# Wersja 318: „wyłącz tryb nocny” – tryb dzienny (dotąd włączało noc), „wyłącz tryb dzienny” – nocny, „tryb ciemny / jasny”;
# „wyłącz głos / dźwięk / komunikaty”, „nie mów” – wyciszenie (dotąd „Nie rozumiem”, a „nie mów” włączało komunikaty)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v318.html');VER=os.environ.get('VER','wersja 318')
async def say(pg,txt,wait=400):
    await pg.evaluate("()=>{window.__sp=[]}")
    await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(wait)
    return await pg.evaluate("()=>({sp:window.__sp.slice(),n:!!night,m:voiceMuted})")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        r=await say(pg,'tryb nocny');t('„tryb nocny”: noc',r['n'] and r['sp']==['Tryb nocny'],r)
        r=await say(pg,'wyłącz tryb nocny');t('„wyłącz tryb nocny”: dzień (dotąd noc)',not r['n'] and r['sp']==['Tryb dzienny'],r)
        r=await say(pg,'wyłącz tryb dzienny');t('„wyłącz tryb dzienny”: noc',r['n'] and r['sp']==['Tryb nocny'],r)
        r=await say(pg,'tryb jasny');t('„tryb jasny”: dzień',not r['n'] and r['sp']==['Tryb dzienny'],r)
        r=await say(pg,'tryb ciemny');t('„tryb ciemny”: noc',r['n'] and r['sp']==['Tryb nocny'],r)
        r=await say(pg,'wyłącz noc');t('„wyłącz noc”: dzień',not r['n'] and r['sp']==['Tryb dzienny'],r)
        for ph in ('wyłącz głos','wyłącz dźwięk','wyłącz komunikaty','nie mów'):
            await pg.evaluate("()=>setSndMode('all',1)")
            r=await say(pg,ph);t('„'+ph+'”: wyciszenie',r['m'] and r['sp']==['Dobrze, wyciszam wszystkie komunikaty'],r)
        r=await say(pg,'włącz głos');t('„włącz głos”: komunikaty włączone',not r['m'] and r['sp']==['Komunikaty włączone'],r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
