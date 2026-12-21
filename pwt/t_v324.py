# Wersja 324: mikrofon – start słuchania odrzucony przez przeglądarkę: „Nie udało się włączyć mikrofonu. Spróbuj jeszcze raz.” (dotąd „Słucham…” bez słuchania);
# błąd przy tworzeniu rozpoznawania mowy – komunikat zamiast błędu strony
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v324.html');VER=os.environ.get('VER','wersja 324')
FAKE="window.webkitSpeechRecognition=window.SpeechRecognition=class{constructor(){if(window.__ctorThrow)throw new Error('x');window.__rec=this}start(){if(window.__startThrow)throw new Error('InvalidStateError');window.__recN=(window.__recN||0)+1}stop(){if(this.onend)this.onend()}};"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        await pg.context.add_init_script(FAKE)
        await pg.reload(wait_until='load')
        await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
        await pg.wait_for_timeout(800)
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        r=await pg.evaluate("()=>{window.__startThrow=true;$('mic').click();return {t:$('micTo').textContent,on:$('mic').classList.contains('on')}}")
        t('start odrzucony: „Nie udało się włączyć mikrofonu. Spróbuj jeszcze raz.”, przycisk nie świeci',r['t']=='Nie udało się włączyć mikrofonu. Spróbuj jeszcze raz.' and not r['on'],r)
        r=await pg.evaluate("()=>{window.__startThrow=false;window.__ctorThrow=true;let err=null;try{$('mic').click()}catch(e){err=String(e)}return {t:$('micTo').textContent,err,on:$('mic').classList.contains('on')}}")
        t('błąd tworzenia rozpoznawania: „Rozpoznawanie mowy jest niedostępne w tej przeglądarce.”, bez błędu',r['t']=='Rozpoznawanie mowy jest niedostępne w tej przeglądarce.' and r['err'] is None and not r['on'],r)
        r=await pg.evaluate("()=>{window.__ctorThrow=false;$('mic').click();return {t:$('micTo').textContent,on:$('mic').classList.contains('on')}}")
        t('potem zwykłe słuchanie: „Słucham…”',r['t']=='Słucham…' and r['on'],r)
        await pg.evaluate("()=>{window.__rec.onend()}")
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
