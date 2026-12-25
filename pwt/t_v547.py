# Wersja 547: pomoc głosowa – „Co to za miejscowość?” (Gdzie jestem i przejazdy), „Ile do przystanku?” (Przystanki), „Radar opadów” (Mapa i trasa)
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v547.html');VER=os.environ.get('VER','wersja 547')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        r=await pg.evaluate("()=>{const g=k=>VHELP[VHT.indexOf(k)]||[];return {a:g('Gdzie jestem i przejazdy').includes('Co to za miejscowość?'),b:g('Przystanki').includes('Ile do przystanku?'),c:g('Mapa i trasa').includes('Radar opadów'),n:VHELP.length,m:VHT.length,all:VHELP.flat()}}")
        t('nowe przykłady w swoich grupach',r['a'] and r['b'] and r['c'],r)
        t('bez powtórzeń, każda grupa z tytułem',len(r['all'])==len(set(r['all'])) and r['n']==r['m'],(r['n'],r['m']))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
