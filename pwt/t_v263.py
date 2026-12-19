# Wersja 263: wskazówki z TomTom – wjazd na autostradę, przystanki, prosto, jezdnia równoległa, prom, „zawróć, jeśli to możliwe”
import asyncio,sys,os,math,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v263.html');VER=os.environ.get('VER','wersja 263')
def ttj():
    pts=[{'latitude':51.1079+i*0.0005,'longitude':17.0385} for i in range(80)]
    I=lambda m,off,**k:dict({'maneuver':m,'routeOffsetInMeters':off,'travelTimeInSeconds':off//10},**k)
    ins=[I('DEPART',0,street='Oławska'),I('ENTER_MOTORWAY',500,roadNumbers=['A4'],signpostText='Katowice',turnAngleInDecimalDegrees=18),
         I('WAYPOINT_REACHED',1500),I('STRAIGHT',2000,street='Legnicka'),I('SWITCH_PARALLEL_ROAD',2600,turnAngleInDecimalDegrees=-15),
         I('TAKE_FERRY',3200),I('TRY_MAKE_UTURN',3700),I('FOLLOW',3900),I('ARRIVE_RIGHT',4400)]
    return {'routes':[{'summary':{'lengthInMeters':4400,'travelTimeInSeconds':440},'legs':[{'points':pts[:40]},{'points':pts[39:]}],'guidance':{'instructions':ins},'sections':[]}]}
async def main():
    t=T()
    async with async_playwright() as p:
        async def tt(route,req):
            await route.fulfill(status=200,content_type='application/json',body=json.dumps(ttj()))
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'},routes=[('https://api.tomtom.com/routing/**',tt)])
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        r=await pg.evaluate("""async()=>{const x=await fetchRoute({lat:51.1079,lon:17.0385},{lat:51.14,lon:17.0385},null,false);
          return {st:x.steps.map(s=>[s.type,s.mod]),tx:x.steps.map(s=>navStep(s,true).txt),say:x.steps.map(s=>navSay(s))}}""")
        st=r['st']
        t('kroki: wjazd (lekko w prawo z kąta), przystanek, prosto, jezdnia równoległa (lekko w lewo), prom, zawracanie, cel; bez „FOLLOW”',
          st==[['depart',''],['on ramp','slight right'],['arrive',''],['continue','straight'],['fork','slight left'],['ferry',''],['turn','uturn'],['arrive','right']],st)
        tx=r['tx']
        t('teksty: „Skręć lekko w prawo na wjazd · A4 Katowice” (wersja 285), „Jedź prosto · Legnicka”, „Na rozwidleniu trzymaj się lewej”, „Wjedź na prom”, „Zawróć”',
          tx[1]=='Skręć lekko w prawo na wjazd · A4 Katowice' and tx[3]=='Jedź prosto · Legnicka' and tx[4]=='Na rozwidleniu trzymaj się lewej' and tx[5]=='Wjedź na prom' and tx[6]=='Zawróć',tx)
        t('głos: „Proszę wjechać na prom”, „Proszę zawrócić”',r['say'][5]=='Proszę wjechać na prom' and r['say'][6]=='Proszę zawrócić',r['say'])
        # przystanek z TomTom w czasie jazdy: baner „Przystanek po drodze”, zapowiedź „dojedziemy do przystanku”
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=800)
        await pg.evaluate("""async()=>{viaList=[{lat:51.1079+30*0.0005,lon:17.0385}];const x=await fetchRoute({lat:51.1079,lon:17.0385},{lat:51.14,lon:17.0385},null,false);
          endPt={lat:51.14,lon:17.0385};setRoute(x.geometry.coordinates,x.duration,x.steps,x.jam,x.delay,x.inc);window.__said=[];const o=say;say=function(k,t){window.__said.push(t);return o.apply(this,arguments)}}""")
        la,lo=51.1079+0.0005*24,17.0385
        for k in range(9):   # skok o 1,3 km – odczyty przyjmowane po 6 s (filtr skoków GPS)
            await fix(pg,la+k*0.00002,lo,0,10);await pg.wait_for_timeout(250)
        q=await pg.evaluate("()=>({n:nav&&nav.i,big:$('big').textContent,said:window.__said.filter(x=>/przystanku/.test(x)),bar:(barTrip(),$('bsub').textContent)})")
        t('przystanek z TomTom: na banerze „Przystanek po drodze”, głos „… dojedziemy do przystanku”, pasek z godziną przyjazdu na przystanek',
          q['big']=='Przystanek po drodze' and any('dojedziemy do przystanku' in x for x in q['said']) and q['bar'].startswith('przystanek '),q)
        await b.close()
    t.end()
asyncio.run(main())
