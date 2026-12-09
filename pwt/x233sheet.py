# arkusz wszystkich modeli aut: widok z tyłu (ikona) i z góry, na tle asfaltu i trawy – do oceny grafiki
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];SC=float(sys.argv[3]) if len(sys.argv)>3 else 1
JS="""(sc)=>{const d=document.createElement('div');d.id='sheet';d.style.cssText='position:fixed;inset:0;z-index:99999;background:#3b3f43;overflow:auto;display:grid;grid-template-columns:repeat(5,1fr);gap:0;padding:0';
 for(const k in CARS){const c=document.createElement('div');c.style.cssText='position:relative;height:'+(150*sc)+'px;background:linear-gradient(90deg,#4f5a3a 0 18%,#55585b 18% 82%,#4f5a3a 82%);border:1px solid #2224;overflow:hidden';
  const a=document.createElement('div');a.style.cssText='position:absolute;left:4%;top:6px;width:'+(96*sc*.62)+'px;height:'+(77*sc*.62)+'px';a.innerHTML=carSvg(k);a.firstChild.style.cssText='width:100%;height:100%;display:block';
  const D=carTopSvg(k),Lp=96*sc*.62*1.05,Wp=Lp*D.W/D.L,m=D.m*Lp/D.Lu;const b=document.createElement('div');b.style.cssText='position:absolute;right:10%;top:'+(10)+'px;width:'+(Wp+2*m)+'px;height:'+(Lp+2*m)+'px';b.innerHTML=D.svg;b.firstChild.style.cssText='width:100%;height:100%;display:block';
  const t=document.createElement('div');t.textContent=k;t.style.cssText='position:absolute;left:4px;bottom:2px;font:600 11px sans-serif;color:#fff;text-shadow:0 1px 2px #000';
  c.append(a,b,t);d.appendChild(c)}
 document.body.appendChild(d);return Object.keys(CARS).length}"""
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=900,h=1100,app=APP,dpr=2)
        n=await pg.evaluate(JS,SC);await pg.wait_for_timeout(500)
        await pg.screenshot(path=OUT,full_page=False);print('modeli',n,logs[:3])
        await b.close()
asyncio.run(main())
