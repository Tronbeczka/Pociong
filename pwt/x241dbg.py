# t_v234: scena przy przejeździe na zdjęciach – gdzie jest przejazd na ekranie przy nowym przybliżeniu
import asyncio,sys,os,math
sys.path.insert(0,'/tmp/pwt')
from h import *
import t_v221 as G
import t_v234 as T4
APP=sys.argv[1];ZP=sys.argv[2]
async def main():
    async with async_playwright() as p:
        XL,XO=T4.XL,T4.XO
        k=111195*math.cos(math.radians(XL));A=math.radians(320)
        at=lambda D:(XL+D*math.cos(A)/111195,XO+D*math.sin(A)/k)
        la,lo,hd,tg=roadpos(*at(-210),['tertiary']);hd=(math.degrees(math.atan2((XO-lo)*k,(XL-la)*111195))+360)%360
        C2=list(roadpos(*at(-60),['tertiary'])[:2]);DST=at(700)
        G.M['hr']='full'
        b,pg,logs=await launch(p,lat=la,lon=lo,app=APP,ls={'ortoOn':'true','wxMap':'false','zoomPref':ZP})
        await pg.evaluate("()=>{ortoOn=false}")
        await pg.context.route('https://mapy.geoportal.gov.pl/**',G.geo)
        await pg.reload(wait_until='domcontentloaded')
        await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
        await goto(pg,la,lo,hd=hd,speed=0,zoom=1.0,tilt=0,wait=600);await G.waitHR(pg,40)
        await T4.scene(pg,la,lo,hd,C2,DST)
        r=await pg.evaluate("(a)=>{const q=proj(a[0],a[1]);return {q:q?{x:Math.round(q.x),y:Math.round(q.y)}:null,W:innerWidth,H:innerHeight,s:scaleCur,orto:ortoOn,ui:ortoUIon}}",[XL,XO])
        rec=await pg.evaluate(T4.REC)
        print(ZP,r,'Przejazd:',T4.styl(rec['m'],'Przejazd'),[x for x in rec['m'] if 'rzejazd' in x[1]][:3])
        await pg.screenshot(path=f'/tmp/shots/dbg241_{ZP}.png')
        await b.close()
asyncio.run(main())
