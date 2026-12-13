# Przegląd: ekran powitalny (splash), pierwsze uruchomienie (wprowadzenie „Zanim ruszysz”), tryb HUD, nagłówki ustawień
# python3 xaudit3.py APP TAG [noc 0/1]
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
import h as H
from h import *
APP=sys.argv[1];TAG=sys.argv[2];NIGHT=len(sys.argv)>3 and sys.argv[3]=='1'
OUT='/tmp/shots/audit3';os.makedirs(OUT,exist_ok=True);N='n' if NIGHT else 'd'
async def main():
    async with async_playwright() as p:
        # splash i wprowadzenie – pierwsze uruchomienie (bez intro1)
        b=await p.chromium.launch(args=['--disable-gpu-vsync'])
        ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,service_workers='block',
            geolocation={'latitude':51.1079,'longitude':17.0385,'accuracy':5},permissions=['geolocation'],locale='pl-PL',timezone_id='Europe/Warsaw')
        H.APP=APP
        await ctx.route('**/*',H.handler)
        await ctx.add_init_script('(()=>{try{localStorage.setItem("ortoOn","false");localStorage.setItem("ortoDef228","true");localStorage.setItem("autonight","0")}catch(e){}})()')
        pg=await ctx.new_page()
        await pg.goto(H.ORIGIN,wait_until='domcontentloaded')
        await pg.wait_for_timeout(350);await pg.screenshot(path=f'{OUT}/{TAG}_{N}_01_splash.png')
        await pg.wait_for_timeout(3500);await pg.screenshot(path=f'{OUT}/{TAG}_{N}_02_intro.png')
        await b.close()
        b,pg,logs=await launch(p,lat=51.1079,lon=17.0385,night=NIGHT,app=APP)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1200)
        await pg.evaluate("()=>{openSettings()}");await pg.wait_for_timeout(400);await pg.screenshot(path=f'{OUT}/{TAG}_{N}_03_settings.png')
        await pg.evaluate("()=>{setCat('data')}");await pg.wait_for_timeout(400);await pg.screenshot(path=f'{OUT}/{TAG}_{N}_04_data.png')
        await pg.evaluate("()=>{setCat('drive');$('hudBtn').click()}");await pg.wait_for_timeout(1200);await pg.screenshot(path=f'{OUT}/{TAG}_{N}_05_hud.png')
        print(TAG,N,'errLog',await pg.evaluate("()=>(window.errLog||[]).map(e=>[e.s,e.m]).slice(-5)"),'logs',logs[:3])
        await b.close()
asyncio.run(main())
