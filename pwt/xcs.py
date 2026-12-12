# wypisuje obliczone style wybranych elementów w stanie jazdy z trasą
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];SEL=sys.argv[2].split(',');PROPS=(sys.argv[3] if len(sys.argv)>3 else 'font-size,font-weight,font-family,line-height,color,background-color,border-radius,padding,width,height').split(',')
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=51.1079,lon=17.0385,app=APP)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1200)
        await plan(pg,51.0905,17.0680);await pg.wait_for_timeout(2500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=11,zoom=1,tilt=50,wait=1500)
        for s in SEL:
            r=await pg.evaluate("([s,P])=>{const e=document.querySelector(s);if(!e)return null;const c=getComputedStyle(e),r=e.getBoundingClientRect();const o={rect:[r.left,r.top,r.width,r.height].map(Math.round),txt:(e.textContent||'').trim().slice(0,40)};for(const p of P)o[p]=c.getPropertyValue(p);return o}",[s,PROPS])
            print(s,json.dumps(r,ensure_ascii=False))
        await b.close()
asyncio.run(main())
