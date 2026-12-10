# Przegląd pozostałych paneli: osiągnięcia, historia, statystyki, obserwowane, zgłoszenie, tablica przejazdu – dzień/noc
# python3 x237ui2.py APP TAG [noc 0/1]
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2];NIGHT=len(sys.argv)>3 and sys.argv[3]=='1'
OUT='/tmp/shots/ui237';os.makedirs(OUT,exist_ok=True)
XL,XO=51.1378168,17.0679643
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=XL-0.0012,lon=XO,app=APP,night=NIGHT)
        await goto(pg,XL-0.0012,XO,hd=0,speed=0,zoom=1.6,tilt=0,wait=2500)
        N='n' if NIGHT else 'd'
        async def shot(nm):
            await pg.wait_for_timeout(450);await pg.screenshot(path=f'{OUT}/{TAG}_{N}_{nm}.png')
        # osiągnięcia
        await pg.evaluate("()=>{$('evToast').style.display='none';openSettings();$('achOpen').click()}");await shot('a_ach')
        await pg.evaluate("()=>{$('achBack').click();closeSettings()}")
        # historia (z dwoma wpisami)
        await pg.evaluate("""()=>{LSput('hist',[{t:Date.now()-86400000,from:'Rynek, Wrocław',to:'Legnicka 12, Wrocław',km:6.2,min:17,x:3},{t:Date.now()-3600000,from:'Dom',to:'Praca',km:12.4,min:24,x:5}]);$('hist').click()}""");await shot('b_hist')
        await pg.evaluate("()=>{try{$('histbox').style.display='none'}catch(e){}}")
        await pg.evaluate("()=>{$('xstat').click()}");await shot('c_xstat')
        await pg.evaluate("()=>{try{$('histbox').style.display='none'}catch(e){}}")
        await pg.evaluate("()=>{$('xwatch').click()}");await shot('d_xwatch')
        await pg.evaluate("()=>{try{$('histbox').style.display='none'}catch(e){}}")
        await pg.keyboard.press('Escape')
        # zgłoszenie
        await pg.evaluate("()=>{$('repfab').click()}");await shot('e_rep')
        await pg.evaluate("()=>{try{$('repSheet').style.display='none'}catch(e){}}")
        # tablica przejazdu
        r=await pg.evaluate("""()=>{let b=null,bd=1e9;for(const c of xAll.values()){const d=dist(last.lat,last.lon,c.lat,c.lon);if(d<bd){bd=d;b=c}}if(!b)return 'brak';showBoard(b);return Math.round(bd)}""")
        print('przejazd',r);await shot('f_board')
        print(TAG,'errLog',await pg.evaluate("()=>(window.errLog||[]).slice(-5)"),'logs',[l for l in logs if 'rror' in l][:5])
        await b.close()
asyncio.run(main())
