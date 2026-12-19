# Wersja 252: trasy alternatywne z serwera OSRM (bez klucza TomTom): wybór tras w planowaniu, etykiety „Najszybsza”, „Najkrótsza”, „Mniej przejazdów”
import asyncio,sys,os,math,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v252.html');VER=os.environ.get('VER','wersja 252')
OUT='/tmp/shots/v252';os.makedirs(OUT,exist_ok=True)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        reqs=[]
        pg.on('request',lambda r:reqs.append(r.url) if 'router.project-osrm.org' in r.url else None)
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1200)
        await plan(pg,51.0905,17.0680)
        for _ in range(60):
            if await pg.evaluate("()=>!!(planRoute.r&&route)"):break
            await pg.wait_for_timeout(500)
        await pg.wait_for_timeout(800)
        t('planowanie: zapytanie z trasami alternatywnymi',any('alternatives=true' in u for u in reqs),reqs)
        q=await pg.evaluate("()=>({n:planRoute.alts&&planRoute.alts.length,d:(planRoute.alts||[]).map(r=>Math.round(r.duration)),st:(planRoute.alts||[]).map(r=>r.steps&&r.steps.length),first:planRoute.r===planRoute.alts[0],btn:document.querySelectorAll('#altlist .alt').length})")
        t('dwie trasy do wyboru, najszybsza pierwsza i wybrana, każda z krokami',q['n']==2 and q['d'][0]<=q['d'][1] and all(x and x>2 for x in q['st']) and q['first'] and q['btn']==2,q)
        tg=await pg.evaluate("()=>[...document.querySelectorAll('#altlist .alt')].map(b=>[...b.querySelectorAll('.tg')].map(e=>e.textContent))")
        t('etykiety: „Najszybsza” i „+N min”',tg[0][0]=='Najszybsza' and tg[1][0].startswith('+') and tg[1][0].endswith('min'),tg)
        # liczba przejazdów kolejowych na każdej trasie
        for _ in range(40):
            xs=await pg.evaluate("()=>[...document.querySelectorAll('#altlist .alt .rcx span')].map(e=>e.textContent)")
            if xs and all('Sprawdzam' not in x for x in xs):break
            await pg.wait_for_timeout(500)
        t('każda trasa: liczba przejazdów kolejowych',len(xs)==2 and all(('przejazd' in x) for x in xs),xs)
        await pg.screenshot(path=f'{OUT}/t_alts.png')
        # wybór drugiej trasy
        L0=await pg.evaluate("()=>Math.round(route.len)")
        await pg.evaluate("()=>document.querySelectorAll('#altlist .alt')[1].click()")
        await pg.wait_for_timeout(1200)
        q=await pg.evaluate("()=>({sel:planRoute.r===planRoute.alts[1],len:Math.round(route.len),on:[...document.querySelectorAll('#altlist .alt')].map(b=>b.classList.contains('on')),ch:!!planRoute.choice})")
        t('wybór drugiej trasy: nowa trasa, zaznaczona na liście',q['sel'] and q['len']!=L0 and q['on']==[False,True] and q['ch'],(q,L0))
        # etykieta „Najkrótsza” (dłuższa w czasie, wyraźnie krótsza w km)
        tg=await pg.evaluate("""()=>{const co=[[17.03,51.1],[17.04,51.11]];
          const A={duration:600,distance:5200,geometry:{coordinates:co},xsN:[{nb:0},{nb:0}]},B={duration:700,distance:4600,geometry:{coordinates:co},xsN:[{nb:0}]},C={duration:640,distance:5100,geometry:{coordinates:co},xsN:[{nb:0},{nb:0},{nb:0}]};
          const o=[planRoute.alts,planRoute.r];planRoute.alts=[A,B,C];planRoute.r=A;renderAlts();
          const out=[...document.querySelectorAll('#altlist .alt')].map(b=>[...b.querySelectorAll('.tg')].map(e=>e.textContent));
          planRoute.alts=o[0];planRoute.r=o[1];renderAlts();return out}""")
        t('„Najkrótsza” i „Mniej przejazdów” przy trasie krótszej o ponad 300 m',tg[1]==['+2 min','Najkrótsza','Mniej przejazdów'] and tg[0]==['Najszybsza'] and tg[2]==['+1 min'],tg)
        await b.close()
        # w czasie jazdy (nowa trasa po zjeździe) i z przystankiem – bez tras alternatywnych
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        reqs.clear();pg.on('request',lambda r:reqs.append(r.url) if 'router.project-osrm.org' in r.url else None)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1000)
        r=await pg.evaluate("async()=>{const x=await fetchRoute({lat:51.1079,lon:17.0385},{lat:51.0905,lon:17.068},30);return {alts:!!x.alts,st:x.steps.length}}")
        t('nowa trasa w czasie jazdy: jedna trasa (bez alternatyw)',not r['alts'] and r['st']>2 and all('alternatives=false' in u for u in reqs),(r,reqs))
        reqs.clear()
        r=await pg.evaluate("async()=>{viaList=[{lat:51.1,lon:17.05}];try{const x=await fetchRoute({lat:51.1079,lon:17.0385},{lat:51.0905,lon:17.068},null,true);return {alts:!!x.alts}}finally{viaList=[]}}")
        t('z przystankiem po drodze: bez tras alternatywnych (serwer liczy je tylko między dwoma punktami)',not r['alts'] and reqs and all('alternatives=false' in u for u in reqs),(r,reqs))
        await b.close()
        # TomTom (domyślny serwer tras): numery dróg, drogowskazy i kąt zjazdu z ronda trafiają do kroków; trasy alternatywne jak dotąd
        def ttj(off):
            pts=[{'latitude':51.1079+i*0.0005,'longitude':17.0385+off} for i in range(40)]
            ins=[{'maneuver':'DEPART','routeOffsetInMeters':0,'travelTimeInSeconds':0,'street':'Oławska'},
                 {'maneuver':'ENTER_HIGHWAY_RIGHT_LANE','routeOffsetInMeters':600,'travelTimeInSeconds':60,'roadNumbers':['A4','E40'],'signpostText':'Katowice'},
                 {'maneuver':'ROUNDABOUT_RIGHT','routeOffsetInMeters':1200,'travelTimeInSeconds':120,'street':'Legnicka','roadNumbers':['DK94'],'roundaboutExitNumber':2,'turnAngleInDecimalDegrees':75},
                 {'maneuver':'ARRIVE','routeOffsetInMeters':2200,'travelTimeInSeconds':220}]
            return {'routes':[{'summary':{'lengthInMeters':2200,'travelTimeInSeconds':220+off*1000},'legs':[{'points':pts}],'guidance':{'instructions':ins},'sections':[]}]}
        async def tt(route,req):
            j=ttj(0);j['routes'].append(ttj(0.002)['routes'][0])
            await route.fulfill(status=200,content_type='application/json',body=json.dumps(j))
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'},routes=[('https://api.tomtom.com/routing/**',tt)])
        r=await pg.evaluate("""async()=>{const x=await fetchRoute({lat:51.1079,lon:17.0385},{lat:51.12,lon:17.04},null,true);
          return {n:x.alts&&x.alts.length,st:x.steps.map(s=>[s.type,s.mod,s.name,s.ref,s.dest,s.ang,s.exit]),t1:navStep(x.steps[1],true).txt,t2:navStep(x.steps[2],true),dv:navDir(x.steps[1])}}""")
        t('TomTom: dwie trasy; kroki z numerami dróg, drogowskazem i kątem zjazdu',r['n']==2 and r['st'][1]==['on ramp','right','A4','A4;E40','Katowice',None,None] and r['st'][2][5]==75,r)
        t('TomTom: „Skręć w prawo na wjazd · A4 E40 Katowice” (wersja 285), rondo z kątem 75° i tablicą 94',r['t1']=='Skręć w prawo na wjazd · A4 E40 Katowice' and r['t2']['ic']=='rb|75|2' and r['t2']['sh']==['94'] and r['t2']['lb']=='Legnicka' and r['dv']==', kierunek Katowice',r)
        await b.close()
    t.end()
asyncio.run(main())
