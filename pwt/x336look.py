# zrzut: „Polecenia głosowe” z nazwami grup; dzień / noc
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];NIGHT='night' in sys.argv[3:];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=NIGHT,ls={'wxMap':'false','xhint':'true'})
        await pg.evaluate("()=>{voiceHelp()}");await pg.wait_for_timeout(500)
        await pg.screenshot(path=f'{OUT}/pomoc.png')
        print([l for l in logs if 'pageerror' in l][:3])
        await b.close()
asyncio.run(main())
