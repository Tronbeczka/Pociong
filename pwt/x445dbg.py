import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1]
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""(fr)=>{window.__xf=fr;xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];
  return {elements:window.__xf.map((f,i)=>{const a=at(f);return {type:'node',id:9300+i,lat:a[0],lon:a[1],tags:i===window.__xf.length-1?{railway:'level_crossing','crossing:barrier':'no','crossing:light':'no'}:{railway:'level_crossing','crossing:barrier':'full'}}}),full:true}}}"""
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate(STUB,[.2,.45,.7])
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        for _ in range(80):
            if await pg.evaluate("()=>!!route&&Array.isArray(route.xs)&&route.xs.length===3"):break
            await pg.wait_for_timeout(250)
        await fix(pg,51.1079,17.0385,30,0);await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{window.__sp=[];$('go').click()}")
        for i in range(8):
            await pg.wait_for_timeout(1000)
            print(i,await pg.evaluate("()=>({t0:route&&route.t0s?Date.now()-route.t0s:null,xs:route&&route.xs?route.xs.length:null,said:route&&route.xsSaid,tr:route&&route.xsTry,lt:last?Date.now()-(last.t||0):null,d:last&&route?Math.round(dist(last.lat,last.lon,route.pts[0][0],route.pts[0][1])):null,bl:bannerLv,al:route&&route.along,pend:window.planPend,sp:window.__sp.slice(-3)})"))
        await b.close()
asyncio.run(main())
