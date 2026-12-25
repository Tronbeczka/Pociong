# Wersja 564: pamięć urządzenia (IndexedDB) nie odpowiada (otwarcie bazy wisi) – mapa wczytuje się z sieci (po limicie 6 s), trasa się wyznacza,
# rozkład nie wisi („pobieranie…” bez końca); przez minutę kolejne odwołania do bazy kończą się od razu (bez czekania po 6 s); bez błędów strony.
# Gdy baza działa – jak dotąd (zapis i odczyt).
import asyncio,sys,os,json,time
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v564.html');VER=os.environ.get('VER','wersja 564')
async def ctx_page(p,hang):
    br=await p.chromium.launch()
    ctx=await br.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,service_workers='block',geolocation={'latitude':51.1079,'longitude':17.0385,'accuracy':5},permissions=['geolocation'],locale='pl-PL',timezone_id='Europe/Warsaw')
    await ctx.route('**/*',H.handler)
    await ctx.add_init_script("(()=>{try{for(const [k,v] of Object.entries({intro1:'1',seenVer:'9999',xhint:'true',hintSL:'1',wxMap:'false'}))if(localStorage.getItem(k)==null)localStorage.setItem(k,v)}catch(e){}})()")
    if hang:await ctx.add_init_script("(()=>{window.__idbOpen=0;IDBFactory.prototype.open=function(){window.__idbOpen++;return {}}})()")
    pg=await ctx.new_page();L=[];pg.on('pageerror',lambda e:L.append(str(e)[:200]))
    return br,pg,L
async def main():
    t=T();H.APP=APP
    async with async_playwright() as p:
        br,pg,L=await ctx_page(p,True)
        t0=time.time();await pg.goto(H.ORIGIN)
        vec=None
        for _ in range(60):
            if await pg.evaluate("()=>typeof vecData!=='undefined'&&!!vecData"):vec=time.time()-t0;break
            await pg.wait_for_timeout(250)
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        t('baza nie odpowiada: mapa i tak się wczytuje (z sieci, po limicie)',vec is not None and vec<14,vec)
        a=time.time();e=await pg.evaluate("()=>idbGet('x').then(()=>'ok',e=>e.message)");dt=time.time()-a
        t('… przez minutę kolejne odwołania do bazy kończą się od razu (bez czekania 6 s)',e=='pamięć urządzenia (IndexedDB) nie odpowiada' and dt<1,(e,dt))
        n0=await pg.evaluate("()=>window.__idbOpen")
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate("(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}",['Kąty Wrocławskie',51.03,16.77])
        ok=False
        for _ in range(60):
            if await pg.evaluate("()=>!!route&&!!window.planPend"):ok=True;break
            await pg.wait_for_timeout(250)
        t('trasa wyznaczona',ok)
        for _ in range(40):
            if await pg.evaluate("()=>!ttBusy"):break
            await pg.wait_for_timeout(250)
        r=await pg.evaluate("()=>({busy:ttBusy,st:$('gstat').textContent,open:window.__idbOpen})")
        t('rozkład nie wisi na bazie (zwykły komunikat o braku serwera rozkładu, bez „pobieranie…”)',not r['busy'] and r['st'].startswith('niedostępny'),r)
        t('w ciągu minuty po zawieszeniu – bez nowych prób otwarcia bazy',r['open']==n0==1,(n0,r['open']))
        t('bez błędów strony',not L,L[:3])
        await br.close()
        # baza działa – jak dotąd
        br,pg,L=await ctx_page(p,False)
        await pg.goto(H.ORIGIN);await pg.wait_for_timeout(2500)
        r=await pg.evaluate("async()=>{await idbSet('t564',{a:1});const v=await idbGet('t564');return v&&v.a}")
        t('baza działa: zapis i odczyt jak dotąd',r==1,r)
        t('bez błędów strony (baza działa)',not L,L[:3])
        await br.close()
    t.end()
asyncio.run(main())
