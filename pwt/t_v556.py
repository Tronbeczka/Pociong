# Wersja 556: bez internetu – „brak internetu” na początku żółtego napisu (ostrzeżenie, bez „problemu z wczytaniem mapy”), wyjaśnienie
# po dotknięciu; netErr offline: „brak internetu w telefonie…” (z siecią i dla innych błędów – jak dotąd); ekran ładowania znika szybko,
# gdy nie ma internetu (navigator.onLine=false) albo gdy mapa się nie wczytała (serwery map niedostępne) – dotąd zawsze 7 s
import asyncio,sys,os,json,time
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v556.html');VER=os.environ.get('VER','wersja 556')
async def splash_time(p,offline):
    H.APP=APP
    br=await p.chromium.launch()
    ctx=await br.new_context(viewport={'width':390,'height':780},is_mobile=True,has_touch=True,service_workers='block',geolocation={'latitude':51.1079,'longitude':17.0385,'accuracy':5},permissions=['geolocation'],locale='pl-PL',timezone_id='Europe/Warsaw')
    async def off(route,req):
        if req.url.startswith(H.ORIGIN) and (req.url==H.ORIGIN or req.url.split('?')[0].endswith(('/','index.html'))):
            return await route.fulfill(status=200,content_type='text/html; charset=utf-8',body=open(APP,'rb').read())
        return await route.abort()
    await ctx.route('**/*',off)
    await ctx.add_init_script("(()=>{try{for(const [k,v] of Object.entries({intro1:'1',seenVer:'9999',xhint:'true',hintSL:'1'}))if(localStorage.getItem(k)==null)localStorage.setItem(k,v)}catch(e){}})()")
    if offline:await ctx.add_init_script("Object.defineProperty(Navigator.prototype,'onLine',{get:()=>false,configurable:true})")
    pg=await ctx.new_page();L=[];pg.on('pageerror',lambda e:L.append(str(e)[:200]))
    t0=time.time();await pg.goto(H.ORIGIN);dt=None
    for i in range(60):
        sp=await pg.evaluate("()=>{const s=document.getElementById('splash');return s?(s.classList.contains('out')?'out':'on'):'gone'}")
        if sp!='on':dt=time.time()-t0;break
        await pg.wait_for_timeout(200)
    v=await pg.evaluate("()=>document.getElementById('ver').textContent")
    await br.close();return dt,v,L
async def main():
    t=T()
    async with async_playwright() as p:
        dt,v,L=await splash_time(p,True)
        t('wersja',v==VER,v)
        t('bez internetu: ekran ładowania znika szybko (< 4 s; dotąd 7 s)',dt is not None and dt<4,dt)
        dt2,v2,L2=await splash_time(p,False)
        t('z siecią, ale serwery map niedostępne: ekran ładowania znika, gdy mapa się nie wczytała (< 5 s)',dt2 is not None and dt2<5,dt2)
        t('bez błędów strony (ekran ładowania)',not L and not L2,(L,L2))
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        await pg.wait_for_timeout(2500)
        on0=await pg.evaluate("()=>({tx:$('info').textContent,w:$('info').classList.contains('warn')})")
        t('z siecią: bez „brak internetu” w napisie',not on0['tx'].startswith('brak internetu'),on0)
        ne=await pg.evaluate("()=>[netErr(new TypeError('Failed to fetch')),netErr(new Error('nie znaleziono trasy'))]")
        t('z siecią: netErr jak dotąd',ne==['brak połączenia z internetem albo serwer nie odpowiada – spróbuj za chwilę','nie znaleziono trasy'],ne)
        await pg.context.set_offline(True);await pg.wait_for_timeout(600)
        r=await pg.evaluate("()=>{vecErr='błąd mapy: test';infoRefresh();const e=$('info');return {tx:e.textContent,w:e.classList.contains('warn'),d:e.style.display,role:e.getAttribute('role'),on:navigator.onLine}}")
        t('bez internetu: napis zaczyna się od „brak internetu” i jest ostrzeżeniem (dotykalny)',r['tx'].startswith('brak internetu · ') and r['w'] and r['d']!='none' and r['role']=='button' and r['on'] is False,r)
        t('… bez „problem z wczytaniem mapy” (to skutek braku sieci), dalej z „brak danych o pociągach”',not 'problem z wczytaniem mapy' in r['tx'] and 'brak danych o pociągach' in r['tx'],r['tx'])
        ne2=await pg.evaluate("()=>[netErr(new TypeError('Failed to fetch')),netErr(new Error('HTTP 503')),netErr(new Error('nie znaleziono trasy'))]")
        t('bez internetu: netErr – „brak internetu w telefonie…”, inne błędy bez zmian',ne2==['brak internetu w telefonie – spróbuj ponownie, gdy wróci zasięg']*2+['nie znaleziono trasy'],ne2)
        await pg.evaluate("()=>{window.__dlg=null;const o=dlg;dlg=function(a){window.__dlg=a;return Promise.resolve(false)};infoExplain()}");await pg.wait_for_timeout(300)
        d=await pg.evaluate("()=>window.__dlg&&window.__dlg.text")
        t('wyjaśnienie po dotknięciu: co działa bez internetu',bool(d) and d.startswith('Telefon nie ma teraz połączenia z internetem.') and 'pamięci telefonu' in d,(d or '')[:160])
        # z rozkładem w pamięci: jeden komunikat o braku internetu (bez powtórzenia)
        r2=await pg.evaluate("()=>{const g0=gtfs;gtfs={trips:[]};liveN=0;try{infoRefresh();return $('info').textContent}finally{gtfs=g0;infoRefresh()}}")
        t('z rozkładem: „brak internetu” tylko raz („pociągi tylko wg rozkładu”)',r2.count('brak internetu')==1 and r2.startswith('brak internetu – pociągi tylko wg rozkładu'),r2)
        await pg.context.set_offline(False);await pg.wait_for_timeout(300)
        r3=await pg.evaluate("()=>{vecErr='';infoRefresh();return $('info').textContent}")
        t('sieć wróciła: bez „brak internetu”',not r3.startswith('brak internetu'),r3)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
