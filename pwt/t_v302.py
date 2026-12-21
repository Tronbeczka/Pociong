# Wersja 302: „jakie ograniczenie?” / „ile mogę jechać?” – ograniczenie prędkości w tym miejscu głosem
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v302.html');VER=os.environ.get('VER','wersja 302')
async def ask(pg,txt,setup):
    await pg.evaluate("()=>{window.__sp=[]}")
    await pg.evaluate(setup)
    await pg.evaluate("(x)=>window.voiceCmd(x)",txt);await pg.wait_for_timeout(300)
    return await pg.evaluate("()=>window.__sp.slice()")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)};updLimit=()=>{}}")   # ograniczenie ustawiane w teście, nie z mapy
        sp=await ask(pg,'jakie jest ograniczenie prędkości',"()=>{limV=50;limShow=Date.now();limImp=false}")
        t('„jakie jest ograniczenie prędkości” → „Ograniczenie prędkości: 50 kilometrów na godzinę.”',sp==['Ograniczenie prędkości: 50 kilometrów na godzinę.'],sp)
        sp=await ask(pg,'ile mogę jechać',"()=>{limV=90;limShow=Date.now();limImp=true}")
        t('ograniczenie z przepisów: „…: 90 kilometrów na godzinę, ogólne dla tego typu drogi.”',sp==['Ograniczenie prędkości: 90 kilometrów na godzinę, ogólne dla tego typu drogi.'],sp)
        sp=await ask(pg,'jaki limit',"()=>{limV=70;limShow=Date.now()-60000;limImp=false}")
        t('nieaktualne / brak: „Nie znam ograniczenia prędkości w tym miejscu.”',sp==['Nie znam ograniczenia prędkości w tym miejscu.'],sp)
        sp=await ask(pg,'pomoc',"()=>{}")
        r=await pg.evaluate("()=>[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent)")
        t('przykłady poleceń: „Jakie ograniczenie?”',any(x.startswith('„Jakie ograniczenie?”') for x in r),r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
