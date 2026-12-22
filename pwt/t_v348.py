# Wersja 348: „Wstecz” (Android) zamyka otwarte okno od wierzchniego zamiast całej aplikacji; bez okien – podpowiedź, drugie „Wstecz” w ciągu 3 s
# zamyka aplikację; przed pierwszym dotknięciem żadnych wpisów w historii
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v348.html');VER=os.environ.get('VER','wersja 348')
ST="""()=>{const sh=id=>getComputedStyle($(id)).display!=='none';return {g:!!(history.state&&history.state.ppBack),set:$('settings').classList.contains('open'),cat:$('settings').dataset.cat||'',
  srch:sh('srchBox'),rep:sh('repSheet'),pick:sh('pick'),hud:sh('hud'),dlg:$('dlg').classList.contains('open'),sl:sh('stepList'),hist:sh('histbox'),
  toast:getComputedStyle($('evToast')).display!=='none'?$('evT1').textContent:'',r:window.__r}}"""
async def back(pg,ms=450):
    await pg.evaluate("()=>{history.back()}");await pg.wait_for_timeout(ms)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await pg.wait_for_timeout(900)
        # przed pierwszym dotknięciem aplikacja nie dodaje wpisu (Chrome pomijałby go przy cofaniu) – w Chromium bez okna strona jest „aktywna” od startu,
        # więc sprawdzamy tylko warunek: bez aktywacji – bez wpisu
        r=await pg.evaluate("()=>{const d=Object.getOwnPropertyDescriptor(Navigator.prototype,'userActivation');Object.defineProperty(navigator,'userActivation',{value:{hasBeenActive:false,isActive:false},configurable:true});"
          "const g0=!!(history.state&&history.state.ppBack);if(g0)history.back();return new Promise(res=>setTimeout(()=>{const g=!!(history.state&&history.state.ppBack);delete navigator.userActivation;res({g0,g,ua:navigator.userActivation&&navigator.userActivation.hasBeenActive})},900))}")
        t('bez aktywacji strony (przed pierwszym dotknięciem) – bez wpisu w historii',not r['g'] and r['ua'] is True,r)
        await pg.wait_for_timeout(600)
        await pg.click('#setfab');await pg.wait_for_timeout(700)
        r=await pg.evaluate(ST)
        t('po dotknięciu (otwarte ustawienia) – wpis w historii',r['set'] and r['g'],r)
        await pg.evaluate("()=>{setCat('snd')}");await pg.wait_for_timeout(300)
        await back(pg)
        r=await pg.evaluate(ST)
        t('„Wstecz” w kategorii ustawień – powrót do listy kategorii, ustawienia otwarte',r['set'] and r['cat']=='' and not r['toast'],r)
        await pg.wait_for_timeout(300);r=await pg.evaluate(ST)
        t('… wpis w historii z powrotem (następne „Wstecz” też zadziała)',r['g'],r)
        await back(pg);r=await pg.evaluate(ST)
        t('drugie „Wstecz” – ustawienia zamknięte, bez podpowiedzi o zamykaniu aplikacji',not r['set'] and not r['toast'].startswith('Naciśnij'),r)
        await pg.click('#srchfab');await pg.wait_for_timeout(500)
        await back(pg);r=await pg.evaluate(ST)
        t('„Wstecz” zamyka wyszukiwarkę',not r['srch'],r)
        await pg.click('#repfab');await pg.wait_for_timeout(500)
        r0=await pg.evaluate(ST)
        await back(pg);r=await pg.evaluate(ST)
        t('„Wstecz” zamyka panel zgłoszeń',r0['rep'] and not r['rep'],[r0,r])
        await pg.evaluate("()=>{window.__r='?';dlg({title:'Test',text:'Czy na pewno?',ok:'Tak',no:'Nie'}).then(v=>window.__r=v)}");await pg.wait_for_timeout(400)
        await back(pg);r=await pg.evaluate(ST)
        t('„Wstecz” w oknie pytania – jak „Nie” (okno zamknięte, wynik false)',not r['dlg'] and r['r'] is False,r)
        await pg.evaluate("()=>{window.__r='?';dlg({title:'Informacja',text:'Tekst',ok:'OK',no:false}).then(v=>window.__r=v)}");await pg.wait_for_timeout(400)
        await back(pg);r=await pg.evaluate(ST)
        t('„Wstecz” w oknie informacji (bez „Anuluj”) – jak „OK”',not r['dlg'] and r['r'] is True,r)
        await pg.evaluate("()=>{showPlanner();openSettings()}");await pg.wait_for_timeout(500)
        await back(pg);r=await pg.evaluate(ST)
        t('ustawienia nad planowaniem trasy: „Wstecz” zamyka najpierw ustawienia',not r['set'] and r['pick'],r)
        await pg.wait_for_timeout(300);await back(pg);r=await pg.evaluate(ST)
        t('… a następne – planowanie trasy',not r['pick'],r)
        await pg.evaluate("()=>{$('hudBtn').onclick()}");await pg.wait_for_timeout(500)
        await back(pg);r=await pg.evaluate(ST)
        t('„Wstecz” zamyka tryb HUD',not r['hud'],r)
        await pg.evaluate("()=>{$('hist').onclick()}");await pg.wait_for_timeout(400)
        await back(pg);r=await pg.evaluate(ST)
        t('„Wstecz” zamyka historię przejazdów',not r['hist'],r)
        # trasa i lista „Przed nami”
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{stepListOpen()}");await pg.wait_for_timeout(500)
        await back(pg);r=await pg.evaluate(ST)
        t('„Wstecz” zamyka listę „Przed nami”, trasa zostaje',not r['sl'] and await pg.evaluate("()=>!!route&&!!nav"),r)
        # bez otwartych okien: podpowiedź, aplikacja zostaje; po 3 s znów chroniona
        await pg.wait_for_timeout(400);await back(pg,600);r=await pg.evaluate(ST)
        t('bez otwartych okien: „Naciśnij Wstecz jeszcze raz, aby zamknąć aplikację” (w czasie jazdy – o ostrzeżeniach), aplikacja działa',
          r['toast'].startswith('Naciśnij Wstecz jeszcze raz') and await pg.evaluate("()=>$('evT2').textContent.includes('Ostrzeżenia')&&!!route"),r)
        await pg.wait_for_timeout(3300);r=await pg.evaluate(ST)
        t('po 3 s „Wstecz” znów najpierw pyta (wpis w historii z powrotem)',r['g'],r)
        u0=pg.url
        await back(pg,600)
        try:await pg.evaluate("()=>{history.back()}")
        except Exception as e:pass
        await pg.wait_for_timeout(1500)
        t('dwa razy „Wstecz” – aplikacja zamknięta (przeglądarka wraca na poprzednią stronę)',pg.url!=u0,pg.url)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
