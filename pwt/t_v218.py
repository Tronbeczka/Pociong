# Wersja 218: przycisk „Dodaj aplikację do ekranu głównego” zawsze widoczny (z ikony – potwierdzenie) i pytanie o odświeżenie, gdy jest nowsza wersja (wersja.json).
# APP=/tmp/app/v218.html PWA=/tmp/pwa/out VER="wersja 218" python3 t_v218.py
import asyncio,sys,os,json,shutil,threading,http.server,functools,io
sys.path.insert(0,'/tmp/pwt')
from h import T,P
from playwright.async_api import async_playwright
from PIL import Image
t=T()
APP=os.environ.get('APP','/tmp/app/v218.html');PWA=os.environ.get('PWA','/tmp/pwa/out');VER=os.environ.get('VER','wersja 218')
SITE='/tmp/pwa/site218';ROOT=SITE+'/Pociong'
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

def setv(v):
    p=ROOT+'/wersja.json'
    if v is None:
        if os.path.exists(p):os.remove(p)
    else:open(p,'w').write(json.dumps({'v':v}))
async def main():
    N=int(VER.split()[-1])
    async with async_playwright() as p:
        b=await p.chromium.launch()
        c=await ctx_new(b);pg=await c.new_page();logs=[]
        pg.on('pageerror',lambda e:logs.append('pageerror: '+str(e)[:300]))
        pg.on('console',lambda m:logs.append('console: '+m.text[:300]) if m.type=='error' and 'net::ERR' not in m.text and 'Failed to load resource' not in m.text else None)
        setv(N)
        await pg.goto(BASE,wait_until='load');await pg.wait_for_timeout(1500)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        st=lambda:pg.evaluate("()=>({open:$('dlg').classList.contains('open'),t:$('dlgT').textContent,p:$('dlgP').textContent})")
        # przycisk: zwykła przeglądarka i aplikacja z ikony
        r=await pg.evaluate("()=>{const b=$('pwaInst');return {t:b.textContent,vis:getComputedStyle(b).display!=='none'}}")
        t('w przeglądarce: „Dodaj aplikację do ekranu głównego” widoczny',r['vis'] and r['t']=='Dodaj aplikację do ekranu głównego',r)
        r=await pg.evaluate("""async()=>{const mm=window.matchMedia;window.matchMedia=q=>/display-mode: standalone/.test(q)?{matches:true,media:q,addEventListener(){},removeEventListener(){}}:mm.call(window,q);
          pwaBtn();const b=$('pwaInst'),o={t:b.textContent,vis:getComputedStyle(b).display!=='none'};b.click();await new Promise(r=>setTimeout(r,300));o.dlg=$('dlg').classList.contains('open');o.dt=$('dlgT').textContent;$('dlgOk').click();
          window.matchMedia=mm;pwaBtn();o.back=b.textContent;return o}""")
        t('w aplikacji z ikony przycisk nadal jest – potwierdza, że aplikacja jest na ekranie głównym',r['vis'] and r['t']=='Aplikacja jest na ekranie głównym' and r['dlg'] and r['dt']=='Aplikacja jest na ekranie głównym' and r['back']=='Dodaj aplikację do ekranu głównego',r)
        # ta sama wersja – nic; brak pliku – nic, bez błędów
        await pg.evaluate("()=>verCheck(true)");await pg.wait_for_timeout(600)
        t('opublikowana ta sama wersja: bez pytania',not (await st())['open'])
        setv(None);await pg.evaluate("()=>verCheck(true)");await pg.wait_for_timeout(600)
        t('brak pliku z wersją: bez pytania',not (await st())['open'])
        # nowsza wersja w czasie nawigacji: nie przeszkadzamy; po zakończeniu – pytanie
        setv(N+1)
        await pg.evaluate("()=>{window.__r=route;route={len:1000,steps:[],pts:[[0,0],[0,0]]}}")
        await pg.evaluate("()=>verCheck(true)");await pg.wait_for_timeout(700)
        t('nowsza wersja w czasie nawigacji: bez pytania',not (await st())['open'])
        await pg.evaluate("()=>{route=window.__r;verAsk()}");await pg.wait_for_timeout(500)
        s1=await st()
        t('po nawigacji: „Nowa wersja aplikacji – jest wersja N+1 (masz N). Odświeżyć teraz?”',s1['open'] and s1['t']=='Nowa wersja aplikacji' and f'Jest wersja {N+1} (masz {N})' in s1['p'],s1)
        await pg.evaluate("()=>$('dlgNo').click()");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{verAsk()}");await pg.wait_for_timeout(400)
        t('„Później”: nie pyta ponownie o tę wersję',not (await st())['open'])
        # nowa wersja na serwerze i „Odśwież”: strona się przeładowuje i jest nowa
        s=open(ROOT+'/index.html',encoding='utf-8').read();open(ROOT+'/index.html','w',encoding='utf-8').write(s.replace('<span id="ver">'+VER+'<','<span id="ver">wersja '+str(N+1)+'<'))
        await pg.reload(wait_until='load');await pg.wait_for_timeout(1200)
        # strona już nowa (N+1), plik z wersją N+2: pytanie i „Odśwież”
        setv(N+2)
        await pg.evaluate("()=>{window.__mark=1;verCheck(true)}");await pg.wait_for_timeout(700)
        s2=await st()
        async with pg.expect_navigation(timeout=8000):
            await pg.evaluate("()=>$('dlgOk').click()")
        await pg.wait_for_timeout(1500)
        m=await pg.evaluate("()=>({mark:window.__mark||0,ask:localStorage.getItem('verAsk'),ver:$('ver').textContent})")
        t('„Odśwież” przeładowuje stronę',s2['open'] and m['mark']==0 and m['ask'] and f'"v":{N+2}' in m['ask'],(s2,m))
        await pg.evaluate("()=>verCheck(true)");await pg.wait_for_timeout(700)
        t('zaraz po odświeżeniu nie pyta drugi raz o tę samą wersję (np. serwer jeszcze podaje starą stronę)',not (await st())['open'])
        t('bez błędów strony',not logs,logs[:5])
        await c.close();await b.close()
    srv.shutdown()
    t.end()
asyncio.run(main())
