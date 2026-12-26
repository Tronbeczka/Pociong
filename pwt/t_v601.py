# Wersja 601: jednorazowa propozycja „Sprawdź telefon przed jazdą” – przy drugim uruchomieniu, gdy auto stoi i ekran jest wolny: komunikat
# z „Sprawdź” (otwiera listę) i „Nie teraz”, potem już nie; pierwsze uruchomienie – bez; w czasie jazdy (trasa) – później; w testach bez flagi –
# bez; stan propozycji poza kopią danych.
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v601.html');VER=os.environ.get('VER','wersja 601')
SPY="()=>{window.__ts=[];const o=evToast;evToast=function(a,b,c){if(/Sprawdź telefon/.test(a))window.__ts.push([a,b,(c||[]).map(x=>x[0])]);return o.apply(this,arguments)}}"
async def main():
    t=T()
    async with async_playwright() as p:
        # pierwsze uruchomienie (runs → 1)
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=400)
        await pg.evaluate(SPY)
        r=await pg.evaluate("()=>{window.__chkAskTest=true;return {ret:window.chkAskTry?window.chkAskTry():null,runs:localStorage.getItem('runs'),ts:window.__ts.length}}")
        t('pierwsze uruchomienie: bez propozycji (koniec prób)',r['ret'] is True and r['runs']=='1' and r['ts']==0,r)
        await b.close()
        # drugie uruchomienie (runs → 2)
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1','runs':'1'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=400)
        await pg.evaluate(SPY)
        r=await pg.evaluate("()=>({ret:(window.chkAskTry?window.chkAskTry():null),ts:window.__ts.length})")
        t('drugie uruchomienie, testy bez flagi – bez propozycji',r['ret'] is True and r['ts']==0,r)
        # w czasie jazdy (trasa) – później
        await plan(pg,51.0300,16.7700)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        r=await pg.evaluate("()=>{window.__chkAskTest=true;return {ret:(window.chkAskTry?window.chkAskTry():null),ts:window.__ts.length,ask:LSget('chkAsk',0)}}")
        t('z trasą (jazda) – jeszcze nie (spróbuje później)',r['ret'] is False and r['ts']==0 and not r['ask'],r)
        await pg.evaluate("()=>{clearRoute()}");await pg.wait_for_timeout(500)
        r=await pg.evaluate("()=>{$('evToast').style.display='none';return {ret:(window.chkAskTry?window.chkAskTry():null),ts:window.__ts.slice(),ask:!!LSget('chkAsk',0)}}")
        t('auto stoi, ekran wolny: komunikat „✅ Sprawdź telefon przed jazdą” z „Sprawdź” i „Nie teraz”',r['ret'] is True and len(r['ts'])==1 and r['ts'][0][0]=='✅ Sprawdź telefon przed jazdą' and r['ts'][0][2]==['Sprawdź','Nie teraz'] and r['ask'],r)
        await pg.wait_for_timeout(400)
        await pg.evaluate("()=>{const b=[...$('evB').querySelectorAll('button')].find(x=>x.textContent.trim()==='Sprawdź');if(b)b.click()}");await pg.wait_for_timeout(700)
        h=await pg.evaluate("()=>getComputedStyle($('histbox')).display!=='none'?($('histbox').querySelector('h3')||{}).textContent:''")
        t('„Sprawdź” – otwiera listę „Sprawdź telefon przed jazdą”',h=='Sprawdź telefon przed jazdą',h)
        await pg.evaluate("()=>{$('histbox').style.display='none'}")
        r=await pg.evaluate("()=>({ret:(window.chkAskTry?window.chkAskTry():null),ts:window.__ts.length})")
        t('potem już bez propozycji',r['ret'] is True and r['ts']==1,r)
        nox=await pg.evaluate("()=>{const sc=String(document.documentElement.innerHTML);return /pwaAsk\\|chkAsk/.test(sc)}")
        t('stan propozycji (chkAsk) poza kopią danych',nox)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
