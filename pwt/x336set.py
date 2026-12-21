# ustawienia na wąskim ekranie: każdy dział (zrzut całej strony działu)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];W=int(sys.argv[3]);H=int(sys.argv[4]);NIGHT='night' in sys.argv[5:];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=NIGHT,ls={'wxMap':'false','xhint':'true'})
        await pg.evaluate("()=>openSettings()");await pg.wait_for_timeout(600)
        cats=await pg.evaluate("()=>[...document.querySelectorAll('#settings .setRow[data-cat]')].filter(b=>getComputedStyle(b).display!=='none'&&b.offsetParent).map(b=>b.dataset.cat)")
        for k in cats:
            await pg.evaluate("(k)=>{setCat(k)}",k);await pg.wait_for_timeout(500)
            # przewijanie po kawałku – zrzut każdego ekranu działu
            n=0
            while n<4:
                await pg.screenshot(path=f'{OUT}/{k}_{n}.png')
                more=await pg.evaluate("(H)=>{const SB=document.querySelector('#settings .sBody')||document.querySelector('#settings');const before=SB.scrollTop;SB.scrollTop+=H-120;return SB.scrollTop>before}",H)
                n+=1
                if not more:break
                await pg.wait_for_timeout(250)
            await pg.evaluate("()=>{const SB=document.querySelector('#settings .sBody')||document.querySelector('#settings');SB.scrollTop=0}")
        print(cats,[l for l in logs if 'pageerror' in l][:3])
        await b.close()
asyncio.run(main())
