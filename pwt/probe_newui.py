# Zrzuty nowych elementów (575–603) w małych układach: lista „Sprawdź telefon”, wyjaśnienie z przyciskiem, napis „brak sygnału GPS” w jeździe,
# HUD bez sygnału GPS. Użycie: python3 probe_newui.py APP WxH [prefix]
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];W,HH=map(int,sys.argv[2].split('x'));PFX=sys.argv[3] if len(sys.argv)>3 else 'nu'
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=W,h=HH,dpr=2,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        out=[]
        async def shot(nm):
            f=f'/tmp/shots/{PFX}_{W}x{HH}_{nm}.png';await pg.screenshot(path=f);out.append(f)
        await pg.evaluate("()=>{$('alarmOn').checked=false;chkPhone()}");await pg.wait_for_timeout(900);await shot('1_lista')
        await pg.evaluate("()=>{$('histbox').scrollTop=9999}");await pg.wait_for_timeout(300);await shot('2_lista_dol')
        await pg.evaluate("()=>{$('alarmOn').checked=true;$('histbox').style.display='none';infoRefresh();infoExplain()}");await pg.wait_for_timeout(500);await shot('3_wyjasnienie')
        await pg.evaluate("()=>$('dlgNo').click()");await pg.wait_for_timeout(300)
        await plan(pg,51.0300,16.7700)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}window.__gpsLostTest=true}")
        co,_=osrm_route((51.1079,17.0385),(51.0300,16.7700));cum,at=poly(co)
        d=40
        for i in range(4):
            la,lo,hh=at(d);await fix(pg,la,lo,hh,12);d+=12;await pg.wait_for_timeout(600)
        await pg.evaluate("()=>{dr=null;drOn=false;gpsAt=Date.now()-130000;gpsRaw=null;infoRefresh()}");await pg.wait_for_timeout(900);await shot('4_jazda_bez_gps')
        await pg.evaluate("()=>$('hudBtn').onclick()");await pg.wait_for_timeout(700);await shot('5_hud_bez_gps')
        print('zrzuty:',len(out),'błędy:',[l for l in logs if 'pageerror' in l][:3])
        await b.close()
asyncio.run(main())
