# przegląd wyglądu nowych elementów (250–255): dzień / noc / zdjęcia lotnicze
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
from x236soak import geo
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
async def one(p,tag,night,orto):
    b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,night=night,app=APP,ls={'wxMap':'false','ortoOn':'true' if orto else 'false'},routes=[('https://mapy.geoportal.gov.pl/**',geo)] if orto else None)
    await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=800)
    await plan(pg,51.0300,16.7700)
    for _ in range(60):
        if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
        await pg.wait_for_timeout(500)
    await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
    st=await pg.evaluate("()=>route.steps.map(s=>({type:s.type,name:s.name,off:s.off}))")
    co,_=osrm_route((51.1079,17.0385),(51.0300,16.7700));cum,at=poly(co)
    k=next(i for i,s in enumerate(st) if s['type']=='on ramp')
    la,lo,hh=at(st[k]['off']-250)
    await goto(pg,la,lo,hd=hh,speed=14,zoom=1,tilt=50,wait=1200)
    await fix(pg,la,lo,hh,14);await pg.wait_for_timeout(800)
    await pg.evaluate("()=>{limNext={v:40,t:Date.now(),d:450};limAheadAt=0;limitAhead({lat:last.lat,lon:last.lon,speed:20});$('sigi').innerHTML=SIG_ICON.curve_R;$('sigt').textContent='Za 200 m ostry zakręt w prawo';$('sig').classList.add('on')}")
    await pg.wait_for_timeout(600)
    await pg.screenshot(path=f'{OUT}/{tag}_a.png')
    await pg.evaluate("()=>{opp={id:1,to:{lat:last.lat+.01,lon:last.lon},lim:80,t0:last.t-60000,odo:1500,lp:{lat:last.lat,lon:last.lon,t:last.t},minD:1200,dTo:1200,avg:90,overAt:Date.now()};oppDraw()}")
    await pg.wait_for_timeout(500)
    await pg.screenshot(path=f'{OUT}/{tag}_b.png')
    await b.close()
async def main():
    async with async_playwright() as p:
        for tag,n,o in (('day',False,False),('night',True,False),('orto',False,True)):
            await one(p,tag,n,o)
asyncio.run(main())
