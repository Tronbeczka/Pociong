# Wersja 359: propozycja „Dodaj aplikację do ekranu głównego” – raz, przy trzecim uruchomieniu, gdy przeglądarka pozwala zainstalować, auto stoi,
# nie ma trasy i ekran jest wolny; „Dodaj” otwiera okno instalacji; przy kolejnych uruchomieniach już nie
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v359.html');VER=os.environ.get('VER','wersja 359')
BIP="""()=>{const e=new Event('beforeinstallprompt',{cancelable:true});e.prompt=()=>{window.__pr=(window.__pr||0)+1;return Promise.resolve()};e.userChoice=Promise.resolve({outcome:'dismissed'});dispatchEvent(e)}"""
TO="()=>({vis:getComputedStyle($('evToast')).display!=='none',t1:$('evT1').textContent,b:[...$('evB').children].map(x=>x.textContent),ask:localStorage.getItem('pwaAsk'),runs:localStorage.getItem('runs')})"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await pg.evaluate(BIP)
        r=await pg.evaluate("()=>({ok:pwaAskTry(),runs:localStorage.getItem('runs')})");q=await pg.evaluate(TO)
        t('pierwsze uruchomienie – bez propozycji',not q['vis'] or 'ekranu głównego' not in q['t1'],(r,q))
        for _ in range(2):
            await pg.reload();await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await pg.evaluate(BIP)
        # w czasie jazdy – później
        await fix(pg,51.1079,17.0385,30,15);r=await pg.evaluate("()=>pwaAskTry()");q=await pg.evaluate(TO)
        t('trzecie uruchomienie, auto jedzie – jeszcze nie (próba później)',r is False and 'ekranu głównego' not in q['t1'] and q['runs']=='3',(r,q))
        await fix(pg,51.1079,17.0385,30,0);await pg.evaluate("()=>{$('evToast').style.display='none'}")
        r=await pg.evaluate("()=>pwaAskTry()");await pg.wait_for_timeout(200);q=await pg.evaluate(TO)
        t('trzecie uruchomienie, auto stoi – „Dodaj aplikację do ekranu głównego” z „Dodaj” i „Nie teraz”',r is True and q['vis'] and q['t1']=='Dodaj aplikację do ekranu głównego' and q['b']==['Dodaj','Nie teraz'] and q['ask'],(r,q))
        ic=await pg.evaluate("()=>$('evIc').innerHTML.includes('M12 4v11')")
        t('ikona pobierania (nie emoji)',ic)
        await pg.click('#evB button');await pg.wait_for_timeout(400)
        t('„Dodaj” – okno instalacji przeglądarki',await pg.evaluate("()=>window.__pr===1"))
        await pg.reload();await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
        await pg.evaluate(BIP);await pg.evaluate("()=>{$('evToast').style.display='none'}")
        r=await pg.evaluate("()=>pwaAskTry()");q=await pg.evaluate(TO)
        t('kolejne uruchomienie – już nie proponuje',r is True and not q['vis'],(r,q))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
