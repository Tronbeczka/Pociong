# Wersja 235: zrzuty świateł auta nocą (2D z góry, 3D z tyłu, hamowanie) na sztucznym zdjęciu lotniczym i na rysowanej mapie
# python3 x235.py APP TAG
import asyncio,sys,os,math,io,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import aer
from x234 import geo,XL,XO
APP=sys.argv[1];TAG=sys.argv[2]
async def main():
    async with async_playwright() as p:
        k=111195*math.cos(math.radians(XL));A=math.radians(320)
        at=lambda D:(XL+D*math.cos(A)/111195,XO+D*math.sin(A)/k)
        la,lo,hd,tg=roadpos(*at(-210),['tertiary']);hd=(math.degrees(math.atan2((XO-lo)*k,(XL-la)*111195))+360)%360;DST=at(700)
        for mode in ('orto','vec'):
            b,pg,logs=await launch(p,lat=la,lon=lo,app=APP,ls={'ortoOn':'true' if mode=='orto' else 'false','wxMap':'false'},night=True)
            await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
            await pg.reload(wait_until='load');await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
            await pg.evaluate("()=>{HR.mode=-1;if(!night){night=true;applyNight()}}")
            await goto(pg,la,lo,hd=hd,speed=0,zoom=1.6,tilt=0,wait=1200)
            await plan(pg,DST[0],DST[1]);await pg.wait_for_timeout(4500)
            for k_ in range(3):await fix(pg,la,lo,hd,12);await pg.wait_for_timeout(500)
            hide="()=>{for(const id of ['evToast','jp'])try{$(id).style.display='none'}catch(e){}}"
            for nm,zoom,tilt,brk in (('2d',2.2,0,False),('3d',1.5,50,False),('3d_brk',1.5,50,True)):
                await cam(pg,zoom,tilt);await pg.wait_for_timeout(2500)
                if brk:await pg.evaluate("()=>{$('carIcon').classList.add('brk')}");await pg.wait_for_timeout(600)
                await pg.evaluate(hide);await pg.wait_for_timeout(300)
                await pg.screenshot(path=f'/tmp/shots/x235_{TAG}_{mode}_{nm}.png')
                st=await pg.evaluate("()=>({on:typeof carBeamOn!=='undefined'?carBeamOn:null,top:$('carTopW').style.display,n:night})")
                print(TAG,mode,nm,st)
                if brk:await pg.evaluate("()=>{$('carIcon').classList.remove('brk')}")
            print([l for l in logs if 'pageerror' in l][:3])
            await b.close()
asyncio.run(main())
