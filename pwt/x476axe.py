# axe: ekrany spoza x281axe / x433axe / x470axe – działy ustawień, osiągnięcia, przykładowy alarm, tablica pociągu, planer z „Więcej opcji”
# (przyjazd na godzinę), trasa na mapie z opisem przejazdów; dzień albo noc. Użycie: python3 x476axe.py APP [night]
import asyncio,sys,json,collections,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
AXE=open('/tmp/axe/node_modules/axe-core/axe.min.js').read()
RUN="""async()=>{const r=await axe.run(document,{resultTypes:['violations'],rules:{region:{enabled:false}}});
  return r.violations.map(v=>({id:v.id,imp:v.impact,help:v.help,n:v.nodes.length,ex:v.nodes.slice(0,6).map(n=>(n.target||[]).join(' ')+' | '+String(n.html||'').slice(0,110)+' | '+String(n.failureSummary||'').replace(/\\s+/g,' ').slice(0,140))}))}"""
APP=sys.argv[1];NIGHT='night' in sys.argv[2:]
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];
  return {elements:[.2,.6].map((f,i)=>{const a=at(f);return {type:'node',id:9800+i,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':i?'no':'full'}}}),full:true}}}"""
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
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,night=NIGHT,app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await pg.evaluate(STUB)
        await pg.evaluate("()=>{openSettings()}");await pg.wait_for_timeout(400)
        for c in ['look','snd','car','drive','data','about']:
            await pg.evaluate(f"()=>{{setCat('{c}')}}");await pg.wait_for_timeout(400);await scan(pg,'ustawienia: '+c,acc)
        await pg.evaluate("()=>{setCat('');$('achOpen').click()}");await pg.wait_for_timeout(500);await scan(pg,'osiągnięcia',acc)
        await pg.evaluate("()=>{closeSettings()}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{try{showTrainBoard({id:'IC 6101 → Kraków Główny',lat:51.1,lon:17.0,speed:50,late:3})}catch(e){}}");await pg.wait_for_timeout(400);await scan(pg,'tablica pociągu',acc)
        await pg.evaluate("()=>{const x=$('xBoardX');if(x)x.click()}")
        if await pg.evaluate("()=>typeof alarmDemo==='function'||typeof testAlarm==='function'"):
            await pg.evaluate("()=>{try{(window.alarmDemo||window.testAlarm)()}catch(e){}}");await pg.wait_for_timeout(600);await scan(pg,'przykładowy alarm',acc)
            await pg.evaluate("()=>{try{$('alOk').click()}catch(e){}}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{showPlanner();showSug([{title:'Kąty Wrocławskie',sub:'Rynek',label:'Kąty Wrocławskie, Rynek',lat:51.03,lon:16.77}],'to');$('sug').firstChild.click()}")
        for _ in range(60):
            if await pg.evaluate("()=>!!route&&$('rinfo').textContent.indexOf('Trasa:')>=0"):break
            await pg.wait_for_timeout(250)
        A=(datetime.datetime.now()+datetime.timedelta(minutes=80)).replace(second=0,microsecond=0).strftime('%Y-%m-%dT%H:%M')
        if await pg.evaluate("()=>!!$('arrBy')"):
            await pg.evaluate("(v)=>{const e=$('arrBy');e.value=v;e.dispatchEvent(new Event('change',{bubbles:true}))}",A)
            for _ in range(60):
                if await pg.evaluate("()=>$('rinfo').textContent.startsWith('Wyjedź o ')"):break
                await pg.wait_for_timeout(250)
        await pg.evaluate("()=>{const m=$('more');m.open=true}");await pg.wait_for_timeout(400);await scan(pg,'planer: więcej opcji (przyjazd na godzinę)',acc)
        await pg.evaluate("()=>{const m=$('more');m.open=false;if(getComputedStyle($('pkMap')).display!=='none')$('pkMap').click()}");await pg.wait_for_timeout(1600);await scan(pg,'trasa na mapie (opis przejazdów)',acc)
        await b.close()
    print('\n== podsumowanie')
    for (i,imp,h),d in sorted(acc.items(),key=lambda kv:({'critical':0,'serious':1,'moderate':2,'minor':3}.get(kv[0][1],4),-kv[1]['n'])):
        print('%-28s %-9s %4d  %s  [%s]'%(i,imp,d['n'],h,', '.join(sorted(d['where']))))
        for e in d['ex'][:6]:print('      ',e[:300])
asyncio.run(main())
