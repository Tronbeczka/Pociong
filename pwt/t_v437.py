# Wersja 437: historia przejazdów – liczba minionych przejazdów kolejowych i czas czekania przy podróży (nowe wpisy); stare wpisy bez zmian
import asyncio,sys,os,json,time
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v437.html');VER=os.environ.get('VER','wersja 437')
now=int(time.time()*1000)
H=[{'t':now-86400000,'to':'Kąty Wrocławskie','km':25.9,'min':23,'est':21,'x':3,'xw':240},{'t':now-2*86400000,'to':'Rynek','km':2.1,'min':8,'est':7}]
ITEMS="()=>[...$('histbox').querySelectorAll('.it')].map(d=>[d.querySelector('b').textContent,d.querySelector('small').textContent])"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','hist':json.dumps(H)})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>$('hist').click()");await pg.wait_for_timeout(300)
        r=await pg.evaluate(ITEMS)
        t('wpis z przejazdami: „przejazdy kolejowe: 3, czekanie 4 min”; stary wpis bez zmian',len(r)==2 and r[0][1].endswith(' · przejazdy kolejowe: 3, czekanie 4 min') and 'przejazdy kolejowe' not in r[1][1] and r[1][1].endswith('(plan 7 min)'),r)
        await pg.evaluate("()=>{$('histbox').style.display='none'}")
        await pg.evaluate("()=>{F.to.el.value='Testowy cel';startTrip({lat:51.1,lon:17.03},{lat:51.03,lon:16.77},{distance:12000,duration:900});trip.t0=Date.now()-600000;trip.xs.add(11);trip.xs.add(12);trip.xw=30;finishTrip()}")
        await pg.wait_for_timeout(300)
        h=await pg.evaluate("()=>JSON.parse(localStorage.getItem('hist'))[0]")
        t('zakończona podróż – w historii liczba przejazdów i czekanie',h['to']=='Testowy cel' and h['x']==2 and h['xw']==30,h)
        await pg.evaluate("()=>{$('histbox').style.display='none';$('hist').click()}");await pg.wait_for_timeout(300)
        r=await pg.evaluate(ITEMS)
        t('… na liście: „przejazdy kolejowe: 2” (czekanie poniżej minuty – bez niego)',r[0][0]=='Testowy cel' and r[0][1].endswith(' · przejazdy kolejowe: 2') and len(r)==3,r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
