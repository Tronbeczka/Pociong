# Wersja 339: komunikaty z podpowiedzią – „Brak pozycji GPS”, „Najpierw wyznacz trasę”, „Nie zapisano jeszcze miejsca parkowania”;
# „jak szybko jadę” przy starym odczycie GPS
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v339.html');VER=os.environ.get('VER','wersja 339')
TOAST="()=>$('evToast').style.display==='block'?[$('evT1').textContent,$('evT2').textContent]:null"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.wait_for_timeout(600)
        await pg.evaluate("()=>{$('evToast').style.display='none';$('share').onclick()}");q=await pg.evaluate(TOAST)
        t('udostępnianie bez trasy: „Najpierw wyznacz trasę” z podpowiedzią',q==['Najpierw wyznacz trasę','Dotknij przycisku „Wyznacz trasę” na mapie i wybierz cel.'],q)
        await pg.evaluate("()=>{localStorage.removeItem('park');$('evToast').style.display='none';$('parkShow').onclick()}");q=await pg.evaluate(TOAST)
        t('„Pokaż zaparkowane auto” bez zapisu: podpowiedź „zapamiętaj parking”',q==['Nie zapisano jeszcze miejsca parkowania','Po zaparkowaniu dotknij „Zapamiętaj miejsce parkowania” albo powiedz „zapamiętaj parking”.'],q)
        await pg.evaluate("()=>{window.__l=last;last=null;$('evToast').style.display='none';$('report').onclick()}");q=await pg.evaluate(TOAST)
        await pg.evaluate("()=>{last=window.__l}")
        t('zgłoszenie błędu mapy bez GPS: „Brak pozycji GPS” z podpowiedzią',q==['Brak pozycji GPS','Włącz lokalizację w telefonie i poczekaj chwilę na sygnał.'],q)
        r=await pg.evaluate("()=>{const o=gpsOk;gpsOk=Object.assign({},o||{lat:last.lat,lon:last.lon,speed:10,h:0},{t:Date.now()-60000});window.__sp=[];const s0=speak;speak=function(x){window.__sp.push(x);return s0.apply(this,arguments)};try{window.voiceCmd('jak szybko jadę')}finally{gpsOk=o;speak=s0}return window.__sp.slice()}")
        t('„jak szybko jadę” przy odczycie sprzed minuty: „Nie mam aktualnej pozycji GPS.”',r==['Nie mam aktualnej pozycji GPS.'],r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
