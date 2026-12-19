import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];NIGHT='night' in sys.argv[3:]
os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=NIGHT,ls={'wxMap':'false','xhint':'true'})
        await pg.evaluate("()=>$('setfab').click()");await pg.wait_for_timeout(700)
        await pg.screenshot(path=OUT+'/home.png')
        for c in ['about','drive','look']:
            await pg.evaluate("(c)=>setCat(c)",c);await pg.wait_for_timeout(400);await pg.screenshot(path=OUT+'/cat_'+c+'.png')
        if await pg.evaluate("()=>!!$('sFind')"):
            await pg.evaluate("()=>setCat('')");await pg.wait_for_timeout(200)
            for q in ['bater','głos','noc','xyzzy','wyciszone','dźwięk']:
                await pg.fill('#sFind',q);await pg.wait_for_timeout(500);await pg.screenshot(path=OUT+'/q_'+q+'.png')
            await pg.fill('#sFind','bater');await pg.wait_for_timeout(400)
            await pg.evaluate("()=>{const r=document.querySelector('#sFindRes button');if(r)r.click()}");await pg.wait_for_timeout(500);await pg.screenshot(path=OUT+'/hit.png')
            await pg.wait_for_timeout(1800);await pg.screenshot(path=OUT+'/hit2.png')
        await b.close()
asyncio.run(main())
