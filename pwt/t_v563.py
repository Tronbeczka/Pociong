# Wersja 563: pobieranie rozkładu – (A) serwer nie odpowiada wcale: po 30 s bez danych przerwane, komunikat „niedostępny – brak połączenia…”,
# ponowienie zaplanowane, ttBusy zwolnione (dotąd wisiało bez końca); (B) połączenie zrywa się w połowie: tak samo, wcześniej widać postęp
# w procentach; (C) zwykłe pobieranie w kawałkach: „pobieranie… N%”, potem rozkład wczytany („gotowy, 3 kursy”)
import asyncio,sys,os,json,io,zipfile,base64,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v563.html');VER=os.environ.get('VER','wersja 563')
def gtfs_zip():
    b=io.BytesIO();z=zipfile.ZipFile(b,'w',zipfile.ZIP_STORED)
    z.writestr('calendar.txt','service_id,monday,tuesday,wednesday,thursday,friday,saturday,sunday,start_date,end_date\nS1,1,1,1,1,1,1,1,20260101,20281231\n')
    z.writestr('routes.txt','route_id,agency_id,route_short_name,route_long_name,route_type\nR1,A1,IC,,2\n')
    z.writestr('trips.txt','route_id,service_id,trip_id,trip_headsign,trip_short_name\nR1,S1,T1,Kraków Główny,6101\n')
    z.writestr('stops.txt','stop_id,stop_name,stop_lat,stop_lon\nP1,Wrocław Główny,51.0983,17.0367\nP2,Opole Główne,50.6625,17.9268\n')
    z.writestr('stop_times.txt','trip_id,arrival_time,departure_time,stop_id,stop_sequence\nT1,08:00:00,08:00:00,P1,1\nT1,09:00:00,09:00:00,P2,2\n')
    z.writestr('readme.txt',os.urandom(900000))   # wypełnienie – pobieranie w wielu kawałkach
    z.close();return b.getvalue()
ZIP=gtfs_zip()
STUB="""(a)=>{window.__ttK=0.05;window.__tt=[];const g=$('gstat');new MutationObserver(()=>window.__tt.push(g.textContent)).observe(g,{childList:true,characterData:true,subtree:true});
  const bin=Uint8Array.from(atob(a.b64),c=>c.charCodeAt(0)),of=window.fetch;
  window.fetch=function(u,o){if(!String(u).includes('polish_trains.zip'))return of.apply(this,arguments);
    const N=bin.length,CH=Math.ceil(N/10);let i=0;
    const rs=new ReadableStream({start(c){if(o&&o.signal)o.signal.addEventListener('abort',()=>{try{c.error(new DOMException('The user aborted a request.','AbortError'))}catch(e){}})},
      pull(c){if(a.mode==='stall'&&i>=2)return new Promise(()=>{});if(i*CH>=N){c.close();return}
        return new Promise(r=>setTimeout(()=>{c.enqueue(bin.slice(i*CH,Math.min(N,(i+1)*CH)));i++;r()},60))}});
    return Promise.resolve(new Response(rs,{status:200,headers:{'content-length':String(N),'content-type':'application/zip'}}))};
  gtfs=null;ttBusy=false;ttFails=0;ttRetryAt=0;idbSet('zip',null).catch(()=>{});loadTimetable(true)}"""
async def hang(route,req):
    await asyncio.sleep(3600)
async def wait_idle(pg,sec):
    for _ in range(int(sec*4)):
        if await pg.evaluate("()=>!ttBusy"):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        # (A) serwer rozkładu nie odpowiada wcale
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[(re.compile(r'polish_trains\.zip'),hang)])
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=400)
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        ok=await wait_idle(pg,45)   # pierwsza próba przy starcie: 30 s bez danych – przerwana
        r=await pg.evaluate("()=>({busy:ttBusy,st:$('gstat').textContent,retry:ttRetryAt>Date.now()-1000,fails:ttFails})")
        t('(A) serwer nie odpowiada: pobieranie przerwane (bez wiszenia), „niedostępny – brak połączenia z serwerem rozkładu”, ponowienie zaplanowane',ok and r['st'].startswith('niedostępny – brak połączenia z serwerem rozkładu') and r['retry'] and r['fails']>=1,r)
        err=[l for l in logs if 'pageerror' in l];t('(A) bez błędów strony',not err,err[:3])
        await b.close()
        # (B) zerwanie w połowie, (C) zwykłe pobieranie z postępem
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=400)
        await wait_idle(pg,10)
        await pg.evaluate(STUB,{'b64':base64.b64encode(ZIP).decode(),'mode':'stall'})
        ok=await wait_idle(pg,12)
        r=await pg.evaluate("()=>({busy:ttBusy,st:$('gstat').textContent,tt:window.__tt.slice(0,12)})")
        pr=[x for x in r['tt'] if re.match(r'^pobieranie… \d+%$',x)]
        t('(B) połączenie zerwane w połowie: najpierw postęp („pobieranie… 10%”, „…20%”), potem przerwane i „niedostępny – brak połączenia…”',ok and len(pr)>=1 and r['st'].startswith('niedostępny – brak połączenia z serwerem rozkładu'),r)
        await pg.evaluate(STUB,{'b64':base64.b64encode(ZIP).decode(),'mode':'ok'})
        ok=await wait_idle(pg,15)
        r=await pg.evaluate("()=>({busy:ttBusy,st:$('gstat').textContent,tt:window.__tt,n:gtfs?gtfs.length:null})")
        pr=[int(x.split()[1][:-1]) for x in r['tt'] if re.match(r'^pobieranie… \d+%$',x)]
        t('(C) zwykłe pobieranie: postęp rośnie (kilka wartości < 100%), potem rozkład wczytany („gotowy, 3 kursy” – jeden pociąg wczoraj, dziś i jutro)',ok and len(set(pr))>=5 and pr==sorted(pr) and max(pr)<100 and r['st'].startswith('gotowy, 3 kursy') and r['n']==3,(r['st'],pr,r['n']))
        err=[l for l in logs if 'pageerror' in l];t('(B, C) bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
