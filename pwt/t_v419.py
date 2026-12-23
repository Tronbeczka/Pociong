# Wersja 419: zapasowa wysokość „vh” obok „dvh” (wyszukiwarka, okienka komunikatów) dla starszych przeglądarek
import asyncio,sys,os,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v419.html');VER=os.environ.get('VER','wersja 419')
async def main():
    t=T()
    code=open(APP).read()
    dv=[m.start() for m in re.finditer(r'max-height:(calc\()?100dvh',code)]
    ok=all(re.search(r'max-height:(calc\()?100vh[^;{}]*;\s*$',code[max(0,i-200):i]) for i in dv)
    t('każde „max-height: …100dvh” poprzedzone wersją z „100vh”',len(dv)>=3 and ok,len(dv))
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.click('#srchfab');await pg.wait_for_timeout(300)
        mh=await pg.evaluate("()=>getComputedStyle($('srchBox')).maxHeight")
        t('nowoczesna przeglądarka – wysokość z „dvh” (844px)',mh=='844px',mh)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
