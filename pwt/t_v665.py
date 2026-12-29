# Wersja 665: planer – paliwo (energia) na trasę i koszt w „⛽ …”: z ceną – „na trasę ok. 1,5 l (ok. 9,3 zł)”, bez ceny – sama ilość, bez baku – sam zapis
# „⛽ Na trasę …”; auto elektryczne – kWh i zł/kWh (podpowiedź pola); cena zapisana w telefonie
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v665.html');VER=os.environ.get('VER','wersja 665')
A=(51.1079,17.0385);B=(51.1079,17.0385+20000/(111195*math.cos(math.radians(51.1079))))
async def setv(pg,id,v):
    await pg.evaluate("(a)=>{const e=$(a[0]);e.value=a[1];e.onchange()}",[id,v]);await pg.wait_for_timeout(150)
async def fi(pg):return await pg.evaluate("()=>$('fuelInfo').textContent")
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await plan(pg,*B)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.len>19000)"):break
            await pg.wait_for_timeout(500)
        L=await pg.evaluate("()=>route.len")
        ok=await pg.evaluate("()=>!!$('fuelPrice')")
        t('pole „Cena paliwa (zł/l)” w opcjach paliwa',ok and await pg.evaluate("()=>$('fuelPrice').placeholder")=='Cena paliwa (zł/l), np. 6,20')
        if not ok:
            await b.close();t.end();return
        await setv(pg,'fuelCons','7.5');f0=await fi(pg)
        q=L/1000*7.5/100;qs=f"{q:.1f}".replace('.',',')
        t(f'samo spalanie (bez baku i ceny): „⛽ Na trasę ok. {qs} l”',f0==f'⛽ Na trasę ok. {qs} l',(f0,L))
        await setv(pg,'fuelPrice','6.20');f1=await fi(pg)
        z=q*6.2;zs=f"{z:.1f}".replace('.',',') if z<10 else str(round(z))
        t(f'z ceną 6,20 zł: „⛽ Na trasę ok. {qs} l (ok. {zs} zł)”',f1==f'⛽ Na trasę ok. {qs} l (ok. {zs} zł)',f1)
        await setv(pg,'fuelCap','50');await setv(pg,'fuelLvl','100');f2=await fi(pg)
        t('z bakiem: „⛽ Zasięg ok. 667 km · do celu 20 km · na trasę ok. … l (ok. … zł)”',f2==f'⛽ Zasięg ok. 667 km · do celu {L/1000:.0f} km · na trasę ok. {qs} l (ok. {zs} zł)',f2)
        st=await pg.evaluate("()=>JSON.parse(localStorage.getItem('fuel')).price")
        t('cena zapisana w telefonie',st==6.2,st)
        await pg.evaluate("()=>{const e=$('fuelType');e.value='1';e.onchange()}");await pg.wait_for_timeout(150)
        ph=await pg.evaluate("()=>[$('fuelPrice').placeholder,$('fuelPrice').getAttribute('aria-label')]")
        t('auto elektryczne: „Cena energii (zł/kWh)”',ph==['Cena energii (zł/kWh), np. 1,20','Cena energii w złotych za kWh'],ph)
        await setv(pg,'fuelCons','18');await setv(pg,'fuelPrice','1.2');await setv(pg,'fuelCap','60');f3=await fi(pg)
        q2=L/1000*18/100;z2=q2*1.2
        c=lambda x:f"{x:.1f}".replace('.',',')
        t('elektryczne: „🔋 Zasięg … · na trasę ok. 3,6 kWh (ok. 4,3 zł)”',f3.startswith('🔋 Zasięg ok. ') and f3.endswith(f" · na trasę ok. {c(q2)} kWh (ok. {c(z2)} zł)"),f3)
        await setv(pg,'fuelPrice','');f4=await fi(pg)
        t('bez ceny – sama ilość',f4.endswith(f" · na trasę ok. {c(q2)} kWh"),f4)
        await pg.evaluate("()=>{const e=$('fuelType');e.value='0';e.onchange()}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
