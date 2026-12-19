import asyncio,sys
sys.path.insert(0,'/tmp/pwt')
from h import *
async def main():
    async with async_playwright() as p:
        for night,tag in [(False,'d'),(True,'n')]:
            b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,night=night,app='/tmp/app/v280.html',ls={'wxMap':'false','seenVer':'260'})
            for _ in range(20):
                if await pg.evaluate("()=>$('dlg').classList.contains('open')"):break
                await pg.wait_for_timeout(500)
            await pg.wait_for_timeout(500);await pg.screenshot(path=f'/tmp/shots/v280/news_{tag}.png')
            await b.close()
asyncio.run(main())
