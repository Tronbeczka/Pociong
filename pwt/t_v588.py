# Wersja 588: wyjaśnienie żółtego napisu („Co oznacza to ostrzeżenie?”) – przycisk „Sprawdź telefon przed jazdą” między wyjaśnieniem a szczegółami;
# dotknięcie zamyka okno i otwiera listę z 587; tekst wyjaśnienia i szczegóły – jak dotąd.
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v588.html');VER=os.environ.get('VER','wersja 588')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1500)
        tx=await pg.evaluate("()=>{infoRefresh();return $('info').textContent}")
        t('napis u góry jest ostrzeżeniem (kontrola: brak rozkładu)','brak danych o pociągach' in tx and await pg.evaluate("()=>$('info').classList.contains('warn')"),tx)
        await pg.evaluate("()=>{infoExplain()}");await pg.wait_for_timeout(400)
        r=await pg.evaluate("""()=>{const P=$('dlgP'),b=P.querySelector('button.chkLink'),nodes=[...P.childNodes].map(n=>n.nodeType===3?'T:'+n.textContent.slice(0,40):'B:'+n.textContent);
          const rb=b&&b.getBoundingClientRect();return {open:$('dlg').classList.contains('open'),tx:P.textContent,nodes,btn:!!b&&rb.height>30&&rb.width>200}}""")
        t('okno wyjaśnienia: wyjaśnienie, przycisk „Sprawdź telefon przed jazdą”, szczegóły',r['open'] and r['btn'] and len(r['nodes'])==3 and r['nodes'][0].startswith('T:Rozkład jazdy pociągów nie jest jeszcze') and r['nodes'][1]=='B:Sprawdź telefon przed jazdą' and r['nodes'][2].startswith('T:Szczegóły:'),r['nodes'])
        t('tekst jak dotąd: wyjaśnienie na początku, przypomnienie o znakach i szczegóły w środku',r['tx'].startswith('Rozkład jazdy pociągów nie jest jeszcze wczytany') and 'Na przejeździe zawsze patrz na znaki' in r['tx'] and 'Rozkład jazdy: ' in r['tx'],r['tx'][:200])
        await pg.screenshot(path=f'/tmp/shots/t588_dlg_{VER.split()[-1]}.png')
        if not r['btn']:   # (poprzednia wersja – bez przycisku)
            await b.close();t.end();return
        await pg.evaluate("()=>$('dlgP').querySelector('button.chkLink').click()");await pg.wait_for_timeout(900)
        r=await pg.evaluate("()=>({dlg:$('dlg').classList.contains('open'),h:getComputedStyle($('histbox')).display!=='none'?($('histbox').querySelector('h3')||{}).textContent:''})")
        t('dotknięcie: okno zamknięte, otwarta lista „Sprawdź telefon przed jazdą”',not r['dlg'] and r['h']=='Sprawdź telefon przed jazdą',r)
        await pg.evaluate("()=>{[...$('histbox').querySelectorAll('button')].pop().click()}")
        # „Spróbuj ponownie” – jak dotąd
        await pg.evaluate("()=>{window.__rt=0;const o=liveRetry;liveRetry=function(){window.__rt++;return o.apply(this,arguments)};infoExplain()}");await pg.wait_for_timeout(400)
        await pg.evaluate("()=>$('dlgOk').click()");await pg.wait_for_timeout(300)
        t('„Spróbuj ponownie” – jak dotąd ponawia pobieranie danych',await pg.evaluate("()=>window.__rt")==1)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
