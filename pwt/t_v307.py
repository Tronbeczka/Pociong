# Wersja 307: komunikaty o rozkładzie bez wskazówek tylko dla właściciela (plik zip, ręczne ładowanie) – zwykły użytkownik: „sprawdź połączenie z internetem”,
# tablica przejazdu: „wczytuje się sam, gdy telefon ma internet”; właściciel – jak dotąd
# (wersja 328) tablica: także „Rozkład jazdy jest niedostępny – aplikacja ponawia próby…”, gdy rozkładu nie udało się pobrać
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v307.html');VER=os.environ.get('VER','wersja 307')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        tx=''
        for _ in range(40):
            tx=await pg.evaluate("()=>$('ttstat').textContent")
            if 'niedostępny' in tx:break
            await pg.wait_for_timeout(500)
        t('rozkład niedostępny (test bez serwera): „Ponawiam próby – sprawdź połączenie z internetem.”, bez „plik zip”',tx.endswith('Ponawiam próby – sprawdź połączenie z internetem.') and 'plik zip' not in tx,tx)
        r=await pg.evaluate("()=>{const c={id:'b307',lat:51.11,lon:17.04,br:'full'};showBoard(c);const x=$('xBoard').textContent;$('xBoard').style.display='none';return x}")
        t('tablica przejazdu bez rozkładu: „wczytuje się sam, gdy telefon ma internet. Poczekaj chwilę.”',('Rozkład jazdy nie jest jeszcze wczytany – wczytuje się sam, gdy telefon ma internet. Poczekaj chwilę.' in r or 'Rozkład jazdy jest niedostępny – aplikacja ponawia próby, gdy telefon ma internet.' in r) and 'w ustawieniach' not in r,r[:300])
        # właściciel – jak dotąd
        await pg.evaluate("()=>{OWNER=true}")
        r=await pg.evaluate("()=>{const c={id:'b307',lat:51.11,lon:17.04,br:'full'};showBoard(c);const x=$('xBoard').textContent;$('xBoard').style.display='none';return x}")
        t('właściciel: „…poczekaj chwilę lub wczytaj go w ustawieniach.”',('poczekaj chwilę lub wczytaj go w ustawieniach.' in r or 'wczytaj go w ustawieniach albo poczekaj' in r),r[:300])
        await pg.evaluate("()=>{ttBusy=false;loadTimetable(false)}")
        for _ in range(40):
            tx=await pg.evaluate("()=>$('ttstat').textContent")
            if 'plik zip' in tx:break
            await pg.wait_for_timeout(500)
        t('właściciel: „…Ponawiam próby, plik zip możesz też wskazać w ustawieniach.”',tx.endswith('Ponawiam próby, plik zip możesz też wskazać w ustawieniach.'),tx)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
