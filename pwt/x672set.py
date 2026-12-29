# zdjęcia ustawień: lista działów i każdy dział (przewinięty na górę i na dół); 390×844 dzień i noc, 320×568
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        for w,h,night in ((390,844,0),(390,844,1),(320,568,0)):
            tag=f'{w}x{h}_{"noc" if night else "dzien"}'
            b,pg,logs=await launch(p,w=w,h=h,dpr=1,lat=51.1079,lon=17.0385,app=APP,night=bool(night),ls={'wxMap':'false','xhint':'true'})
            await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=600)
            await pg.evaluate("()=>{$('setfab').click()}");await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'{OUT}/{tag}_0lista.png')
            cats=await pg.evaluate("()=>[...document.querySelectorAll('#setHome .setRow[data-cat]')].filter(e=>e.offsetParent!==null).map(e=>e.dataset.cat)")
            for c in cats:
                await pg.click(f'#setHome .setRow[data-cat={c}]');await pg.wait_for_timeout(400)
                await pg.screenshot(path=f'{OUT}/{tag}_{c}_a.png')
                await pg.evaluate("()=>{const b=document.querySelector('#settings .sBody');if(b)b.scrollTop=1e6}");await pg.wait_for_timeout(250)
                await pg.screenshot(path=f'{OUT}/{tag}_{c}_b.png')
                await pg.click('#setBack');await pg.wait_for_timeout(300)
            err=[l for l in logs if 'pageerror' in l];print(tag,cats,'błędy:',err[:2],flush=True)
            await b.close()
asyncio.run(main())
