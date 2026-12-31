# Wersja 699: przejazdy za granicą – zamiast „brak pociągów” „za granicą – bez rozkładu jazdy” (Görlitz, przy granicy – „rozkład może być niepełny”): obserwowane (nextTrainTxt), tablica przejazdu (bez „W ciągu
# 3 godzin nie ma kursów…” i „żaden pociąg … 20 minut”; z pociągiem z polskiego rozkładu – dopisek), głos „kiedy najbliższy pociąg”, pasek przy dojeździe
# do przejazdu w Czechach (w Polsce – nadal „brak pociągów pasażerskich…”), planer: trasa w Czechach – „wszystkie za granicą – bez rozkładu jazdy”,
# bez prognozy „brak pociągów”, głos „kiedy najlepiej wyjechać” i „czy będę czekać na przejeździe”; trasa w Polsce – jak dotąd
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v699.html');VER=os.environ.get('VER','wersja 699')
OUT='/tmp/shots/v699';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v682.py').read();i=src.index('CASES=[');M={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v682.html');VER=os.environ.get('VER','wersja 682')","APP=None;VER=None"),'t682','exec'),M)
CZ=(50.4000,16.1600);PL=(51.1079,17.0385)
DEP="()=>{gtfs=[];window.__dep={};xDepartures=(c,n)=>(window.__dep[c.id]||[]).slice();try{for(const k in xNI)delete xNI[k]}catch(e){}}"
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];const xy=[at(.3),at(.7)];
  return {elements:xy.map((a,i)=>({type:'node',id:9900+i+(a[0]<51?50:0),lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'full'}})),full:true}}}"""
async def plan(pg,a,bb):
    M['SC'].update(a=a,b=bb,st=[('',False)])
    await goto(pg,a[0],a[1],hd=90,speed=0,zoom=1,tilt=50,wait=300)
    await pg.evaluate("()=>{try{clearRoute()}catch(e){}F.to.el.value='';F.to.pt=null;$('dep').value='';showPlanner()}");await pg.wait_for_timeout(300)
    await pg.evaluate("(x)=>{showSug([{title:'Cel',sub:'',label:'Cel testowy',lat:x[0],lon:x[1]}],'to');$('sug').firstChild.click()}",list(bb))
    for _ in range(120):
        if await pg.evaluate("()=>!!route&&Array.isArray(route.xs)&&route.xs.length===2&&/Przejazdy kolejowe na trasie: 2/.test($('rxinfo').textContent)&&!!route.fcHit===!route.xs.every(xAbr)"):return True
        await pg.wait_for_timeout(250)
    return False
async def approach(pg,o,lab):   # przejazd 520 m na północ jako jedyny w okolicy (bez wczytywania przejazdów i śledzenia drogi na mapie – sprawdzamy sam napis)
    await goto(pg,o[0],o[1],hd=0,speed=0,zoom=1,tilt=50,wait=400)
    await pg.evaluate(DEP)
    await pg.evaluate("(x)=>{window.__lc=window.__lc||loadCrossings;loadCrossings=()=>{};window.__rt=window.__rt||roadTrace;roadTrace=()=>null;const c={id:x[2],lat:x[0]+520/111195,lon:x[1],br:'full',tr:1};crossings=[c];xAdd([c]);lastFetch={lat:x[0],lon:x[1]}}",[o[0],o[1],lab])
    seen=None
    try:
        for k in range(0,16):
            await fix(pg,o[0]+k*30/111195,o[1],0,15);await pg.wait_for_timeout(150)
            r=await pg.evaluate("()=>({big:$('big').textContent,sub:$('sub').textContent})")
            if r['big'] in ('Przejazd kolejowy','Przejazd bez zapór'):seen=r;break
    finally:
        await pg.evaluate("()=>{if(window.__lc)loadCrossings=window.__lc;if(window.__rt)roadTrace=window.__rt}")
    return seen
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=PL[0],lon=PL[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',M['osrm'])])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await pg.evaluate(DEP)
        # obserwowane przejazdy: tekst o najbliższym pociągu
        r=await pg.evaluate("(x)=>[nextTrainTxt({id:'wcz',lat:x[0],lon:x[1]}),nextTrainTxt({id:'wpl',lat:x[2],lon:x[3]})]",[CZ[0],CZ[1],PL[0],PL[1]])
        if r[0]!='za granicą – bez rozkładu jazdy':
            t('obserwowany przejazd w Czechach: „za granicą – bez rozkładu jazdy”',False,r);await b.close();t.end();return
        t('obserwowany przejazd w Czechach: „za granicą – bez rozkładu jazdy”, w Polsce – „brak pociągów w ciągu 3 godzin”',r==['za granicą – bez rozkładu jazdy','brak pociągów w ciągu 3 godzin'],r)
        GZ=(51.1465,14.9750)   # Görlitz, ok. 0,5 km od granicy
        r=await pg.evaluate("(x)=>nextTrainTxt({id:'wgz',lat:x[0],lon:x[1]})",list(GZ))
        t('obserwowany przejazd w Görlitz (przy granicy): „przy granicy – rozkład może być niepełny”',r=='przy granicy – rozkład może być niepełny',r)
        # tablica przejazdu
        BD="(x)=>{showBoard({id:x[2],lat:x[0],lon:x[1],br:'full',tr:1});const B=$('xBoard');const o={t:B.textContent,vis:getComputedStyle(B).display!=='none'};$('xBoardX').click();return o}"
        r=await pg.evaluate(BD,[CZ[0],CZ[1],'bcz'])
        t('tablica przejazdu w Czechach: „Przejazd za granicą – aplikacja zna tylko polski rozkład jazdy. Patrz na sygnalizację i rogatki.”, bez „nie ma kursów” i „żaden pociąg”',
          r['vis'] and 'Przejazd za granicą – aplikacja zna tylko polski rozkład jazdy. Patrz na sygnalizację i rogatki.' in r['t'] and 'nie ma kursów' not in r['t'] and 'żaden pociąg' not in r['t'],r['t'][:400])
        r=await pg.evaluate(BD,[PL[0],PL[1],'bpl'])
        t('tablica przejazdu w Polsce – jak dotąd („W ciągu 3 godzin nie ma kursów…”, „żaden pociąg … w ciągu 20 minut”)',
          'W ciągu 3 godzin nie ma kursów pasażerskich przez ten przejazd.' in r['t'] and 'żaden pociąg pasażerski nie dojedzie do tego przejazdu w ciągu 20 minut' in r['t'] and 'za granicą' not in r['t'],r['t'][:400])
        r=await pg.evaluate(BD,[GZ[0],GZ[1],'bgz'])
        t('tablica przejazdu w Görlitz (przy granicy): „Przejazd przy granicy – w rozkładzie może brakować pociągów z sąsiedniego kraju. Patrz na sygnalizację i rogatki.”',
          'Przejazd przy granicy – w rozkładzie może brakować pociągów z sąsiedniego kraju. Patrz na sygnalizację i rogatki.' in r['t'] and 'nie ma kursów' not in r['t'] and 'żaden pociąg' not in r['t'],r['t'][:400])
        await pg.evaluate("()=>{window.__dep['bcz2']=[{t:nowT()+3600,late:0,name:'KD 66721 → Hradec Králové',live:false,along:null,sp:null}]}")
        r=await pg.evaluate(BD,[CZ[0],CZ[1],'bcz2'])
        t('tablica przejazdu w Czechach z pociągiem z polskiego rozkładu: pociąg i dopisek „widać tylko pociągi z polskiego rozkładu jazdy”',
          'Przejazd za granicą – widać tylko pociągi z polskiego rozkładu jazdy.' in r['t'] and 'KD 66721' in r['t'],r['t'][:400])
        # głos
        VO="(x)=>{const o=nearestX,out=[];try{nearestX=()=>({id:x[2],lat:x[0],lon:x[1],d:800});window.__sp=[];window.voiceCmd('kiedy najbliższy pociąg');out.push(window.__sp[0])}finally{nearestX=o}return out[0]}"
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        a=await pg.evaluate(VO,[CZ[0],CZ[1],'vcz']);c=await pg.evaluate(VO,[PL[0],PL[1],'vpl'])
        t('głos „kiedy najbliższy pociąg” przy przejeździe w Czechach: „… jest za granicą – nie znam tamtejszego rozkładu jazdy. Patrz na sygnalizację i rogatki.”; w Polsce – jak dotąd',
          bool(a) and a.startswith('Najbliższy przejazd, ') and a.endswith(' stąd, jest za granicą – nie znam tamtejszego rozkładu jazdy. Patrz na sygnalizację i rogatki.') and bool(c) and c.endswith('przez trzy godziny nie ma pociągów'),(a,c))
        # pasek przy dojeździe do przejazdu
        r=await approach(pg,CZ,'acz')
        if r:await pg.screenshot(path=f'{OUT}/pasek_cz_{VER.split()[-1]}.png')
        t('dojazd do przejazdu w Czechach: pasek „Przejazd kolejowy” · „Za granicą – bez rozkładu jazdy”',r is not None and 'za granicą – bez rozkładu jazdy' in r['sub'].lower() and 'brak pociągów' not in r['sub'].lower(),r)
        r=await approach(pg,PL,'apl')
        t('dojazd do przejazdu w Polsce: nadal „Brak pociągów pasażerskich w najbliższych 3 godzinach”',r is not None and 'brak pociągów pasażerskich w najbliższych 3 godzinach' in r['sub'].lower(),r)
        # planer
        await pg.evaluate(STUB);await pg.evaluate(DEP)
        ok=await plan(pg,CZ,(50.21,15.83))
        rx=await pg.evaluate("()=>$('rxinfo').textContent")
        t('planer, trasa w Czechach: „Przejazdy kolejowe na trasie: 2 · wszystkie za granicą – bez rozkładu jazdy”, bez prognozy „brak pociągów”',
          ok and rx.startswith('Przejazdy kolejowe na trasie: 2 · wszystkie za granicą – bez rozkładu jazdy') and 'brak pociągów' not in rx and 'prognoza' not in rx,(ok,rx[:300]))
        await pg.evaluate("()=>{const e=$('rxinfo');e&&e.scrollIntoView({block:'center'})}");await pg.wait_for_timeout(200)
        await pg.screenshot(path=f'{OUT}/planer_cz_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("()=>window.voiceCmd('kiedy najlepiej wyjechać')");await pg.wait_for_timeout(500)
        sp=await pg.evaluate("()=>window.__sp.slice()")
        t('głos „kiedy najlepiej wyjechać” (trasa w Czechach): „Przejazdy kolejowe na trasie są za granicą – nie znam tamtejszego rozkładu jazdy.”',sp==['Przejazdy kolejowe na trasie są za granicą – nie znam tamtejszego rozkładu jazdy.'],sp)
        await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("()=>window.voiceCmd('czy będę czekać na przejeździe')");await pg.wait_for_timeout(500)
        sp=await pg.evaluate("()=>window.__sp.slice()")
        t('głos „czy będę czekać na przejeździe” (trasa w Czechach): „… Przejazd jest za granicą – nie znam tamtejszego rozkładu jazdy, patrz na sygnalizację i rogatki.”',
          len(sp)==1 and sp[0].startswith('Najbliższy przejazd kolejowy za ') and sp[0].endswith(' Przejazd jest za granicą – nie znam tamtejszego rozkładu jazdy, patrz na sygnalizację i rogatki.'),sp)
        await pg.evaluate(DEP)
        ok=await plan(pg,(51.10,17.03),(51.03,16.77))
        rx=await pg.evaluate("()=>$('rxinfo').textContent")
        t('planer, trasa w Polsce – jak dotąd: „Przejazdy kolejowe na trasie: 2 · prognoza wg rozkładu: brak pociągów w Twoim czasie przejazdu (orientacyjnie)”',
          ok and rx.startswith('Przejazdy kolejowe na trasie: 2 · prognoza wg rozkładu: brak pociągów w Twoim czasie przejazdu') and 'za granicą' not in rx,(ok,rx[:300]))
        await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("()=>window.voiceCmd('czy będę czekać na przejeździe')");await pg.wait_for_timeout(500)
        sp=await pg.evaluate("()=>window.__sp.slice()")
        t('głos „czy będę czekać na przejeździe” (trasa w Polsce) – jak dotąd („Według rozkładu w tym czasie nie ma tam pociągu pasażerskiego…”)',
          len(sp)==1 and 'Według rozkładu w tym czasie nie ma tam pociągu pasażerskiego' in sp[0] and 'za granicą' not in sp[0],sp)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
