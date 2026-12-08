# Wersja 214: aplikacja na ekranie głównym – opis aplikacji (manifest), ikony, service worker (bez sieci z pamięci telefonu, z siecią zawsze najnowsza wersja),
# przycisk „Dodaj aplikację do ekranu głównego”. Strona z lokalnego serwera (localhost – jak https), service worker włączony.
# APP=/tmp/app/v214.html PWA=/tmp/pwa/out VER="wersja 214" python3 t_v214.py
import asyncio,sys,os,json,shutil,threading,http.server,functools,io
sys.path.insert(0,'/tmp/pwt')
from h import T,P
from playwright.async_api import async_playwright
from PIL import Image
t=T()
APP=os.environ.get('APP','/tmp/app/v214.html');PWA=os.environ.get('PWA','/tmp/pwa/out');VER=os.environ.get('VER','wersja 214')
SITE='/tmp/pwa/site';ROOT=SITE+'/Pociong'
shutil.rmtree(SITE,ignore_errors=True);shutil.copytree(PWA,ROOT);shutil.copy(APP,ROOT+'/index.html')
open(ROOT+'/v1.html','w').write('<!doctype html><title>stara wersja</title><p id=old>stara wersja 1</p>')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
    def end_headers(self):
        self.send_header('Cache-Control','max-age=600');super().end_headers()   # jak GitHub Pages
    def guess_type(self,p):
        return 'application/manifest+json' if p.endswith('.webmanifest') else super().guess_type(p)
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=SITE));PORT=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
BASE=f'http://localhost:{PORT}/Pociong/'
LEAF='/tmp/npmx/package/dist/'
async def ctx_new(b,ua=None):
    c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,locale='pl-PL',service_workers='allow',user_agent=ua) if ua else \
      await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,locale='pl-PL',service_workers='allow')
    async def h(route,req):
        u=req.url
        if u.startswith(f'http://localhost:{PORT}/'):return await route.continue_()
        if u.startswith('https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/'):
            f=LEAF+('leaflet.js' if u.endswith('.js') else 'leaflet.css');return await route.fulfill(status=200,content_type='application/javascript' if f.endswith('.js') else 'text/css',body=open(f,'rb').read())
        return await route.abort()
    await c.route('**/*',h)
    await c.add_init_script("try{localStorage.setItem('intro1','1');localStorage.setItem('autonight','0')}catch(e){}")
    return c
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        c=await ctx_new(b);pg=await c.new_page();logs=[]
        pg.on('pageerror',lambda e:logs.append('pageerror: '+str(e)[:300]))
        pg.on('console',lambda m:logs.append('console: '+m.text[:300]) if m.type=='error' and 'net::ERR' not in m.text and 'Failed to load resource' not in m.text else None)
        await pg.goto(BASE,wait_until='load');await pg.wait_for_timeout(1500)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        # 1) opis aplikacji i ikony
        m=await pg.evaluate("async()=>{const l=document.querySelector('link[rel=manifest]');const r=await fetch(l.href);return {ok:r.ok,ct:r.headers.get('content-type'),j:await r.json(),ati:!!document.querySelector('link[rel=apple-touch-icon]'),fav:!!document.querySelector('link[rel=icon]')}}")
        j=m['j'];P('manifest:',j)
        t('opis aplikacji: nazwa, krótka nazwa, start, pełny ekran bez paska, kolory',m['ok'] and j['name']=='Przejazd – alert kolejowy' and j['short_name']=='Przejazd' and j['start_url']=='./' and j['display']=='standalone' and j['theme_color']=='#0f7a3e' and j['lang']=='pl',j)
        sizes=[]
        for ic in j['icons']:
            r=await pg.evaluate("async(u)=>{const r=await fetch(new URL(u,location.href));const b=new Uint8Array(await r.arrayBuffer());return {ok:r.ok,ct:r.headers.get('content-type'),b:Array.from(b)}}",ic['src'])
            im=Image.open(io.BytesIO(bytes(r['b'])));sizes.append((ic['src'],ic['sizes'],ic.get('purpose'),im.size,r['ct']))
        P('ikony:',sizes)
        t('ikony 192 i 512 px (też „maskable”) – PNG zgodne z opisem',all(s[3]==tuple(int(x) for x in s[1].split('x')) and 'png' in s[4] for s in sizes) and any(s[2]=='maskable' for s in sizes) and {s[1] for s in sizes}>={'192x192','512x512'},sizes)
        t('ikona na ekran iPhone’a i ikona karty',m['ati'] and m['fav'],m)
        # 2) service worker: zarejestrowany, aktywny, steruje stroną
        sw=await pg.evaluate("async()=>{const r=await navigator.serviceWorker.ready;return {scope:r.scope,active:!!r.active}}")
        await pg.reload(wait_until='load');await pg.wait_for_timeout(1200)
        ctl=await pg.evaluate("!!navigator.serviceWorker.controller")
        t('service worker aktywny i steruje stroną (zakres: katalog aplikacji)',sw['active'] and sw['scope']==BASE and ctl,(sw,ctl))
        cdp=await c.new_cdp_session(pg)
        am=await cdp.send('Page.getAppManifest');ie=await cdp.send('Page.getInstallabilityErrors')
        P('manifest wg przeglądarki – błędy:',am.get('errors'),'instalowalność:',ie)
        t('przeglądarka uznaje aplikację za możliwą do zainstalowania',not am.get('errors') and not ie.get('installabilityErrors'),(am.get('errors'),ie))
        cache=await pg.evaluate("async()=>{const c=await caches.open('przejazd-app-1');return (await c.keys()).map(r=>new URL(r.url).pathname)}")
        t('w pamięci telefonu: strona aplikacji, opis i ikony',all(x in cache for x in ['/Pociong/index.html','/Pociong/manifest.webmanifest','/Pociong/ikony/icon-192.png']),cache)
        # 3) bez sieci: aplikacja się otwiera
        await c.set_offline(True)
        await pg.reload(wait_until='load');await pg.wait_for_timeout(1500)
        v=await pg.evaluate("()=>{const e=document.getElementById('ver');return e?e.textContent:null}")
        t('bez sieci aplikacja się otwiera (z pamięci telefonu)',v==VER,v)
        await pg.goto(BASE+'?x=1',wait_until='load');await pg.wait_for_timeout(800)
        v2=await pg.evaluate("()=>{const e=document.getElementById('ver');return e?e.textContent:null}")
        t('… także z dodatkiem w adresie (np. link do udostępnionej trasy)',v2==VER,v2)
        await c.set_offline(False)
        # 4) nowa wersja na serwerze: z siecią od razu nowa (bez utknięcia na starej), potem także bez sieci
        s=open(ROOT+'/index.html',encoding='utf-8').read().replace('<span id="ver">'+VER+'<','<span id="ver">'+VER+'-nowa<');open(ROOT+'/index.html','w',encoding='utf-8').write(s)
        await pg.goto(BASE,wait_until='load');await pg.wait_for_timeout(1500)
        v3=await pg.evaluate("document.getElementById('ver').textContent")
        t('nowa wersja na serwerze: przy następnym otwarciu z siecią jest od razu',v3==VER+'-nowa',v3)
        await c.set_offline(True);await pg.reload(wait_until='load');await pg.wait_for_timeout(1200)
        v4=await pg.evaluate("()=>{const e=document.getElementById('ver');return e?e.textContent:null}")
        t('… i bez sieci otwiera się już ta nowa',v4==VER+'-nowa',v4)
        await c.set_offline(False)
        # 5) inne strony w katalogu (stare wersje) nie zastępują aplikacji w pamięci
        await pg.goto(BASE+'v1.html',wait_until='load');o=await pg.evaluate("()=>{const e=document.getElementById('old');return e?e.textContent:null}")
        await c.set_offline(True);await pg.goto(BASE,wait_until='load');await pg.wait_for_timeout(1000)
        v5=await pg.evaluate("()=>{const e=document.getElementById('ver');return e?e.textContent:null}");await c.set_offline(False)
        t('stara wersja v1.html otwiera się normalnie i nie zastępuje aplikacji w pamięci',o=='stara wersja 1' and v5==VER+'-nowa',(o,v5))
        # 6) przycisk „Dodaj aplikację do ekranu głównego”
        await pg.goto(BASE,wait_until='load');await pg.wait_for_timeout(1200)
        bt=await pg.evaluate("()=>{const b=$('pwaInst');return {vis:getComputedStyle(b).display!=='none',txt:b.textContent,inAbout:!!b.closest('.sc[data-g=\"about\"]')}}")
        t('przycisk w Ustawieniach → O aplikacji',bt['vis'] and bt['inAbout'] and bt['txt']=='Dodaj aplikację do ekranu głównego',bt)
        await pg.evaluate("()=>$('pwaInst').click()");await pg.wait_for_timeout(400)
        d=await pg.evaluate("()=>({open:$('dlg').classList.contains('open'),t:$('dlgT').textContent,p:$('dlgP').textContent})")
        t('bez okna instalacji przeglądarki: podpowiedź, jak dodać (Android)',d['open'] and '⋮' in d['p'] and 'Zainstaluj aplikację' in d['p'],d)
        await pg.evaluate("()=>$('dlgOk').click()")
        r=await pg.evaluate("""async()=>{let n=0;const e=new Event('beforeinstallprompt',{cancelable:true});e.prompt=()=>{n++;return Promise.resolve()};e.userChoice=Promise.resolve({outcome:'accepted'});
          window.dispatchEvent(e);$('pwaInst').click();await new Promise(r=>setTimeout(r,300));return {n,def:e.defaultPrevented,dlg:$('dlg').classList.contains('open')}}""")
        t('z oknem instalacji przeglądarki (Android Chrome): przycisk je otwiera',r['n']==1 and r['def'] and not r['dlg'],r)
        hid=await pg.evaluate("()=>{const mm=window.matchMedia;window.matchMedia=q=>/display-mode: standalone/.test(q)?{matches:true,media:q,addEventListener(){},removeEventListener(){}}:mm.call(window,q);pwaBtn();const b=$('pwaInst'),r=getComputedStyle(b).display==='none'||b.textContent==='Aplikacja jest na ekranie głównym';window.matchMedia=mm;pwaBtn();return r&&getComputedStyle(b).display!=='none'}")   # tryb aplikacji (display-mode: standalone): do wersji 217 przycisk ukryty, od 218 – potwierdzenie
        t('aplikacja uruchomiona z ikony: przycisku nie ma (od wersji 218: potwierdzenie zamiast dodawania)',hid,hid)
        t('bez błędów strony',not logs,logs[:5])
        await c.close()
        # iPhone (Safari): podpowiedź dla iOS
        c2=await ctx_new(b,'Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1')
        pg2=await c2.new_page();await pg2.goto(BASE,wait_until='load');await pg2.wait_for_timeout(1200)
        await pg2.evaluate("()=>$('pwaInst').click()");await pg2.wait_for_timeout(300)
        d=await pg2.evaluate("()=>$('dlgP').textContent")
        t('iPhone: podpowiedź „Udostępnij → Do ekranu początkowego”',('Udostępnij' in d and 'Do ekranu początkowego' in d),d)
        await c2.close();await b.close()
    srv.shutdown()
    t.end()
asyncio.run(main())
