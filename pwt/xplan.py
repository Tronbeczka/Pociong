# planowanie trasy: puste, z celem (trasa policzona), „Więcej opcji” otwarte – dzień/noc
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2];NIGHT=len(sys.argv)>3 and sys.argv[3]=='1'
OUT='/tmp/shots/plan';os.makedirs(OUT,exist_ok=True);N='n' if NIGHT else 'd'
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=51.1079,lon=17.0385,night=NIGHT,app=APP)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1200)
        await pg.evaluate("()=>{try{showPlanner()}catch(e){$('pick').style.display='flex'}}");await pg.wait_for_timeout(500)
        # cel przez listę podpowiedzi planera: wpisanie + wybór pierwszej (Photon zablokowany) – zamiast tego bezpośrednio punkt i podgląd trasy
        r=await pg.evaluate("()=>{F.to.pt={lat:51.0905,lon:17.0680,label:'Galeria Dominikańska'};F.to.el.value='Galeria Dominikańska';const fs=Object.keys(window).filter(k=>/^(plan|route|calc|prev)/i.test(k)&&typeof window[k]==='function').slice(0,40);return fs}")
        print('funkcje',r)
        await pg.wait_for_timeout(300);await pg.screenshot(path=f'{OUT}/{TAG}_{N}_1.png')
        await pg.evaluate("()=>{$('more').open=true}");await pg.wait_for_timeout(400);await pg.screenshot(path=f'{OUT}/{TAG}_{N}_2more.png')
        await pg.evaluate("()=>{$('more').open=false;$('go').click()}");await pg.wait_for_timeout(3000)
        await pg.evaluate("()=>{$('pick').style.display='flex';$('pick').scrollTop=0}");await pg.wait_for_timeout(1500);await pg.screenshot(path=f'{OUT}/{TAG}_{N}_3route.png')
        print('errLog',await pg.evaluate("()=>errLog.map(e=>[e.s,e.m])"),logs[:3])
        await b.close()
asyncio.run(main())
