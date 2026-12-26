# Wersja 572: w trakcie wczytywania rozkładu – napis u góry „wczytuję rozkład jazdy (N%) – ostrzeżenia o pociągach za chwilę” (ostrzeżenie,
# z postępem z pobierania), po dotknięciu – wyjaśnienie; po wczytaniu – bez napisu o rozkładzie; gdy pobranie się nie uda – „brak danych
# o pociągach – aplikacja nie ostrzeże”, jak dotąd
import asyncio,sys,os,json,io,zipfile,base64,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v572.html');VER=os.environ.get('VER','wersja 572')
def gtfs_zip():
    b=io.BytesIO();z=zipfile.ZipFile(b,'w',zipfile.ZIP_STORED)
    z.writestr('calendar.txt','service_id,monday,tuesday,wednesday,thursday,friday,saturday,sunday,start_date,end_date\nS1,1,1,1,1,1,1,1,20260101,20281231\n')
    z.writestr('routes.txt','route_id,agency_id,route_short_name,route_long_name,route_type\nR1,A1,IC,,2\n')
    z.writestr('trips.txt','route_id,service_id,trip_id,trip_headsign,trip_short_name\nR1,S1,T1,Kraków Główny,6101\n')
    z.writestr('stops.txt','stop_id,stop_name,stop_lat,stop_lon\nP1,Wrocław Główny,51.0983,17.0367\nP2,Opole Główne,50.6625,17.9268\n')
    z.writestr('stop_times.txt','trip_id,arrival_time,departure_time,stop_id,stop_sequence\nT1,08:00:00,08:00:00,P1,1\nT1,09:00:00,09:00:00,P2,2\n')
    z.writestr('readme.txt',os.urandom(600000))
    z.close();return b.getvalue()
ZIP=gtfs_zip()
STUB="""(a)=>{window.__inf=[];const I=$('info');new MutationObserver(()=>window.__inf.push(I.textContent+'|'+(I.classList.contains('warn')?'w':''))).observe(I,{childList:true,characterData:true,subtree:true,attributes:true});
  const bin=Uint8Array.from(atob(a.b64),c=>c.charCodeAt(0)),of=window.__of||(window.__of=window.fetch);
  window.fetch=function(u,o){if(!/(pt_app|polish_trains)\\.zip/.test(String(u)))return of.apply(this,arguments);
    if(a.fail)return Promise.reject(new TypeError('Failed to fetch'));
    const N=bin.length,CH=Math.ceil(N/8);let i=0;
    const rs=new ReadableStream({pull(c){if(i*CH>=N){c.close();return}return new Promise(r=>setTimeout(()=>{c.enqueue(bin.slice(i*CH,Math.min(N,(i+1)*CH)));i++;r()},700))}});
    return Promise.resolve(new Response(rs,{status:200,headers:{'content-length':String(N),'content-type':'application/zip'}}))};
  const ri=setInterval(()=>{try{infoRefresh()}catch(e){}},300);window.__ri=ri;
  gtfs=null;ttBusy=false;ttFails=0;ttRetryAt=0;return idbSet('zip',null).catch(()=>{}).then(()=>{loadTimetable(true)})}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=400)
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        for _ in range(40):
            if await pg.evaluate("()=>!ttBusy"):break
            await pg.wait_for_timeout(250)
        await pg.evaluate(STUB,{'b64':base64.b64encode(ZIP).decode(),'fail':False})
        await pg.wait_for_timeout(2600)
        mid=await pg.evaluate("()=>({tx:$('info').textContent,w:$('info').classList.contains('warn'),busy:ttBusy})")
        t('w trakcie pobierania: „wczytuję rozkład jazdy (N%) – ostrzeżenia o pociągach za chwilę” jako ostrzeżenie',mid['busy'] and re.match(r'^wczytuję rozkład jazdy \(\d+%\) – ostrzeżenia o pociągach za chwilę',mid['tx']) is not None and mid['w'],mid)
        await pg.evaluate("()=>{window.__dlg=null;const o=dlg;dlg=function(a){window.__dlg=a;return Promise.resolve(false)};infoExplain()}");await pg.wait_for_timeout(300)
        d=await pg.evaluate("()=>window.__dlg&&window.__dlg.text")
        t('po dotknięciu – wyjaśnienie (rozkład się wczytuje, przejazdy już działają)',bool(d) and d.startswith('Aplikacja pobiera i przygotowuje rozkład jazdy pociągów') and 'ostrzeżenia o samych przejazdach już działają' in d,(d or '')[:200])
        for _ in range(60):
            if await pg.evaluate("()=>!ttBusy&&!!gtfs"):break
            await pg.wait_for_timeout(250)
        await pg.wait_for_timeout(600)
        r=await pg.evaluate("()=>({tx:$('info').textContent,inf:window.__inf.map(x=>x.split('|')[0])})")
        pc=[int(m.group(1)) for x in r['inf'] for m in [re.match(r'^wczytuję rozkład jazdy \((\d+)%\)',x)] if m]
        t('postęp rośnie w napisie; po wczytaniu – bez napisu o rozkładzie',len(set(pc))>=2 and pc==sorted(pc) and 'rozkład jazdy' not in r['tx'] and 'brak danych o pociągach' not in r['tx'],(sorted(set(pc)),r['tx']))
        await pg.evaluate(STUB,{'b64':base64.b64encode(ZIP).decode(),'fail':True})
        for _ in range(40):
            if await pg.evaluate("()=>!ttBusy"):break
            await pg.wait_for_timeout(250)
        await pg.wait_for_timeout(600)
        tx=await pg.evaluate("()=>$('info').textContent")
        t('pobranie się nie udało – „brak danych o pociągach – aplikacja nie ostrzeże”, jak dotąd',tx.startswith('brak danych o pociągach – aplikacja nie ostrzeże'),tx)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
