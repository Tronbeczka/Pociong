# Wersja 538: „Zaparkowane auto” w wyszukiwarce – dziś: sama godzina, wczoraj: „wczoraj 20:40”, dawniej: „21.12 20:40” (zegar strony
# ustawiony na 24.12.2026 12:00), bez czasu zapisu – sama nazwa
import asyncio,sys,os,json,datetime,zoneinfo
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v538.html');VER=os.environ.get('VER','wersja 538')
Z=zoneinfo.ZoneInfo('Europe/Warsaw')
def ms(*a):return int(datetime.datetime(*a,tzinfo=Z).timestamp()*1000)
ROW="(t)=>{localStorage.setItem('park',JSON.stringify(t==null?{lat:51.109,lon:17.04}:{lat:51.109,lon:17.04,t}));renderFavs();const e=document.querySelector('#srchFavs span.pkCar');return e?e.textContent:null}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.clock.set_fixed_time(datetime.datetime(2026,12,24,12,0,tzinfo=Z));await pg.wait_for_timeout(150)
        await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(300)
        r=await pg.evaluate(ROW,ms(2026,12,24,8,5))
        t('dziś 8:05 – „Zaparkowane auto · 08:05”',r=='Zaparkowane auto · 08:05',r)
        r=await pg.evaluate(ROW,ms(2026,12,23,20,40))
        t('wczoraj 20:40 – „Zaparkowane auto · wczoraj 20:40”',r=='Zaparkowane auto · wczoraj 20:40',r)
        r=await pg.evaluate(ROW,ms(2026,12,21,7,15))
        t('21.12 7:15 – „Zaparkowane auto · 21.12 07:15”',r=='Zaparkowane auto · 21.12 07:15',r)
        r=await pg.evaluate(ROW,None)
        t('bez czasu zapisu – „Zaparkowane auto”',r=='Zaparkowane auto',r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
