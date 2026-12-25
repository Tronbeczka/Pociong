# Wersja 557: brak zgody na lokalizację – planer: podpowiedź „Start: wpisz adres (brak GPS)”, komunikat z „Jak włączyć lokalizację?” (okno
# z instrukcją), baner „w planerze (pole „Start”)”, gpsNow: „brak zgody…”; po udzieleniu zgody GPS włącza się sam (bez odświeżania),
# komunikat znika, podpowiedź wraca do „Twoja lokalizacja (GPS)”
import asyncio,sys,os,json,time
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v557.html');VER=os.environ.get('VER','wersja 557')
async def main():
    t=T();H.APP=APP
    async with async_playwright() as p:
        br=await p.chromium.launch()
        ctx=await br.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,service_workers='block',locale='pl-PL',timezone_id='Europe/Warsaw')
        await ctx.route('**/*',H.handler)
        await ctx.add_init_script("(()=>{try{for(const [k,v] of Object.entries({intro1:'1',seenVer:'9999',xhint:'true',hintSL:'1',wxMap:'false'}))if(localStorage.getItem(k)==null)localStorage.setItem(k,v)}catch(e){}})()")
        pg=await ctx.new_page();L=[];pg.on('pageerror',lambda e:L.append(str(e)[:200]))
        await pg.goto(H.ORIGIN)
        for i in range(40):
            if await pg.evaluate("()=>!!window.gpsErr&&$('pick').style.display!=='none'"):break
            await pg.wait_for_timeout(250)
        await pg.wait_for_timeout(400)
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        r=await pg.evaluate("()=>({err:window.gpsErr,pick:$('pick').style.display,ph:$('from').placeholder,ri:$('rinfo').textContent,k:$('rinfo').dataset.k,how:!!$('rinfo').querySelector('button.gpsHow'),sub:$('sub').textContent})")
        t('brak zgody: planer otwarty, w polu startu „Start: wpisz adres (brak GPS)”',r['err'] is True and r['pick']!='none' and r['ph'] in ('Start: wpisz adres (brak GPS)','Start: wpisz adres'),r)
        t('… komunikat w planerze: „Brak dostępu do lokalizacji – wpisz start ręcznie. Jak włączyć lokalizację?” (jako błąd)',r['ri']=='Brak dostępu do lokalizacji – wpisz start ręcznie. Jak włączyć lokalizację?' and r['how'] and r['k']=='err',r)
        t('baner: „Możesz wpisać start ręcznie w planerze (pole „Start”).” (bez „pole A”)',r['sub'].endswith('Możesz wpisać start ręcznie w planerze (pole „Start”).') and 'pole A' not in r['sub'],r['sub'][-90:])
        rr=await pg.evaluate("()=>{const sp=$('rinfo').firstChild;sp.__m=1;gpsPlanNote({code:1});const same=$('rinfo').firstChild.__m===1;gpsPlanNote({code:2});const t2=$('rinfo').textContent;gpsPlanNote({code:1});return {same,t2,t3:$('rinfo').textContent}}")
        t('powtórny błąd GPS (co 20 s) – komunikat bez ponownego wstawiania (czytnik ekranu nie powtarza); inna przyczyna – nowy tekst',rr['same'] and rr['t2']=='Brak sygnału GPS – wpisz start ręcznie albo poczekaj na sygnał. Jak włączyć lokalizację?' and rr['t3']==r['ri'],rr)
        await pg.click('#rinfo button.gpsHow');await pg.wait_for_timeout(400)
        d=await pg.evaluate("()=>({open:$('dlg').classList.contains('open'),t:$('dlgT').textContent,p:$('dlgP').textContent,no:getComputedStyle($('dlgNo')).display,z:+getComputedStyle($('dlg')).zIndex>+getComputedStyle($('pick')).zIndex||getComputedStyle($('pick')).zIndex==='auto'})")
        t('„Jak włączyć lokalizację?” – okno z instrukcją (jak na banerze), jeden przycisk, nad planerem',d['open'] and d['t']=='Jak włączyć lokalizację' and d['p'].startswith('Brak zgody na lokalizację. Dotknij ikony obok adresu strony') and d['no']=='none' and d['z'],d)
        await pg.screenshot(path='/tmp/shots/t557_dlg.png')
        await pg.evaluate("()=>$('dlgOk').click()");await pg.wait_for_timeout(300)
        await pg.screenshot(path='/tmp/shots/t557_planer.png')
        g=await pg.evaluate("()=>gpsNow().then(()=>'ok',e=>e.message)")
        t('„Jedź” bez startu: „brak zgody na lokalizację – wpisz start ręcznie albo zezwól…” (dotąd „brak sygnału GPS”)',g=='brak zgody na lokalizację – wpisz start ręcznie albo zezwól na lokalizację w przeglądarce',g)
        # wybór celu czyści komunikat; start ręcznie – trasa działa bez GPS
        await pg.evaluate("(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'from');$('sug').firstChild.click()}",['Rynek',51.1100,17.0320])
        await pg.evaluate("(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}",['Kąty Wrocławskie',51.03,16.77])
        ok=False
        for _ in range(60):
            if await pg.evaluate("()=>!!route&&!!window.planPend"):ok=True;break
            await pg.wait_for_timeout(250)
        t('start wpisany ręcznie: trasa wyznaczona bez GPS',ok,await pg.evaluate("()=>$('rinfo').textContent"))
        # zgoda udzielona w ustawieniach – GPS sam
        await ctx.set_geolocation({'latitude':51.1079,'longitude':17.0385,'accuracy':5})
        await ctx.grant_permissions(['geolocation'],origin='https://tronbeczka.github.io')
        got=False
        for i in range(40):
            if await pg.evaluate("()=>!window.gpsErr&&!!last"):got=True;break
            await pg.wait_for_timeout(250)
        r2=await pg.evaluate("()=>({err:window.gpsErr,last:!!last,ph:$('from').placeholder,how:!!$('rinfo').querySelector('.gpsHow')})")
        t('zgoda udzielona: GPS włącza się sam (bez odświeżania strony)',got,r2)
        await pg.evaluate("()=>{$('fromGps').click()}");await pg.wait_for_timeout(300)
        r3=await pg.evaluate("()=>({ph:$('from').placeholder,how:!!$('rinfo').querySelector('.gpsHow')})")
        t('… podpowiedź znów „Start: Twoja lokalizacja (GPS)”, bez komunikatu o braku dostępu',r3['ph'] in ('Start: Twoja lokalizacja (GPS)','Start: Twoja lokalizacja') and not r3['how'],r3)
        t('bez błędów strony',not L,L[:3])
        await br.close()
    t.end()
asyncio.run(main())
