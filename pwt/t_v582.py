# Wersja 582: serwer TomTom zwraca niepoprawne dane (strona HTML z kodem 200 zamiast JSON) – w planie trasy „bez danych o ruchu (serwer TomTom
# zwrócił niepoprawne dane)” zamiast surowego błędu przeglądarki; pozostałe opisy błędów TomTom – bez zmian.
import asyncio,sys,os,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v582.html');VER=os.environ.get('VER','wersja 582')
A=(51.1079,17.0385);B=(51.1175,16.9900)
RAW=re.compile(r"JSON|Unexpected|token|Failed to fetch|HTTP \d{3}")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        u=await pg.evaluate("""()=>[ttErrTxt(`Unexpected token '<', "<!DOCTYPE "... is not valid JSON`),ttErrTxt("JSON Parse error: Unrecognized token '<'"),ttErrTxt('JSON.parse: unexpected character at line 1 column 1 of the JSON data')]""")
        t('opis błędu TomTom: niepoprawny JSON (Chrome, Safari, Firefox) → „serwer TomTom zwrócił niepoprawne dane”',u==['serwer TomTom zwrócił niepoprawne dane']*3,u)
        u=await pg.evaluate("()=>[ttErrTxt('TomTom HTTP 429'),ttErrTxt('TomTom HTTP 403'),ttErrTxt('TomTom HTTP 503'),ttErrTxt('Failed to fetch'),ttErrTxt('TomTom: brak trasy'),ttErrTxt('')]")
        t('pozostałe opisy bez zmian',u==['wyczerpany dzienny limit TomTom','TomTom nie przyjął klucza','serwer TomTom nie odpowiada','brak połączenia z TomTom','TomTom: brak trasy','brak odpowiedzi TomTom'],u)
        async def tt(route,req):await route.fulfill(status=200,content_type='text/html; charset=utf-8',body='<!DOCTYPE html><html><body>Błąd</body></html>')
        await pg.route('https://api.tomtom.com/**',tt)
        await goto(pg,A[0],A[1],hd=0,speed=0,zoom=1.6,tilt=0,wait=1200)
        await plan(pg,B[0],B[1])
        r=''
        for _ in range(40):
            await pg.wait_for_timeout(250)
            r=await pg.evaluate("()=>$('rinfo').textContent")
            if 'bez danych o ruchu' in r:break
        m=re.search(r'bez danych o ruchu \(([^)]*)\)',r)
        t('plan trasy: „bez danych o ruchu (serwer TomTom zwrócił niepoprawne dane)”, bez surowego tekstu przeglądarki',bool(m) and m.group(1)=='serwer TomTom zwrócił niepoprawne dane' and not RAW.search(r),r)
        t('trasa wyznaczona mimo to (OSRM)',await pg.evaluate("()=>!!route&&route.len>0"))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
