# Wersja 225: auto dopasowane do drogi (na zdjęciach prawdziwy rozmiar, najmniej 12 px), bliższe przybliżenie (na zdjęciach do 40 px/m),
# auto widziane z góry zamiast strzałki (widok z góry; mapa obrócona / przesunięta – auto w bok ekranu).
# Zdjęcia: generator z t_v221 (wysoka rozdzielczość w całym widoku).
# APP=/tmp/app/v225.html VER="wersja 225" python3 t_v225.py
import asyncio,sys,os,json,math,io,re,time
sys.path.insert(0,'/tmp/pwt')
from h import *
import t_v221 as G
t=T()
APP=os.environ.get('APP','/tmp/app/v225.html');VER=os.environ.get('VER','wersja 225')
REQ=[]
async def geo(route,req):
    REQ.append(req.url)
    return await G.geo(route,req)
CAR="""()=>{const e=$('carIcon'),tw=$('carTopW'),top=getComputedStyle(tw).display!=='none',g=carGeo,q=g&&proj(g.lat,g.lon),r=e.getBoundingClientRect();
  let quad=null;if(top){const t=$('carTop'),D=carTopD,M=new DOMMatrix(getComputedStyle(t).transform),rc=$('carWrap').getBoundingClientRect(),m=D.m;
    const P=(u,v)=>{const p=M.transformPoint(new DOMPoint(u,v));return [p.x+rc.left,p.y+rc.top]};quad={fl:P(m,m),fr:P(m+D.Wu,m),rl:P(m,m+D.Lu),rr:P(m+D.Wu,m+D.Lu),W:D.W,L:D.L}}
  return {s:scaleCur,vs:vf&&vf.s,k:q?q.k:null,q:q?[q.x,q.y]:null,top,vis:getComputedStyle(e).visibility,cls:e.className,w:parseFloat(e.style.width)||e.offsetWidth,bw:r.width,quad,hd:carHdG,lastH,curRot,tilt:tiltDeg,show:ortoShow,on:ortoOn,
    arrow:getComputedStyle(e,'::after').content}}"""
def qinfo(c):
    Q=c['quad'];fl,fr,rl,rr=Q['fl'],Q['fr'],Q['rl'],Q['rr']
    W=math.hypot(fr[0]-fl[0],fr[1]-fl[1]);L=math.hypot(rl[0]-fl[0],rl[1]-fl[1])
    cx=(fl[0]+rr[0])/2;cy=(fl[1]+rr[1])/2
    fx=(fl[0]+fr[0])/2-cx;fy=(fl[1]+fr[1])/2-cy;ang=math.degrees(math.atan2(fx,-fy))   # kierunek przodu auta na ekranie (0 = do góry, + w prawo)
    return W,L,cx,cy,ang
async def boot(p,la,lo,ls):
    b,pg,logs=await launch(p,lat=la,lon=lo,app=APP,ls=ls)
    await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
    await pg.reload(wait_until='load');await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
    return b,pg,logs
async def main():
    async with async_playwright() as p:
        la,lo,hd,tg=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        G.M['hr']='full'
        b,pg,logs=await boot(p,la,lo,{'ortoOn':'true','wxMap':'false'})
        await goto(pg,la,lo,hd=hd,speed=0,zoom=1.0,tilt=50,wait=1500)
        await G.waitHR(pg,40);await pg.wait_for_timeout(800)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        # --- 1) 3D, widok jazdy, zdjęcia: mała ikona auta (prawdziwy rozmiar, najmniej 12 px) ---
        c=await pg.evaluate(CAR);P('3D 2,8 px/m:',{k:c[k] for k in ('s','k','top','vis','w','bw','show')})
        CM=await pg.evaluate("typeof CARMIN!=='undefined'?CARMIN:12")   # najmniejsza szerokość auta (wersja 225: 12 px, od 226: 20 px)
        exp=max(CM,1.8*c['vs']*c['k'])/.76
        t('zdjęcia, 3D (2,8 px/m): ikona auta z tyłu, szerokość dopasowana do drogi (najmniej %d px auta = %.1f px ikony; dotąd ok. 96 px)'%(CM,exp),c['show'] and not c['top'] and c['vis']=='visible' and abs(c['w']-exp)<.3 and c['bw']<exp+2,c)
        await pg.screenshot(path='/tmp/shots/v225_3d.png')
        # --- 2) bliższe przybliżenie: przycisk „+” do 40 px/m, dalej nie; „−” działa od razu ---
        ss=[]
        for i in range(12):
            await pg.evaluate("()=>$('zin').onclick()");await pg.wait_for_timeout(700);ss.append(round(await pg.evaluate("scaleTgt"),2))
        P('„+”:',ss)
        t('na zdjęciach przybliżenie do 40 px/m (dotąd 5)',max(ss)==40 and ss[-1]==40 and ss[0]<ss[1]<ss[2],ss)
        await pg.evaluate("()=>$('zout').onclick()");await pg.wait_for_timeout(300);s1=await pg.evaluate("scaleTgt")
        t('„−” przy największym przybliżeniu od razu oddala (40 → %.1f px/m)'%s1,abs(s1-40/1.45)<.5,s1)
        await pg.evaluate("()=>{setZoom(20/scaleBase)}");await pg.wait_for_timeout(3000);await G.waitHR(pg,30);await pg.wait_for_timeout(600)
        c=await pg.evaluate(CAR);exp=max(12,1.8*c['vs']*c['k'])/.76
        P('3D 20 px/m:',{k:c[k] for k in ('s','k','top','w','bw')})
        t('zdjęcia, 3D (20 px/m): ikona w prawdziwym rozmiarze (auto 1,8 m = %.1f px)'%(exp*.76),not c['top'] and abs(c['w']-exp)<.3 and c['w']*.76>30,c)
        await pg.screenshot(path='/tmp/shots/v225_3d20.png')
        hz=await pg.evaluate("()=>{const S=$('rot').clientWidth,sh=vShift(S,vd.s,vd.cam),P=hrPlan(vd.cam,vd.s,S,vd.kx,sh,tiltDeg>8?1.25:1);return {z:P.z,zb:P.zb}}")
        REQ.clear();await pg.evaluate("()=>{setZoom(40/scaleBase)}");await pg.wait_for_timeout(3000);await G.waitHR(pg,30)
        hz2=await pg.evaluate("()=>{const S=$('rot').clientWidth,sh=vShift(S,vd.s,vd.cam),P=hrPlan(vd.cam,vd.s,S,vd.kx,sh,tiltDeg>8?1.25:1);return {z:P.z,zb:P.zb,s:vd.s}}")
        nstd=len([u for u in REQ if 'StandardResolution' in u])
        P('ostre zdjęcia przy 20 i 40 px/m:',hz,hz2,'zapytania o zwykłe',nstd)
        t('przy dużym przybliżeniu najostrzejsze zdjęcia (poziom 16, baza 15), bez zwykłych',hz['z']==16 and hz2['z']==16 and hz2['zb']==15 and nstd==0,(hz,hz2,nstd))
        # --- 3) widok z góry: auto z góry w prawdziwym rozmiarze, na swoim miejscu i w kierunku jazdy ---
        await pg.evaluate("()=>{setZoom(20/scaleBase)}");await cam(pg,None,0);await pg.wait_for_timeout(3000)
        c=await pg.evaluate(CAR);W,L,cx,cy,ang=qinfo(c);sa=((c['lastH']+c['curRot'])+540)%360-180
        P('2D 20 px/m:',{k:c[k] for k in ('s','top','vis','hd','lastH','curRot')},'szer.',round(W,2),'dł.',round(L,2),'środek',(round(cx,1),round(cy,1)),'rzut auta',c['q'],'kąt',round(ang,1),'oczek.',round(sa,1))
        t('widok z góry: auto z góry (ikona z tyłu ukryta)',c['top'] and c['vis']=='hidden',c)
        t('widok z góry: prawdziwy rozmiar auta (1,8 × 4,7 m przy 20 px/m: 36 × 94 px, ±1 px)',abs(W-1.8*c['vs'])<=1 and abs(L-4.7*c['vs'])<=1,(W,L,c['vs']))
        t('widok z góry: środek auta w jego miejscu na mapie (±1 px), przodem w kierunku jazdy (±2°)',math.hypot(cx-c['q'][0],cy-c['q'][1])<=1 and abs(((ang-sa)+540)%360-180)<=2,(cx,cy,c['q'],ang,sa))
        await pg.screenshot(path='/tmp/shots/v225_2d20.png')
        await pg.evaluate("()=>{setZoom(2.8/scaleBase)}");await pg.wait_for_timeout(2500)
        c=await pg.evaluate(CAR);W,L,cx,cy,ang=qinfo(c)
        P('2D 2,8 px/m:',round(W,2),round(L,2))
        t('widok z góry, 2,8 px/m: auto najmniej %d px szerokości (proporcje zachowane)'%CM,c['top'] and abs(W-CM)<=.6 and abs(L/W-4.7/1.8)<.05,(W,L))
        await pg.screenshot(path='/tmp/shots/v225_2d28.png')
        # --- 4) mapa przesunięta i obrócona: auto z góry zamiast strzałki, z histerezą ---
        await cam(pg,1.0,50);await pg.wait_for_timeout(2500)
        await pg.evaluate("()=>{enterFree();panN+=15}");await pg.wait_for_timeout(1500)
        c0=await pg.evaluate(CAR)
        await pg.evaluate("()=>{tgtRot+=100;curRot+=100;rotOff+=100}");await pg.wait_for_timeout(1500)
        c=await pg.evaluate(CAR);W,L,cx,cy,ang=qinfo(c) if c['quad'] else (0,0,0,0,0)
        sa=((c['lastH']+c['curRot'])+540)%360-180
        P('obrót o 100°:',{k:c[k] for k in ('top','vis','cls','arrow')},'kąt auta',round(ang,1),'oczek.',round(sa,1))
        t('mapa przesunięta (bez obrotu): auto z tyłu, jak dotąd',not c0['top'] and c0['vis']=='visible',c0)
        t('mapa przesunięta i obrócona o 100°: auto z góry leżące na drodze, nie strzałka',c['top'] and c['vis']=='hidden' and 'top' not in c['cls'].split() and abs(((ang-sa)+540)%360-180)<=3,(c,ang,sa))
        await pg.screenshot(path='/tmp/shots/v225_rot.png')
        await pg.evaluate("()=>{tgtRot-=45;curRot-=45;rotOff-=45}");await pg.wait_for_timeout(800)
        h1=await pg.evaluate(CAR)
        await pg.evaluate("()=>{tgtRot-=20;curRot-=20;rotOff-=20}");await pg.wait_for_timeout(800)
        h2=await pg.evaluate(CAR)
        P('histereza: 55° –',h1['top'],'35° –',h2['top'])
        t('histereza: przy 55° dalej auto z góry, przy 35° znów z tyłu (bez migania na granicy)',h1['top'] and not h2['top'],(h1['top'],h2['top']))
        await pg.evaluate("()=>recenter()");await pg.wait_for_timeout(2500)
        # --- 5) światła stopu, dodatek, wszystkie modele ---
        await cam(pg,None,0);await pg.wait_for_timeout(1500)
        r=await pg.evaluate("()=>new Promise(ok=>{$('carIcon').classList.add('brk');updCarSnap();const a=$('carTop').classList.contains('brk');setTimeout(()=>{const f=getComputedStyle($('carTop').querySelector('.tl')).fill;$('carIcon').classList.remove('brk');updCarSnap();ok({a,f,b:$('carTop').classList.contains('brk')})},450)})")   # światła mają przejście koloru 0,2 s
        t('auto z góry: światła stopu jak na ikonie',r['a'] and not r['b'] and r['f'] in ('rgb(255, 48, 48)','#ff3030'),r)
        md=await pg.evaluate("""()=>{const out=[],P=new DOMParser();for(const k in CARS){const D=carTopSvg(k),d=P.parseFromString(D.svg.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" '),'image/svg+xml'),bad=d.querySelector('parsererror');
          const o=CTOP[k];out.push({k,ok:!bad&&!!o&&D.Wu===Math.round(o.W*20)&&D.Lu===Math.round(o.L*20)&&D.svg.includes('<'),n:d.querySelectorAll('rect,path,polygon,circle,ellipse').length})}return out}""")
        P('modele:',[(x['k'],x['n']) for x in md])
        t('auto z góry dla każdego modelu (%d): poprawny rysunek i wymiary'%len(md),all(x['ok'] and x['n']>=(1 if x['k']=='arrow' else 3) for x in md),[x for x in md if not(x['ok'] and x['n']>=(1 if x['k']=='arrow' else 3))])
        cl=await pg.evaluate("()=>{const k0=carKind,c0=colOf('sedan');carKind='sedan';setColOf('sedan','red');showCar();const f=$('carTop').querySelector('path').getAttribute('fill');setColOf('sedan',c0);carKind=k0;showCar();return f}")
        t('auto z góry w wybranym lakierze',cl=='#d62828',cl)
        # wyłączenie zdjęć przy dużym przybliżeniu: od razu granica rysowanej mapy, „−” działa od pierwszego naciśnięcia
        await pg.evaluate("()=>{setZoom(40/scaleBase)}");await pg.wait_for_timeout(1200)
        await pg.evaluate("()=>{const e=$('ortoCb');e.checked=false;e.onchange()}");await pg.wait_for_timeout(800)
        z0=await pg.evaluate("()=>({s:scaleTgt,zm:zoomMul,b:scaleBase})")
        await pg.evaluate("()=>$('zout').onclick()");await pg.wait_for_timeout(300);z1=await pg.evaluate("scaleTgt")
        P('wyłączenie zdjęć przy 40 px/m:',z0,'po „−”',z1)
        t('wyłączenie zdjęć przy 40 px/m: od razu 5 px/m, „−” oddala od pierwszego naciśnięcia',abs(z0['s']-5)<1e-6 and z0['zm']*z0['b']<=5+1e-6 and z1<4.9,(z0,z1))
        t('brak błędów strony',not [l for l in logs if 'pageerror' in l or 'console' in l],logs[:5])
        await b.close()
        # --- 6) bez zdjęć: ikona jak dotąd, przybliżenie do 5 px/m, w widoku z góry auto z góry w skali rysowanych dróg ---
        b,pg,logs=await boot(p,la,lo,{'wxMap':'false'})
        await goto(pg,la,lo,hd=hd,speed=0,zoom=1.0,tilt=50,wait=1500)
        c=await pg.evaluate(CAR)
        exp=await pg.evaluate("()=>{const zf=Math.max(.36,Math.min(1,scaleCur/.85));return 96*zf}")
        t('bez zdjęć, 3D: ikona auta jak dotąd',not c['top'] and c['vis']=='visible' and abs(c['bw']-exp)<1.5 and not c['on'],(c,exp))
        for i in range(8):await pg.evaluate("()=>$('zin').onclick()");await pg.wait_for_timeout(250)
        await pg.wait_for_timeout(500);sm=await pg.evaluate("scaleTgt")
        t('bez zdjęć: przybliżenie jak dotąd najwyżej 5 px/m',abs(sm-5)<1e-6,sm)
        await pg.evaluate("()=>$('zout').onclick()");await pg.wait_for_timeout(300);s1=await pg.evaluate("scaleTgt")
        t('bez zdjęć: „−” od razu oddala (5 → %.2f px/m)'%s1,s1<4.9,s1)
        await cam(pg,1.0,0);await pg.wait_for_timeout(2000)
        c=await pg.evaluate(CAR);W,L,cx,cy,ang=qinfo(c)
        P('bez zdjęć, 2D:',{k:c[k] for k in ('top','w')},round(W,1),round(L,1))
        t('bez zdjęć, widok z góry: auto z góry, długie jak szeroka ikona (%.0f px)'%c['w'],c['top'] and abs(L-c['w'])<=1 and abs(L/W-4.7/1.8)<.05,(c['w'],W,L))
        await pg.screenshot(path='/tmp/shots/v225_vec2d.png')
        t('brak błędów strony (bez zdjęć)',not [l for l in logs if 'pageerror' in l or 'console' in l],logs[:5])
        await b.close()
    t.end()
if __name__=='__main__':asyncio.run(main())
