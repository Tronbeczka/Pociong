# zdjęcia ekranu jazdy do przeglądu wzrokiem: trasa, jazda (kilka odczytów GPS), lista „Przed nami”, przegląd trasy; rozmiary i rozmiary interfejsu, dzień/noc
# Użycie: python3 x668drive.py APP OUTDIR
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
DST=(51.0300,16.7700)
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
ONE="(q)=>{try{dr=null;drOn=false}catch(e){}window.__T=Math.max(window.__T||0,Date.now());onPos({coords:{latitude:q[0],longitude:q[1],speed:q[3],heading:q[2],accuracy:5},timestamp:window.__T})}"
async def main():
    async with async_playwright() as p:
        for w,h,ui,night in ((390,844,'0',0),(390,844,'0',1),(360,740,'1',0),(412,915,'2',0),(320,568,'0',0),(844,390,'0',0),(844,390,'2',1)):
            tag=f'{w}x{h}_ui{ui}_{"noc" if night else "dzien"}'
            b,pg,logs=await launch(p,w=w,h=h,dpr=1,lat=51.1079,lon=17.0385,app=APP,night=bool(night),ls={'wxMap':'false','xhint':'true','uiSize':ui})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=800)
            await plan(pg,*DST)
            for _ in range(60):
                if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
                await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'{OUT}/{tag}_1planer.png')
            await pg.evaluate("()=>{$('go').click()}");await pg.wait_for_timeout(1200)
            pts=await pg.evaluate(PTS,{'from':30,'to':900,'step':14})
            for q in pts[:12]:
                await pg.evaluate(ONE,[q[0],q[1],q[2],14]);await pg.wait_for_timeout(350)
            await pg.wait_for_timeout(800)
            await pg.screenshot(path=f'{OUT}/{tag}_2jazda.png')
            await pg.evaluate("()=>{try{stepListOpen()}catch(e){}}");await pg.wait_for_timeout(700)
            await pg.screenshot(path=f'{OUT}/{tag}_3przednami.png')
            await pg.evaluate("()=>{try{stepListClose()}catch(e){}try{$('ovBtn').click()}catch(e){}}");await pg.wait_for_timeout(1600)
            await pg.screenshot(path=f'{OUT}/{tag}_4przeglad.png')
            err=[l for l in logs if 'pageerror' in l];print(tag,'błędy:',err[:2],flush=True)
            await b.close()
asyncio.run(main())
