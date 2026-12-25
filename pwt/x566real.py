# jednorazowe sprawdzenie na prawdziwym rozkładzie: pełny polish_trains.zip i pt_app.zip (tools/gtfs_slim.py) dają w aplikacji dokładnie to samo
# (kursy, godziny, przystanki, odległości wzdłuż torów, tory) – dla kilku miejsc i godzin. Użycie: python3 x566real.py APP FULL.zip SLIM.zip
import asyncio,sys,os,json,time
sys.path.insert(0,'/tmp/pwt')
from h import *
APP,FULL,SLIM=sys.argv[1],sys.argv[2],sys.argv[3]
async def zipr(route,req):
    f=FULL if req.url.endswith('/full.zip') else SLIM
    await route.fulfill(status=200,content_type='application/zip',body=open(f,'rb').read(),headers={'Access-Control-Allow-Origin':'*'})
CMP="""async(a)=>{const want=['stops.txt','trips.txt','routes.txt','stop_times.txt','calendar.txt','calendar_dates.txt','shapes.txt','shapes_d.txt'];
  const load=async u=>{const b=new Uint8Array(await (await fetch(u)).arrayBuffer());const z=fflate.unzipSync(b,{filter:e=>want.includes(e.name)}),f={};for(const k in z)f[k]=fflate.strFromU8(z[k]);return f};
  const t0=performance.now();const F=await load('https://zip.test/full.zip');const t1=performance.now();const S=await load('https://zip.test/slim.zip');const t2=performance.now();
  const res=[];
  for(const c of a.cases){const now=new Date(c.t),C={lat:c.lat,lon:c.lon,r:150000};
    const q0=performance.now(),A=await buildGtfs(F,now,C),q1=performance.now(),B=await buildGtfs(S,now,C),q2=performance.now();
    const sa=JSON.stringify(A.trips),sb=JSON.stringify(B.trips);
    let shDiff=0;const ka=Object.keys(A.shapes).sort(),kb=Object.keys(B.shapes).sort();
    if(ka.join()!==kb.join())shDiff=-1;else for(const k of ka){const p=A.shapes[k],q=B.shapes[k];if(p.length!==q.length){shDiff++;continue}for(let i=0;i<p.length;i++)if(p[i]!==q[i]){shDiff++;break}}
    res.push({c:c.n,trips:A.trips.length,same:sa===sb,shapes:ka.length,shDiff,msA:Math.round(q1-q0),msB:Math.round(q2-q1)})}
  return {unzipFull:Math.round(t1-t0),unzipSlim:Math.round(t2-t1),lenF:Object.values(F).reduce((s,x)=>s+x.length,0),lenS:Object.values(S).reduce((s,x)=>s+x.length,0),res}}"""
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://zip.test/**',zipr)])
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=400)
        cases=[{'n':'Wrocław 25.12 9:30','t':'2026-12-25T09:30:00+01:00','lat':51.1079,'lon':17.0385},
               {'n':'Warszawa 27.12 18:00','t':'2026-12-27T18:00:00+01:00','lat':52.2297,'lon':21.0122},
               {'n':'Kraków 31.12 23:50','t':'2026-12-31T23:50:00+01:00','lat':50.0647,'lon':19.9450},
               {'n':'Gdańsk 6.01 7:00','t':'2027-01-06T07:00:00+01:00','lat':54.3520,'lon':18.6466},
               {'n':'Poznań 14.01 16:30','t':'2027-01-14T16:30:00+01:00','lat':52.4064,'lon':16.9252}]
        r=await pg.evaluate(CMP,{'cases':cases})
        print(json.dumps({k:v for k,v in r.items() if k!='res'},ensure_ascii=False))
        for x in r['res']:print(' ',json.dumps(x,ensure_ascii=False))
        ok=all(x['same'] and x['shDiff']==0 and x['trips']>0 for x in r['res'])
        print('WYNIK:', 'te same dane' if ok else 'RÓŻNICE!')
        print('błędy:',[l for l in logs if 'pageerror' in l][:3])
        await b.close()
asyncio.run(main())
