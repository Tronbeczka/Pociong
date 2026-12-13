# Przegląd pozostałych stanów: podgląd trasy, pasy ruchu, dojazd do celu, podgląd miejsca z wyszukiwania, duży interfejs (ui2), tablet
# python3 xaudit4.py APP TAG [noc 0/1] [W H]
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2];NIGHT=len(sys.argv)>3 and sys.argv[3]=='1'
W=int(sys.argv[4]) if len(sys.argv)>4 else 390;H=int(sys.argv[5]) if len(sys.argv)>5 else 844
OUT='/tmp/shots/audit4';os.makedirs(OUT,exist_ok=True);N=('n' if NIGHT else 'd')+(f'_{W}x{H}' if (W,H)!=(390,844) else '')
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=W,h=H,lat=51.1079,lon=17.0385,night=NIGHT,app=APP)
        async def shot(nm,w=500):
            await pg.wait_for_timeout(w);await pg.screenshot(path=f'{OUT}/{TAG}_{N}_{nm}.png')
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1200)
        # podgląd trasy (przed „Jedź”) – planer z celem, potem „Pokaż trasę”/podgląd
        await plan(pg,51.0905,17.0680);await pg.wait_for_timeout(2500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=11,zoom=1,tilt=50,wait=1200)
        # pasy ruchu (podstawione)
        await pg.evaluate("()=>{lnRender({lanes:['L','S','SR'],valid:[true,false,false],need:'L'});window.lnRender=()=>{}}")
        await shot('01_lanes',600)
        await pg.evaluate("()=>{try{lnRender(null)}catch(e){$('lanes').style.display='none'}}")
        # widok całej trasy
        await pg.evaluate("()=>{try{routeOverview()}catch(e){}}");await shot('02_overview',1800)
        await pg.evaluate("()=>{try{routeOverview()}catch(e){}}");await pg.wait_for_timeout(800)
        # duży interfejs
        await pg.evaluate("()=>{document.body.classList.add('ui2');try{fitUI()}catch(e){}}");await shot('03_ui2',700)
        await pg.evaluate("()=>{document.body.classList.remove('ui2');try{fitUI()}catch(e){}}")
        # dojazd do celu
        await pg.evaluate("()=>{try{arrivedAt=Date.now();arrivedSub='Galeria Dominikańska · 3,5 km w 9 min';clearRoute();barTrip()}catch(e){console.log(e)}}");await shot('04_arrived',600)
        print(TAG,N,'errLog',await pg.evaluate("()=>(window.errLog||[]).map(e=>[e.s,e.m]).slice(-5)"),'logs',logs[:3])
        await b.close()
asyncio.run(main())
