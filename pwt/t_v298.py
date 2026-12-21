# Wersja 298: wstęp zgodny z wyglądem – „żółta informacja z ostrzeżeniem”, a ostrzeżenie o danych faktycznie jest żółte (bursztynowe)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v298.html');VER=os.environ.get('VER','wersja 298')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','intro1':None,'seenVer':None})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.wait_for_timeout(1200)
        r=await pg.evaluate("()=>({vis:getComputedStyle($('intro')).display,txt:$('intro').textContent})")
        t('nowa instalacja: wstęp z „żółta informacja z ostrzeżeniem (np. „brak danych o pociągach”)”',r['vis']!='none' and 'u góry ekranu pojawi się żółta informacja z ostrzeżeniem (np. „brak danych o pociągach”)' in r['txt'] and 'czerwony pasek' not in r['txt'],r['txt'][:300])
        await pg.evaluate("()=>$('introOk').click()");await pg.wait_for_timeout(1500)
        r=await pg.evaluate("()=>{const e=$('info');return {w:e.classList.contains('warn'),bg:getComputedStyle(e).backgroundColor,t:e.textContent}}")
        t('ostrzeżenie o danych u góry – żółte (bursztynowe) tło',r['w'] and r['bg']=='rgb(255, 243, 212)' and 'brak danych o pociągach' in r['t'],r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
