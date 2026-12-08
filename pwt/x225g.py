import asyncio,sys
sys.path.insert(0,'/tmp/pwt')
from h import *
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,app='/tmp/app/v225.html',ls={'wxMap':'false'})
        await pg.evaluate("""()=>{const d=document.createElement('div');d.id='gal';d.style.cssText='position:fixed;inset:0;z-index:99999;background:#5a6b52;display:flex;flex-wrap:wrap;gap:6px;padding:8px;align-content:flex-start';
          for(const k in CARS){const D=carTopSvg(k),w=document.createElement('div');w.style.cssText='display:flex;flex-direction:column;align-items:center;font:9px sans-serif;color:#fff';
            const s=document.createElement('div');s.innerHTML=D.svg;const sc=1.15;s.style.width=((D.Wu+2*D.m)*sc)+'px';s.style.height=((D.Lu+2*D.m)*sc)+'px';s.firstChild.style.width='100%';s.firstChild.style.height='100%';
            w.appendChild(s);const t=document.createElement('div');t.textContent=k;w.appendChild(t);d.appendChild(w)}document.body.appendChild(d)}""")
        await pg.wait_for_timeout(500);await pg.screenshot(path='/tmp/shots/v225_gallery.png')
        await b.close()
asyncio.run(main())
