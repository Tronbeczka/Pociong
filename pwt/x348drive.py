# poziom: jazda z trasą – pasek wskazówki, dolny pasek, lista „Przed nami”, podpowiedź z przyciskami, podgląd całej trasy
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];W=int(sys.argv[3]);H=int(sys.argv[4]);os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.screenshot(path=f'{OUT}/a_plan.png')
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await fix(pg,51.1079,17.0385,30,14);await pg.wait_for_timeout(1500)
        await pg.screenshot(path=f'{OUT}/b_jazda.png')
        await pg.evaluate("()=>{stepListOpen()}");await pg.wait_for_timeout(500)
        await pg.screenshot(path=f'{OUT}/c_przed_nami.png')
        await pg.evaluate("()=>{stepListClose()}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{evToast('🚓 Policja za 300 m','Zgłoszone przez kierowców. Czy nadal tu jest?',[['Nadal jest',()=>{}],['Już nie ma',()=>{}]],12000)}");await pg.wait_for_timeout(500)
        await pg.screenshot(path=f'{OUT}/d_toast.png')
        await pg.evaluate("()=>{$('evToast').style.display='none';routeOverview()}");await pg.wait_for_timeout(2800)
        await pg.screenshot(path=f'{OUT}/e_przeglad.png')
        print([l for l in logs if 'pageerror' in l][:3])
        await b.close()
asyncio.run(main())
