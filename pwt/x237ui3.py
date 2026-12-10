# Przegląd: plan trasy (więcej opcji, trasa wyznaczona, alternatywy), tryb HUD, alarm pociągu, karta czekania – dzień/noc, zdjęcia
# python3 x237ui3.py APP TAG [noc 0/1] [zdjęcia 0/1]
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
from x236soak import geo
APP=sys.argv[1];TAG=sys.argv[2];NIGHT=len(sys.argv)>3 and sys.argv[3]=='1';ORTO=len(sys.argv)>4 and sys.argv[4]=='1'
OUT='/tmp/shots/ui237c';os.makedirs(OUT,exist_ok=True)
A=(51.1079,17.0385);B=(51.1175,16.9900)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=A[0],lon=A[1],app=APP,night=NIGHT,ls={'ortoOn':'true' if ORTO else 'false','wxMap':'false'})
        if ORTO:await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
        N=('n' if NIGHT else 'd')+('o' if ORTO else 'v')
        async def shot(nm,w=450):
            await pg.wait_for_timeout(w);await pg.screenshot(path=f'{OUT}/{TAG}_{N}_{nm}.png')
        await goto(pg,A[0],A[1],hd=0,speed=0,zoom=1.6,tilt=50,wait=1500)
        await plan(pg,B[0],B[1]);await pg.wait_for_timeout(2500)
        await pg.evaluate("()=>{$('evToast').style.display='none';try{showPlanner()}catch(e){$('pick').style.display='flex'}}");await shot('a_plan_route',700)
        await pg.evaluate("()=>{const d=document.querySelector('#pick details');if(d)d.open=true;const b=document.querySelector('#pick .pkBody,#pick .box');if(b)b.scrollTop=300}");await shot('b_plan_opts')
        await pg.evaluate("()=>{try{hidePlanner()}catch(e){$('pick').style.display='none'}}")
        # HUD
        await pg.evaluate("()=>{openSettings();setCat('drive');$('hudBtn').click()}");await shot('c_hud',800)
        await pg.keyboard.press('Escape');await pg.evaluate("()=>{try{$('hud').style.display='none'}catch(e){}}")
        # alarm
        await pg.evaluate("()=>{showAlarm(23,180,'t1')}");await shot('d_alarm',300)
        await pg.evaluate("()=>{$('alarm').style.display='none'}")
        # czekanie
        await pg.evaluate("()=>{let c=null;for(const x of xAll.values()){c=x;break}showWait({t:{id:'IC 5310 Szczecin → Przemyśl',speed:90},r:{v:25,q:'live'},a:{c:c||{id:1,lat:51.1,lon:17}}},95,2,null)}");await shot('e_wait')
        await pg.evaluate("()=>{$('wait').style.display='none'}")
        print(TAG,N,'errLog',await pg.evaluate("()=>(window.errLog||[]).map(e=>[e.s,e.m,e.w]).slice(-5)"),'logs',[l for l in logs if 'rror' in l][:5])
        await b.close()
asyncio.run(main())
