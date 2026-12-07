# światła (i znaki) na mapie przy oddaleniu: ile ikon, ile się nakłada, czas rysowania; zrzuty
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
TAG=os.environ.get('TAG','tl')
MEAS=r"""async(n)=>{const o=drawAreaSigns;let tt=[],cnt=[];const od=drawSignIcon;let c=0,pts=[];
  drawSignIcon=function(k,x,y,u){c++;pts.push([x,y,u,k]);return od.apply(this,arguments)};
  drawAreaSigns=function(){c=0;pts=[];const t=performance.now();const r=o.apply(this,arguments);tt.push(performance.now()-t);cnt.push(c);window.__pts=pts.slice();return r};
  await new Promise(r=>setTimeout(r,n));drawAreaSigns=o;drawSignIcon=od;
  const P=window.__pts||[];let ov=0;for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){const d=Math.hypot(P[i][0]-P[j][0],P[i][1]-P[j][1]);if(d<(P[i][2]+P[j][2])*.9)ov++}
  tt.sort((a,b)=>a-b);return {frames:tt.length,icons:cnt.length?Math.max(...cnt):0,lights:P.filter(p=>p[3]==='lights').length,overlapPairs:ov,ms_med:+(tt[tt.length>>1]||0).toFixed(2),ms_max:+(tt[tt.length-1]||0).toFixed(2),s:+scaleCur.toFixed(2)}}"""
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=51.1095,lon=17.03,app=os.environ.get('APP'))
        await goto(pg,51.1095,17.03,hd=0,speed=0,zoom=1.0,tilt=0,wait=800)
        for _ in range(60):
            if await pg.evaluate("!!(signs&&signs.lights&&signs.lights.length>50)"):break
            await pg.wait_for_timeout(500)
        print('światła w danych:',await pg.evaluate("signs?signs.lights.length:0"))
        cdp=await pg.context.new_cdp_session(pg)
        for i,zm in enumerate([1.0,.5,.25,.12,.06]):
            await pg.evaluate("(z)=>{setZoom(z);updRecenter()}",zm);await pg.wait_for_timeout(2500)
            await cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
            # ruch mapy: obrót, żeby nakładka rysowała się co klatkę
            await pg.evaluate("()=>{window.__rot=setInterval(()=>{tgtRot+=.02},16)}")
            r=await pg.evaluate(MEAS,1500)
            await pg.evaluate("()=>clearInterval(window.__rot)")
            await cdp.send('Emulation.setCPUThrottlingRate',{'rate':1})
            print(zm,r,flush=True)
            await pg.screenshot(path=f'/tmp/shots/{TAG}_{i}.png')
        await b.close()
asyncio.run(main())
