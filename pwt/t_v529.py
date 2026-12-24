# Wersja 529: głos – zachód i wschód Słońca (Wrocław, 24–25 grudnia 2026, zegar strony ustawiony): godziny zgodne z biblioteką astral
# (±2 min), „za ile” przy zachodzie, „Słońce już zaszło/wzeszło”, „jutro”; „ile jeszcze będzie jasno” – zachód (dotąd czas dojazdu)
import asyncio,sys,os,json,re,datetime,zoneinfo
sys.path.insert(0,'/tmp/pwt')
from h import *
from astral import LocationInfo
from astral.sun import sun
APP=os.environ.get('APP','/tmp/app/v529.html');VER=os.environ.get('VER','wersja 529')
Z=zoneinfo.ZoneInfo('Europe/Warsaw');OBS=LocationInfo('W','PL','Europe/Warsaw',51.1079,17.0385).observer
def ref(d,k):
    x=sun(OBS,date=d,tzinfo=Z)[k];return x.hour*60+x.minute+x.second/60
def hm(txt,pfx):
    m=re.search(pfx+r' (\d\d):(\d\d)',txt);return int(m.group(1))*60+int(m.group(2)) if m else None
async def say(pg,txt,ms=600):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(ms)
    return await pg.evaluate("()=>window.__sp.slice()")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await fix(pg,51.1079,17.0385,30,0)
        d24=datetime.date(2026,12,24);d25=datetime.date(2026,12,25)
        await pg.clock.set_fixed_time(datetime.datetime(2026,12,24,12,0,tzinfo=Z));await pg.wait_for_timeout(200)
        S=ref(d24,'sunset');R2=ref(d25,'sunrise')
        r=await say(pg,'kiedy zachód słońca')
        x=hm(r[0],'Zachód słońca o') if len(r)==1 else None
        left=round(x-720) if x else None
        exp=(f'{left//60} godziny' if left else '')+(f' i {left%60} minut' if left and left%60 else '')
        t('12:00 – „kiedy zachód słońca” – godzina (±2 min) i „za …”',len(r)==1 and x is not None and abs(x-S)<=2 and r[0].endswith('– za '+exp+'.'),(r,S,exp))
        r2=await say(pg,'ile jeszcze będzie jasno')
        t('„ile jeszcze będzie jasno” – ta sama odpowiedź (zachód)',r2==r,(r2,r))
        r=await say(pg,'wschód słońca')
        t('12:00 – „wschód słońca” – „Słońce już wzeszło. Zachód…”',len(r)==1 and r[0].startswith('Słońce już wzeszło. Zachód słońca o ') and abs((hm(r[0],'Zachód słońca o') or 0)-S)<=2,(r,S))
        await pg.clock.set_fixed_time(datetime.datetime(2026,12,24,20,0,tzinfo=Z));await pg.wait_for_timeout(200)
        r=await say(pg,'kiedy się ściemni')
        t('20:00 – „kiedy się ściemni” – „Słońce już zaszło. Wschód słońca jutro o …”',len(r)==1 and r[0].startswith('Słońce już zaszło. Wschód słońca jutro o ') and abs((hm(r[0],'jutro o') or 0)-R2)<=2,(r,R2))
        r=await say(pg,'kiedy będzie jasno')
        t('20:00 – „kiedy będzie jasno” – „Wschód słońca jutro o …”',len(r)==1 and r[0].startswith('Wschód słońca jutro o ') and abs((hm(r[0],'jutro o') or 0)-R2)<=2,(r,R2))
        await pg.clock.set_fixed_time(datetime.datetime(2026,12,25,7,0,tzinfo=Z));await pg.wait_for_timeout(200)
        r=await say(pg,'o której świt')
        t('7:00 – „o której świt” – „Wschód słońca o …” (dziś, bez „jutro”)',len(r)==1 and r[0].startswith('Wschód słońca o ') and abs((hm(r[0],'Wschód słońca o') or 0)-R2)<=2,(r,R2))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
