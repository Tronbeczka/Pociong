# przegląd dostępności (axe-core 4) ekranów z wersji 422–456: lista ulubionych z ołówkiem i okno zmiany nazwy, planer z listą przejazdów (godziny, możliwy pociąg)
# i tablicą przejazdu z listy
# i aktywnymi opcjami („Więcej opcji”), trasa na mapie z planera; dzień i noc. Użycie: python3 x433axe.py APP [night]
import asyncio,sys,json,collections
sys.path.insert(0,'/tmp/pwt')
from h import *
AXE=open('/tmp/axe/node_modules/axe-core/axe.min.js').read()
RUN="""async()=>{const r=await axe.run(document,{resultTypes:['violations'],rules:{region:{enabled:false}}});
  return r.violations.map(v=>({id:v.id,imp:v.impact,help:v.help,n:v.nodes.length,ex:v.nodes.slice(0,6).map(n=>(n.target||[]).join(' ')+' | '+String(n.html||'').slice(0,110)+' | '+String(n.failureSummary||'').replace(/\\s+/g,' ').slice(0,140))}))}"""
async def scan(pg,name,acc):   # jak w x281axe.py (bez importu – tamten plik od razu uruchamia swój przegląd)
    if not await pg.evaluate("()=>!!window.axe"):await pg.add_script_tag(content=AXE)
    try:await pg.wait_for_function("()=>document.getAnimations().every(a=>a.playState!=='running'||((a.effect&&a.effect.getTiming&&a.effect.getTiming().iterations)===Infinity))",timeout=3000)   # (wersja 487) bez pomiaru w trakcie animacji (np. pojawianie się okna)
    except Exception:pass
    v=await pg.evaluate(RUN)
    for x in v:
        k=(x['id'],x['imp'],x['help']);acc[k]['n']+=x['n'];acc[k]['where'].add(name);acc[k]['ex']+=x['ex']
    print(name,':',', '.join('%s(%d)'%(x['id'],x['n']) for x in v),flush=True)
APP=sys.argv[1];NIGHT='night' in sys.argv[2:]
FAV=[{'title':'Siłownia','sub':'','label':'Kasztanowa 5, Wrocław','lat':51.12,'lon':17.0},{'title':'Rynek','sub':'','label':'Rynek, Oława','lat':50.94,'lon':17.29}]
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))],a=at(.7),b=at(.2),c=at(.45);
  return {elements:[{type:'node',id:9101,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'no','crossing:light':'no'}},
    {type:'node',id:9102,lat:b[0],lon:b[1],tags:{railway:'level_crossing','crossing:barrier':'full',tracks:'2'}},
    {type:'node',id:9103,lat:c[0],lon:c[1],tags:{railway:'level_crossing','crossing:light':'yes'}}],full:true}};
  gtfs=[];xDepartures=c=>{const R=route;if(!R||!R.pts)return [];const m=projRoute(R,c.lat,c.lon,0,R.pts.length-2),eta=nowT()+Math.max(0,routeT(R,m.along)-routeT(R,R.along||0));   // od 454: „możliwy pociąg”
    return (c.id===9103?[25,205,325]:[700]).map((o,i)=>({t:eta+o,late:c.id===9103&&!i?4:0,name:'IC 610'+i+' → Kraków Główny',live:true,along:null,sp:null})).concat([{t:eta+1900,late:0,name:'KD 66100 → Legnica',live:false,along:null,sp:null}])}}"""   # od 461: trzy pociągi – „wyjazd za ok. 8 min” z przyciskiem
async def main():
    acc=collections.defaultdict(lambda:{'n':0,'where':set(),'ex':[]})
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,night=NIGHT,app=APP,ls={'wxMap':'false','xhint':'true','favs':json.dumps(FAV),'xoff84':'1','opts':json.dumps({'mw':True,'x':True})})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1200)
        await pg.evaluate(STUB)
        await pg.evaluate("()=>$('srchfab').click()");await pg.wait_for_timeout(1200);await scan(pg,'ulubione',acc)
        if await pg.evaluate("()=>!!$('srchFavs').querySelector('button.fe')"):
            await pg.evaluate("()=>$('srchFavs').querySelector('button.fe').click()");await pg.wait_for_timeout(400);await scan(pg,'zmiana nazwy',acc);await pg.evaluate("()=>$('dlgNo').click()")
        await pg.evaluate("()=>$('srchX').click()");await pg.wait_for_timeout(300)
        if await pg.evaluate("()=>!!$('mpHist')"):   # od 439/441: historia z przejazdami do ponownej jazdy, „Historia i dane” z kopią danych
            await pg.evaluate("()=>{const t=Date.now();localStorage.setItem('hist',JSON.stringify([{t,to:'Kąty Wrocławskie',km:25.9,min:23,est:21,x:3,xw:240,lat:51.03,lon:16.77},{t:t-864e5,to:'Rynek',km:2,min:8,est:7}]));$('hist').click()}")
            await pg.wait_for_timeout(400);await scan(pg,'historia przejazdów',acc);await pg.evaluate("()=>{$('histbox').style.display='none'}")
            await pg.evaluate("()=>{openSettings();setCat('data')}");await pg.wait_for_timeout(500);await scan(pg,'historia i dane',acc);await pg.evaluate("()=>closeSettings()")
        await pg.evaluate("()=>{showPlanner();showSug([{title:'Kąty Wrocławskie',sub:'Rynek',label:'Kąty Wrocławskie, Rynek',lat:51.03,lon:16.77}],'to');$('sug').firstChild.click()}")
        for _ in range(60):
            if await pg.evaluate("()=>!!route&&!rerouting&&!!document.querySelector('#altlist .alt')"):break
            await pg.wait_for_timeout(250)
        await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{const d=$('rxDet');if(d)d.open=true;const m=$('more');if(m)m.open=false}");await pg.wait_for_timeout(300);await scan(pg,'planer: przejazdy i opcje',acc)
        if await pg.evaluate("()=>!!$('rxDet')&&$('rxList').querySelectorAll('.rxr').length>1"):   # od 456: tablica przejazdu z listy – „Będziesz tu ok. …”
            await pg.evaluate("()=>{$('rxList').querySelectorAll('.rxr')[1].click()}");await pg.wait_for_timeout(600);await scan(pg,'tablica przejazdu z listy',acc)
            await pg.evaluate("()=>{const x=$('xBoardX');if(x)x.click()}");await pg.wait_for_timeout(300)
        if await pg.evaluate("()=>!!$('pkMap')&&getComputedStyle($('pkMap')).display!=='none'"):
            await pg.evaluate("()=>$('pkMap').click()");await pg.wait_for_timeout(1500);await scan(pg,'trasa na mapie',acc)
        else:print('(trasa na mapie: przycisk niewidoczny)')
        await b.close()
    print('\n== podsumowanie')
    for (i,imp,h),d in sorted(acc.items(),key=lambda kv:({'critical':0,'serious':1,'moderate':2,'minor':3}.get(kv[0][1],4),-kv[1]['n'])):
        print('%-28s %-9s %4d  %s  [%s]'%(i,imp,d['n'],h,', '.join(sorted(d['where']))))
        for e in d['ex'][:6]:print('      ',e[:300])
asyncio.run(main())
