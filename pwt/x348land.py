# poziom: ustawienia, wyszukiwarka, panel zgłoszeń, osiągnięcia, historia, „W pobliżu”
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];W=int(sys.argv[3]);H=int(sys.argv[4]);os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','hist':json.dumps([{'to':'Kraków, Rynek Główny','t':1766300000000,'km':271.4,'min':176,'est':170},{'to':'Dom','t':1766200000000,'km':12.2,'min':19}])})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await pg.evaluate("()=>openSettings()");await pg.wait_for_timeout(600)
        await pg.screenshot(path=f'{OUT}/a_ustawienia.png')
        await pg.evaluate("()=>{setCat('snd')}");await pg.wait_for_timeout(400)
        await pg.screenshot(path=f'{OUT}/b_glos.png')
        await pg.evaluate("()=>{closeSettings();$('srchfab').click()}");await pg.wait_for_timeout(600)
        await pg.screenshot(path=f'{OUT}/c_szukaj.png')
        await pg.evaluate("()=>{$('srchX').click();$('repfab').click()}");await pg.wait_for_timeout(500)
        await pg.screenshot(path=f'{OUT}/d_zgloszenia.png')
        await pg.evaluate("()=>{$('repCancel').click();$('achOpen').click()}");await pg.wait_for_timeout(600)
        await pg.screenshot(path=f'{OUT}/e_osiagniecia.png')
        await pg.evaluate("()=>{$('achv').classList.remove('open');$('hist').click()}");await pg.wait_for_timeout(600)
        await pg.screenshot(path=f'{OUT}/f_historia.png')
        print([l for l in logs if 'pageerror' in l][:3])
        await b.close()
asyncio.run(main())
