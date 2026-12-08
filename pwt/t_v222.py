# Wersja 222: na zdjęciach lotniczych trasa i auto na właściwym pasie (prawdziwe metry), linia trasy mieści się w pasie.
# Zdjęcia zastępuje sztuczny obraz dróg z OSM (aer.py): jezdnie w prawdziwej szerokości z liniami pasów. Oczekiwane położenie pasa liczy niezależnie ten test
# (tagi OSM drogi pod trasą: lanes, lanes:forward/backward, oneway) i porównuje z linią trasy narysowaną przez aplikację.
# APP=/tmp/app/v222.html VER="wersja 222" python3 t_v222.py
import asyncio,sys,os,json,math,io,re,time
sys.path.insert(0,'/tmp/pwt')
from h import *
from PIL import Image
import aer
t=T()
APP=os.environ.get('APP','/tmp/app/v222.html');VER=os.environ.get('VER','wersja 222')
REQ=[]
async def geo(route,req):
    u=req.url;REQ.append(u)
    if 'HighResolution' in u:return await route.fulfill(status=404,body='')
    m=re.search(r'TILEMATRIX=EPSG:3857:(\d+)&TILEROW=(\d+)&TILECOL=(\d+)',u)
    if not m:return await route.fulfill(status=400,body='')
    z,y,x=map(int,m.groups())
    if z>=16:body=aer.tile(z,x,y)
    else:
        b=io.BytesIO();aer._noise().save(b,'JPEG',quality=80);body=b.getvalue()
    return await route.fulfill(status=200,content_type='image/jpeg',headers={'Cache-Control':'no-store'},body=body)
from ovp import data
D=data()
def bearing(a1,o1,a2,o2):return (math.degrees(math.atan2((o2-o1)*math.cos(math.radians(a1)),a2-a1))+360)%360
def expect(la,lo,brg):
    """oczekiwane przesunięcie środka pasa [m, + w prawo] wg tagów OSM drogi pod punktem; zwraca (oczekiwane, odległość punktu od osi OSM ze znakiem, opis) albo None"""
    k=111195*math.cos(math.radians(la));G=D['G'];best=None
    for cy in range(int(la//G)-1,int(la//G)+2):
        for cx in range(int(lo//G)-1,int(lo//G)+2):
            for wid in D['wg'].get((cy,cx),()):
                tg,g=D['W'][wid];hw=tg.get('highway')
                if hw not in aer.HWC:continue
                for i in range(len(g)-1):
                    ax=(g[i][2]-lo)*k;ay=(g[i][1]-la)*111195;bx=(g[i+1][2]-lo)*k;by=(g[i+1][1]-la)*111195;dx=bx-ax;dy=by-ay;L2=dx*dx+dy*dy
                    if L2<.01:continue
                    tt=max(0,min(1,-(ax*dx+ay*dy)/L2));px=ax+dx*tt;py=ay+dy*tt;dd=math.hypot(px,py)
                    sb=(math.degrees(math.atan2(dx,dy))+360)%360;da=abs((sb-brg+540)%360-180)
                    if da>35 and da<145:continue
                    if dd<4 and (best is None or dd<best[0]):best=(dd,wid,da<=35,px,py,dx,dy)
    if not best:return None
    dd,wid,fwd,px,py,dx,dy=best;tg=D['W'][wid][0];hw=tg['highway'];kc=aer.HWC[hw];W=aer.LW(kc)
    nf,nb,c,ow=aer.lanes(tg)
    if (ow==1 and not fwd) or (ow==-1 and fwd):return None
    nt,no=(nf,nb) if fwd else (nb,nf);N=nf+nb+c
    L=math.hypot(dx,dy);ux,uy=dx/L,dy/L
    if not fwd:ux,uy=-ux,-uy
    side=-px*uy+py*ux   # punkt (0,0) względem osi OSM: + w prawo od kierunku jazdy
    # czy aplikacja ma tę drogę w danych o pasach (jak lnWay0): co najmniej 2 pasy i (3+ albo jednokierunkowa albo strzałki)
    tf=tg.get('turn:lanes:forward') or (tg.get('turn:lanes') if ow==1 else '');tb=tg.get('turn:lanes:backward') or (tg.get('turn:lanes') if ow==-1 else '')
    inL=N>=2 and (N>=3 or ow!=0 or tf or tb) and not any(k_ in tg for k_ in ('bus:lanes','psv:lanes','bus:lanes:forward','bus:lanes:backward','psv:lanes:forward','psv:lanes:backward'))
    if inL and nt>=1:
        C=[(-N/2+no+c+k_+.5)*W for k_ in range(nt)];desc=f"{tg.get('name')} {hw} pasy {nf}+{nb}{'+'+str(c) if c else ''} ow={ow} (dane o pasach)"
    else:
        if any(k_ in tg for k_ in ('bus:lanes','psv:lanes','bus:lanes:forward','bus:lanes:backward')):return None
        if not inL and N>=3:return None   # wielopasowa bez danych w aplikacji – pomijamy
        C=[0.0 if (ow!=0 or hw=='service') else W/2];desc=f"{tg.get('name')} {hw} {'jednokier.' if ow else 'dwukier.'} bez danych o pasach"
    return C,side,desc,W,wid
async def main():
    async with async_playwright() as p:
        la,lo,hd,tg=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        b,pg,logs=await launch(p,lat=la,lon=lo,app=APP,ls={'ortoOn':'true'})
        await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
        await pg.reload(wait_until='load');await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
        await pg.evaluate("()=>{HR.mode=-1}")
        await goto(pg,la,lo,hd=hd,speed=0,zoom=2.4,tilt=0,wait=1000)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__RT=null;window.__RT2=null;window.__dbgRt=o=>{window.__RT=o};window.__dbgRt2=o=>{window.__RT2=o}}")
        async def sample(ds):
            return await pg.evaluate("""(DS)=>{const R=route,RT=window.__RT;if(!R||!RT)return null;const ca=window.__RT2.ca,out=[];
              const P=RT.pts,k0=111195*Math.cos(rad(P[0][0]));const X=P.map(q=>[(q[1]-P[0][1])*k0,(q[0]-P[0][0])*111195]);
              for(const d of DS){const al=ca+d,A=dAt(R,al),a=dAt(R,Math.max(0,al-4)),b=dAt(R,Math.min(R.len,al+4));
                const ax=(A[1]-P[0][1])*k0,ay=(A[0]-P[0][0])*111195;let tx=(b[1]-a[1])*k0,ty=(b[0]-a[0])*111195;const L=Math.hypot(tx,ty);if(L<1)continue;tx/=L;ty/=L;
                const nx=ty,ny=-tx;   // w prawo od kierunku jazdy
                let best=null;for(let i=0;i<X.length-1;i++){const p=X[i],q=X[i+1],ex=q[0]-p[0],ey=q[1]-p[1],den=ex*ny-ey*nx;if(Math.abs(den)<1e-9)continue;
                  const s=((p[0]-ax)*ny-(p[1]-ay)*nx)/(-den),u=((p[0]-ax)*ey-(p[1]-ay)*ex)/(-den);if(s<-1e-6||s>1+1e-6)continue;if(best==null||Math.abs(u)<Math.abs(best))best=u}
                if(best!=null&&Math.abs(best)<15)out.push([d,A[0],A[1],bear(a[0],a[1],b[0],b[1]),best])}
              return {out,steps:R.steps.map(s=>s.off-ca)}}""",ds)
        ALL=[]
        async def check(name,start,dest,d1=420,shots=None):
            sl,so,sh_=start
            await pg.evaluate("()=>{try{endNav()}catch(e){};gpsOk=null}")
            await goto(pg,sl,so,hd=sh_,speed=0,zoom=2.4,tilt=0,wait=800)
            for k_ in range(3):await fix(pg,sl,so,sh_,0);await pg.wait_for_timeout(500)
            await plan(pg,dest[0],dest[1]);await pg.wait_for_timeout(4500)
            for i in range(30):
                await pg.wait_for_timeout(300)
                if await pg.evaluate("ortoShow&&!!window.__RT2&&__RT2.pm&&!!window.__RT"):break
            st=await pg.evaluate("()=>({show:ortoShow,len:route?Math.round(route.len):0,steps:route?route.steps.map(s=>[Math.round(s.off),s.type,s.mod,s.name]):[],rt2:window.__RT2})")
            P(name,'– trasa',st['len'],'m; kroki:',st['steps'][:8])
            r=await sample(list(range(15,d1,5)))
            man=[q for q in r['steps']]
            rows=[]
            for d,A0,A1,brg,off in r['out']:
                ex=expect(A0,A1,brg)
                if not ex:continue
                C,side,desc,W,wid=ex;E=off+side
                rows.append([d,off,side,E,C,desc,min([abs(m_-d) for m_ in man]+[9999]),wid])
            for i,q in enumerate(rows):
                d,off,side,E,C,desc,dm,wid=q
                nb=[x for x in rows if abs(x[0]-d)<=12]
                tr=any(abs(x[3]-E)>.3 for x in nb) or any(x[7]!=wid for x in nb)   # zmiana pasa albo drogi w pobliżu
                err=min(abs(E-c) for c in C);k=min(range(len(C)),key=lambda j:abs(E-C[j]))
                chk=not tr and dm>12
                P('  d=%3d m  trasa %+5.2f m od osi trasy, %+5.2f m od osi OSM; środki pasów %s; błąd %.2f m (pas %d/%d) %s%s'%(d,off,E,[round(c,2) for c in C],err,k+1,len(C),desc,'' if chk else '  [pominięte]'))
                if chk:ALL.append((name,d,err,'dane o pasach' in desc,k,len(C),dm,desc,off,C[k]))
            if shots:
                await pg.screenshot(path=f'/tmp/shots/v222_{shots}_2d.png')
                await cam(pg,1.4,50);await pg.wait_for_timeout(3000);await pg.screenshot(path=f'/tmp/shots/v222_{shots}_3d.png')
                await cam(pg,2.4,0);await pg.wait_for_timeout(1500)
            return rows
        la_,lo_,hd_,tg_=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        await check('Kujawska → Traugutta → Podwale (drogi z danymi o pasach)',(la_,lo_,hd_),(51.104,17.0395),shots='pasy')
        await check('Mazowiecka (osiedlowa, dwukierunkowa, bez danych o pasach)',(51.10615,17.04985,bearing(51.1060869,17.0497615,51.1088988,17.05123)),(51.10885,17.05118),330,shots='osiedlowa')
        await check('Komuny Paryskiej (jednokierunkowa, jeden pas)',(51.10208,17.04595,bearing(51.1020428,17.0461214,51.1036221,17.0410958)),(51.10357,17.04122),330)
        wl=[q for q in ALL if q[3]];nl=[q for q in ALL if not q[3]]
        eL=max([q[2] for q in wl]+[0]);eN=max([q[2] for q in nl]+[0])
        P('sprawdzone próbki: z danymi o pasach %d (największy błąd %.2f m), bez danych %d (%.2f m)'%(len(wl),eL,len(nl),eN))
        t('drogi z danymi o pasach: trasa na środku pasa (do 0,3 m od środka wg OSM, na prawdziwej osi drogi)',len(wl)>=15 and eL<=.3,(len(wl),eL))
        # bez danych o pasach aplikacja ma tylko oś drogi z kafelków mapy; ta oś bywa przesunięta względem osi w OSM (inna data danych, uproszczenie kafelków) – w tych danych do ok. 0,75 m
        mod=[abs(q[8]-q[9]) for q in nl]
        t('drogi bez danych o pasach: przesunięcie od osi drogi z mapy dokładnie jak w modelu (środek prawej połowy / środek drogi)',len(nl)>=15 and max(mod)<=.05,max(mod+[0]))
        t('drogi bez danych o pasach: względem osi w OSM do 0,8 m (różnica osi kafelków mapy i OSM)',eN<=.8,(len(nl),eN))
        far=[q for q in wl if q[6]>220]
        t('daleko od manewru (ponad 220 m): skrajnie prawy pas',all(q[4]==q[5]-1 for q in far),[q for q in far if q[4]!=q[5]-1][:5])
        rt2=await pg.evaluate("window.__RT2")
        s_=await pg.evaluate("scaleCur")
        tot=rt2['lw']*1.3/s_
        P('szerokość linii trasy z obrysem: %.2f m (pas %.2f m)'%(tot,rt2['pmW']))
        t('linia trasy (z obrysem) mieści się w pasie: ok. 72% jego szerokości',abs(tot-.72*rt2['pmW'])<.05 and tot<rt2['pmW'],(tot,rt2))
        await pg.screenshot(path='/tmp/shots/v222_2d.png')
        # auto na tym samym pasie co początek trasy
        await pg.wait_for_timeout(2500)
        cr=await pg.evaluate("""()=>{const R=route,g=carGeo,c=carSnap;if(!g||!c)return null;const k=111195*Math.cos(rad(c.lat));const a=dAt(R,Math.max(0,carAl-4)),b=dAt(R,Math.min(R.len,carAl+4));
          let tx=(b[1]-a[1])*k,ty=(b[0]-a[0])*111195;const L=Math.hypot(tx,ty);tx/=L;ty/=L;const dx=(g.lon-c.lon)*k,dy=(g.lat-c.lat)*111195;return {off:dx*ty-dy*tx,exp:olOffPx(R,carAl+5)/scaleCur,lane:laneCur/scaleCur}}""")
        P('auto:',cr)
        t('auto na tym samym pasie co trasa (do 0,3 m)',cr and abs(cr['off']-cr['exp'])<=.3,cr)
        cw=await pg.evaluate("()=>{const q=proj(carGeo.lat,carGeo.lon);return {w:parseFloat($('carIcon').style.width),exp:Math.max(typeof CARMIN!=='undefined'?CARMIN:12,1.8*vf.s*q.k)/.76}}")
        t('auto na zdjęciach: od wersji 225 w prawdziwym rozmiarze (auto 1,8 m, najmniej 12 px, od wersji 226 – 20 px; ikona – koła na 76% szerokości)',abs(cw['w']-cw['exp'])<.15,cw)
        # 3D, widok jazdy
        await cam(pg,1.4,50);await pg.wait_for_timeout(3000)
        await pg.screenshot(path='/tmp/shots/v222_3d.png')
        rt2=await pg.evaluate("window.__RT2");s_=await pg.evaluate("scaleCur")
        t('3D: tryb zdjęć, szerokość ok. 72% pasa (najmniej 4,5 px)',rt2['pm'] and abs(rt2['lw']*1.3-max(4.5,.72*rt2['pmW']*s_))<.05,(rt2,s_))
        # przegląd z góry (oddalenie): jak dotąd
        await cam(pg,.15,0);await pg.wait_for_timeout(1500)
        for i in range(30):
            if await pg.evaluate("scaleCur<.45&&tiltE()<8"):break
            await pg.wait_for_timeout(300)
        await pg.wait_for_timeout(600)
        rt2=await pg.evaluate("window.__RT2")
        t('przegląd z góry (mapa oddalona): zwykła linia trasy',rt2 and not rt2['pm'],rt2)
        await cam(pg,2.4,0);await pg.wait_for_timeout(2000)
        # wyłączenie zdjęć: trasa jak na mapie
        await pg.evaluate("()=>{const e=$('ortoCb');e.checked=false;e.onchange()}");await pg.wait_for_timeout(2500)
        rt2=await pg.evaluate("window.__RT2")
        t('bez zdjęć: trasa jak dotąd (szerokość i pas z rysowanej mapy)',rt2 and not rt2['pm'] and not await pg.evaluate("ortoShow"),rt2)
        cw=await pg.evaluate("()=>{const s=scaleCur,zf=Math.max(.36,Math.min(1,s/.85)),Rr=rw('tr',s);return {w:parseFloat($('carIcon').style.width),exp:Math.round(Math.max(30,Math.min(96*zf,Rr*.8)))}}")
        t('bez zdjęć: auto jak dotąd',cw['w']==cw['exp'],cw)
        await pg.screenshot(path='/tmp/shots/v222_vec.png')
        t('brak błędów strony',not [l for l in logs if 'pageerror' in l],logs[:5])
        await b.close()
    t.end()
if __name__=='__main__':asyncio.run(main())
