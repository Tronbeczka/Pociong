# Pomiar szybkości (raport z aplikacji, tryb właściciela): jazda ok. 45 s po trasie – zdjęcia 3D, rysowana 3D, zdjęcia 2D
# python3 x236perf.py APP
import asyncio,sys,os,math,time
sys.path.insert(0,'/tmp/pwt')
from h import *
from x236soak import geo
import t_v221 as G
APP=sys.argv[1];ONLY=sys.argv[2].split(',') if len(sys.argv)>2 else None
A=(51.1079,17.0385);B=(51.0905,17.0680)
async def main():
    import osrm
    j=osrm.osrm(f'https://router.project-osrm.org/route/v1/driving/{A[1]},{A[0]};{B[1]},{B[0]}?x')
    co=[(c[1],c[0]) for c in j['routes'][0]['geometry']['coordinates']]
    cum,at=poly(co)
    async with async_playwright() as p:
        for nm,orto,tilt,hr in (('zdjecia3d',True,50,True),('rysowana3d',False,50,False),('zdjecia2d',True,0,True)):
            if ONLY and nm not in ONLY:continue
            b,pg,logs=await launch(p,lat=co[0][0],lon=co[0][1],app=APP,ls={'ortoOn':'true' if orto else 'false','wxMap':'false'})
            if orto:
                G.M['hr']='full'
                await pg.context.route('https://mapy.geoportal.gov.pl/**',G.geo if hr else geo)
            la,lo,h=at(0)
            await goto(pg,la,lo,hd=h,speed=0,zoom=2.0,tilt=tilt,wait=1500)
            await plan(pg,B[0],B[1]);await pg.wait_for_timeout(3000)
            await pg.evaluate("()=>{OWNER=true;$('fpsOn').checked=true;$('fpsOn').onchange()}")
            d=0;t0=time.time()
            while time.time()-t0<45 and d<cum[-1]-50:
                la,lo,h=at(d);await fix(pg,la,lo,h,12);await pg.wait_for_timeout(1000);d+=12
            rep=await pg.evaluate("()=>pfReport()")
            print('=====',nm);print(rep,flush=True)
            await b.close()
asyncio.run(main())
