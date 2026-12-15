# zrzut ekranu jazdy z trasą (do planowania układu)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];W=int(sys.argv[3]) if len(sys.argv)>3 else 390;H=int(sys.argv[4]) if len(sys.argv)>4 else 844
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1500)
        await plan(pg,51.0905,17.0680);await pg.wait_for_timeout(2500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        co,_=osrm_route((51.1079,17.0385),(51.0905,17.0680))
        cum,at=poly(co)
        la,lo,h=at(400)
        await goto(pg,la,lo,hd=h,speed=11,zoom=1,tilt=50,wait=1500)
        await pg.screenshot(path=OUT)
        print(await pg.evaluate("()=>JSON.stringify(route.steps.slice(0,6).map(s=>[s.type,s.mod,s.name,s.ref,s.dest,Math.round(s.off)]))"))
        print(await pg.evaluate("()=>JSON.stringify([...document.querySelectorAll('#bar,#lim,#speed,#nextStrip,#jp,#repfab,#srchfab,#rcol,#mic,#lfab,#rfab,#attr,#zoomb,#tilt')].map(e=>[e.id,e.getBoundingClientRect().toJSON()]).map(([i,r])=>[i,Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)]))"))
        await b.close()
asyncio.run(main())
