# Wersja 316: „pogoda” – „Teraz 2 stopnie / 1 stopień / 5 stopni / 22 stopnie / -3 stopnie”; „kiedy pociąg” bez rozkładu:
# w trakcie wczytywania „Rozkład jazdy jeszcze się wczytuje.”, a gdy go nie ma – „Rozkład jazdy jest niedostępny – …”
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v316.html');VER=os.environ.get('VER','wersja 316')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        r=await pg.evaluate("()=>{const w0=wxNow,x0=wxTxt,out=[];try{wxTxt='';for(const v of [2,1,5,22,-3,0,12]){window.__sp=[];wxNow={lat:last.lat,lon:last.lon,at:Date.now(),kd:'bez opadów',t:v};window.voiceCmd('jaka jest pogoda');out.push(window.__sp[0])}}finally{wxNow=w0;wxTxt=x0}return out}")
        exp=['Teraz 2 stopnie, bez opadów.','Teraz 1 stopień, bez opadów.','Teraz 5 stopni, bez opadów.','Teraz 22 stopnie, bez opadów.','Teraz -3 stopnie, bez opadów.','Teraz 0 stopni, bez opadów.','Teraz 12 stopni, bez opadów.']
        t('pogoda: 2 stopnie, 1 stopień, 5 stopni, 22 stopnie, -3 stopnie, 0 stopni, 12 stopni',r==exp,r)
        r=await pg.evaluate("()=>{const o=nearestX,b0=ttBusy,g0=gtfs,out=[];try{nearestX=()=>({id:'x1',lat:last.lat+.005,lon:last.lon,d:800});gtfs=null;for(const b of [false,true]){ttBusy=b;window.__sp=[];window.voiceCmd('kiedy najbliższy pociąg');out.push(window.__sp[0])}}finally{nearestX=o;ttBusy=b0;gtfs=g0}return out}")
        t('bez rozkładu: „Rozkład jazdy jest niedostępny – …” (dotąd „jeszcze się wczytuje”), w trakcie wczytywania – „jeszcze się wczytuje.”',r==['Rozkład jazdy jest niedostępny – nie wiem, kiedy przejedzie pociąg. Na przejeździe patrz na sygnalizację i rogatki.','Rozkład jazdy jeszcze się wczytuje.'],r)
        await pg.evaluate("()=>{localStorage.setItem('park',JSON.stringify({lat:last.lat+.002,lon:last.lon,t:Date.now()}))}")
        for ph in ('gdzie jest zaparkowany samochód','moje auto'):
            r=await pg.evaluate("(x)=>{window.__sp=[];window.voiceCmd(x);return {sp:window.__sp.slice(),b:!!window.browse,t:(window.browseIt||{}).title}}",ph)
            t('„'+ph+'”: zaparkowane auto (dotąd wyśrodkowanie mapy / „Nie rozumiem”)',r['sp']==['Pokazuję zaparkowane auto'] and r['b'] and r['t']=='Zaparkowane auto',r)
            await pg.evaluate("()=>$('brwBack').click()");await pg.wait_for_timeout(600)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
