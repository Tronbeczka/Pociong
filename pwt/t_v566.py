# Wersja 566: odchudzony rozkład (pt_app.zip z tools/gtfs_slim.py) – (a) aplikacja wylicza z niego dokładnie to samo co z pełnego GTFS (te same
# kursy, godziny, przystanki i tory – zapis torów bez strat), autobusy i kursy spoza okna dat pominięte; (b) pobieranie: najpierw pt_app.zip,
# gdy go brak (404) albo jest niepełny – pełny polish_trains.zip; rozkład wczytany w każdym przypadku
import asyncio,sys,os,json,io,zipfile,base64,re,datetime,math,subprocess,tempfile
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v566.html');VER=os.environ.get('VER','wersja 566')
SLIM=os.environ.get('SLIM','/home/claude/pociong/tools/gtfs_slim.py')
TODAY=datetime.date(2026,12,25)
def full_zip():
    b=io.BytesIO();z=zipfile.ZipFile(b,'w',zipfile.ZIP_DEFLATED)
    ds=[(TODAY+datetime.timedelta(days=k)).strftime('%Y%m%d') for k in range(-5,25)]
    z.writestr('calendar_dates.txt','date,service_id,exception_type\n'+''.join(f'{d},S1,1\n' for d in ds)+''.join(f'{d},S2,1\n' for d in ds[-3:]))
    z.writestr('routes.txt','route_id,agency_id,route_short_name,route_long_name,route_type,route_color\nR1,A1,IC,Intercity,2,ff0000\nR2,A2,ZKA,Zastępcza,3,00ff00\n')
    z.writestr('trips.txt','trip_id,route_id,service_id,direction_id,shape_id,trip_short_name,trip_headsign,wheelchair_accessible,plk_train_number\n'
      'T1,R1,S1,0,SH1,6101,Kraków Główny,1,6101\nT2,R2,S1,0,SH2,900,Oława,0,\nT3,R1,S2,0,SH1,6103,Kraków Główny,1,6103\n')
    z.writestr('stops.txt','stop_id,stop_name,stop_lat,stop_lon,location_type\nP1,Wrocław Główny,51.0983,17.0367,0\nP2,Wrocław Brochów,51.0662,17.0911,0\nP3,Święta Katarzyna,51.0378,17.1452,0\nP4,Siechnice,51.0357,17.1497,0\nB1,Oława Dworzec,50.9459,17.2914,0\n')
    z.writestr('stop_times.txt','trip_id,stop_sequence,stop_id,arrival_time,departure_time,shape_dist_traveled,platform\n'
      'T1,1,P1,10:00:00,10:00:00,0,1\nT1,2,P2,10:06:00,10:07:00,,2\nT1,3,P3,10:12:00,10:12:30,,1\nT1,4,P4,10:15:00,10:15:00,,1\n'
      'T2,1,P1,11:00:00,11:00:00,0,\nT2,2,B1,11:40:00,11:40:00,,\nT3,1,P1,12:00:00,12:00:00,0,\nT3,2,P4,12:15:00,12:15:00,,\n')
    # tor gęsto (co ok. 7 m) po łuku Wrocław Główny → Siechnice; drugi tor dla autobusu
    pts=[];N=1600
    for i in range(N+1):
        f=i/N;la=51.0983+(51.0357-51.0983)*f+0.004*math.sin(f*math.pi);lo=17.0367+(17.1497-17.0367)*f
        pts.append(f'SH1,{i+1},{la:.6f},{lo:.6f},{i*7.1:.1f}\n')
    pts+= [f'SH2,{i+1},{51.0983+(50.9459-51.0983)*i/50:.6f},{17.0367+(17.2914-17.0367)*i/50:.6f},\n' for i in range(51)]
    z.writestr('shapes.txt','shape_id,shape_pt_sequence,shape_pt_lat,shape_pt_lon,shape_dist_traveled\n'+''.join(pts))
    z.writestr('vehicle_categories.txt','x\n'+'y\n'*1000)
    z.close();return b.getvalue()
FULL=full_zip()
with tempfile.TemporaryDirectory() as d:
    open(d+'/f.zip','wb').write(FULL)
    subprocess.run([sys.executable,SLIM,d+'/f.zip',d+'/s.zip','20261225'],check=True,capture_output=True)
    SL=open(d+'/s.zip','rb').read()
    BAD=io.BytesIO();zb=zipfile.ZipFile(BAD,'w');zb.writestr('trips.txt','trip_id\n');zb.close();BAD=BAD.getvalue()
CMP="""async(a)=>{const dec=b64=>Uint8Array.from(atob(b64),c=>c.charCodeAt(0));
  const want=['stops.txt','trips.txt','routes.txt','stop_times.txt','calendar.txt','calendar_dates.txt','shapes.txt','shapes_d.txt'];
  const load=b=>{const z=fflate.unzipSync(dec(b),{filter:e=>want.includes(e.name)}),f={};for(const k in z)f[k]=fflate.strFromU8(z[k]);return f};
  const now=new Date('2026-12-25T09:30:00+01:00'),C={lat:51.1079,lon:17.0385,r:150000};
  const A=await buildGtfs(load(a.full),now,C),B=await buildGtfs(load(a.slim),now,C);
  const ids=x=>x.trips.map(t=>t.id+'@'+t.dy).sort();
  let dst=0,dsd=0,dsh=0;const ta={};A.trips.forEach(t=>ta[t.id+'@'+t.dy]=t);
  for(const t of B.trips){const u=ta[t.id+'@'+t.dy];if(!u)continue;
    t.st.forEach((r,i)=>{const q=u.st[i];dst=Math.max(dst,Math.abs(r[0]-q[0]),Math.abs(r[1]-q[1]),Math.abs(r[2]-q[2])*111195,Math.abs(r[3]-q[3])*111195);if(r[4]!=null&&q[4]!=null)dsd=Math.max(dsd,Math.abs(r[4]-q[4]))})}
  for(const k in A.shapes){const p=A.shapes[k],q=B.shapes[k];if(!q){dsh=1e9;continue}
    if(p.length!==q.length){dsh=Math.max(dsh,1e6+Math.abs(p.length-q.length));continue}
    for(let i=0;i<p.length;i++)dsh=Math.max(dsh,Math.abs(p[i]-q[i])*111195)}
  return {a:ids(A),b:ids(B),dst,dsd,dsh,na:Object.keys(A.shapes).length,nb:Object.keys(B.shapes).length,shN:A.shapes.SH1?A.shapes.SH1.length:0}}"""
FETCH="""(a)=>{window.__u=[];const dec=b64=>Uint8Array.from(atob(b64),c=>c.charCodeAt(0)),of=window.__of||(window.__of=window.fetch);
  window.fetch=function(u,o){const s=String(u);if(!/(pt_app|polish_trains)\\.zip/.test(s))return of.apply(this,arguments);window.__u.push(s.replace(/^.*\\//,''));
    const b=/pt_app/.test(s)?a.slim:a.full;if(b==='404')return Promise.resolve(new Response('Not Found',{status:404}));
    return Promise.resolve(new Response(dec(b),{status:200,headers:{'content-type':'application/zip'}}))};
  gtfs=null;ttBusy=false;ttFails=0;ttRetryAt=0;return idbSet('zip',null).catch(()=>{}).then(()=>{loadTimetable(true)})}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=400)
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        t('odchudzony plik mniejszy od pełnego',len(SL)<len(FULL),(len(SL),len(FULL)))
        r=await pg.evaluate(CMP,{'full':base64.b64encode(FULL).decode(),'slim':base64.b64encode(SL).decode()})
        t('(a) te same kursy z pełnego i odchudzonego rozkładu (bez autobusu i kursu spoza okna dat)',r['a']==r['b'] and len(r['a'])>=2 and all(x.startswith('T1@') for x in r['a']),(r['a'],r['b']))
        t('(a) dokładnie te same godziny, przystanki i odległości wzdłuż toru',r['dst']==0 and r['dsd']==0,(r['dst'],r['dsd']))
        t('(a) tory bez strat: dokładnie te same punkty po przerzedzeniu w aplikacji',r['na']==r['nb']>=1 and r['dsh']==0 and r['shN']>20,(r['na'],r['nb'],r['dsh'],r['shN']))
        for case,slim,exp_urls in (('jest pt_app.zip',base64.b64encode(SL).decode(),['pt_app.zip']),('pt_app.zip – 404','404',['pt_app.zip','polish_trains.zip']),('pt_app.zip niepełny',base64.b64encode(BAD).decode(),['pt_app.zip','polish_trains.zip'])):
            for _ in range(40):
                if await pg.evaluate("()=>!ttBusy"):break
                await pg.wait_for_timeout(250)
            await pg.evaluate(FETCH,{'slim':slim,'full':base64.b64encode(FULL).decode()})
            for _ in range(60):
                await pg.wait_for_timeout(250)
                if await pg.evaluate("()=>!ttBusy&&!!gtfs"):break
            r=await pg.evaluate("()=>({u:window.__u,st:$('gstat').textContent,n:gtfs?gtfs.length:null})")
            t(f'(b) {case}: pobrane {", ".join(exp_urls)}; rozkład wczytany',r['u']==exp_urls and r['st'].startswith('gotowy') and (r['n'] or 0)>=1,r)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
