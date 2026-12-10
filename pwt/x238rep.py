# Zgłoszenia: wybór zdarzenia (policja), problem w aplikacji, szybkie ustawienia (#qs), okno dialogowe – zrzuty dzień/noc
# python3 x238rep.py APP TAG [noc]
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2];NIGHT=len(sys.argv)>3 and sys.argv[3]=='1'
OUT='/tmp/shots/rep238';os.makedirs(OUT,exist_ok=True)
A=(51.1079,17.0385)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=A[0],lon=A[1],app=APP,night=NIGHT)
        await goto(pg,A[0],A[1],hd=0,speed=0,zoom=1.6,tilt=0,wait=1200)
        N='n' if NIGHT else 'd'
        async def shot(nm,w=500):
            await pg.wait_for_timeout(w);await pg.screenshot(path=f'{OUT}/{TAG}_{N}_{nm}.png')
        await pg.evaluate("()=>{$('evToast').style.display='none';$('repfab').click()}");await shot('a_sheet')
        await pg.evaluate("()=>{const b=document.querySelector('#repGrid button');if(b)b.click()}");await shot('b_after_police',700)
        await pg.evaluate("()=>{try{$('repSheet').style.display='none'}catch(e){}$('repfab').click()}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{$('repBug').click()}");await shot('c_bug',900)
        txt=await pg.evaluate("()=>document.body.innerText.split('\\n').filter(x=>x.trim()).slice(0,60).join(' | ')")
        print(txt[:1500])
        await pg.evaluate("()=>{const d=$('dlg');if(getComputedStyle(d).display!=='none'){$('dlgNo').click()}}");await pg.wait_for_timeout(300)
        # szybkie ustawienia: długie przytrzymanie przycisku ustawień?
        await pg.evaluate("()=>{$('evToast').style.display='none';$('speed').click()}");await shot('d_qs')
        print(TAG,N,'errLog',await pg.evaluate("()=>(window.errLog||[]).map(e=>[e.s,e.m,e.w]).slice(-5)"),'logs',[l for l in logs if 'rror' in l][:5])
        await b.close()
asyncio.run(main())
