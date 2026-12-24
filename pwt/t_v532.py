# Wersja 532: „Więcej opcji” – „jutro” przy godzinie wyjazdu/przyjazdu z kalendarza: noc zmiany czasu na zimowy (25.10.2026, 0:30),
# na letni (27.03.2027, 23:30) i zwykły dzień (pojutrze – data)
import asyncio,sys,os,json,datetime,zoneinfo
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v532.html');VER=os.environ.get('VER','wersja 532')
Z=zoneinfo.ZoneInfo('Europe/Warsaw')
SUM="(a)=>{$('dep').value=a[0];$('arrBy').value=a[1];moreSum();return document.querySelector('#more summary small').textContent}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.clock.set_fixed_time(datetime.datetime(2026,10,25,0,30,tzinfo=Z));await pg.wait_for_timeout(150)
        r=await pg.evaluate(SUM,['2026-10-26T08:00',''])
        t('25.10, 0:30 (zmiana na czas zimowy) – wyjazd 26.10 8:00 to „jutro”',r=='wyjazd jutro 08:00',r)
        r=await pg.evaluate(SUM,['','2026-10-26T09:00'])
        t('… przyjazd 26.10 9:00 – „jutro”',r=='przyjazd jutro 09:00',r)
        r=await pg.evaluate(SUM,['2026-10-25T18:00',''])
        t('… wyjazd tego samego dnia – sama godzina',r=='wyjazd 18:00',r)
        await pg.clock.set_fixed_time(datetime.datetime(2027,3,27,23,30,tzinfo=Z));await pg.wait_for_timeout(150)
        r=await pg.evaluate(SUM,['2027-03-28T10:00',''])
        t('27.03.2027, 23:30 (noc przed zmianą na letni) – wyjazd 28.03 10:00 to „jutro”',r=='wyjazd jutro 10:00',r)
        await pg.clock.set_fixed_time(datetime.datetime(2026,12,24,12,0,tzinfo=Z));await pg.wait_for_timeout(150)
        r=await pg.evaluate(SUM,['2026-12-25T08:00','2026-12-26T09:30'])
        t('zwykły dzień – „jutro” i data pojutrze',r=='wyjazd jutro 08:00 · przyjazd 26.12 09:30',r)
        await pg.evaluate(SUM,['',''])
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
