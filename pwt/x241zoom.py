# Bazowe przybliżenie przy aucie: porównanie małe / średnie / duże / bardzo duże przy 0, 40 i 70 km/h – zdjęcia 3D i rysowana 3D
# python3 x241zoom.py APP TAG
import asyncio,sys,os,math
sys.path.insert(0,'/tmp/pwt')
from h import *
from x236soak import geo
APP=sys.argv[1];TAG=sys.argv[2]
OUT='/tmp/shots/zoom241';os.makedirs(OUT,exist_ok=True)
A=(51.1079,17.0385);B=(51.1175,16.9900)
async def main():
    import osrm
    j=osrm.osrm(f'https://router.project-osrm.org/route/v1/driving/{A[1]},{A[0]};{B[1]},{B[0]}?x')
    co=[(c[1],c[0]) for c in j['routes'][0]['geometry']['coordinates']]
    cum,at=poly(co)
    async with async_playwright() as p:
        for mode,orto in (('zdj',True),('rys',False)):
            b,pg,logs=await launch(p,lat=co[0][0],lon=co[0][1],app=APP,ls={'ortoOn':'true' if orto else 'false','wxMap':'false'})
            if orto:await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
            la,lo,h=at(0)
            await goto(pg,la,lo,hd=h,speed=0,zoom=2.0,tilt=50,wait=1500)
            await plan(pg,B[0],B[1]);await pg.wait_for_timeout(2500)
            await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}setZoom(1);updRecenter()}")   # jak po „do auta”: bez ręcznego zbliżenia (test ustawia ×2)
            d=900
            for kmh in (0,40,70):
                for zp in ('1','1.45','2.1','3'):
                    await pg.evaluate("(v)=>{const s=$('zoomSel');s.value=v;s.onchange()}",zp)
                    v=kmh/3.6
                    for i in range(5):
                        la,lo,h=at(d);await fix(pg,la,lo,h,v);await pg.wait_for_timeout(450);d+=v*0.45*2
                    await pg.evaluate("()=>{$('evToast').style.display='none'}")
                    await pg.wait_for_timeout(1200)
                    sc=await pg.evaluate("()=>[Math.round(scaleCur*100)/100,Math.round(scaleTgt*100)/100]")
                    await pg.screenshot(path=f'{OUT}/{TAG}_{mode}_{kmh:03d}_{zp}.png')
                    print(mode,kmh,zp,sc,flush=True)
            print('errLog',await pg.evaluate("()=>errLog.map(e=>[e.s,e.m])"))
            await b.close()
asyncio.run(main())
