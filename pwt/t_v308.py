# Wersja 308: „Brak sygnału GPS” nie zastępuje podpowiedzi z przyciskami – pojawia się po jej zamknięciu; bez takiej podpowiedzi – od razu jak dotąd
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v308.html');VER=os.environ.get('VER','wersja 308')
TOAST="()=>$('evToast').style.display==='block'?{t1:$('evT1').textContent,b:[...$('evB').children].map(x=>x.textContent)}:null"
async def moving(pg):
    q=await pg.evaluate("()=>{const a=routeAt(route,(route.along||0)+30),b=routeAt(route,(route.along||0)+45);return [a[0],a[1],bear(a[0],a[1],b[0],b[1])]}")
    await fix(pg,q[0],q[1],q[2],10);await pg.wait_for_timeout(300)
    return await pg.evaluate("()=>!!dr")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(300)
        t('(test) jazda po trasie – szacowanie pozycji gotowe',await moving(pg))
        await pg.evaluate("()=>evToast('📍 Pominięto przystanek','Test',[['Wróć do przystanku',()=>{}],['OK',()=>{}]],30000)")
        await pg.wait_for_timeout(7500)
        q=await pg.evaluate(TOAST)
        t('7 s bez GPS przy pytaniu z przyciskami: pytanie zostaje (bez „Brak sygnału GPS”)',q and q['t1']=='Pominięto przystanek' and q['b']==['Wróć do przystanku','OK'] and not await pg.evaluate("()=>drOn"),q)
        await pg.evaluate("()=>[...$('evB').children][1].click()")
        for _ in range(12):
            q=await pg.evaluate(TOAST)
            if q:break
            await pg.wait_for_timeout(250)
        t('po zamknięciu pytania – „Brak sygnału GPS”',q and q['t1']=='Brak sygnału GPS',q)
        # bez pytania – od razu jak dotąd
        await pg.evaluate("()=>{$('evToast').style.display='none'}")
        t('(test) znowu jazda z GPS',await moving(pg))
        await pg.wait_for_timeout(7000)
        q=await pg.evaluate(TOAST)
        t('bez pytania na ekranie – „Brak sygnału GPS” po ok. 5 s',q and q['t1']=='Brak sygnału GPS',q)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
