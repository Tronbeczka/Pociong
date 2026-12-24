# axe: statystyki przejazdów (468), lista obserwowanych (468), karta „Awaria przejazdu” (469); dzień albo noc. Użycie: python3 x470axe.py APP [night]
import asyncio,sys,json,collections
sys.path.insert(0,'/tmp/pwt')
from h import *
AXE=open('/tmp/axe/node_modules/axe-core/axe.min.js').read()
RUN="""async()=>{const r=await axe.run(document,{resultTypes:['violations'],rules:{region:{enabled:false}}});
  return r.violations.map(v=>({id:v.id,imp:v.impact,help:v.help,n:v.nodes.length,ex:v.nodes.slice(0,6).map(n=>(n.target||[]).join(' ')+' | '+String(n.html||'').slice(0,110)+' | '+String(n.failureSummary||'').replace(/\\s+/g,' ').slice(0,140))}))}"""
APP=sys.argv[1];NIGHT='night' in sys.argv[2:]
async def scan(pg,name,acc):
    if not await pg.evaluate("()=>!!window.axe"):await pg.add_script_tag(content=AXE)
    try:await pg.wait_for_function("()=>document.getAnimations().every(a=>a.playState!=='running'||((a.effect&&a.effect.getTiming&&a.effect.getTiming().iterations)===Infinity))",timeout=3000)   # (wersja 487) bez pomiaru w trakcie animacji (np. pojawianie się okna)
    except Exception:pass
    v=await pg.evaluate(RUN)
    for x in v:
        k=(x['id'],x['imp'],x['help']);acc[k]['n']+=x['n'];acc[k]['where'].add(name);acc[k]['ex']+=x['ex']
    print(name,':',', '.join('%s(%d)'%(x['id'],x['n']) for x in v),flush=True)
async def main():
    acc=collections.defaultdict(lambda:{'n':0,'where':set(),'ex':[]})
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,night=NIGHT,app=APP,ls={'wxMap':'false','xhint':'true',
          'xwait':json.dumps({'9101':{'n':3,'s':300,'lat':51.1101,'lon':17.0402},'555':{'n':1,'s':40,'lat':51.1201,'lon':17.0502}}),'xwatch':json.dumps([{'lat':51.1101,'lon':17.0402,'nm':'Przejazd testowy'}])})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await pg.evaluate("()=>{xAdd([xParse({type:'node',id:9101,lat:51.1101,lon:17.0402,tags:{railway:'level_crossing','crossing:barrier':'full'}})])}")
        await pg.evaluate("()=>{openSettings();setCat('data');$('xstat').click()}");await pg.wait_for_timeout(500);await scan(pg,'statystyki przejazdów',acc)
        await pg.evaluate("()=>{$('histbox').style.display='none';openSettings();setCat('data');$('xwatch').click()}");await pg.wait_for_timeout(500);await scan(pg,'obserwowane',acc)
        await pg.evaluate("()=>{$('histbox').style.display='none';showBoard(xAll.get(9101));$('xFail').click()}");await pg.wait_for_timeout(500);await scan(pg,'awaria przejazdu',acc)
        await b.close()
    print('\n== podsumowanie')
    for (i,imp,h),d in sorted(acc.items(),key=lambda kv:({'critical':0,'serious':1,'moderate':2,'minor':3}.get(kv[0][1],4),-kv[1]['n'])):
        print('%-28s %-9s %4d  %s  [%s]'%(i,imp,d['n'],h,', '.join(sorted(d['where']))))
        for e in d['ex'][:6]:print('      ',e[:300])
asyncio.run(main())
