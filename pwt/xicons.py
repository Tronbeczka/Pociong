# arkusz ikon manewrów (podgląd)
import asyncio,sys
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=760,h=520,dpr=2,app=APP,ls={'wxMap':'false'})
        await pg.wait_for_timeout(1500)
        await pg.evaluate("""()=>{
          const K=['straight','right','left','sright','sleft','shright','shleft','uturn','forkL','forkR','rampR','rampL','mergeL','mergeR','arrive','round',
            'rb|90|1','rb|0|2','rb|-90|3','rb|-150|4','rb|45|1','rb|-45|2','rb|135|1','rb|-135|3','rb|0|'];
          const d=document.createElement('div');d.id='icsheet';d.style.cssText='position:fixed;inset:0;z-index:99999;background:#e9edf2;display:flex;flex-wrap:wrap;gap:14px;padding:14px;align-content:flex-start;font:12px system-ui';
          for(const k of K){const c=document.createElement('div');c.style.cssText='display:flex;flex-direction:column;align-items:center;gap:4px;width:80px';
            c.innerHTML='<div style="width:58px;height:58px;padding:9px;box-sizing:border-box;border-radius:16px;background:#2b333f"><svg viewBox="0 0 40 40" style="width:40px;height:40px;display:block">'+navIcon(k)+'</svg></div><span>'+k+'</span>';d.appendChild(c)}
          document.body.appendChild(d)}""")
        await pg.wait_for_timeout(400)
        await pg.screenshot(path=OUT)
        await b.close()
asyncio.run(main())
