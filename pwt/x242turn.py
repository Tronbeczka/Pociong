# dalsza mapa w zakrętach: klatki co ~0,45 s przy 50 km/h, 3D+ (rysowana) – czy na górze ekranu nie pojawiają się dziury
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2]
OUT='/tmp/shots/turn242';os.makedirs(OUT,exist_ok=True)
A=(51.1079,17.0385);B=(51.1175,16.9900)
async def main():
    import osrm
    j=osrm.osrm(f'https://router.project-osrm.org/route/v1/driving/{A[1]},{A[0]};{B[1]},{B[0]}?x')
    co=[(c[1],c[0]) for c in j['routes'][0]['geometry']['coordinates']]
    cum,at=poly(co)
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=co[0][0],lon=co[0][1],app=APP,ls={'ortoOn':'false','wxMap':'false'})
        la,lo,h=at(0)
        await goto(pg,la,lo,hd=h,speed=0,zoom=1,tilt=64,wait=1500)
        await plan(pg,B[0],B[1]);await pg.wait_for_timeout(2500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}setZoom(1);updRecenter();$('evToast').style.display='none'}")
        dd=0;hs=[]
        for i in range(40):
            la,lo,h=at(dd);await fix(pg,la,lo,h,14);await pg.wait_for_timeout(450);dd+=14*0.45*1.6
            r=await pg.evaluate("()=>({hz:window.__sky().hz,rot:Math.round(curRot),fd:getComputedStyle($('vfar')).display,bg:(()=>{const c=document.createElement('canvas');return 0})()})")
            hs.append((round(h),r['hz'],r['rot']))
            if i%5==4:await pg.screenshot(path=f'{OUT}/{TAG}_{i:02d}.png',clip={'x':0,'y':0,'width':390,'height':420})
        print(hs)
        print('errLog',await pg.evaluate("()=>errLog.map(e=>[e.s,e.m])"))
        await b.close()
asyncio.run(main())
