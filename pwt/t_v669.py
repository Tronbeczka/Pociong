# Wersja 669: planer – przy trasie „· paliwo ok. 9,3 zł” (spalanie × cena × długość), elektryczne – „· prąd ok. …”; bez ceny albo spalania – bez dopisku;
# po zmianie ceny w opcjach – od razu przy trasie
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v669.html');VER=os.environ.get('VER','wersja 669')
A=(51.1079,17.0385);B=(51.1079,17.0385+20000/(111195*math.cos(math.radians(51.1079))))
ROW="()=>{const e=document.querySelector('#altlist .alt .rcs>span:first-child');return e?e.textContent:''}"
async def setv(pg,id,v):
    await pg.evaluate("(a)=>{const e=$(a[0]);e.value=a[1];e.onchange()}",[id,v]);await pg.wait_for_timeout(200)
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await plan(pg,*B)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.len>19000&&document.querySelector('#altlist .alt'))"):break
            await pg.wait_for_timeout(500)
        r0=await pg.evaluate(ROW)
        t('bez spalania i ceny – bez dopisku',r0 and 'paliwo' not in r0 and 'prąd' not in r0,r0)
        await setv(pg,'fuelCons','7.5');r1=await pg.evaluate(ROW)
        t('samo spalanie – bez dopisku',r1 and 'paliwo' not in r1,r1)
        await setv(pg,'fuelPrice','6.20');r2=await pg.evaluate(ROW)
        D=await pg.evaluate("()=>planRoute.r.distance")
        z=D/1000*7.5/100*6.2;zs=f"{z:.1f}".replace('.',',') if z<10 else str(round(z))
        t(f'spalanie i cena: od razu „· paliwo ok. {zs} zł” (na końcu opisu trasy)',r2.endswith(f' · paliwo ok. {zs} zł'),(r2,D))
        if 'paliwo ok.' not in r2:
            await b.close();t.end();return
        await pg.evaluate("()=>{const e=$('fuelType');e.value='1';e.onchange()}");await pg.wait_for_timeout(200)
        await setv(pg,'fuelCons','18');await setv(pg,'fuelPrice','1.2');r3=await pg.evaluate(ROW)
        z2=D/1000*18/100*1.2;zs2=f"{z2:.1f}".replace('.',',') if z2<10 else str(round(z2))
        t(f'elektryczne: „· prąd ok. {zs2} zł”',r3.endswith(f' · prąd ok. {zs2} zł'),r3)
        await setv(pg,'fuelPrice','');r4=await pg.evaluate(ROW)
        t('cena usunięta – bez dopisku',r4 and 'prąd ok.' not in r4,r4)
        await pg.evaluate("()=>{const e=$('fuelType');e.value='0';e.onchange()}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
