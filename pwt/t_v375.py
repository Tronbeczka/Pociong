# Wersja 375: „Pokaż przykładowe ostrzeżenie o pociągu” – alarm z napisem „Przykład…”, komunikat „To tylko przykład…”, odliczanie, sam znika; „Widzę” zamyka;
# „test ostrzeżenia” głosem; prawdziwy alarm po przykładzie – bez napisu „Przykład”; przy wyłączonym alarmie – informacja i sam komunikat
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v375.html');VER=os.environ.get('VER','wersja 375')
ST="()=>{const a=$('alarm');return {vis:getComputedStyle(a).display!=='none',demo:a.classList.contains('demo'),badge:getComputedStyle(a,'::before').content,t:$('alT').textContent,sp:(window.__sp||[]).slice(),set:$('settings').classList.contains('open')}}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await pg.evaluate("()=>{openSettings();setCat('snd')}");await pg.wait_for_timeout(300)
        inSnd=await pg.evaluate("()=>{const b=$('atest');return !!b&&!!b.closest('.sc[data-g=\"snd\"]')&&getComputedStyle(b).display!=='none'}")
        t('przycisk „Pokaż przykładowe ostrzeżenie o pociągu” w „Głos i dźwięk”',inSnd)
        await pg.evaluate("()=>{window.__sp=[];$('atest').click()}");await pg.wait_for_timeout(600)
        r=await pg.evaluate(ST)
        t('alarm z napisem „Przykład – tak wygląda ostrzeżenie”, ustawienia zamknięte, komunikat „To tylko przykład…”',r['vis'] and r['demo'] and 'Przykład' in r['badge'] and not r['set'] and any(x.startswith('To tylko przykład') for x in r['sp']),r)
        await pg.wait_for_timeout(2200);r2=await pg.evaluate(ST)
        t('… odliczanie jak przy prawdziwym pociągu',r2['vis'] and r2['t']!=r['t'],(r['t'],r2['t']))
        await pg.wait_for_timeout(7500);r=await pg.evaluate(ST)
        t('… po kilku sekundach alarm sam znika',not r['vis'],r)
        # „Widzę” w trakcie przykładu
        await pg.evaluate("()=>{alarmDemo()}");await pg.wait_for_timeout(800)
        await pg.evaluate("()=>{$('alOk').click()}");await pg.wait_for_timeout(1500);r=await pg.evaluate(ST)
        t('„Widzę” zamyka przykład (i nie wraca)',not r['vis'],r)
        # głosem
        await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{window.__sp=[];window.voiceCmd('test ostrzeżenia')}");await pg.wait_for_timeout(700);r=await pg.evaluate(ST)
        t('„test ostrzeżenia” głosem – przykładowy alarm',r['vis'] and r['demo'],r)
        await pg.evaluate("()=>{$('alOk').click()}");await pg.wait_for_timeout(500)
        # prawdziwy alarm po przykładzie – bez napisu
        await pg.evaluate("()=>{alarm.dis=null;showAlarm(30,300,'x1')}");await pg.wait_for_timeout(300);r=await pg.evaluate(ST)
        t('prawdziwy alarm po przykładzie – bez napisu „Przykład”',r['vis'] and not r['demo'] and 'Przykład' not in r['badge'],r)
        await pg.evaluate("()=>{$('alOk').click()}");await pg.wait_for_timeout(2500)
        # wyłączony alarm pełnoekranowy
        await pg.evaluate("()=>{$('alarmOn').checked=false;window.__sp=[];alarmDemo()}");await pg.wait_for_timeout(600)
        r=await pg.evaluate(ST);q=await pg.evaluate("()=>getComputedStyle($('evToast')).display!=='none'?$('evT1').textContent:''")
        t('alarm pełnoekranowy wyłączony – informacja i sam komunikat głosowy',not r['vis'] and q.startswith('Alarm pełnoekranowy jest wyłączony') and any(x.startswith('To tylko przykład') for x in r['sp']),(r,q))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
