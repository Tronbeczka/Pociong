import asyncio,sys,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];SEL=sys.argv[2:]
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        await pg.evaluate("()=>{showPlanner();$('pkMap').style.display=''}");await pg.wait_for_timeout(300)
        for s in SEL:
            r=await pg.evaluate("(s)=>{const e=document.querySelector(s);if(!e)return null;const c=getComputedStyle(e),q=e.getBoundingClientRect();return {ml:c.marginLeft,mr:c.marginRight,w:c.width,h:c.height,disp:c.display,gap:c.gap,x:Math.round(q.left),r:Math.round(q.right)}}",s)
            print(s,r)
        await b.close()
asyncio.run(main())
