# axe: ekrany z wersji 575–589 – „Sprawdź telefon przed jazdą” (lista z ostrzeżeniami i przyciskami), wyjaśnienie napisu u góry z przyciskiem
# „Sprawdź telefon przed jazdą”, napis „brak sygnału GPS…” w czasie jazdy, HUD bez sygnału GPS; dzień albo noc. Użycie: python3 x589axe.py APP [night]
import asyncio,sys,json,collections
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
AXE=open('/tmp/axe/node_modules/axe-core/axe.min.js').read()
RUN="""async()=>{const r=await axe.run(document,{resultTypes:['violations'],rules:{region:{enabled:false}}});
  return r.violations.map(v=>({id:v.id,imp:v.impact,help:v.help,n:v.nodes.length,ex:v.nodes.slice(0,6).map(n=>(n.target||[]).join(' ')+' | '+String(n.html||'').slice(0,110)+' | '+String(n.failureSummary||'').replace(/\\s+/g,' ').slice(0,160))}))}"""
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
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,night=NIGHT,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        # lista „Sprawdź telefon przed jazdą” – z błędem (rozkład), ostrzeżeniem (alarm wyłączony) i przyciskami
        await pg.evaluate("()=>{$('alarmOn').checked=false;chkPhone()}");await pg.wait_for_timeout(900)
        await scan(pg,'„Sprawdź telefon przed jazdą”',acc)
        await pg.evaluate("()=>{$('alarmOn').checked=true;$('histbox').style.display='none'}")
        # wyjaśnienie napisu u góry z przyciskiem
        await pg.evaluate("()=>{infoRefresh();infoExplain()}");await pg.wait_for_timeout(500)
        await scan(pg,'wyjaśnienie napisu u góry (z przyciskiem)',acc)
        await pg.evaluate("()=>$('dlgNo').click()");await pg.wait_for_timeout(300)
        # jazda po trasie i utrata sygnału GPS: napis, szare auto, HUD
        await plan(pg,51.0300,16.7700)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}window.__gpsLostTest=true}")
        co,_=osrm_route((51.1079,17.0385),(51.0300,16.7700));cum,at=poly(co)
        d=40
        for i in range(4):
            la,lo,hh=at(d);await fix(pg,la,lo,hh,12);d+=12;await pg.wait_for_timeout(600)
        await pg.evaluate("()=>{dr=null;drOn=false;gpsAt=Date.now()-40000;gpsRaw=null;infoRefresh()}");await pg.wait_for_timeout(700)
        await scan(pg,'jazda: „brak sygnału GPS…”',acc)
        await pg.evaluate("()=>$('hudBtn').onclick()");await pg.wait_for_timeout(700)
        await scan(pg,'HUD bez sygnału GPS',acc)
        await b.close()
    print('== podsumowanie')
    for k,v in sorted(acc.items(),key=lambda kv:-kv[1]['n']):
        print(f"{k[0]} [{k[1]}] {k[2]} – {v['n']} ({', '.join(sorted(v['where']))})")
        for e in v['ex'][:4]:print('   ',e)
asyncio.run(main())
