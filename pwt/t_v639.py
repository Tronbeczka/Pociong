# Wersja 639: podgląd miejsca – pigułka z godzinami otwarcia odświeżana co 30 s: o 19:59 „Otwarte do 20:00”, po 20:00 „Zamknięte – otwarcie jutro o 08:00”;
# po wyjściu z podglądu odświeżanie się kończy; inne miejsce – nowe odświeżanie
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v639.html');VER=os.environ.get('VER','wersja 639')
PILL="()=>{const e=$('brwOh');return e&&e.style.display!=='none'?{t:e.textContent.replace(/\\u00a0/g,' '),c:e.className}:null}"
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=600)
        await at(pg,'2027-01-11T19:59')
        await pg.evaluate("()=>{enterBrowse({title:'Sklep',sub:'',label:'Sklep, Wrocław',lat:51.11,lon:17.03,oh:'Mo-Sa 08:00-20:00'})}");await pg.wait_for_timeout(500)
        r=await pg.evaluate(PILL)
        t('o 19:59: „Otwarte do 20:00”',r=={'t':'Otwarte do 20:00','c':'on'},r)
        has=await pg.evaluate("()=>typeof ohPlace.upd==='function'&&!!ohPlace.tm")
        t('odświeżanie włączone',has)
        if not has:
            await b.close();t.end();return
        await at(pg,'2027-01-11T20:00:20');await pg.evaluate("()=>ohPlace.upd()")
        r=await pg.evaluate(PILL)
        t('po 20:00 (odświeżenie): „Zamknięte – otwarcie jutro o 08:00” (czerwona)',r=={'t':'Zamknięte – otwarcie jutro o 08:00','c':'off'},r)
        # odświeżanie z zegara (30 s) – rzeczywiście działa
        await at(pg,'2027-01-12T07:59:50')
        await pg.wait_for_timeout(31500)
        r=await pg.evaluate(PILL)
        t('po 30 s samo: „Otwarte do 20:00”? nie – o 07:59:50+30 s już 08:00:20 → „Otwarte do 20:00”',r=={'t':'Otwarte do 20:00','c':'on'},r)
        await pg.evaluate("()=>{$('brwBack').click()}");await pg.wait_for_timeout(400)
        n=await pg.evaluate("()=>{const e=$('brwOh');return e.style.display}")
        await pg.evaluate("()=>{ohPlace.upd&&ohPlace.upd()}");await pg.wait_for_timeout(200)
        n2=await pg.evaluate("()=>{const e=$('brwOh');return e.style.display}")
        t('po wyjściu z podglądu – pigułka schowana i nie wraca',n=='none' and n2=='none',(n,n2))
        await pg.evaluate("()=>{enterBrowse({title:'Bez godzin',sub:'',label:'Bez godzin',lat:51.12,lon:17.03})}");await pg.wait_for_timeout(500)
        r=await pg.evaluate(PILL);u=await pg.evaluate("()=>typeof ohPlace.upd")
        t('miejsce bez godzin – bez pigułki i bez odświeżania',r is None and u=='object',(r,u))
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
