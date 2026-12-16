import asyncio,sys
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1]
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        await pg.wait_for_timeout(1500)
        for cat in ('drive','look'):
            await pg.evaluate("(c)=>{$('settings').classList.add('open');setCat(c)}",cat)
            await pg.wait_for_timeout(600)
            if cat=='look':await pg.evaluate("()=>{const e=$('crOn');e&&e.scrollIntoView({block:'center'})}")
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'/tmp/shots/v260/set_{cat}.png')
        await b.close()
asyncio.run(main())
