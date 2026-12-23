import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1]
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""(fr)=>{window.__xf=fr;xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];
  return {elements:window.__xf.map((f,i)=>{const a=at(f);return {type:'node',id:9500+i,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'full'}}}),full:true}}}"""
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate(STUB,[.05,.45,.7])
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        for _ in range(80):
            if await pg.evaluate("()=>!!route&&Array.isArray(route.xs)&&(planRoute.alts||[]).every(r=>Array.isArray(r.xsN))"):break
            await pg.wait_for_timeout(250)
        await pg.click('#pkMap');await pg.wait_for_timeout(2200)
        r=await pg.evaluate("""()=>{const L=planRoute.alts;const out={lb:window.__altLb.map(b=>[b.i,Math.round(b.x),Math.round(b.y),b.w,b.h]),sel:L.indexOf(planRoute.r)};
          out.x=L.map((r,i)=>r.xsN.map(c=>{const q=proj(c.lat,c.lon);return [i,c.id,Math.round(q.x),Math.round(q.y)]}));
          out.rx=route.xs.map(c=>{const q=proj(c.lat,c.lon);return [c.id,Math.round(q.x),Math.round(q.y)]});
          const W=vpW(),H=vpH();out.area=[58,W-62,Math.max(uiTopLim||0,100)+10,H-104];
          const co=L[0].geometry.coordinates,n=co.length;out.cand=ALT_FR.map(f=>{const p=co[Math.min(n-1,Math.floor(n*f))],q=proj(p[1],p[0]);return [f,Math.round(q.x),Math.round(q.y)]});
          return out}""")
        print(json.dumps(r))
        await b.close()
asyncio.run(main())
