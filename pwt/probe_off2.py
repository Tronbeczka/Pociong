# prawdziwy tryb bez sieci: aplikacja z pamięci telefonu (service worker), navigator.onLine=false
import asyncio,sys,os,json,shutil,threading,http.server,functools,time
sys.path.insert(0,'/tmp/pwt')
from playwright.async_api import async_playwright
APP=sys.argv[1];PWA='/tmp/pwa/out';OUT='/tmp/shots/st'
SITE='/tmp/pwa/site2';ROOT=SITE+'/Pociong'
shutil.rmtree(SITE,ignore_errors=True);shutil.copytree(PWA,ROOT);shutil.copy(APP,ROOT+'/index.html')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
    def guess_type(self,p):return 'application/manifest+json' if p.endswith('.webmanifest') else super().guess_type(p)
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=SITE));PORT=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
BASE=f'http://localhost:{PORT}/Pociong/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        c=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=1,is_mobile=True,has_touch=True,locale='pl-PL',timezone_id='Europe/Warsaw',service_workers='allow',geolocation={'latitude':51.1079,'longitude':17.0385,'accuracy':5},permissions=['geolocation'])
        async def h(route,req):
            if req.url.startswith(f'http://localhost:{PORT}/'):return await route.continue_()
            return await route.abort()
        await c.route('**/*',h)
        await c.add_init_script("try{localStorage.setItem('intro1','1');localStorage.setItem('seenVer','9999');localStorage.setItem('xhint','true');localStorage.setItem('hintSL','1')}catch(e){}")
        pg=await c.new_page();L=[];pg.on('pageerror',lambda e:L.append(str(e)[:200]))
        await pg.goto(BASE,wait_until='load');await pg.wait_for_timeout(2500)
        await pg.evaluate("async()=>{await navigator.serviceWorker.ready}");await pg.reload(wait_until='load');await pg.wait_for_timeout(1500)
        await c.set_offline(True)
        t0=time.time();await pg.reload(wait_until='load')
        for i in range(24):
            sp=await pg.evaluate("()=>{const s=document.getElementById('splash');return s?(s.classList.contains('out')?'out':'on'):'gone'}")
            if sp!='on':print('bez sieci: ekran ładowania znika po',round(time.time()-t0,1),'s');break
            await pg.wait_for_timeout(500)
        await pg.wait_for_timeout(2500)
        await pg.screenshot(path=f'{OUT}/14_bez_sieci.png')
        print(await pg.evaluate("()=>({ver:$('ver').textContent,onl:navigator.onLine,ban:($('banner')||{}).textContent.replace(/\\s+/g,' '),L:typeof L})"))
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(800)
        await pg.screenshot(path=f'{OUT}/15_bez_sieci_planer.png')
        await pg.evaluate("()=>{const i=$('to');i.focus();i.value='Kraków';i.dispatchEvent(new Event('input',{bubbles:true}))}");await pg.wait_for_timeout(2500)
        await pg.screenshot(path=f'{OUT}/16_bez_sieci_szukanie.png')
        print('błędy',L[:4])
        await b.close()
asyncio.run(main())
