# Wersja 210: fotoradary, zdarzenia, znaki i światła, parkingi i stacje w jednym układzie bez nakładania się; ikonki omijają znaki przejazdów, ich etykiety i szpilki.
# APP=/tmp/app/v210.html REF=/tmp/app/v209.html VER="wersja 210" python3 t_v210.py   (REF= pomija porównanie z poprzednią wersją)
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
t=T()
APP=os.environ.get('APP','/tmp/app/v210.html');REF=os.environ.get('REF','/tmp/app/v209.html');VER=os.environ.get('VER','wersja 210')
XC=(51.1228,17.0222)   # w pobliżu kilku przejazdów kolejowych (Wrocław, Nadodrze)
# rysowanie przejazdów w jednej klatce: znaki (id, położenie), kropki, etykiety (pierwsze linie)
XREC=r"""()=>{const R={marks:[],dots:[],labs:[]};const om=drawXMark,od=drawXDot;
  drawXMark=function(o,rank){R.marks.push([o.c.id,+o.p.x.toFixed(1),+o.p.y.toFixed(1)]);return om.apply(this,arguments)};
  drawXDot=function(o,big){R.dots.push([o.c.id,!!big,+o.p.x.toFixed(1),+o.p.y.toFixed(1)]);return od.apply(this,arguments)};
  const ft=CanvasRenderingContext2D.prototype.fillText;mx.fillText=function(t,x,y){if(/^Przejazd|^bez zapór/.test(t))R.labs.push([t,+x.toFixed(1),+y.toFixed(1)]);return ft.apply(this,arguments)};
  try{drawMarkers()}finally{drawXMark=om;drawXDot=od;delete mx.fillText}
  R.marks.sort();R.dots.sort();R.labs.sort();return R}"""
# pomiar w v210: wszystkie ikonki w każdej klatce (prostokąty), miejsca zajęte przez przejazdy, fotoradary na ekranie
MEAS=r"""async(n)=>{
  const BOX={lights:[-.66,-1,.66,1],stop:[-1.15,-1.15,1.15,1.15],give_way:[-1.22,-.98,1.22,1.13],bump:[-1.26,-1.2,1.26,1.01],works:[-1.26,-1.2,1.26,1.01],accident:[-1.26,-1.2,1.26,1.01],camera:[-1.08,-.78,1.08,.78],crossing:[-.98,-.98,.98,.98]};
  const sb=p=>{const b=BOX[p.k]||BOX.lights;return [p.x+b[0]*p.u,p.y+b[1]*p.u,p.x+b[2]*p.u,p.y+b[3]*p.u]};
  const F=[];let fr=null,obs=null;const o={};for(const k of ['placeCams','placeEvents','placeRouteSigns','placePoi','placeAreaSigns','drawSignsAll','xObst','camLab'])o[k]=window[k];
  camLab=function(it){const w=camLabW(it.lab)/2+2.5;fr.L.push({b:[it.x-w,it.y+it.u+2.5,it.x+w,it.y+it.u+16.5],t:it.lab});return o.camLab.apply(this,arguments)};
  placeCams=function(){const r=o.placeCams();fr.C=r.map(c=>({b:c.box.slice(),key:c.key}));return r};
  placeEvents=function(){const r=o.placeEvents();fr.E=r.map(c=>({b:c.box.slice(),key:c.key}));return r};
  placeRouteSigns=function(){const r=o.placeRouteSigns();fr.R=r.map(c=>({b:sb(c),k:c.k}));return r};
  placePoi=function(){const r=o.placePoi();fr.P=r.map(c=>({b:c.box.slice(),key:c.key}));return r};
  placeAreaSigns=function(){const r=o.placeAreaSigns();fr.A=r.map(c=>({b:sb(c),k:c.k,key:String(c.key)}));return r};
  xObst=function(){const r=o.xObst.apply(this,arguments);obs=(SGP.obs||[]).map(b=>b.slice());return r};
  drawSignsAll=function(){fr={C:[],E:[],R:[],P:[],A:[],L:[],O:obs||[]};obs=null;const r=o.drawSignsAll();fr.keys=[...SGP.cur].map(String);F.push(fr);return r};
  await new Promise(r=>setTimeout(r,n));for(const k in o)window[k]=o[k];
  const ov=(a,b)=>Math.min(a[2],b[2])-Math.max(a[0],b[0])>.3&&Math.min(a[3],b[3])-Math.max(a[1],b[1])>.3;
  let ovMax=0,obsHit=0,obsHitEx=null;
  for(const f of F){const all=[...f.C,...f.E,...f.R,...f.P,...f.A,...f.L];let c=0;for(let i=0;i<all.length;i++)for(let j=i+1;j<all.length;j++)if(ov(all[i].b,all[j].b))c++;ovMax=Math.max(ovMax,c);
    for(const s of [...f.R,...f.P,...f.A,...f.L])for(const b of f.O)if(ov(s.b,b)){obsHit++;if(!obsHitEx)obsHitEx=[s,b]}}
  let blink=0,ifr=0;for(let i=1;i<F.length-1;i++){const a=new Set(F[i-1].keys),b=new Set(F[i].keys);ifr+=b.size;for(const k of a)if(!b.has(k)){for(let j=i+1;j<Math.min(F.length,i+9);j++)if(F[j].keys.includes(k)){blink++;break}}}
  const L=F.length?F[F.length-1]:{C:[],E:[],R:[],P:[],A:[],L:[],O:[],keys:[]};let labs=0;for(const f of F)labs=Math.max(labs,f.L.length);
  // fotoradary na ekranie: każdy postawiony albo zasłonięty przez inny postawiony fotoradar (pierwszeństwo fotoradarów przed resztą)
  let camMiss=0;const W=innerWidth,H=innerHeight;
  if($('camShow').checked)for(const c of cams){const q=proj(c.lat,c.lon);if(!q||q.x<-30||q.x>W+30||q.y<-30||q.y>H+30)continue;if(scaleCur<.03&&!(route&&routeHaz(c)===true))continue;
    if(L.keys.includes('cam'+c.id))continue;const u=Math.max(10,Math.min(16,12*q.k)),b=[q.x-u*1.1-3.6,q.y-u*1.1-3.6,q.x+u*1.1+3.6,q.y+u*1.1+3.6];
    if(!L.C.some(p=>ov(p.b,b)))camMiss++}
  return {frames:F.length,labs,ovMax,obsHit,obsHitEx,blink,ifr,cams:L.C.length,ev:L.E.length,route:L.R.length,poi:L.P.length,area:L.A.length,obs:L.O.length,camMiss,keys:L.keys,s:+scaleCur.toFixed(3)}}"""
BENCH9=r"""(n)=>{const f=()=>{drawSignsAll();drawPoi();drawEvents();drawCams()};f();const t0=performance.now();for(let i=0;i<n;i++)f();return +((performance.now()-t0)/n).toFixed(4)}"""
BENCH10=r"""(n)=>{let ob=null;const ox=xObst;xObst=function(){const r=ox.apply(this,arguments);ob=(SGP.obs||[]).map(b=>b.slice());return r};drawMarkers();xObst=ox;
  const f=()=>{SGP.obs=ob;drawSignsAll()};f();const t0=performance.now();for(let i=0;i<n;i++)f();return +((performance.now()-t0)/n).toFixed(4)}"""
async def view(pg,z,tilt,wait=1500):
    await pg.evaluate("(a)=>{setZoom(a[0]);tiltDeg=a[1];tiltDyn=0;tiltOv=tiltGo=null;try{ovTilt=null}catch(e){}try{tiltLbl()}catch(e){}applyRot();updRecenter()}",[z,tilt])
    await pg.wait_for_timeout(wait)
    for _ in range(25):   # aż widok przestanie się przesuwać (porównanie położeń między wersjami)
        a=await pg.evaluate("()=>vf?[vf.s,vf.cam.lat,vf.cam.lon,curRot]:null");await pg.wait_for_timeout(200)
        b=await pg.evaluate("()=>vf?[vf.s,vf.cam.lat,vf.cam.lon,curRot]:null")
        if a and b and abs(a[0]-b[0])<1e-4*a[0] and abs(a[1]-b[1])<2e-7 and abs(a[2]-b[2])<2e-7 and abs(a[3]-b[3])<.01:break
async def layers(pg,on):
    await pg.evaluate("(on)=>{const d=$('sigDens');d.value=on?'all':'off';d.onchange();for(const id of ['camShow','evShow']){const e=$(id);if(e.checked!==on){e.checked=on;e.onchange&&e.onchange()}}}",on)
async def session(p,app,tag,full):
    b,pg,logs=await launch(p,lat=XC[0],lon=XC[1],app=app)   # GPS przeglądarki w tym samym miejscu (inaczej auto wraca do miejsca startu)
    await goto(pg,XC[0],XC[1],hd=0,speed=0,zoom=1.0,tilt=0,wait=800)
    for _ in range(60):
        if await pg.evaluate("!!(signs&&signs.lights&&signs.lights.length>50&&xAll.size>100)"):break
        await pg.wait_for_timeout(500)
    R={'ver':await pg.evaluate("document.getElementById('ver').textContent")}
    # 1) przejazdy rysowane tak samo jak dawniej (drobne ikonki wyłączone)
    await layers(pg,False)
    for z in (1,.5,.25):
        for tl in (0,50):
            await view(pg,z,tl);R[f'X{z}_{tl}']=await pg.evaluate(XREC)
    if full is None:
        await b.close();return R
    cdp=await pg.context.new_cdp_session(pg)
    # 2) wszystkie warstwy: fotoradary (testowe – w danych testu ich nie ma), zdarzenia, trasa z parkingami i stacjami
    X=await pg.evaluate("""(c)=>[...xAll.values()].map(x=>[dist(c[0],c[1],x.lat,x.lon),x.lat,x.lon]).sort((a,b)=>a[0]-b[0]).slice(0,4)""",list(XC))
    L=await pg.evaluate("""(c)=>sgItems().filter(i=>i.m&&i.m.length>=2).map(i=>[dist(c[0],c[1],i.lat,i.lon),i.lat,i.lon]).sort((a,b)=>a[0]-b[0]).slice(0,3)""",list(XC))
    R['X']=X;R['L']=L
    await pg.evaluate("""(a)=>{const [X,L]=a,list=[];let id=990001;
      list.push({id:id++,lat:X[0][1],lon:X[0][2],dir:null,ms:'50',avg:false,role:''});            // fotoradar dokładnie na przejeździe
      list.push({id:id++,lat:X[0][1]+.00012,lon:X[0][2],dir:null,ms:'50',avg:false,role:''});     // drugi 13 m dalej (przy oddaleniu się nakładają)
      list.push({id:id++,lat:L[0][1],lon:L[0][2]+.0002,dir:null,ms:'50',avg:true,role:'from'});   // odcinkowy przy skrzyżowaniu ze światłami (z podpisem)
      list.push({id:id++,lat:L[1][1],lon:L[1][2],dir:null,ms:'50',avg:false,role:''});           // na środku skrzyżowania ze światłami
      const c=a[2];list.push({id:id++,lat:c[0]+.0001,lon:c[1]+.0005,dir:null,ms:'50',avg:true,role:'to'});   // odcinkowy obok auta (z podpisem)
      camCells.set('test',{ok:true,next:1e15,list});camRebuild();
      evMine.push({id:'tx1',ty:'xfail',lat:X[1][1],lon:X[1][2],t:Date.now()});                    // awaria przejazdu – na samym przejeździe
      evMine.push({id:'tx2',ty:'accident',lat:c[0]+.00025,lon:c[1]-.0002,t:Date.now()});         // wypadek obok auta
      evMine.push({id:'tx3',ty:'police',lat:c[0]-.0002,lon:c[1]+.0003,t:Date.now()});
      evMine.push({id:'tx4',ty:'works',lat:L[0][1]+.0001,lon:L[0][2],t:Date.now()});             // roboty przy skrzyżowaniu ze światłami
    }""",[X,L,list(XC)])
    await layers(pg,True)
    await fix(pg,XC[0],XC[1],0,0);await pg.wait_for_timeout(300)
    await plan(pg,51.1335,17.0330)
    for _ in range(40):
        if await pg.evaluate("!!(route&&route.len>0)"):break
        await pg.wait_for_timeout(500)
    await pg.wait_for_timeout(1500)
    # parkingi i stacje przy trasie (lokalne dane testu ich nie zwracają) – kilka w pobliżu, w tym jeden przy etykiecie przejazdu
    await pg.evaluate("""(a)=>{const [X,L,c]=a;poi=[{id:880001,kind:'parking',lat:c[0]+.0006,lon:c[1]+.0004},{id:880002,kind:'fuel',lat:c[0]-.0005,lon:c[1]+.0008},
      {id:880003,kind:'charge',lat:c[0]+.0009,lon:c[1]-.0006},{id:880004,kind:'parking',lat:X[0][1]-.0002,lon:X[0][2]},{id:880005,kind:'parking',lat:L[0][1],lon:L[0][2]-.0002}];window._poiR=route}""",[X,L,list(XC)])
    for i in range(6):   # odczyty GPS: znaki na trasie liczą się przy każdym odczycie
        await fix(pg,XC[0],XC[1],0,0);await pg.wait_for_timeout(700)
    R['poiN']=await pg.evaluate("poi.length");R['rs']=await pg.evaluate("rSigns.length")
    for z in (1,.5,.25,.12):
        for tl in (0,50):
            await view(pg,z,tl,wait=1800)
            if tl==0 and z in (.5,.25):await pg.screenshot(path=f'/tmp/shots/{tag}_all{z}.png')
            await cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
            if not full:   # poprzednia wersja: tylko czas rysowania ikonek w tym samym widoku
                R[f'M{z}_{tl}']={'bench':await pg.evaluate(BENCH9,120)};await cdp.send('Emulation.setCPUThrottlingRate',{'rate':1});continue
            await pg.evaluate("()=>{window.__rot=setInterval(()=>{tgtRot+=.015},16)}")
            r=await pg.evaluate(MEAS,1400)
            await pg.evaluate("()=>clearInterval(window.__rot)");await pg.wait_for_timeout(150)
            r['bench']=await pg.evaluate(BENCH10 if 'drawCams' not in await pg.evaluate("Object.keys(window).filter(k=>k==='drawCams').join()") else BENCH9,120)
            await cdp.send('Emulation.setCPUThrottlingRate',{'rate':1})
            R[f'M{z}_{tl}']=r;P(tag,'M',z,tl,{k:v for k,v in r.items() if k not in ('keys',)})
    if not full:
        await b.close();return R
    # 3) zdarzenie „awaria przejazdu” na samym przejeździe jest widoczne (ma pierwszeństwo przed znakiem przejazdu)
    await view(pg,1,0,wait=1500);R['kx']=await pg.evaluate("()=>[...SGP.cur].map(String)")
    R['logs']=logs[:5]
    await b.close();return R
async def main():
    async with async_playwright() as p:
        N=await session(p,APP,'v210',True)
        O=await session(p,REF,'v209',False) if REF else None   # False: przejazdy i czasy rysowania w tych samych widokach
    t(VER,N['ver']==VER,N['ver'])
    if O:
        def same_x(a,b):   # te same przejazdy, kropki i etykiety; położenia do 1,5 px (widok po ustaleniu się kamery)
            if [m[0] for m in a['marks']]!=[m[0] for m in b['marks']] or [d[:2] for d in a['dots']]!=[d[:2] for d in b['dots']] or [l[0] for l in a['labs']]!=[l[0] for l in b['labs']]:return False
            return all(abs(p[i]-q[i])<=1.5 for p,q in zip(a['marks'],b['marks']) for i in (1,2)) and all(abs(p[i]-q[i])<=1.5 for p,q in zip(a['labs'],b['labs']) for i in (1,2)) and all(abs(p[i]-q[i])<=1.5 for p,q in zip(a['dots'],b['dots']) for i in (2,3))
        for k in [k for k in N if k.startswith('X') and '_' in k]:
            same=same_x(N[k],O[k]);t(f'przejazdy narysowane tak samo jak w v209 ({k}: {len(N[k]["marks"])} znaków, {len(N[k]["dots"])} kropek, {len(N[k]["labs"])} etykiet)',same,(N[k],O[k]) if not same else '')
        t('w widokach testu są znaki przejazdów i etykiety',sum(len(N[k]['marks']) for k in N if k.startswith('X') and '_' in k)>0 and sum(len(N[k]['labs']) for k in N if k.startswith('X') and '_' in k)>0)
    M=[N[k] for k in N if k.startswith('M')]
    t('dane testu: trasa ze znakami i parkingami/stacjami',N['rs']>0 and N['poiN']>0,(N['rs'],N['poiN']))
    for k in [k for k in N if k.startswith('M')]:
        r=N[k];t(f'{k}: żadne ikonki nie nachodzą na siebie',r['ovMax']==0,r)
        t(f'{k}: znaki, parkingi, stacje i podpisy fotoradarów nie zasłaniają znaków przejazdów, etykiet i szpilek',r['obsHit']==0,r['obsHitEx'])
        t(f'{k}: każdy fotoradar na ekranie widoczny albo zasłonięty tylko innym fotoradarem',r['camMiss']==0,r)
    t('fotoradary, zdarzenia, znaki i parkingi/stacje pojawiają się w widokach',max(r['cams'] for r in M)>=3 and max(r['ev'] for r in M)>=2 and max(r['route'] for r in M)>0 and max(r['poi'] for r in M)>0 and max(r['area'] for r in M)>0,[(r['cams'],r['ev'],r['route'],r['poi'],r['area']) for r in M])
    t('podpis odcinkowego pomiaru widać, gdy jest miejsce',max(r['labs'] for r in M)>=1,[r['labs'] for r in M])
    t('awaria przejazdu na samym przejeździe jest widoczna',any(k=='evtx1' for k in N['kx']) or any('evtx1' in r['keys'] for r in M),N['kx'][:20])
    t('fotoradar na samym przejeździe jest widoczny',any('cam990001' in r['keys'] for r in M),[r['keys'][:8] for r in M[:2]])
    bl=sum(r['blink'] for r in M);fr=sum(r['ifr'] for r in M)
    t('obracanie mapy: ikonki nie migają (poniżej 1% ikono-klatek)',bl<=max(3,.01*fr),(bl,fr))
    t('bez błędów strony',not N['logs'],N['logs'])
    P('czasy (ms na klatkę, 4× wolniejszy procesor):',[(k,N[k]['bench'],O[k]['bench'] if O else None) for k in N if k.startswith('M')])
    if O:
        sn=sum(N[k]['bench'] for k in N if k.startswith('M'));so=sum(O[k]['bench'] for k in O if k.startswith('M'))
        t('rysowanie ikonek nie wolniejsze niż w v209 (suma czasów w tych samych widokach)',sn<=so*1.1+.1,(round(sn,3),round(so,3)))
    t.end()
asyncio.run(main())
