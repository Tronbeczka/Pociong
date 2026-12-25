# profil procesora: ok. 30 s jazdy po trasie (mapa rysowana, 3D), CDP Profiler – funkcje z największym czasem własnym
import asyncio,sys,os,math,time,json,collections
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];SEC=int(sys.argv[2]) if len(sys.argv)>2 else 30
A=(51.1079,17.0385);B=(51.0905,17.0680)
async def main():
    import osrm
    j=osrm.osrm(f'https://router.project-osrm.org/route/v1/driving/{A[1]},{A[0]};{B[1]},{B[0]}?x')
    co=[(c[1],c[0]) for c in j['routes'][0]['geometry']['coordinates']]
    cum,at=poly(co)
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=co[0][0],lon=co[0][1],app=APP,ls={'wxMap':'false','xhint':'true'})
        la,lo,h=at(0)
        await goto(pg,la,lo,hd=h,speed=0,zoom=2.0,tilt=50,wait=1500)
        await plan(pg,B[0],B[1]);await pg.wait_for_timeout(3000)
        cdp=await pg.context.new_cdp_session(pg)
        await cdp.send('Profiler.enable');await cdp.send('Profiler.setSamplingInterval',{'interval':500});await cdp.send('Profiler.start')
        d=0;t0=time.time()
        while time.time()-t0<SEC and d<cum[-1]-50:
            la,lo,h=at(d);await fix(pg,la,lo,h,12);await pg.wait_for_timeout(1000);d+=12
        prof=(await cdp.send('Profiler.stop'))['profile']
        nodes={n['id']:n for n in prof['nodes']};self=collections.Counter()
        dt=prof['timeDeltas'];samples=prof['samples']
        for s,dd in zip(samples,dt):
            n=nodes[s];cf=n['callFrame'];k=(cf['functionName'] or '(anon)')+':'+str(cf['lineNumber']+1)
            self[k]+=dd
        tot=sum(self.values())
        print('łącznie próbkowano ms:',round(tot/1000),' czas jazdy s:',round(time.time()-t0,1))
        for k,v in self.most_common(30):print(f'{v/1000:9.1f} ms  {100*v/tot:5.1f}%  {k}')
        await b.close()
asyncio.run(main())
