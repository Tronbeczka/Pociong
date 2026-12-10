# Wersja 238: bez surowych komunikatów przeglądarki („Failed to fetch”, „Load failed”, „TomTom HTTP 429”) w tekstach dla kierowcy;
# czas przejazdu ponad godzinę jako „1 h 51 min”.
# APP=/tmp/app/v238.html VER="wersja 238" python3 t_v238.py
import asyncio,sys,os,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
t=T()
APP=os.environ.get('APP','/tmp/app/v238.html');VER=os.environ.get('VER','wersja 238')
A=(51.1079,17.0385);B=(51.1175,16.9900)
RAW=re.compile(r"Failed to fetch|Load failed|NetworkError|TypeError|HTTP \d{3}|undefined")
async def main():
    async with async_playwright() as p:
        for nm,st,exp in (('brak połączenia',None,'brak połączenia z TomTom'),('limit',429,'wyczerpany dzienny limit TomTom'),('klucz',403,'TomTom nie przyjął klucza'),('awaria',503,'serwer TomTom nie odpowiada')):
            b,pg,logs=await launch(p,lat=A[0],lon=A[1],app=APP)
            if st:
                async def tt(route,req,st=st):await route.fulfill(status=st,content_type='application/json',body='{"error":"x"}')
                await pg.route('https://api.tomtom.com/**',tt)
            await goto(pg,A[0],A[1],hd=0,speed=0,zoom=1.6,tilt=0,wait=1200)
            if nm=='brak połączenia':t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
            await plan(pg,B[0],B[1]);await pg.wait_for_timeout(3500)
            r=await pg.evaluate("()=>$('rinfo').textContent")
            m=re.search(r'bez danych o ruchu \(([^)]*)\)',r)
            P(nm,r)
            t(f'plan trasy, TomTom – {nm}: „bez danych o ruchu ({exp})”, bez surowego tekstu przeglądarki',bool(m) and m.group(1)==exp and not RAW.search(r),r)
            if nm=='brak połączenia':
                # wyszukiwarka bez połączenia z serwerem adresów
                await pg.evaluate("()=>{try{hidePlanner()}catch(e){$('pick').style.display='none'}$('srchfab').click()}")
                await pg.fill('#srchIn','Legnicka');await pg.wait_for_timeout(2500)
                s=await pg.evaluate("()=>({t:$('srchSug').innerText,h:$('srchSug').innerHTML})")
                P('wyszukiwarka',s)
                t('wyszukiwarka bez połączenia: „Wyszukiwanie niedostępne: brak połączenia…”, bez „Failed to fetch”',s['t'].startswith('Wyszukiwanie niedostępne: brak połączenia') and not RAW.search(s['t']),s['t'])
                await pg.evaluate("()=>{$('srchBox').style.display='none'}")
                # pobieranie trasy offline – błąd sieci z iPhone’a („Load failed”)
                await pg.evaluate("()=>{window.__ro=routeOffline;window.routeOffline=async()=>{throw new TypeError('Load failed')}}")
                await pg.evaluate("()=>{openSettings();setCat('data');$('dlroute').click()}");await pg.wait_for_timeout(500)
                d=await pg.evaluate("()=>$('dlast').textContent")
                await pg.evaluate("()=>{$('dlmap').disabled=false;$('dlmap').onclick()}");await pg.wait_for_timeout(500)
                d2=await pg.evaluate("()=>$('dlst').textContent")
                await pg.evaluate("()=>{window.routeOffline=window.__ro;closeSettings()}")
                P('offline',d,'|',d2)
                t('pobieranie trasy offline (ustawienia i plan trasy) – błąd sieci opisany po polsku, bez „Load failed”',d.startswith('Błąd: brak połączenia') and d2.startswith('Nie udało się pobrać: brak połączenia') and not RAW.search(d+d2),(d,d2))
                u=await pg.evaluate("()=>[ttErrTxt('TomTom: brak trasy'),ttErrTxt('Load failed'),ttErrTxt(''),netErr(new Error('HTTP 401 – ustaw reguły .read/.write na true'))]")
                t('opis błędu: własne komunikaty bez zmian („TomTom: brak trasy”, kod bazy z podpowiedzią), błąd sieci iPhone’a przetłumaczony',u==['TomTom: brak trasy','brak połączenia z TomTom','brak odpowiedzi TomTom','HTTP 401 – ustaw reguły .read/.write na true'],u)
            t(f'{nm}: brak błędów strony',not [l for l in logs if l.startswith('pageerror')],[l for l in logs][:3])
            await b.close()
        # 3) czas przejazdu ponad godzinę: „1 h 51 min” (trasa testowa 80 km, 12 m/s)
        b,pg,logs=await launch(p,lat=A[0],lon=A[1],app=APP)
        u=await pg.evaluate("()=>[fmtMin(7),fmtMin(60),fmtMin(187),fmtMin(125.4),fmtMin(0),fmtMin(59.6)]")
        t('fmtMin: 7 min, 1 h, 3 h 7 min, 2 h 5 min, 0 min, 1 h (zaokrąglenie)',u==['7 min','1 h','3 h 7 min','2 h 5 min','0 min','1 h'],u)
        H.SYNTH_ROUTE=[(A[0]+k*0.7194/80,A[1]) for k in range(81)]
        try:
            await goto(pg,A[0],A[1],hd=0,speed=0,zoom=1.6,tilt=0,wait=1200)
            await plan(pg,A[0]+0.7194,A[1]);await pg.wait_for_timeout(4000)
            r=await pg.evaluate("""()=>({info:$('rinfo').textContent,card:[...document.querySelectorAll('#altlist .rct b')].map(e=>e.textContent),bar:$('bmain').textContent})""")
            P('długa trasa',r)
            t('długa trasa: plan „Trasa: 1 h 51 min · 80,0 km”, karta trasy „1 h 51 min”, dolny pasek w godzinach',r['info'].startswith('Trasa: 1 h 51 min · 80,0 km') and r['card'][:1]==['1 h 51 min'] and re.fullmatch(r'1 h( \d+ min)?',r['bar']) is not None,r)
            await pg.evaluate("""()=>{LSput('hist',[{t:Date.now()-3600000,to:'Daleko',km:80,min:117,est:111},{t:Date.now()-7200000,to:'Blisko',km:3.1,min:60,est:58}]);$('hist').click()}""")
            hs=await pg.evaluate("()=>{const s=$('histbox').innerText;$('histbox').style.display='none';return s}")
            P('historia',hs)
            t('historia: „1 h 57 min (plan 1 h 51 min)”, „1 h (plan 58 min)”',('80,0 km · 1 h 57 min (plan 1 h 51 min)' in hs) and ('3,1 km · 1 h (plan 58 min)' in hs),hs)
        finally:H.SYNTH_ROUTE=None
        t('długa trasa: brak błędów strony',not [l for l in logs if l.startswith('pageerror')],[l for l in logs][:3])
        await b.close()
    t.end()
asyncio.run(main())
