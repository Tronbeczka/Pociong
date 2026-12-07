# Wersja 209: znaki i światła na mapie nie nakładają się po oddaleniu, jedna ikona świateł na skrzyżowanie przy oddaleniu, ikony z gotowych obrazków.
# APP=/tmp/app/v209.html REF=/tmp/app/v208.html VER="wersja 209" python3 t_v209.py   (REF – wersja do porównania; REF= pomija porównanie)
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
t=T()
APP=os.environ.get('APP','/tmp/app/v209.html');REF=os.environ.get('REF','/tmp/app/v208.html');VER=os.environ.get('VER','wersja 209')
MEAS=r"""async(n)=>{
  const BOX={lights:[-.66,-1,.66,1],stop:[-1.15,-1.15,1.15,1.15],give_way:[-1.22,-.98,1.22,1.13],bump:[-1.26,-1.2,1.26,1.01],works:[-1.26,-1.2,1.26,1.01],accident:[-1.26,-1.2,1.26,1.01],camera:[-1.08,-.78,1.08,.78],crossing:[-.98,-.98,.98,.98]};
  const F=[],tt=[];let ic=0;const nv=typeof drawSignsAll==='function';
  if(nv){const od=drawSignsAll,oR=placeRouteSigns,oA=placeAreaSigns,oi=drawSignIcon;let fr=null;
    placeRouteSigns=function(){const r=oR.apply(this,arguments);fr.R=r.map(o=>[o.k,o.x,o.y,o.u]);return r};
    placeAreaSigns=function(){const r=oA.apply(this,arguments);fr.A=r.map(o=>[o.k,o.x,o.y,o.u,String(o.key)]);return r};
    drawSignIcon=function(){ic++;return oi.apply(this,arguments)};
    drawSignsAll=function(){fr={R:[],A:[]};const t0=performance.now();const r=od.apply(this,arguments);tt.push(performance.now()-t0);fr.keys=[...SGP.cur].map(String);F.push(fr);return r};
    await new Promise(r=>setTimeout(r,n));drawSignsAll=od;placeRouteSigns=oR;placeAreaSigns=oA;drawSignIcon=oi;
  }else{const oA=drawAreaSigns,oR=drawRouteSigns,oi=drawSignIcon;let fr=null,mode='A';
    drawSignIcon=function(k,x,y,u){ic++;if(fr)fr[mode].push([k,x,y,u]);return oi.apply(this,arguments)};
    drawAreaSigns=function(){fr={R:[],A:[]};mode='A';const t0=performance.now();const r=oA.apply(this,arguments);tt.push(performance.now()-t0);return r};
    drawRouteSigns=function(){mode='R';const t0=performance.now();const r=oR.apply(this,arguments);tt[tt.length-1]+=performance.now()-t0;if(fr)F.push(fr);fr=null;return r};
    await new Promise(r=>setTimeout(r,n));drawAreaSigns=oA;drawRouteSigns=oR;drawSignIcon=oi;
  }
  const ov=P=>{let c=0;const B=P.map(p=>{const b=BOX[p[0]]||BOX.lights;return [p[1]+b[0]*p[3],p[2]+b[1]*p[3],p[1]+b[2]*p[3],p[2]+b[3]*p[3]]});
    for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++){const a=B[i],b=B[j];if(Math.min(a[2],b[2])-Math.max(a[0],b[0])>.3&&Math.min(a[3],b[3])-Math.max(a[1],b[1])>.3)c++}return c};
  let ovMax=0,icons=0;for(const f of F){ovMax=Math.max(ovMax,ov(f.R.concat(f.A)));icons=Math.max(icons,f.R.length+f.A.length)}
  let blink=0,ifr=0;if(nv)for(let f=1;f<F.length-1;f++){const a=new Set(F[f-1].keys),b=new Set(F[f].keys);ifr+=b.size;for(const k of a)if(!b.has(k)){for(let j=f+1;j<Math.min(F.length,f+9);j++)if(F[j].keys.includes(k)){blink++;break}}}
  const L=F.length?F[F.length-1]:{R:[],A:[]},s=tt.slice().sort((a,b)=>a-b);
  return {nv,frames:F.length,icons,last:L.R.length+L.A.length,route:L.R.length,lights:L.R.concat(L.A).filter(p=>p[0]==='lights').length,
    clusterIcons:L.A.filter(p=>p[0]==='lights'&&p[4]&&p[4][0]==='c').length,memberIcons:L.A.filter(p=>p[0]==='lights'&&p[4]&&p[4][0]!=='c').length,
    kinds:[...new Set(L.R.concat(L.A).map(p=>p[0]))],ovMax,ovLast:ov(L.R.concat(L.A)),ms_med:+(s[s.length>>1]||0).toFixed(3),ms_p90:+(s[Math.floor(s.length*.9)]||0).toFixed(3),ms_max:+(s[s.length-1]||0).toFixed(2),
    icPerFrame:+(ic/Math.max(1,F.length)).toFixed(2),blink,ifr,routePts:L.R.map(p=>[p[0],+p[1].toFixed(1),+p[2].toFixed(1)]),s:+scaleCur.toFixed(3)}}"""
BENCH=r"""(n)=>{const f=typeof drawSignsAll==='function'?()=>drawSignsAll():()=>{drawAreaSigns();drawRouteSigns()};f();const t0=performance.now();for(let i=0;i<n;i++)f();return +((performance.now()-t0)/n).toFixed(4)}"""
async def measure(pg,cdp,zoom,tilt,n=1500,rot=True,thr=4,wait=2500,shot=None):
    await pg.evaluate("(a)=>{setZoom(a[0]);tiltDeg=a[1];tiltDyn=0;tiltOv=tiltGo=null;try{ovTilt=null}catch(e){}try{tiltLbl()}catch(e){}applyRot();updRecenter()}",[zoom,tilt])
    await pg.wait_for_timeout(wait)
    await pg.evaluate("()=>{sgViewAt={v:-1,lat:0,lon:0}}")   # lista znaków liczona od nowa przy tym przybliżeniu (w obu wersjach – uczciwe porównanie)
    if shot:await pg.screenshot(path=shot)
    await cdp.send('Emulation.setCPUThrottlingRate',{'rate':thr})
    if rot:await pg.evaluate("()=>{window.__rot=setInterval(()=>{tgtRot+=.02},16)}")
    else:await pg.evaluate("()=>{window.__rot=setInterval(()=>{try{needDraw=true}catch(e){}},16)}")
    r=await pg.evaluate(MEAS,n)
    await pg.evaluate("()=>clearInterval(window.__rot)")
    await pg.wait_for_timeout(100)
    r['bench']=await pg.evaluate(BENCH,150)   # ten sam widok: średni czas rozmieszczenia i narysowania znaków (4× wolniejszy procesor)
    await cdp.send('Emulation.setCPUThrottlingRate',{'rate':1})
    return r
async def session(p,app,tag,checks):
    b,pg,logs=await launch(p,lat=51.1095,lon=17.03,app=app)
    await goto(pg,51.1095,17.03,hd=0,speed=0,zoom=1.0,tilt=0,wait=800)
    for _ in range(60):
        if await pg.evaluate("!!(signs&&signs.lights&&signs.lights.length>50)"):break
        await pg.wait_for_timeout(500)
    cdp=await pg.context.new_cdp_session(pg)
    R={'ver':await pg.evaluate("document.getElementById('ver').textContent"),'nl':await pg.evaluate("signs.lights.length")}
    # A: bez trasy, widok z góry, od dużego przybliżenia do mocnego oddalenia (obracanie mapy – rysowanie co klatkę)
    for i,z in enumerate([2,1,.5,.25,.12,.06]):
        R[f'A{z}']=r=await measure(pg,cdp,z,0,shot=f'/tmp/shots/{tag}_A{i}.png');P(tag,'A',z,{k:v for k,v in r.items() if k!='routePts'})
    # B: pochylona mapa (perspektywa)
    for z in (1,.5,.25):
        R[f'B{z}']=r=await measure(pg,cdp,z,50);P(tag,'B',z,{k:v for k,v in r.items() if k!='routePts'})
    # D: płynne oddalanie i przybliżanie (czy ikony nie migają)
    await pg.evaluate("(a)=>{tiltDeg=0;applyRot()}",[0])
    # D (właściwy): pomiar w trakcie płynnej zmiany przybliżenia
    await pg.evaluate("()=>{setZoom(1);updRecenter()}");await pg.wait_for_timeout(1200)
    await pg.evaluate("()=>{let z=1,d=-1;window.__zz=setInterval(()=>{z*=d<0?.985:1/.985;if(z<.12)d=1;if(z>1)d=-1;setZoom(z)},20)}")
    R['D']=r=await pg.evaluate(MEAS,4000)
    await pg.evaluate("()=>clearInterval(window.__zz)");P(tag,'D',{k:v for k,v in r.items() if k!='routePts'})
    # C: trasa przez skrzyżowania ze światłami
    await fix(pg,51.1095,17.03,90,0);await pg.wait_for_timeout(300)
    await plan(pg,51.1117,17.0596);
    for _ in range(40):
        if await pg.evaluate("!!(route&&route.len>0&&!window.preview)"):break
        await pg.wait_for_timeout(500)
    await pg.wait_for_timeout(1500)
    R['rl']=await pg.evaluate("rSigns.filter(s=>s.kind==='lights').length")
    for z in (1,.5,.25,.12):
        R[f'C{z}']=r=await measure(pg,cdp,z,0,rot=False,shot=f'/tmp/shots/{tag}_C{z}.png' if z in (.5,.25,.12) else None);P(tag,'C',z,{k:v for k,v in r.items() if k!='routePts'})
    for z in (.5,.25):
        R[f'Ct{z}']=r=await measure(pg,cdp,z,50,rot=False);P(tag,'Ct',z,{k:v for k,v in r.items() if k!='routePts'})
    if checks:
        # J: jazda po trasie (12 m/s, odczyt GPS co sekundę), mapa pochylona i oddalona – ikony bez nakładania i bez migania
        for z in (.5,.25):
            await pg.evaluate("(z)=>{setZoom(z);tiltDeg=50;tiltDyn=0;applyRot();updRecenter()}",z);await pg.wait_for_timeout(1500)
            await pg.evaluate("""()=>{let al=route.along||0;window.__drv=setInterval(()=>{al+=12;const p=routeAt(route,al),q=routeAt(route,al+8),hd=bear(p[0],p[1],q[0],q[1]);
              window.__T=Math.max((window.__T||Date.now())+1000,Date.now());onPos({coords:{latitude:p[0],longitude:p[1],speed:12,heading:hd,accuracy:5},timestamp:window.__T})},1000)}""")
            await pg.wait_for_timeout(2500)
            R[f'J{z}']=r=await pg.evaluate(MEAS,7000)
            await pg.evaluate("()=>clearInterval(window.__drv)");P(tag,'J',z,{k:v for k,v in r.items() if k!='routePts'})
        # E: ustawienie gęstości znaków
        for dn in ('main','route','off','all'):
            await pg.evaluate("(d)=>{const e=$('sigDens');e.value=d;e.onchange()}",dn)
            R['E'+dn]=r=await measure(pg,cdp,.25,0,n=600,rot=False,wait=800,thr=1);P(tag,'E',dn,r['kinds'],r['route'],r['last'])
        # F: grupy świateł (skrzyżowania)
        R['F']=await pg.evaluate("""()=>{signs.items=null;const I=sgItems(),C=I.filter(i=>i.m),n=C.reduce((a,c)=>a+c.m.length,0),cl=Math.cos(rad(signs.lat||52));
          let maxD=0,maxN=0;for(const c of C){maxN=Math.max(maxN,c.m.length);const L=c.m[0];for(const o of c.m)maxD=Math.max(maxD,Math.hypot((o.lat-c.lat)*111195,(o.lon-c.lon)*111195*cl))}
          const ids=new Set();for(const c of C)for(const o of c.m)ids.add(o.id);
          signs.items=null;const I2=sgItems(),same=JSON.stringify(I2.filter(i=>i.m).map(c=>c.id))===JSON.stringify(C.map(c=>c.id));
          return {lights:signs.lights.length,clusters:C.length,members:n,unique:ids.size,maxN,maxD:+maxD.toFixed(1),same,sprites:SG_SPR.size}}""")
        P(tag,'F',R['F'])
        # G: dwa skrzyżowania blisko na ekranie przy dużym przybliżeniu – pojedyncze światła (jak dawniej)
        c=await pg.evaluate("""()=>{const car=vf.car;let best=null,bd=1e18;for(const i of sgItems())if(i.m&&i.m.length>=3){const d=dist(car.lat,car.lon,i.lat,i.lon);if(d<bd){bd=d;best=i}}return best?{lat:best.lat,lon:best.lon,n:best.m.length}:null}""")
        R['Gc']=c
        if c:
            await pg.evaluate("()=>{try{endNav()}catch(e){}}")
            await goto(pg,c['lat']-0.0004,c['lon'],hd=0,speed=0,zoom=2,tilt=0,wait=800)
            R['G']=r=await measure(pg,cdp,2,0,n=800,rot=False,wait=1200,shot=f'/tmp/shots/{tag}_G.png');P(tag,'G',c,{k:v for k,v in r.items() if k!='routePts'})
    R['logs']=logs[:5]
    await b.close();return R
async def main():
    async with async_playwright() as p:
        N=await session(p,APP,'v209',True)
        O=await session(p,REF,'v208',False) if REF else None
    t(VER,N['ver']==VER,N['ver'])
    for z in (2,1,.5,.25,.12,.06):t(f'widok z góry, przybliżenie {z}: ikony nie nachodzą na siebie (obracanie mapy)',N[f'A{z}']['ovMax']==0,N[f'A{z}'])
    for z in (1,.5,.25):t(f'mapa pochylona, przybliżenie {z}: ikony nie nachodzą na siebie',N[f'B{z}']['ovMax']==0,N[f'B{z}'])
    for z in (1,.5,.25,.12):t(f'z trasą, przybliżenie {z}: ikony nie nachodzą na siebie',N[f'C{z}']['ovMax']==0,N[f'C{z}'])
    for z in (.5,.25):t(f'z trasą, mapa pochylona, przybliżenie {z}: bez nakładania',N[f'Ct{z}']['ovMax']==0,N[f'Ct{z}'])
    t('płynne oddalanie i przybliżanie: bez nakładania',N['D']['ovMax']==0,N['D'])
    for z in (.5,.25):
        J=N[f'J{z}'];t(f'jazda po trasie, przybliżenie {z}: ikony bez nakładania, znaki przy trasie są, migania poniżej 2%',J['ovMax']==0 and J['route']>0 and J['blink']<=max(3,.02*J['ifr']),J)
    t('trasa ma światła po drodze (dane testu)',N['rl']>=3,N['rl'])
    t('przy oddaleniu 0,5 i 0,25 ikony świateł przy trasie są',N['C0.5']['route']>0 and N['C0.25']['route']>0,(N['C0.5']['route'],N['C0.25']['route']))
    t('oddalona mapa nadal pokazuje światła w okolicy (0,25: co najmniej 10 ikon; 0,12: co najmniej 10)',N['A0.25']['lights']>=10 and N['A0.12']['lights']>=10,(N['A0.25']['lights'],N['A0.12']['lights']))
    t('oddalona mapa: światła skrzyżowań jako jedna ikona (bez pojedynczych węzłów)',N['A0.25']['memberIcons']==0 and N['A0.12']['memberIcons']==0 and N['A0.25']['clusterIcons']>0,(N['A0.25'],N['A0.12']))
    if N.get('G'):t('duże przybliżenie przy skrzyżowaniu: światła osobno, jak dawniej',N['G']['memberIcons']>=2,N['G'])
    rot=[N[f'A{z}'] for z in (1,.5,.25,.12)]
    bl=sum(r['blink'] for r in rot);fr=sum(r['ifr'] for r in rot)
    t('obracanie mapy: ikony nie migają (znikają i wracają) – poniżej 1% ikono-klatek',bl<=max(2,.01*fr),(bl,fr))
    t('płynna zmiana przybliżenia: migania poniżej 2% ikono-klatek',N['D']['blink']<=max(3,.02*N['D']['ifr']),(N['D']['blink'],N['D']['ifr']))
    t('ikony z gotowych obrazków: kształty nie są rysowane co klatkę',all(N[f'A{z}']['icPerFrame']<=.5 for z in (1,.5,.25,.12)),[N[f'A{z}']['icPerFrame'] for z in (1,.5,.25,.12)])
    F=N['F'];t('grupy świateł: każde światło w dokładnie jednej grupie, grupy niewielkie (≤ 45 m od środka), stałe',F['members']==F['lights']==F['unique'] and F['maxD']<=45 and F['same'],F)
    t('gotowych obrazków niewiele (≤ 120)',F['sprites']<=120,F['sprites'])
    A=N['A0.12'];t('oddalenie 0,12 (ok. 0,34 px/m): z okolicy tylko światła i STOP, bez drobnych znaków',set(A['kinds'])<={'lights','stop'},A['kinds'])
    A=N['A0.06'];t('mocne oddalenie 0,06: tylko światła, rzadko (≤ 90 ikon)',set(A['kinds'])<={'lights'} and A['last']<=90,(A['kinds'],A['last']))
    E=N;t('gęstość „główne”: tylko światła i STOP',set(E['Emain']['kinds'])<={'lights','stop'},E['Emain']['kinds'])
    t('gęstość „tylko trasa”: bez znaków z okolicy',E['Eroute']['last']==E['Eroute']['route'],(E['Eroute']['last'],E['Eroute']['route']))
    t('gęstość „wyłączone”: bez znaków',E['Eoff']['last']==0,E['Eoff'])
    t('bez błędów strony',not N['logs'],N['logs'])
    if O:
        P('porównanie (ikony, nakładające się pary w najgorszej klatce, ms mediana/p90 przy 4× wolniejszym CPU):')
        for k in ['A2','A1','A0.5','A0.25','A0.12','A0.06','B1','B0.5','B0.25','C1','C0.5','C0.25','C0.12','D']:
            P(f'  {k:6s} v208: {O[k]["last"]:3d} ikon, {O[k]["ovMax"]:3d} par, {O[k].get("bench",0):.3f} ms   v209: {N[k]["last"]:3d} ikon, {N[k]["ovMax"]:3d} par, {N[k].get("bench",0):.3f} ms')
        tm=lambda R,ks:sum(R[k]['bench'] for k in ks)
        ks=['A0.5','A0.25','A0.12','A0.06','B0.5','B0.25','C0.5','C0.25','C0.12']
        t('rysowanie znaków przy oddalonej mapie szybsze niż w v208 (suma średnich czasów, ten sam widok)',tm(N,ks)<tm(O,ks),(round(tm(N,ks),3),round(tm(O,ks),3)))
        # przy dużym przybliżeniu znaki na trasie w tych samych miejscach co dawniej
        o=O['C1']['routePts'];n=N['C1']['routePts']
        okp=all(any(a[0]==b[0] and abs(a[1]-b[1])<=1 and abs(a[2]-b[2])<=1 for b in o) for a in n)
        t('przybliżona mapa z trasą: ikony przy trasie w tych samych miejscach co w v208',okp and len(n)>=len(o)-2,(len(n),len(o),n[:4],o[:4]))
    t.end()
asyncio.run(main())
