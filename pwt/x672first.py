# zdjęcia pierwszego uruchomienia (czysta pamięć przeglądarki): ekran startowy, okna powitalne, mapa po zamknięciu okien; dwa rozmiary, dzień
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        for w,h in ((390,844),(320,568)):
            b,pg,logs=await launch(p,w=w,h=h,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={})
            await pg.wait_for_timeout(2500)
            await pg.screenshot(path=f'{OUT}/{w}x{h}_1start.png')
            for k in range(4):
                vis=await pg.evaluate("()=>{const d=$('dlg');if(d&&d.classList.contains('open'))return 'dlg:'+$('dlgT').textContent;const c=[...document.querySelectorAll('[id]')].filter(e=>{const s=getComputedStyle(e);return (s.position==='fixed')&&s.display!=='none'&&s.visibility!=='hidden'&&e.offsetWidth>200&&e.offsetHeight>200&&+s.zIndex>3000}).map(e=>e.id);return c.join(',')}")
                print(w,h,k,'widoczne:',vis,flush=True)
                await pg.screenshot(path=f'{OUT}/{w}x{h}_2okno{k}.png')
                ok=await pg.evaluate("()=>{const d=$('dlg');if(d&&d.classList.contains('open')){$('dlgOk').click();return 1}const x=[...document.querySelectorAll('button')].find(b=>/^(Zaczynamy|Rozumiem|OK|Dalej|Zamknij|Pomiń)$/i.test(b.textContent.trim())&&b.offsetParent!==null);if(x){x.click();return 2}return 0}")
                await pg.wait_for_timeout(700)
                if not ok:break
            await pg.screenshot(path=f'{OUT}/{w}x{h}_3mapa.png')
            err=[l for l in logs if 'pageerror' in l];print(w,h,'błędy:',err[:2],flush=True)
            await b.close()
asyncio.run(main())
