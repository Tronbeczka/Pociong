# Wersja 565: podgląd dojazdu znajomego (#sledz=…): gdy serwer przestaje odpowiadać (zapytania wiszą), po ok. 30 s od ostatniej pozycji pojawia
# się „Brak połączenia – Próbuję ponownie…” (dotąd zapytania wisiały bez końca, pasek stał bez informacji); zapytania się nie nakładają;
# gdy serwer znowu odpowiada – pozycja wraca
import asyncio,sys,os,json,time,base64
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v565.html');VER=os.environ.get('VER','wersja 565')
ST={'mode':'ok','n':0}
async def trk(route,req):
    ST['n']+=1
    if ST['mode']=='hang':
        await asyncio.sleep(60);return
    o={'n':'Ania','lat':51.11,'lon':17.03,'h':90,'t':int(time.time()*1000),'v':42,'eta':None,'to':'Rynek'}
    await route.fulfill(status=200,content_type='application/json',body=json.dumps(o),headers={'Access-Control-Allow-Origin':'*'})
async def main():
    t=T();H.APP=APP
    db=base64.b64encode(b'https://db.test').decode()
    async with async_playwright() as p:
        br=await p.chromium.launch()
        ctx=await br.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,service_workers='block',geolocation={'latitude':51.1079,'longitude':17.0385,'accuracy':5},permissions=['geolocation'],locale='pl-PL',timezone_id='Europe/Warsaw')
        await ctx.route('**/*',H.handler)
        await ctx.route('https://db.test/**',trk)
        await ctx.add_init_script("(()=>{try{for(const [k,v] of Object.entries({intro1:'1',seenVer:'9999',xhint:'true',hintSL:'1',wxMap:'false'}))if(localStorage.getItem(k)==null)localStorage.setItem(k,v)}catch(e){}})()")
        await ctx.add_init_script("(()=>{window.__tl=0;window.__tm=0;const of=window.fetch;window.fetch=function(u){const k=String(u).includes('db.test/trk/');if(k){window.__tl++;window.__tm=Math.max(window.__tm,window.__tl)}const p=of.apply(this,arguments);if(k){const d=()=>{window.__tl--};p.then(r=>{if(r&&r.body)r.clone().text().then(d,d);else d()},d)}return p}})()")
        pg=await ctx.new_page();L=[];pg.on('pageerror',lambda e:L.append(str(e)[:200]))
        await pg.goto(H.ORIGIN+'#sledz=ABC&b='+db)
        ok=False
        for _ in range(40):
            await pg.wait_for_timeout(250)
            if (await pg.evaluate("()=>$('big').textContent")).startswith('Ania'):ok=True;break
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        t('podgląd: pozycja znajomego na pasku',ok,await pg.evaluate("()=>$('big').textContent"))
        ST['mode']='hang';t0=time.time();got=None
        while time.time()-t0<55:
            await pg.wait_for_timeout(1000)
            if await pg.evaluate("()=>$('big').textContent")=='Brak połączenia':got=time.time()-t0;break
        t('serwer przestaje odpowiadać: po ok. 30–45 s „Brak połączenia – Próbuję ponownie…”',got is not None and 25<got<50 and await pg.evaluate("()=>$('sub').textContent")=='Próbuję ponownie…',got)
        tm=await pg.evaluate("()=>window.__tm")
        t('zapytania się nie nakładają (najwyżej jedno naraz w przeglądarce)',tm==1,(tm,ST))
        ST['mode']='ok';back=False
        for _ in range(30):
            await pg.wait_for_timeout(500)
            if (await pg.evaluate("()=>$('big').textContent")).startswith('Ania'):back=True;break
        t('serwer znowu odpowiada – pozycja wraca',back)
        t('bez błędów strony',not L,L[:3])
        await br.close()
    t.end()
asyncio.run(main())
