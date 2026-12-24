# Wersja 531: pomoc głosowa – przykłady „Stop”, „Pomniejsz”, „Objazd”, „Wznów trasę”; grupa „Statystyki i dzień” (4 przykłady, ostatnia);
# bez powtórzeń; okno pomocy pokazuje nowy tytuł
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v531.html');VER=os.environ.get('VER','wersja 531')
G=['Ile dziś przejechaliśmy?','Historia przejazdów','Osiągnięcia','Kiedy zachód słońca?']
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        r=await pg.evaluate("()=>({i:VHT.indexOf('Statystyki i dzień'),n:VHELP.length,m:VHT.length,g:VHELP[VHT.indexOf('Statystyki i dzień')]||null,all:VHELP.flat()})")
        t('grupa „Statystyki i dzień” – ostatnia, 4 przykłady',r['i']==r['m']-1 and r['n']==r['m'] and r['g']==G,(r['i'],r['n'],r['m'],r['g']))
        t('przykłady „Stop”, „Pomniejsz”, „Objazd”, „Wznów trasę”',all(x in r['all'] for x in ['Stop','Pomniejsz','Objazd','Wznów trasę']),r['all'])
        t('bez powtórzeń',len(r['all'])==len(set(r['all'])))
        await pg.evaluate("()=>{voiceHelp()}");await pg.wait_for_timeout(500)
        h=await pg.evaluate("()=>[...document.querySelectorAll('#dlgP .vht')].map(x=>x.textContent)")
        t('okno pomocy – tytuł „Statystyki i dzień” na końcu',h[-1:]==['Statystyki i dzień'],h)
        await pg.evaluate("()=>$('dlgOk').click()")
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
