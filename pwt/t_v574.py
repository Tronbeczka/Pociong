# Wersja 574: serwer zwraca niepoprawne dane (np. stronę HTML z kodem 200 zamiast JSON/zip) – zrozumiałe komunikaty po polsku zamiast surowego
# błędu przeglądarki: wyszukiwarka, planer (trasa), rozkład jazdy („serwer rozkładu zwrócił uszkodzony plik”, ponowne próby jak przy braku sieci;
# przy odświeżaniu – zostaje poprzedni rozkład). Zwykłe błędy sieci i kody HTTP – bez zmian.
import asyncio,sys,os,json,io,zipfile,base64,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v574.html');VER=os.environ.get('VER','wersja 574')
MSG='serwer zwrócił niepoprawne dane – spróbuj za chwilę'
def gtfs_zip():
    b=io.BytesIO();z=zipfile.ZipFile(b,'w',zipfile.ZIP_DEFLATED)
    z.writestr('calendar.txt','service_id,monday,tuesday,wednesday,thursday,friday,saturday,sunday,start_date,end_date\nS1,1,1,1,1,1,1,1,20260101,20281231\n')
    z.writestr('routes.txt','route_id,agency_id,route_short_name,route_long_name,route_type\nR1,A1,IC,,2\n')
    z.writestr('trips.txt','route_id,service_id,trip_id,trip_headsign,trip_short_name\nR1,S1,T1,Kraków Główny,6101\n')
    z.writestr('stops.txt','stop_id,stop_name,stop_lat,stop_lon\nP1,Wrocław Główny,51.0983,17.0367\nP2,Opole Główne,50.6625,17.9268\n')
    z.writestr('stop_times.txt','trip_id,arrival_time,departure_time,stop_id,stop_sequence\nT1,08:00:00,08:00:00,P1,1\nT1,09:00:00,09:00:00,P2,2\n')
    z.close();return b.getvalue()
ZIP=gtfs_zip()
HTML='<!DOCTYPE html><html><head><title>Błąd</title></head><body><h1>Usługa chwilowo niedostępna</h1></body></html>'
# podmiana odpowiedzi w przeglądarce: wybrane adresy (adresy: Photon, a po nim TomTom; trasy: OSRM; rozkład) dostają stronę HTML z kodem 200 (albo poprawny zip rozkładu)
STUB="""(a)=>{const of=window.__of||(window.__of=window.fetch);window.__zipMode=a.zip;
  const bin=a.b64?Uint8Array.from(atob(a.b64),c=>c.charCodeAt(0)):null;
  window.fetch=function(u,o){const s=String(u);
    if(/photon\\.komoot\\.io|api\\.tomtom\\.com\/search|router\\.project-osrm\\.org/.test(s))return Promise.resolve(new Response(a.html,{status:200,headers:{'content-type':'text/html; charset=utf-8'}}));
    if(/(pt_app|polish_trains)\\.zip/.test(s)){
      if(window.__zipMode==='ok')return Promise.resolve(new Response(bin,{status:200,headers:{'content-length':String(bin.length),'content-type':'application/zip'}}));
      return Promise.resolve(new Response(a.html,{status:200,headers:{'content-type':'text/html; charset=utf-8'}}))}
    return of.apply(this,arguments)}}"""
async def tt_wait(pg):
    for _ in range(80):
        if await pg.evaluate("()=>!ttBusy"):break
        await pg.wait_for_timeout(250)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=400)
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        # 1) wspólny opis błędów – komunikaty różnych przeglądarek o niepoprawnym JSON
        r=await pg.evaluate("""()=>[`Unexpected token '<', "<!DOCTYPE "... is not valid JSON`,'Unexpected end of JSON input',"JSON Parse error: Unrecognized token '<'",
            'JSON.parse: unexpected character at line 1 column 1 of the JSON data','Unexpected token < in JSON at position 0'].map(m=>netErr(new SyntaxError(m)))""")
        t('netErr: błąd odczytu JSON (Chrome, Safari, Firefox) → „'+MSG+'”',all(x==MSG for x in r),r)
        r=await pg.evaluate("()=>[netErr(new TypeError('Failed to fetch')),netErr(new Error('HTTP 503')),netErr(new Error('HTTP 404')),netErr('nie znaleziono trasy')]")
        t('netErr: brak sieci, HTTP 5xx – jak dotąd „brak połączenia…”; HTTP 404 i własne komunikaty – bez zmian',r[0].startswith('brak połączenia z internetem albo serwer nie odpowiada') and r[1]==r[0] and r[2]=='HTTP 404' and r[3]=='nie znaleziono trasy',r)
        await pg.evaluate(STUB,{'html':HTML,'zip':'html','b64':base64.b64encode(ZIP).decode()})
        # 2) wyszukiwarka: serwer adresów zwraca stronę HTML
        await pg.evaluate("()=>$('srchfab').click()");await pg.wait_for_timeout(500)
        await pg.fill('#srchIn','Kąty Wrocławskie')
        tx=''
        for _ in range(40):
            await pg.wait_for_timeout(250)
            tx=await pg.evaluate("()=>$('srchSug')?$('srchSug').textContent:''")
            if 'niedostępne' in tx:break
        t('wyszukiwarka: „Wyszukiwanie niedostępne: '+MSG+'” zamiast błędu przeglądarki','Wyszukiwanie niedostępne: '+MSG in tx and not re.search(r'JSON|Unexpected|token',tx),tx)
        await pg.evaluate("()=>{try{$('srchX').click()}catch(e){}}");await pg.wait_for_timeout(400)
        # 3) planer: serwer tras zwraca stronę HTML
        await pg.evaluate("()=>{showPlanner();showSug([{title:'Kąty Wrocławskie',sub:'Rynek',label:'Kąty Wrocławskie, Rynek',lat:51.03,lon:16.77}],'to');$('sug').firstChild.click()}")
        ri=''
        for _ in range(60):
            await pg.wait_for_timeout(250)
            ri=await pg.evaluate("()=>$('rinfo').textContent")
            if ri.startswith('Błąd'):break
        t('planer: „Błąd: '+MSG+'”, bez trasy',ri=='Błąd: '+MSG and await pg.evaluate("()=>!route"),ri)
        k=await pg.evaluate("()=>$('rinfo').dataset.k");t('planer: komunikat oznaczony jako błąd (ikona i kolor)',k=='err',k)
        await pg.evaluate("()=>{try{$('pickX').click()}catch(e){}try{hidePlanner()}catch(e){}}");await pg.wait_for_timeout(300)
        # 4) rozkład jazdy: zamiast pliku zip – strona HTML
        await tt_wait(pg)
        await pg.evaluate("()=>{gtfs=null;ttBusy=false;ttFails=0;ttRetryAt=0;return idbSet('zip',null).catch(()=>{}).then(()=>{loadTimetable(true)})}")
        await pg.wait_for_timeout(300);await tt_wait(pg);await pg.wait_for_timeout(300)
        g=await pg.evaluate("()=>({g:$('gstat').textContent,f:ttFails,ra:ttRetryAt-Date.now(),gt:!!gtfs})")
        t('rozkład: „niedostępny – serwer rozkładu zwrócił uszkodzony plik…”, bez „invalid zip data”',g['g'].startswith('niedostępny – serwer rozkładu zwrócił uszkodzony plik. Bez rozkładu aplikacja nie ostrzeże o pociągach. Ponawiam próby') and 'invalid' not in g['g'] and not g['gt'],g)
        t('rozkład: ponowna próba zaplanowana sama (jak przy braku sieci: za ok. 15 s)',g['f']==1 and 5000<g['ra']<=16000,g)
        await pg.evaluate("()=>infoRefresh()");inf=await pg.evaluate("()=>$('info').textContent")
        t('napis u góry: „brak danych o pociągach – aplikacja nie ostrzeże”, jak dotąd',inf.startswith('brak danych o pociągach – aplikacja nie ostrzeże'),inf)
        # 5) poprawny rozkład, potem odświeżenie z uszkodzonym plikiem – zostaje poprzedni
        await pg.evaluate("()=>{window.__zipMode='ok';ttFails=0;ttRetryAt=0;return idbSet('zip',null).catch(()=>{}).then(()=>{loadTimetable(true)})}")
        await pg.wait_for_timeout(300);await tt_wait(pg);await pg.wait_for_timeout(300)
        ok=await pg.evaluate("()=>({gt:!!gtfs&&gtfs.length,g:$('gstat').textContent})")
        t('poprawny plik rozkładu wczytuje się (kontrola)',bool(ok['gt']) and ok['g'].startswith('gotowy'),ok)
        await pg.evaluate("()=>{window.__zipMode='html';return idbSet('zip',null).catch(()=>{}).then(()=>{loadTimetable(true)})}")
        await pg.wait_for_timeout(300);await tt_wait(pg);await pg.wait_for_timeout(300)
        g2=await pg.evaluate("()=>({g:$('gstat').textContent,gt:!!gtfs&&gtfs.length})")
        t('odświeżenie z uszkodzonym plikiem: „nie udało się odświeżyć (serwer rozkładu zwrócił uszkodzony plik) – zostaje poprzedni rozkład”',g2['g'].startswith('nie udało się odświeżyć (serwer rozkładu zwrócił uszkodzony plik) – zostaje poprzedni rozkład') and g2['gt']==ok['gt'],g2)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
