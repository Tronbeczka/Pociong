# pierwsze uruchomienie (pusta pamięć): ekran powitalny, zgody, pierwszy widok mapy i planer – zrzuty dzień/noc, 390 i 320 px
import asyncio,sys,json,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2] if len(sys.argv)>2 else 'first'
OUT='/tmp/shots/first';os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        for night in (False,True):
            for w in (390,320):
                b,pg,logs=await launch(p,w=w,h=760,dpr=1,lat=51.1079,lon=17.0385,app=APP,night=night,ls={})
                k=f'{OUT}/{TAG}_{w}_{"n" if night else "d"}'
                for i,ms in enumerate((600,2500,6000)):
                    await pg.wait_for_timeout(ms);await pg.screenshot(path=f'{k}_{i}.png')
                vis=await pg.evaluate("()=>[...document.querySelectorAll('body *')].filter(e=>{const s=getComputedStyle(e);if(s.position!=='fixed'&&s.position!=='absolute')return false;const r=e.getBoundingClientRect();return r.width>200&&r.height>120&&s.display!=='none'&&s.visibility!=='hidden'&&+s.opacity>0.5}).map(e=>e.id||e.className).slice(0,12)")
                print(k,'widoczne duże warstwy:',vis,'błędy:',[l for l in logs if 'pageerror' in l][:2],flush=True)
                await b.close()
asyncio.run(main())
