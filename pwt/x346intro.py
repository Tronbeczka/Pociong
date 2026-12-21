import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=640,h=360,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','intro1':None})
        await pg.wait_for_timeout(2500)
        await pg.screenshot(path=f'{OUT}/intro.png')
        r=await pg.evaluate("()=>{const c=$('intro').querySelector('.card'),q=c.getBoundingClientRect(),ok=$('introOk').getBoundingClientRect();return {d:getComputedStyle($('intro')).display,top:q.top,bottom:q.bottom,H:innerHeight,sh:c.scrollHeight,ch:c.clientHeight,ov:getComputedStyle(c).overflowY,ok:[ok.top,ok.bottom]}}")
        print(r)
        await pg.evaluate("()=>{$('introOk').click();voiceHelp()}");await pg.wait_for_timeout(600)
        await pg.screenshot(path=f'{OUT}/pomoc.png')
        await b.close()
asyncio.run(main())
