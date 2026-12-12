# Przegląd wyglądu (audyt UI): najważniejsze stany ekranu – dzień/noc, rysowana/zdjęcia, pionowo/poziomo
# python3 xaudit.py APP TAG [noc 0/1] [orto 0/1] [W H]
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
from x236soak import geo
APP=sys.argv[1];TAG=sys.argv[2];NIGHT=len(sys.argv)>3 and sys.argv[3]=='1';ORTO=len(sys.argv)>4 and sys.argv[4]=='1'
W=int(sys.argv[5]) if len(sys.argv)>5 else 390;H=int(sys.argv[6]) if len(sys.argv)>6 else 844
OUT=os.environ.get('OUT','/tmp/shots/audit');os.makedirs(OUT,exist_ok=True)
N=('n' if NIGHT else 'd')+('o' if ORTO else 'v')+('L' if W>H else '')
XL,XO=51.1378168,17.0679643
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,night=NIGHT,app=APP,ls={'ortoOn':'true' if ORTO else 'false','wxMap':'false'},routes=[('https://mapy.geoportal.gov.pl/**',geo)] if ORTO else None)
        async def shot(nm,w=450):
            await pg.wait_for_timeout(w);await pg.screenshot(path=f'{OUT}/{TAG}_{N}_{nm}.png')
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1800)
        await shot('01_idle3d',600)
        await pg.evaluate("()=>{$('tilt').click();$('tilt').click()}");await shot('02_idle2d',900)   # 3D → 3D+ → 2D
        await pg.evaluate("()=>{$('tilt').click()}");await pg.wait_for_timeout(600)
        # trasa i jazda
        await plan(pg,51.0905,17.0680);await pg.wait_for_timeout(2500)
        await shot('03_plan',300)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=11,zoom=1,tilt=50,wait=1500)
        await shot('04_drive',800)
        # ostrzeżenia
        await pg.evaluate("()=>{setBanner('warn','Przejazd kolejowy','Za 350 m · wymaga szczególnej uwagi')}");await shot('05_warn')
        await pg.evaluate("()=>{setBanner('bad','Nadjeżdża pociąg','Pociąg za 40 s · przejazd za 350 m')}");await shot('06_bad')
        await pg.evaluate("()=>{$('alarmOn').checked=true;showAlarm(40,350,'audit')}");await shot('07_alarm')
        await pg.evaluate("()=>{$('alarm').style.display='none';alarm.dis='audit'}")
        await pg.evaluate("()=>{evToast('Zapisano miejsce parkowania','Znajdziesz je pod lupą',null,9000)}");await shot('08_toast')
        await pg.evaluate("()=>{$('evToast').style.display='none'}")
        await pg.evaluate("()=>{let b=null,bd=1e9;for(const c of xAll.values()){const d=dist(last.lat,last.lon,c.lat,c.lon);if(d<bd){bd=d;b=c}}if(b)showBoard(b)}");await shot('09_board',700)
        await pg.keyboard.press('Escape');await pg.evaluate("()=>{try{$('xBoard').style.display='none'}catch(e){}}")
        await pg.evaluate("()=>{$('repfab').click()}");await shot('10_report')
        await pg.evaluate("()=>{try{$('repSheet').style.display='none'}catch(e){}}")
        # bez trasy: wyszukiwanie, ustawienia
        await pg.evaluate("()=>{try{$('closeNav').click()}catch(e){}}");await pg.wait_for_timeout(800)
        try:
            await pg.evaluate("()=>{try{dlgClose&&dlgClose(true)}catch(e){};const o=$('dlgOk');if(o&&o.offsetParent)o.click()}");await pg.wait_for_timeout(400)
        except Exception:pass
        await pg.evaluate("()=>{$('srchfab').click()}");await shot('11_search',500)
        await pg.keyboard.type('Rynek');await shot('12_search_typed',1800)
        await pg.evaluate("()=>{try{$('srchX').click()}catch(e){};try{$('srchBox').style.display='none'}catch(e){}}")
        await pg.evaluate("()=>{openSettings()}");await shot('13_settings',500)
        await pg.evaluate("()=>{setCat('look')}");await shot('14_set_look',400)
        await pg.evaluate("()=>{closeSettings()}")
        print(TAG,N,'errLog',await pg.evaluate("()=>(window.errLog||[]).map(e=>[e.s,e.m]).slice(-5)"),'logs',[l for l in logs][:3])
        await b.close()
asyncio.run(main())
