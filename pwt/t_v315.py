# Wersja 315: mikrofon – komunikaty po polsku zamiast kodów przeglądarki („no-speech”, „network”…), przerwane słuchanie bez komunikatu,
# (wersja 323) pisownia z rozpoznawania mowy na ekranie – sprawdzane bez względu na wielkość liter
# niezrozumiane polecenie – na ekranie to, co usłyszała aplikacja (głos bez zmian)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v315.html');VER=os.environ.get('VER','wersja 315')
FAKE="window.webkitSpeechRecognition=window.SpeechRecognition=class{constructor(){window.__rec=this}start(){window.__recN=(window.__recN||0)+1}stop(){if(this.onend)this.onend()}};"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        await pg.context.add_init_script(FAKE)
        await pg.reload(wait_until='load')
        await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
        await pg.wait_for_timeout(800)
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        t('przycisk mikrofonu widoczny (rozpoznawanie mowy dostępne)',await pg.evaluate("()=>$('mic').style.display==='block'"))
        async def run(ev):
            await pg.evaluate("()=>{window.__sp=[];$('mic').click()}")
            s0=await pg.evaluate("()=>$('micTo').textContent")
            await pg.evaluate("(e)=>{const r=window.__rec;if(e.error)r.onerror(e);else r.onresult(e);r.onend()}",ev)
            await pg.wait_for_timeout(300)
            return s0,await pg.evaluate("()=>({t:$('micTo').textContent,v:$('micTo').style.display,on:$('mic').classList.contains('on'),sp:window.__sp.slice()})")
        s0,r=await run({'error':'no-speech'})
        t('„Słucham…” po dotknięciu mikrofonu',s0=='Słucham…',s0)
        t('no-speech: „Nie słychać polecenia. Dotknij mikrofonu i powiedz je jeszcze raz.” (dotąd „Błąd mikrofonu: no-speech”)',r['t']=='Nie słychać polecenia. Dotknij mikrofonu i powiedz je jeszcze raz.' and r['v']=='block' and not r['on'],r)
        s0,r=await run({'error':'network'})
        t('network: „Rozpoznawanie mowy wymaga internetu.”',r['t']=='Rozpoznawanie mowy wymaga internetu.',r)
        s0,r=await run({'error':'not-allowed'})
        t('not-allowed: „Brak zgody na mikrofon. Zezwól na mikrofon w ustawieniach przeglądarki.”',r['t']=='Brak zgody na mikrofon. Zezwól na mikrofon w ustawieniach przeglądarki.',r)
        s0,r=await run({'error':'audio-capture'})
        t('audio-capture: „Mikrofon jest niedostępny – może używa go inna aplikacja.”',r['t']=='Mikrofon jest niedostępny – może używa go inna aplikacja.',r)
        s0,r=await run({'error':'aborted'})
        t('aborted (drugie dotknięcie): bez komunikatu',r['v']=='none',r)
        s0,r=await run({'error':'xyz'})
        t('inny kod: „Nie udało się rozpoznać mowy (xyz). Spróbuj jeszcze raz.”',r['t']=='Nie udało się rozpoznać mowy (xyz). Spróbuj jeszcze raz.',r)
        s0,r=await run({'results':[[{'transcript':'Zrób mi kawę'}]]})
        t('niezrozumiane: na ekranie „Nie rozumiem „zrób mi kawę”…”, głos bez zmian',r['t'] in ('Nie rozumiem „zrób mi kawę”. Powiedz na przykład „gdzie jestem” albo „pomoc”.','Nie rozumiem „Zrób mi kawę”. Powiedz na przykład „gdzie jestem” albo „pomoc”.') and r['sp']==['Nie rozumiem. Powiedz na przykład „gdzie jestem” albo „pomoc”.'],r)
        s0,r=await run({'results':[[{'transcript':'Pomoc'}]]})
        t('zrozumiane polecenie działa jak dotąd („pomoc”)',r['sp']==['Na przykład: jedź do domu, co przed nami, gdzie jestem albo zgłoś korek. Pełna lista jest na ekranie.'] and await pg.evaluate("()=>$('dlg').classList.contains('open')"),r)
        await pg.evaluate("()=>{if($('dlg').classList.contains('open'))$('dlgOk').click()}")
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
