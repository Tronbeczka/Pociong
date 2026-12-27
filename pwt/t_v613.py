# Wersja 613: po zakończeniu trasy znika propozycja z „Dodaj przystanek” albo „Wróć do przystanku” (bez trasy te przyciski nic nie robiły);
# inne komunikaty z przyciskami zostają
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v613.html');VER=os.environ.get('VER','wersja 613')
VIS="()=>$('evToast').style.display==='block'"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','mopOn':'false','pkOn':'false'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        R=[]
        for title,btns,gone in [('⛽ Stacja paliw po drodze',['Dodaj przystanek','Więcej'],True),('📍 Pominięto przystanek',['Wróć do przystanku','OK'],True),
                                ('🚧 Roboty drogowe za 300 m',['Nadal jest','Już nie ma'],False),('📍 Cel od znajomego',['Prowadź','Zapisz'],False)]:
            await plan(pg,51.03,16.77)
            for _ in range(40):
                if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
                await pg.wait_for_timeout(500)
            await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
            await pg.evaluate("(a)=>{evToast(a.t,'test',a.b.map(x=>[x,()=>{}]),20000)}",{'t':title,'b':btns})
            v0=await pg.evaluate(VIS)
            await pg.evaluate("()=>{clearRoute()}");await pg.wait_for_timeout(200)
            v1=await pg.evaluate(VIS)
            R.append((title,v0,v1))
            t(f'„{title}” ({", ".join(btns)}) po zakończeniu trasy – '+('znika' if gone else 'zostaje'),v0 and v1==(not gone),(v0,v1))
            await pg.evaluate("()=>{$('evToast').style.display='none'}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
