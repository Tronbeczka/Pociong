# Wersja 596: tylko przybliżona lokalizacja (odczyty ±2 km): po 30 s komunikat „📍 Tylko przybliżona lokalizacja” (raz na uruchomienie, z radą
# jak włączyć dokładną lokalizację), wpis w dzienniku jazdy; w „Sprawdź telefon przed jazdą” – ostrzeżenie z tą samą radą. Dokładne odczyty
# przerywają odliczanie; krótko (< 30 s) – bez komunikatu.
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v596.html');VER=os.environ.get('VER','wersja 596')
ROW="()=>new Promise(r=>{chkPhone().then(()=>setTimeout(()=>{const d=$('histbox').querySelector('.it.chk[data-k=\"gps\"]');const o=d?{st:d.classList[2],tx:d.querySelector('small').textContent}:null;$('histbox').style.display='none';r(o)},300))})"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        await pg.evaluate("()=>{window.__ts=[];const o=evToast;evToast=function(a,b){if(/przybliżona/.test(a))window.__ts.push(a+'|'+b);return o.apply(this,arguments)}}")
        # 20 s przybliżonych odczytów, potem dokładny – bez komunikatu
        for i in range(20):
            await fix(pg,51.1079,17.0385,0,0,2000);await pg.wait_for_timeout(1000)
        await fix(pg,51.1079,17.0385,0,0,5)
        t('20 s przybliżonych odczytów i dokładny – bez komunikatu',await pg.evaluate("()=>window.__ts.length")==0)
        r=await pg.evaluate(ROW)
        t('po dokładnym odczycie – w liście „Działa – dokładność ±5 m.”',bool(r) and r['st']=='ok',r)
        # 32 s przybliżonych odczytów – komunikat (raz)
        for i in range(32):
            await fix(pg,51.1079,17.0385,0,0,2000);await pg.wait_for_timeout(1000)
        ts=await pg.evaluate("()=>window.__ts.slice()")
        t('po 30 s przybliżonych odczytów: „📍 Tylko przybliżona lokalizacja” (±2,0 km, rada jak włączyć dokładną lokalizację) – raz',len(ts)==1 and ts[0].startswith('📍 Tylko przybliżona lokalizacja|Telefon podaje pozycję z dokładnością ok. ±2,0 km') and 'Włącz dokładną lokalizację: w ustawieniach telefonu: Lokalizacja' in ts[0],ts)
        bb=await pg.evaluate("()=>BB.e.filter(x=>x.k==='gps').map(x=>x.x)")
        t('wpis w dzienniku jazdy',any('tylko przybliżona lokalizacja ±2000 m' in x for x in bb),bb)
        r=await pg.evaluate(ROW)
        t('„Sprawdź telefon przed jazdą”: „Lokalizacja (GPS)” – przybliżona pozycja i rada (zamiast „pod gołym niebem”)',bool(r) and r['st']=='warn' and r['tx'].startswith('Telefon podaje tylko przybliżoną pozycję (±2,0 km)') and 'Włącz dokładną lokalizację' in r['tx'],r)
        for i in range(3):
            await fix(pg,51.1079,17.0385,0,0,2000);await pg.wait_for_timeout(400)
        t('kolejne przybliżone odczyty – bez powtórnego komunikatu',await pg.evaluate("()=>window.__ts.length")==1)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
