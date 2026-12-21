# Wersja 328: tablica przejazdu bez rozkładu – nieudane pobranie: „Rozkład jazdy jest niedostępny – aplikacja ponawia próby…”,
# w trakcie pobierania: „Rozkład jazdy jeszcze się wczytuje – poczekaj chwilę.”; właściciel – z podpowiedzią o ustawieniach
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v328.html');VER=os.environ.get('VER','wersja 328')
BRD="(b)=>{const o=ttBusy;ttBusy=b;try{const c={id:'b328',lat:51.11,lon:17.04,br:'full'};showBoard(c);const x=$('xBoard').textContent;$('xBoard').style.display='none';return x}finally{ttBusy=o}}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        r=await pg.evaluate(BRD,False)
        t('brak rozkładu: „Rozkład jazdy jest niedostępny – aplikacja ponawia próby, gdy telefon ma internet. Na przejeździe patrz na sygnalizację i rogatki.”','Rozkład jazdy jest niedostępny – aplikacja ponawia próby, gdy telefon ma internet. Na przejeździe patrz na sygnalizację i rogatki.' in r and 'w ustawieniach' not in r,r[:300])
        r=await pg.evaluate(BRD,True)
        t('w trakcie pobierania: „Rozkład jazdy jeszcze się wczytuje – poczekaj chwilę.”','Rozkład jazdy jeszcze się wczytuje – poczekaj chwilę.' in r,r[:300])
        await pg.evaluate("()=>{OWNER=true}")
        r=await pg.evaluate(BRD,False)
        t('właściciel: „… wczytaj go w ustawieniach albo poczekaj na kolejną próbę pobrania.”','Rozkład jazdy jest niedostępny – wczytaj go w ustawieniach albo poczekaj na kolejną próbę pobrania.' in r,r[:300])
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
