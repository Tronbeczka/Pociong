# Wersja 555: Leaflet 1.9.4 i fflate 0.8.2 wbudowane (+ przejście ze starego service workera: dawne kopie z CDN usunięte) – przy zablokowanych cdnjs i jsdelivr aplikacja startuje (mapa, planer, jazda), bez
# błędów strony; przy starcie żadnych zapytań do cdnjs/jsdelivr; Leaflet 1.9.4 i jego arkusz działają; fflate rozpakowuje zip (rozkład)
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v555.html');VER=os.environ.get('VER','wersja 555')
REQ=[]
async def blocked(route,request):
    REQ.append(request.url);await route.abort()
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'},
          routes=[('https://cdnjs.cloudflare.com/**',blocked),('https://cdn.jsdelivr.net/**',blocked)])
        await pg.wait_for_timeout(1500)
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        r=await pg.evaluate("()=>({L:typeof L==='object'&&L.version,ff:typeof fflate==='object'&&typeof fflate.unzipSync,ps:(()=>{try{return typeof plannerShown}catch(e){return 'TDZ'}})(),ov:getComputedStyle(document.querySelector('.leaflet-container')||document.body).overflow})")
        t('przy zablokowanych cdnjs i jsdelivr: Leaflet 1.9.4, fflate i cała aplikacja wczytane',r['L']=='1.9.4' and r['ff']=='function' and r['ps']!='TDZ',r)
        t('arkusz Leaflet działa (.leaflet-container – overflow: hidden)',r['ov']=='hidden',r)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=400)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate("(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}",['Kąty Wrocławskie',51.03,16.77])
        ok=False
        for _ in range(80):
            if await pg.evaluate("()=>!!route&&!!window.planPend"):ok=True;break
            await pg.wait_for_timeout(250)
        await pg.evaluate("()=>{$('go').click()}")
        for _ in range(60):
            if await pg.evaluate("()=>!!route&&!window.planPend&&!window.planMap&&!window.preview"):break
            await pg.wait_for_timeout(250)
        d=await pg.evaluate("()=>!!route&&!window.planPend&&!window.planMap&&!window.preview")
        t('planer i jazda działają',ok and d,(ok,d))
        z=await pg.evaluate("()=>{const zz=fflate.zipSync({'stops.txt':fflate.strToU8('stop_id,stop_name\\n1,Wrocław Główny')});const u=fflate.unzipSync(zz,{filter:e=>e.name==='stops.txt'});return fflate.strFromU8(u['stops.txt'])}")
        t('fflate: zip z rozkładem – rozpakowany',z=='stop_id,stop_name\n1,Wrocław Główny',z)
        t('żadnych zapytań do cdnjs ani jsdelivr',REQ==[],REQ[:5])
        lk=await pg.evaluate("()=>[...document.querySelectorAll('link[href*=cdnjs],link[href*=jsdelivr],script[src*=cdnjs],script[src*=jsdelivr]')].map(e=>e.outerHTML)")
        t('bez odnośników do cdnjs/jsdelivr w stronie (także bez „preconnect”)',lk==[],lk)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
        await sw_upgrade(p,t)
    t.end()
# (część testu wersji 555 – dopisywana do t_v555.py) przejście ze starego service workera (biblioteki z CDN w pamięci telefonu) na nowy:
# po aktualizacji dawne kopie Leaflet i fflate znikają z pamięci, a aplikacja działa bez zapytań do CDN
import shutil,threading,http.server,functools
async def sw_upgrade(p,t):
    SITE='/tmp/pwa/site555';ROOT=SITE+'/Pociong'
    shutil.rmtree(SITE,ignore_errors=True);shutil.copytree('/tmp/pwa/out',ROOT)
    shutil.copy('/tmp/pwt/sw554.js',ROOT+'/sw.js');shutil.copy(os.environ.get('OLDAPP','/tmp/app/v554.html'),ROOT+'/index.html')
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self,*a):pass
        def end_headers(self):
            self.send_header('Cache-Control','no-cache');super().end_headers()
        def guess_type(self,pth):return 'application/manifest+json' if pth.endswith('.webmanifest') else super().guess_type(pth)
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=SITE));PORT=srv.server_address[1]
    threading.Thread(target=srv.serve_forever,daemon=True).start()
    BASE=f'http://localhost:{PORT}/Pociong/';CDNREQ=[]
    b=await p.chromium.launch()
    c=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,locale='pl-PL',service_workers='allow')
    async def h(route,req):
        u=req.url
        if u.startswith(f'http://localhost:{PORT}/'):return await route.continue_()
        if u.startswith('https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/'):
            CDNREQ.append(u);f='/tmp/npmx/package/dist/'+('leaflet.js' if u.endswith('.js') else 'leaflet.css')
            return await route.fulfill(status=200,content_type='application/javascript' if f.endswith('.js') else 'text/css',body=open(f,'rb').read(),headers={'Access-Control-Allow-Origin':'*'})
        if u.startswith('https://cdn.jsdelivr.net/npm/fflate@0.8.2/'):
            CDNREQ.append(u);return await route.fulfill(status=200,content_type='application/javascript',body=open('/tmp/lib555/fflate-0.8.2.umd.js','rb').read(),headers={'Access-Control-Allow-Origin':'*'})
        return await route.abort()
    await c.route('**/*',h)
    await c.add_init_script("try{localStorage.setItem('intro1','1');localStorage.setItem('seenVer','9999')}catch(e){}")
    pg=await c.new_page();L=[];pg.on('pageerror',lambda e:L.append(str(e)[:200]))
    await pg.goto(BASE,wait_until='load');await pg.wait_for_timeout(2500)
    await pg.evaluate("async()=>{await navigator.serviceWorker.ready}")
    KEYS="async()=>{const c=await caches.open('przejazd-app-1');return (await c.keys()).map(r=>r.url).filter(u=>!u.startsWith(location.origin))}"
    k0=[]
    for _ in range(20):
        k0=await pg.evaluate(KEYS)
        if len(k0)==3:break
        await pg.wait_for_timeout(300)
    t('stary service worker (do 554): biblioteki z CDN w pamięci telefonu (3)',len(k0)==3,k0)
    shutil.copy('/tmp/pwa/out/sw.js',ROOT+'/sw.js');shutil.copy(APP,ROOT+'/index.html');CDNREQ.clear()
    await pg.evaluate("async()=>{const r=await navigator.serviceWorker.getRegistration();await r.update()}")
    ok=False
    for _ in range(40):
        st=await pg.evaluate("async()=>{const r=await navigator.serviceWorker.getRegistration();const a=r&&r.active;if(!a)return '';const s=await (await fetch(a.scriptURL,{cache:'no-store'})).text();return (s.includes('OLD_CDN')&&!r.installing&&!r.waiting)?'nowy':'stary'}")
        if st=='nowy':ok=True;break
        await pg.wait_for_timeout(300)
    await pg.wait_for_timeout(800)
    k1=await pg.evaluate(KEYS)
    t('nowy service worker aktywny: dawne kopie bibliotek z CDN usunięte z pamięci telefonu',ok and k1==[],(ok,k1))
    await pg.reload(wait_until='load');await pg.wait_for_timeout(2000)
    v=await pg.evaluate("()=>({ver:$('ver').textContent,L:typeof L==='object'&&L.version,ff:typeof fflate})")
    t('po aktualizacji: nowa wersja działa (Leaflet i fflate wbudowane), bez zapytań do CDN',v['ver']==VER and v['L']=='1.9.4' and v['ff']=='object' and CDNREQ==[],(v,CDNREQ))
    t('przejście bez błędów strony',not L,L[:3])
    await b.close();srv.shutdown()
asyncio.run(main())
