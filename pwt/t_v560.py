# Wersja 560: Osiągnięcia – karta „Wyzwania dnia” wyśrodkowana jak pozostałe karty (szeroki ekran: telefon poziomo, tablet); w pionie bez zmian szerokości
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v560.html');VER=os.environ.get('VER','wersja 560')
G="()=>{const r=e=>{const b=e.getBoundingClientRect();return [Math.round(b.left),Math.round(b.right)]};return {rank:r($('achRank')),stats:r(document.querySelector('.achStats')),ch:r($('achCh')),list:r(document.querySelector('.achList')||$('achCh')),vw:innerWidth}}"
async def main():
    t=T()
    async with async_playwright() as p:
        for w,h in ((844,390),(1024,768),(390,844)):
            b,pg,logs=await launch(p,w=w,h=h,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true'})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=400)
            if w==844:t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
            await pg.evaluate("()=>{$('achOpen').click()}");await pg.wait_for_timeout(600)
            g=await pg.evaluate(G)
            t(f'{w}×{h}: „Wyzwania dnia” w jednej linii z kartą rangi i statystykami',abs(g['ch'][0]-g['rank'][0])<=1 and abs(g['ch'][1]-g['rank'][1])<=1 and abs(g['stats'][0]-g['rank'][0])<=1,g)
            if w==844:await pg.screenshot(path='/tmp/shots/t560.png')
            err=[l for l in logs if 'pageerror' in l]
            t(f'{w}×{h}: bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
