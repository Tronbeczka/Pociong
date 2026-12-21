# Wersja 311: odległości i liczby w komunikatach – „Za kilometr przejazd kolejowy” (dotąd „Za 1,0 kilometra”), „Do celu zostały 2 kilometry”,
# „Na trasie zostały 2 przejazdy kolejowe”, „przez 22 kilometry”, „sprzed 1 doby”, „około 2 kilometrów”
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v311.html');VER=os.environ.get('VER','wersja 311')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        k=await pg.evaluate("()=>[960,1000,1040,1050,1400,2000,2960,12000,12340,22000].map(d=>kmSay(d,100))")
        t('kmSay: kilometr / 1,1 / 1,4 kilometra / 2, 3, 22 kilometry / 12 kilometrów (bez „,0”)',k==['kilometr','kilometr','kilometr','1,1 kilometra','1,4 kilometra','2 kilometry','3 kilometry','12 kilometrów','12,3 kilometra','22 kilometry'],k)
        k=await pg.evaluate("()=>[300,1000,2000,22000,1400].map(d=>kmSay(d,100,1))")
        t('po „około”: 300 metrów, 1 kilometra, 2 / 22 kilometrów, 1,4 kilometra',k==['300 metrów','1 kilometra','2 kilometrów','22 kilometrów','1,4 kilometra'],k)
        k=await pg.evaluate("()=>plSpeech('Najbliżej jest parking za około '+kmSay(2000,100,1)+'.')")
        t('mowa: „za około dwóch kilometrów”',k=='Najbliżej jest parking za około dwóch kilometrów.',k)
        k=await pg.evaluate("()=>[700,1000,1500,22000].map(m=>demKmW(m))")
        t('stromy zjazd: „przez 700 metrów / kilometr / 1,5 kilometra / 22 kilometry”',k==['700 metrów','kilometr','1,5 kilometra','22 kilometry'],k)
        k=await pg.evaluate("()=>{const o=ttStale,ms=ymdMs(wToday())-864e5,d=new Date(ms);ttStale=d.getUTCFullYear()*10000+(d.getUTCMonth()+1)*100+d.getUTCDate();const r=ttStaleNote();ttStale=o;return r}")
        t('rozkład z wczoraj: „rozkład jazdy sprzed 1 doby – …”',k.startswith('rozkład jazdy sprzed 1 doby – '),k)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        k=await pg.evaluate("()=>{window.__sp=[];const o=nearestX;nearestX=()=>({d:2040,lat:last.lat,lon:last.lon,id:'x'});try{window.voiceCmd('najbliższy przejazd')}finally{nearestX=o}return window.__sp.slice()}")
        t('„najbliższy przejazd” 2 km: „Najbliższy przejazd kolejowy za 2 kilometry” (dotąd „2,0 kilometra”)',k==['Najbliższy przejazd kolejowy za 2 kilometry'],k)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(500)
        k=await pg.evaluate("()=>{const a0=route.along,out=[];for(const r of [2000,1000,1500,5000,600]){route.along=route.len-r;out.push(etaText().split(',')[0])}route.along=a0;return out}")
        t('ile do celu: „zostały 2 kilometry”, „został kilometr”, „zostało 1,5 kilometra / 5 kilometrów / 600 metrów”',k==['Do celu zostały 2 kilometry','Do celu został kilometr','Do celu zostało 1','Do celu zostało 5 kilometrów','Do celu zostało 600 metrów'],k)
        k=await pg.evaluate("()=>{window.__sp=[];const o=routeCross,x0=route.xs;routeCross=c=>({off:0,along:(route.along||0)+500});try{for(const n of [2,5,22]){route.xs=Array.from({length:n},(_,i)=>({id:'t'+i}));window.voiceCmd('ile przejazdów')}}finally{routeCross=o;route.xs=x0}return window.__sp.slice()}")
        t('„ile przejazdów”: „zostały 2 przejazdy”, „zostało 5 przejazdów”, „zostały 22 przejazdy”',k==['Na trasie zostały 2 przejazdy kolejowe','Na trasie zostało 5 przejazdów kolejowych','Na trasie zostały 22 przejazdy kolejowe'],k)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
