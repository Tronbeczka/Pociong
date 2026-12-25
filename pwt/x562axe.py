# axe: ekrany z wersji 555–562 – „Znaki na mapie” (legenda), planer bez zgody na lokalizację (komunikat z odnośnikiem, okno z instrukcją),
# napis „brak internetu” (offline), „Co nowego”; dzień albo noc. Użycie: python3 x562axe.py APP [night]
import asyncio,sys,json,collections
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
AXE=open('/tmp/axe/node_modules/axe-core/axe.min.js').read()
RUN="""async()=>{const r=await axe.run(document,{resultTypes:['violations'],rules:{region:{enabled:false}}});
  return r.violations.map(v=>({id:v.id,imp:v.impact,help:v.help,n:v.nodes.length,ex:v.nodes.slice(0,6).map(n=>(n.target||[]).join(' ')+' | '+String(n.html||'').slice(0,110)+' | '+String(n.failureSummary||'').replace(/\\s+/g,' ').slice(0,200))}))}"""
APP=sys.argv[1];NIGHT='night' in sys.argv[2:]
async def scan(pg,name,acc):
    if not await pg.evaluate("()=>!!window.axe"):await pg.add_script_tag(content=AXE)
    try:await pg.wait_for_function("()=>document.getAnimations().every(a=>a.playState!=='running'||((a.effect&&a.effect.getTiming&&a.effect.getTiming().iterations)===Infinity))",timeout=3000)
    except Exception:pass
    v=await pg.evaluate(RUN)
    for x in v:
        k=(x['id'],x['imp'],x['help']);acc[k]['n']+=x['n'];acc[k]['where'].add(name);acc[k]['ex']+=x['ex']
    print(name,':',', '.join('%s(%d)'%(x['id'],x['n']) for x in v),flush=True)
async def main():
    acc=collections.defaultdict(lambda:{'n':0,'where':set(),'ex':[]})
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,night=NIGHT,app=APP,ls={'wxMap':'false','xhint':'true','seenVer':'554'})
        for _ in range(20):
            if await pg.evaluate("()=>$('dlg').classList.contains('open')"):break
            await pg.wait_for_timeout(400)
        await scan(pg,'„Co nowego”',acc)
        await pg.evaluate("()=>{$('dlgOk').click()}");await pg.wait_for_timeout(300)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=700)
        await pg.evaluate("()=>{openSettings();setCat('legend')}");await pg.wait_for_timeout(500);await scan(pg,'ustawienia: Znaki na mapie',acc)
        await pg.evaluate("()=>{closeSettings()}");await pg.wait_for_timeout(300)
        await pg.context.set_offline(True);await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{infoRefresh()}");await pg.wait_for_timeout(300);await scan(pg,'napis „brak internetu”',acc)
        await pg.context.set_offline(False)
        await pg.evaluate("()=>{window.gpsErr=true;showPlanner();gpsPlanNote({code:1})}");await pg.wait_for_timeout(500);await scan(pg,'planer bez zgody na lokalizację',acc)
        await pg.evaluate("()=>{$('rinfo').querySelector('.gpsHow').click()}");await pg.wait_for_timeout(500);await scan(pg,'okno „Jak włączyć lokalizację”',acc)
        await b.close()
    print('== podsumowanie')
    for k,v in sorted(acc.items(),key=lambda kv:-kv[1]['n']):
        print(f"{k[0]} [{k[1]}] {k[2]} – {v['n']} ({', '.join(sorted(v['where']))})")
        for e in v['ex'][:4]:print('   ',e)
asyncio.run(main())
