# Wersja 305: żółte ostrzeżenie o danych u góry – dotknięcie (i Enter) otwiera wyjaśnienie: co znaczy i co zrobić
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v305.html');VER=os.environ.get('VER','wersja 305')
DLG="()=>$('dlg').classList.contains('open')?{t:$('dlgT').textContent,p:$('dlgP').textContent,ok:$('dlgOk').textContent,no:$('dlgNo').textContent}:null"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=2500)
        r=await pg.evaluate("()=>{const e=$('info'),q=e.getBoundingClientRect(),hit=document.elementFromPoint(q.left+q.width/2,q.top+q.height/2);return {w:e.classList.contains('warn'),role:e.getAttribute('role'),ti:e.getAttribute('tabindex'),t:e.textContent,hit:hit===e||e.contains(hit),x:q.left+q.width/2,y:q.top+q.height/2}}")
        t('bez rozkładu: żółte ostrzeżenie jest przyciskiem (rola, fokus) i odbiera dotyk',r['w'] and r['role']=='button' and r['ti']=='0' and 'brak danych o pociągach' in r['t'] and r['hit'],r)
        await pg.mouse.click(r['x'],r['y']);await pg.wait_for_timeout(400)
        d=await pg.evaluate(DLG)
        t('dotknięcie: „Co oznacza to ostrzeżenie?” – rozkład niewczytany, wczytuje się sam, przypomnienie o znakach',d and d['t']=='Co oznacza to ostrzeżenie?' and d['p'].startswith('Rozkład jazdy pociągów nie jest jeszcze wczytany, więc aplikacja nie ostrzeże przed pociągiem na przejeździe.') and 'wczytuje się sam' in d['p'] and 'Na przejeździe zawsze patrz na znaki, sygnalizację i rogatki.\n\nSzczegóły:\nInternet: ' in d['p'],d)
        t('… pod spodem szczegóły (dawny „Stan danych na żywo”) i „Spróbuj ponownie” / „Zamknij”',d and d['ok']=='Spróbuj ponownie' and d['no']=='Zamknij' and 'Rozkład jazdy: jeszcze niewczytany' in d['p'],d)
        await pg.evaluate("()=>{window.__rt=0;const o=liveRetry;liveRetry=function(){window.__rt++;return o.apply(this,arguments)}}")
        await pg.evaluate("()=>$('dlgOk').click()");await pg.wait_for_timeout(200)
        t('„Spróbuj ponownie” – ponawia pobieranie danych',await pg.evaluate("()=>window.__rt")==1)
        await pg.focus('#info');await pg.keyboard.press('Enter');await pg.wait_for_timeout(300)
        t('Enter na ostrzeżeniu – to samo okienko',(await pg.evaluate(DLG) or {}).get('t')=='Co oznacza to ostrzeżenie?')
        await pg.evaluate("()=>$('dlgNo').click()")
        d=await pg.evaluate("()=>{$('info').textContent='zegar urządzenia chyba się spóźnia – czasy pociągów mogą być przesunięte';infoExplain();return $('dlgP').textContent}")
        t('zegar: „Włącz automatyczne ustawianie daty i godziny…”',('Włącz automatyczne ustawianie daty i godziny w ustawieniach telefonu.' in d),d)
        await pg.evaluate("()=>$('dlgNo').click()")
        d=await pg.evaluate("()=>{$('info').textContent='brak internetu – pociągi tylko wg rozkładu, godziny mogą się różnić';infoExplain();return $('dlgP').textContent}")
        t('brak internetu: „Bez internetu aplikacja zna tylko rozkład jazdy…”',d.startswith('Bez internetu aplikacja zna tylko rozkład jazdy.'),d)
        await pg.evaluate("()=>$('dlgNo').click()")
        r=await pg.evaluate("()=>{const e=$('info');e.classList.remove('warn');infoExplain();return $('dlg').classList.contains('open')?$('dlgT').textContent:null}")
        t('zwykła informacja (bez ostrzeżenia) – jak dotąd „Stan danych na żywo”',r=='Stan danych na żywo',r)
        await pg.evaluate("()=>$('dlgNo').click()")
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
