# Wersja 602: „Sprawdź telefon przed jazdą” – „Internet”: połączenie zgłoszone, ale nic się nie pobiera (mapa + dane o pociągach albo przejazdach)
# – ostrzeżenie z radą (zasięg, dane komórkowe dla przeglądarki); sama mapa albo same pociągi – „Jest połączenie.”; brak sieci – jak dotąd.
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v602.html');VER=os.environ.get('VER','wersja 602')
NET="()=>new Promise(r=>{chkPhone().then(()=>setTimeout(()=>{const d=$('histbox').querySelector('.it.chk[data-k=\"net\"]');const o=d?{st:d.classList[2],tx:d.querySelector('small').textContent}:null;$('histbox').style.display='none';r(o)},300))})"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        r=await pg.evaluate("()=>{window.__s={v:vecErr,l:LV.fails,t:ttFails,x:xErr};vecErr='';LV.fails=0;ttFails=0;xErr=0;return ("+NET+")()}")
        t('wszystko się pobiera: „Jest połączenie.” (✓)',bool(r) and r['st']=='ok' and r['tx']=='Jest połączenie.',r)
        r=await pg.evaluate("()=>{vecErr='błąd mapy: Failed to fetch';LV.fails=3;return ("+NET+")()}")
        t('połączenie zgłoszone, a mapa i opóźnienia się nie pobierają: ostrzeżenie z radą (dane komórkowe dla przeglądarki)',bool(r) and r['st']=='warn' and r['tx'].startswith('Telefon zgłasza połączenie, ale dane się nie pobierają') and 'danych mobilnych' in r['tx'],r)
        r=await pg.evaluate("()=>{LV.fails=0;ttFails=2;return ("+NET+")()}")
        t('mapa i rozkład się nie pobierają – też ostrzeżenie',bool(r) and r['st']=='warn',r)
        r=await pg.evaluate("()=>{ttFails=0;xErr=Date.now();return ("+NET+")()}")
        t('mapa i przejazdy się nie pobierają – też ostrzeżenie',bool(r) and r['st']=='warn',r)
        r=await pg.evaluate("()=>{xErr=0;return ("+NET+")()}")
        t('sama mapa się nie pobiera (np. awaria serwera mapy) – „Jest połączenie.”',bool(r) and r['st']=='ok',r)
        r=await pg.evaluate("()=>{vecErr='';LV.fails=5;ttFails=5;return ("+NET+")()}")
        t('mapa działa, a pociągi nie – „Jest połączenie.” (problem z serwerem danych, nie z siecią)',bool(r) and r['st']=='ok',r)
        r=await pg.evaluate("()=>{Object.defineProperty(navigator,'onLine',{configurable:true,get:()=>false});const p=("+NET+")();return p}")
        t('brak sieci – jak dotąd „Brak połączenia…” (błąd)',bool(r) and r['st']=='bad' and r['tx'].startswith('Brak połączenia'),r)
        await pg.evaluate("()=>{Object.defineProperty(navigator,'onLine',{configurable:true,get:()=>true});vecErr=window.__s.v;LV.fails=window.__s.l;ttFails=window.__s.t;xErr=window.__s.x}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
