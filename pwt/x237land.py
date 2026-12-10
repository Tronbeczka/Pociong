# Ekran poziomy (telefon w uchwycie bokiem): jazda z trasą – rysowana/zdjęcia, dzień/noc, 2D/3D; ustawienia i plan trasy w poziomie
# python3 x237land.py APP TAG
import asyncio,sys,os,math
sys.path.insert(0,'/tmp/pwt')
from h import *
from x236soak import geo
APP=sys.argv[1];TAG=sys.argv[2]
OUT='/tmp/shots/land237';os.makedirs(OUT,exist_ok=True)
A=(51.1079,17.0385);B=(51.1175,16.9900)
async def main():
    import osrm
    j=osrm.osrm(f'https://router.project-osrm.org/route/v1/driving/{A[1]},{A[0]};{B[1]},{B[0]}?x')
    co=[(c[1],c[0]) for c in j['routes'][0]['geometry']['coordinates']]
    cum,at=poly(co)
    async with async_playwright() as p:
        for nm,orto,night,tilt in (('vd3',False,False,50),('od3',True,False,50),('on2',True,True,0),('vn3',False,True,50)):
            b,pg,logs=await launch(p,w=844,h=390,lat=co[0][0],lon=co[0][1],night=night,app=APP,ls={'ortoOn':'true' if orto else 'false','wxMap':'false'})
            if orto:await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
            la,lo,h=at(0)
            await goto(pg,la,lo,hd=h,speed=0,zoom=2.0,tilt=tilt,wait=1500)
            await plan(pg,B[0],B[1]);await pg.wait_for_timeout(2500)
            d=300
            for k in range(8):
                la,lo,h=at(d);await fix(pg,la,lo,h,11);await pg.wait_for_timeout(700);d+=11
            await pg.evaluate("()=>{for(const id of ['evToast','jp'])try{$(id).style.display='none'}catch(e){}}")
            await pg.wait_for_timeout(600)
            await pg.screenshot(path=f'{OUT}/{TAG}_{nm}_drive.png')
            if nm=='vd3' or nm=='on2':
                await pg.evaluate("()=>openSettings()");await pg.wait_for_timeout(500)
                await pg.screenshot(path=f'{OUT}/{TAG}_{nm}_set.png')
                await pg.evaluate("()=>{setCat('look')}");await pg.wait_for_timeout(400)
                await pg.screenshot(path=f'{OUT}/{TAG}_{nm}_setlook.png')
                await pg.evaluate("()=>closeSettings()");await pg.wait_for_timeout(300)
                await pg.evaluate("()=>{try{showPlanner()}catch(e){}}");await pg.wait_for_timeout(600)
                await pg.screenshot(path=f'{OUT}/{TAG}_{nm}_plan.png')
            el=await pg.evaluate("()=>errLog.map(e=>[e.s,e.m,e.w,e.n])")
            print(nm,'errLog',el[:5],'logs',[l for l in logs if 'rror' in l][:3],flush=True)
            await b.close()
asyncio.run(main())
