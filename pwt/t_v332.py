# Wersja 332: tablica przejazdu bez rozkładu – bez „najbliższe pociągi (wg rozkładu i opóźnień na żywo)” pod nazwą; z rozkładem – jak dotąd
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v332.html');VER=os.environ.get('VER','wersja 332')
SUB="(g)=>{const g0=gtfs;if(g!==undefined)gtfs=g;try{const c={id:'b332',lat:51.11,lon:17.04,br:'full'};showBoard(c);const x=$('xBoard').querySelector('h3+.xs').textContent,all=$('xBoard').textContent;$('xBoard').style.display='none';return {x,all}}finally{gtfs=g0}}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        r=await pg.evaluate(SUB,None)
        t('bez rozkładu: pod nazwą tylko rodzaj przejazdu („z zaporami”), bez obietnicy pociągów',r['x']=='z zaporami' and 'Rozkład jazdy' in r['all'],r)
        r=await pg.evaluate(SUB,[])
        t('z rozkładem (pustym): „z zaporami · najbliższe pociągi (wg rozkładu i opóźnień na żywo)”',r['x']=='z zaporami · najbliższe pociągi (wg rozkładu i opóźnień na żywo)' and 'W ciągu 3 godzin nie ma kursów' in r['all'],r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
