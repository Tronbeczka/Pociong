# Wersja 519: „Podsumowanie tygodnia” – „Przyjazdy na godzinę: X z Y na czas” z historii (ostatnie 7 dni, wpisy z godziną celu); bez takich
# przejazdów – bez wiersza
import asyncio,sys,os,json,time
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v519.html');VER=os.environ.get('VER','wersja 519')
now=int(time.time()*1000);D=86400000
H=[{'t':now-1*D,'to':'Praca','km':25.9,'min':24,'est':21,'x':2,'xw':0,'g':now-1*D+30*60000,'gl':-8},
   {'t':now-2*D,'to':'Praca','km':25.9,'min':30,'est':21,'x':2,'xw':0,'g':now-2*D+30*60000,'gl':6},
   {'t':now-3*D,'to':'Praca','km':25.9,'min':22,'est':21,'x':2,'xw':0,'g':now-3*D+30*60000,'gl':1},
   {'t':now-4*D,'to':'Dom','km':25.9,'min':22,'est':21,'x':2,'xw':0},
   {'t':now-9*D,'to':'Praca','km':25.9,'min':22,'est':21,'x':2,'xw':0,'g':now-9*D+30*60000,'gl':12}]
WK="()=>{openSettings();$('achOpen').click();const d=document.querySelector('#achCh .chWk');return d?d.textContent:null}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','hist':json.dumps(H)})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        r=await pg.evaluate(WK)
        t('„Przyjazdy na godzinę: 2 z 3 na czas” (7 dni; spóźnienie 6 min – nie na czas; sprzed 9 dni – poza tygodniem)',bool(r) and 'Przyjazdy na godzinę: 2 z 3 na czas' in r,r)
        await pg.evaluate("()=>{localStorage.setItem('hist',JSON.stringify(JSON.parse(localStorage.getItem('hist')).map(x=>{delete x.g;delete x.gl;return x})));closeSettings()}")
        r=await pg.evaluate(WK)
        t('bez przejazdów z godziną celu – bez wiersza',bool(r) and 'Przyjazdy na godzinę' not in r,r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
