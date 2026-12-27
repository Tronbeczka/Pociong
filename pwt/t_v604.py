# Wersja 604: zgłoszenie problemu w aplikacji zawiera wynik „Sprawdź telefon przed jazdą” (punkt, stan, opis) – także zapisane zgłoszenie.
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v604.html');VER=os.environ.get('VER','wersja 604')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        r=await pg.evaluate("()=>{const s=bbSnapshot('test');return s.check}")
        ks=[x['k'] for x in (r or [])]
        t('migawka zgłoszenia: wynik listy (lokalizacja, ekran, rozkład, internet, przejazdy, zapis, alarm, ekran główny, wersja)',bool(r) and all(k in ks for k in ['gps','scr','tt','net','xs','ls','al','pwa','ver']),ks)
        t('każdy punkt: stan (ok / warn / bad / info) i opis',bool(r) and all(x['st'] in('ok','warn','bad','info') and isinstance(x['d'],str) and len(x['d'])>3 for x in r),r)
        st={x['k']:x['st'] for x in (r or [])}
        t('stany zgodne z telefonem testowym (GPS ✓, rozkład niedostępny)',st.get('gps')=='ok' and st.get('tt')=='bad',st)
        r2=await pg.evaluate("async()=>{await bbReport('test 604');const L=await idbGet('bbrep');return L&&L[0]&&L[0].check?L[0].check.length:0}")
        t('zapisane zgłoszenie (pamięć telefonu) – z wynikiem listy',r2>=9,r2)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
