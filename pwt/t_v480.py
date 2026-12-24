# Wersja 480: prognoza pociągów – wszystkie pociągi z okna czasu (dotąd 8 najbliższych: pociąg dalej na liście był „niewidoczny”),
# rozkład sięga 3 godzin – przejazd później to „nie wiadomo”, a nie „brak pociągów”; przesunięcie wyjazdu tylko w zasięgu rozkładu;
# zdanie i odpowiedź głosowa mówią, ile przejazdów objęła prognoza
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v480.html');VER=os.environ.get('VER','wersja 480')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];window.__xy=window.__xy||[at(.3),at(.7)];
  return {elements:window.__xy.map((a,i)=>({type:'node',id:9600+i,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'full'}})),full:true}};
  window.__xD0=xDepartures;gtfs=[];
  xDepartures=(c,n)=>{const R=route;if(!R||!R.pts)return [];const k=c.id===9600?'a':c.id===9601?'b':null;if(!k)return [];
    const m=projRoute(R,c.lat,c.lon,0,R.pts.length-2),e=nowT()+Math.max(0,routeT(R,m.along)-routeT(R,R.along||0));
    if(window['__T'+k]==null)window['__T'+k]=e;
    return (window.__o[k]||[]).map(x=>({t:window['__T'+k]+x,late:0,name:'IC 6101 → Kraków Główny',live:false,along:null,sp:null})).slice(0,n||8)}}"""
async def say(pg,txt,wait=400):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>window.voiceCmd(x)",txt);await pg.wait_for_timeout(wait)
    return await pg.evaluate("()=>window.__sp.slice()")
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def plan(pg,o,cond):
    await pg.evaluate("(o)=>{window.__o=o;window.__Ta=null;window.__Tb=null;if($('pick').style.display!=='none')$('pickx').click()}",o);await pg.wait_for_timeout(400)
    await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
    await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
    return await until(pg,cond)
# routeT podmienione: od przejazdu A dodane __xA s, od przejazdu B – __xB s (przejazd „daleko w czasie”)
RT="""(x)=>{if(!window.__rT0)window.__rT0=routeT;const f=window.__rT0;window.__xA=0;window.__xB=0;
  routeT=(R,v)=>{const b=f(R,v);return window.__alB!=null&&v>=window.__alB-5?b+window.__xB:window.__alA!=null&&v>=window.__alA-5?b+window.__xA:b}}"""
AL="""()=>{const R=route,a={};for(const c of R.xs){const m=projRoute(R,c.lat,c.lon,0,R.pts.length-2);a[c.id]=m.along}return a}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate(STUB)
        # 1) dziewięć pociągów wcześniej, dziesiąty – w chwili, gdy tam będziemy
        early=[-600,-545,-490,-435,-380,-325,-270,-215,-160]
        ok=await plan(pg,{'a':early+[20]},"()=>!!$('rxDet')&&/możliwy pociąg|brak pociągów/.test($('rxinfo').textContent)")
        await pg.wait_for_timeout(300)
        tx=await pg.evaluate("()=>$('rxinfo').textContent")
        t('pociąg dziesiąty na liście przejazdu – „możliwy pociąg przy 1 przejeździe” (dotąd „brak pociągów”)',ok and 'możliwy pociąg przy 1 przejeździe' in tx and 'brak pociągów' not in tx,(ok,tx))
        r=await pg.evaluate("()=>{for(const k in slXC)delete slXC[k];const R=route,c=R.xs.find(x=>x.id===9600),m=projRoute(R,c.lat,c.lon,0,R.pts.length-2);return slXInfo(c,m.along).w}")
        t('„Przed nami” / pytanie głosem – ten sam pociąg: „możliwe czekanie – pociąg ok. …”',r.startswith('możliwe czekanie – pociąg ok. '),r)
        r=await pg.evaluate("()=>{const R=route,c=R.xs.find(x=>x.id===9600);showBoard(c);const n=$('xBoard').querySelectorAll('.xr').length;$('xBoardX').click();return n}")
        t('tablica przejazdu – nadal najwyżej 8 pociągów',0<r<=8,r)
        r=await pg.evaluate("()=>[window.__xD0.length,(()=>{const g=gtfs;gtfs=null;try{return window.__xD0({id:1,lat:51,lon:17},99)}finally{gtfs=g}})()]")
        t('xDepartures(c, n) – liczba pociągów jako drugi argument; bez rozkładu nadal null',r==[2,None],r)
        # 2) przejazd B „za 3 godziny” (poza rozkładem) – zdanie mówi, ile przejazdów objęła prognoza
        al=await pg.evaluate(AL)
        await pg.evaluate(RT,None)
        await pg.evaluate("(a)=>{window.__alA=a['9600'];window.__alB=a['9601'];window.__xB=10800}",al)
        ok=await plan(pg,{'a':[900]},"()=>!!$('rxDet')&&/możliwy pociąg|brak pociągów/.test($('rxinfo').textContent)")
        await pg.wait_for_timeout(300)
        tx=await pg.evaluate("()=>$('rxinfo').textContent")
        t('przejazd poza zasięgiem rozkładu – „brak pociągów w Twoim czasie przejazdu przy najbliższym przejeździe (orientacyjnie)”',ok and 'brak pociągów w Twoim czasie przejazdu przy najbliższym przejeździe (orientacyjnie)' in tx,(ok,tx))
        sp=await say(pg,'kiedy najlepiej wyjechać')
        t('głosem: „… nie powinno być pociągów pasażerskich. Prognoza obejmuje najbliższy przejazd na trasie.”',sp==['Według rozkładu teraz na przejazdach na trasie nie powinno być pociągów pasażerskich. Prognoza obejmuje najbliższy przejazd na trasie.'],sp)
        # 3) pociąg przy A tuż przed końcem zasięgu rozkładu – bez „wyjazd za ok. 3 min omija je” (dalej rozkład nic nie wie)
        xa=await pg.evaluate("(a)=>10800-220-window.__rT0(route,a)",al['9600'])
        await pg.evaluate("(x)=>{window.__xA=x}",xa)
        ok=await plan(pg,{'a':[20]},"()=>!!$('rxDet')&&/możliwy pociąg|brak pociągów/.test($('rxinfo').textContent)")
        await pg.wait_for_timeout(300)
        tx=await pg.evaluate("()=>$('rxinfo').textContent")
        t('pociąg na skraju rozkładu – „możliwy pociąg”, ale bez „omija je” (wyjazd później – poza rozkładem)',ok and 'możliwy pociąg przy 1 przejeździe' in tx and 'omija' not in tx,(ok,tx))
        # 4) wszystko w zasięgu – po staremu: bez dopisku o liczbie przejazdów
        await pg.evaluate("()=>{window.__xA=0;window.__xB=0}")
        ok=await plan(pg,{'a':[900]},"()=>!!$('rxDet')&&/możliwy pociąg|brak pociągów/.test($('rxinfo').textContent)")
        await pg.wait_for_timeout(300)
        tx=await pg.evaluate("()=>$('rxinfo').textContent")
        t('wszystkie przejazdy w zasięgu – „brak pociągów w Twoim czasie przejazdu (orientacyjnie)”',ok and 'brak pociągów w Twoim czasie przejazdu (orientacyjnie)' in tx,(ok,tx))
        sp=await say(pg,'kiedy najlepiej wyjechać')
        t('głosem – bez dopisku',sp==['Według rozkładu teraz na przejazdach na trasie nie powinno być pociągów pasażerskich.'],sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
