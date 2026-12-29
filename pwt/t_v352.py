# Wersja 352: „W pobliżu” / „Po drodze” – liczba miejsc jako znaczek (osobny element, inne tło niż przycisk), w wybranej kategorii w kolorze akcentu;
# treść przycisku dla czytnika bez zmian („Parkingi 2”), liczba zgadza się z listą
import asyncio,sys,os,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v352.html');VER=os.environ.get('VER','wersja 352')
CH="""()=>[...$('srchAlong').querySelectorAll('.ch button')].map(x=>{const n=x.querySelector('.n');const cs=n&&getComputedStyle(n),bs=getComputedStyle(x);
  return {k:x.dataset.k,txt:x.textContent,n:n&&n.textContent,nbg:cs&&cs.backgroundColor,bbg:bs.backgroundColor,h:n&&Math.round(n.getBoundingClientRect().height),on:x.classList.contains('on'),ncol:cs&&cs.color}})"""
async def main():
    t=T()
    async with async_playwright() as p:
        for night in (False,True):
            b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false'})
            if not night:t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
            await pg.evaluate("()=>{$('srchfab').click()}")
            for _ in range(40):
                n=await pg.evaluate("()=>$('srchAlong').querySelectorAll('.ch button').length")
                if n:break
                await pg.wait_for_timeout(500)
            c=await pg.evaluate(CH)
            nm='noc' if night else 'dzień'
            t(f'{nm}: przyciski kategorii – liczba w osobnym znaczku, treść „Nazwa N”',len(c)>=1 and all(x['n'] and re.match(r'^(Stacje paliw|Ładowarki|Parkingi|Apteki) \d+$',x['txt']) and x['txt'].endswith(' '+x['n']) for x in c),c)
            t(f'{nm}: znaczek odróżnia się od przycisku (inne tło), wysokość ok. 21 px',all(x['nbg']!=x['bbg'] and 19<=x['h']<=24 for x in c),c)
            await pg.evaluate("()=>$('srchAlong').querySelector('.ch button').click()");await pg.wait_for_timeout(200)
            c2=await pg.evaluate(CH);rows=await pg.evaluate("()=>$('srchAlong').querySelectorAll('.ls>div').length")
            sel=[x for x in c2 if x['on']]
            t(f'{nm}: wybrana kategoria – znaczek w kolorze akcentu z białą liczbą, liczba = długość listy',len(sel)==1 and sel[0]['ncol']=='rgb(255, 255, 255)' and sel[0]['nbg']!=c[0]['nbg'] and int(sel[0]['n'])==rows,(sel,rows))
            err=[l for l in logs if 'pageerror' in l]
            t(f'{nm}: bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
