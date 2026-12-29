# sonda: okno „Godziny otwarcia” w poziomie (844×390) – ile dni widać bez przewijania
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=844,h=390,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=600)
        await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",'2026-12-28T21:00')
        await pg.evaluate("()=>{enterBrowse({title:'Apteka',sub:'',label:'Apteka',lat:51.11,lon:17.03,oh:'Mo-Fr 08:00-20:00; Sa 09:00-14:00; Su off'})}");await pg.wait_for_timeout(1200)
        await pg.click('#brwOh');await pg.wait_for_timeout(400)
        n=await pg.evaluate("()=>{const c=document.querySelector('#dlg .dlgc').getBoundingClientRect(),k=$('dlgOk').getBoundingClientRect();return [...document.querySelectorAll('#dlgX .ohwk li')].filter(li=>{const r=li.getBoundingClientRect();return r.bottom<=k.top-4&&r.top>=c.top}).length}")
        print('widocznych dni bez przewijania:',n)
        await pg.screenshot(path=OUT)
        await b.close()
asyncio.run(main())
