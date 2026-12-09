# Wersja 221: ostrzejsze zdjęcia (ortofotomapa wysokiej rozdzielczości, PL-1992), gęstsze płótno, poziom zdjęć z zapasem, bez modeli budynków na zdjęciach.
# Geoportal jest tu nieosiągalny: obie usługi zastępuje generator. Zwykłe zdjęcia (EPSG:3857): szare tło, PURPUROWE kropki w punktach kontrolnych.
# Zdjęcia wysokiej rozdzielczości (EPSG:2180, 512 px): niebieskawy szum, TURKUSOWE kropki w tych samych punktach (położenie liczone przez PROJ/pyproj);
# wybrane kafelki puste (białe) albo w połowie puste – tam ma być widać zwykłe zdjęcia.
# APP=/tmp/app/v221.html VER="wersja 221" python3 t_v221.py
import asyncio,sys,os,json,math,io,re,time,random
sys.path.insert(0,'/tmp/pwt')
from h import *
from PIL import Image,ImageDraw
from pyproj import Transformer
t=T()
APP=os.environ.get('APP','/tmp/app/v221.html');VER=os.environ.get('VER','wersja 221')
TF=Transformer.from_crs('EPSG:4326','EPSG:2180',always_xy=True)
RES={8:94494.23660714286*.00028,9:47247.11830357143*.00028,10:23623.559151785714*.00028,11:9449.423660714287*.00028,12:4724.711830357143*.00028,13:1889.8847321428573*.00028,14:944.9423660714286*.00028,15:472.4711830357143*.00028,16:236.23559151785716*.00028}   # od wersji 224 także grubsze poziomy (warstwa bazowa)
REQ=[];M={'hr':'mix','cors':True}
TG=[]          # punkty kontrolne (lat, lon)
KIND={}        # (z,r,c) -> 'blank' | 'half' (kafelek poziomu 16); od wersji 224 puste miejsca są puste na KAŻDYM poziomie (jak w prawdziwej usłudze)
random.seed(7)
NOISE=None
def std_png(z,x,y):
    im=Image.new('RGB',(256,256),(92,104,84));d=ImageDraw.Draw(im)
    for i in range(0,256,32):d.line([(i,0),(i,255)],fill=(100,112,92));d.line([(0,i),(255,i)],fill=(100,112,92))
    n=2**z
    for la,lo in TG:
        fx=((lo+180)/360*n-x)*256;fy=((1-math.log(math.tan(math.radians(la))+1/math.cos(math.radians(la)))/math.pi)/2*n-y)*256;r=5
        if -r<=fx<=256+r and -r<=fy<=256+r:d.ellipse([fx-r,fy-r,fx+r,fy+r],fill=(255,0,255))
    b=io.BytesIO();im.save(b,'JPEG',quality=92);return b.getvalue()
def blankr():   # puste prostokąty (E0,E1,N0,N1) z KIND – kafelek 'blank' cały, 'half' – lewa połowa
    out=[]
    for (z,r,c),k in KIND.items():
        T=512*RES[z];E0=100000+c*T;N1=850000-r*T
        out.append((E0,E0+(T if k=='blank' else T/2),N1-T,N1))
    return out
def hr_png(z,r,c):
    global NOISE
    T=512*RES[z];E0=100000+c*T;N0=850000-r*T
    k='blank' if M['hr']=='blank' else None
    if k=='blank':im=Image.new('RGB',(512,512),(255,255,255))
    else:
        if NOISE is None:
            NOISE=Image.new('RGB',(512,512));px=NOISE.load()
            for yy in range(512):
                for xx in range(512):v=random.randint(-14,14);px[xx,yy]=(70+v,92+v,124+v)
        im=NOISE.copy();d=ImageDraw.Draw(im)
        for la,lo in TG:
            E,N=TF.transform(lo,la);u=(E-E0)/RES[z];v=(N0-N)/RES[z];rr=7
            if -rr<=u<=512+rr and -rr<=v<=512+rr:d.ellipse([u-rr,v-rr,u+rr,v+rr],fill=(0,235,235))
        if M['hr']=='mix':
            for a0,a1,b0,b1 in blankr():   # część kafelka (dowolnego poziomu) w pustym prostokącie – biała
                u0=round((a0-E0)/RES[z]);u1=round((a1-E0)/RES[z]);v0=round((N0-b1)/RES[z]);v1=round((N0-b0)/RES[z])
                if u1<=0 or u0>=512 or v1<=0 or v0>=512:continue
                d.rectangle([max(0,u0),max(0,v0),min(512,u1)-1,min(512,v1)-1],fill=(255,255,255))
    b=io.BytesIO();im.save(b,'JPEG',quality=90);return b.getvalue()
async def geo(route,req):
    u=req.url;REQ.append(u)
    try:
        if 'HighResolution' in u:
            m=re.search(r'TILEMATRIX=EPSG:2180:(\d+)&TILEROW=(\d+)&TILECOL=(\d+)',u)
            if not m or 'TILEMATRIXSET=EPSG:2180' not in u or 'LAYER=ORTOFOTOMAPA' not in u:return await route.fulfill(status=400,body='')
            z,r,c=map(int,m.groups())
            h={'Cache-Control':'no-store'}
            if M['cors']:h['Access-Control-Allow-Origin']='*'
            return await route.fulfill(status=200,content_type='image/jpeg',headers=h,body=hr_png(z,r,c))
        m=re.search(r'TILEMATRIX=EPSG:3857:(\d+)&TILEROW=(\d+)&TILECOL=(\d+)',u)
        if not m:return await route.fulfill(status=400,body='')
        z,y,x=map(int,m.groups())
        return await route.fulfill(status=200,content_type='image/jpeg',headers={'Cache-Control':'no-store'},body=std_png(z,x,y))
    except Exception as e:
        print('stub err',e);return await route.fulfill(status=500,body='')
def col(im,x,y):return im.getpixel((int(x*2),int(y*2)))
def blob(path,cx,cy,R,pred):
    im=Image.open(path).convert('RGB');W,H=im.size;xs=[];ys=[]
    for yy in range(max(0,int((cy-R)*2)),min(H,int((cy+R)*2))):
        for xx in range(max(0,int((cx-R)*2)),min(W,int((cx+R)*2))):
            if pred(im.getpixel((xx,yy))):xs.append(xx);ys.append(yy)
    return (sum(xs)/len(xs)/2,sum(ys)/len(ys)/2,len(xs)) if xs else None
MAG=lambda p:p[0]>180 and p[2]>180 and p[1]<90
CYA=lambda p:p[0]<80 and p[1]>170 and p[2]>170
async def pshot(pg,path,pts):
    for i in range(12):
        q0=await pg.evaluate("(P)=>P.map(a=>{const q=proj(a[0],a[1]);return q?[q.x,q.y]:null})",pts)
        await pg.screenshot(path=path)
        q1=await pg.evaluate("(P)=>P.map(a=>{const q=proj(a[0],a[1]);return q?[q.x,q.y]:null})",pts)
        if all(a and b and abs(a[0]-b[0])<.2 and abs(a[1]-b[1])<.2 for a,b in zip(q0,q1)):break
        await pg.wait_for_timeout(500)
    return q1
async def waitHR(pg,n=40):
    # Wersja 229: płótno jest „pełne” (tło zastępcze pod wczytującymi się zdjęciami) od pierwszej klatki, a pierwsze dwa kafelki sprawdzają, czy warstwa działa –
    # czekamy, aż nic się nie wczytuje i liczba kafelków się nie zmienia przez 3 kolejne odczyty (0,9 s), nie tylko na pierwszą chwilę bez wczytywania
    q=0;last=None
    for i in range(n):
        await pg.wait_for_timeout(300)
        r=await pg.evaluate("()=>{let a=0,b=0;for(const o of ORTO.values())if(o.hr){if(o.st===0)a++;else b++}return {busy:a,done:b,mode:HR.mode,full:ortoFull}}")
        if r['busy']==0 and r['done']>0 and r['full']:
            q=q+1 if r['done']==last else 1;last=r['done']
            if q>=3:return r
        else:q=0;last=None
    return r
async def main():
    async with async_playwright() as p:
        la,lo,hd,tg=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        k=111195*math.cos(math.radians(la))
        # punkty kontrolne: T1 – kafelek pełny; jego wschodni sąsiad – pusty (T2 w środku); południowy sąsiad – lewa połowa pusta (T3 w pustej, T4 w pełnej połowie)
        T1=(la+40/111195,lo-20/k);E,N=TF.transform(T1[1],T1[0]);Z=16;TT=512*RES[Z];c1=int((E-100000)//TT);r1=int((850000-N)//TT)
        inv=Transformer.from_crs('EPSG:2180','EPSG:4326',always_xy=True)
        def at(r,c,u,v):
            lo_,la_=inv.transform(100000+(c+u/512)*TT,850000-(r+v/512)*TT);return (la_,lo_)
        T2=at(r1,c1+1,256,256);T3=at(r1+1,c1,100,300);T4=at(r1+1,c1,420,300)
        TG.extend([T1,T2,T3,T4]);KIND[(Z,r1,c1+1)]='blank';KIND[(Z,r1+1,c1)]='half'
        b,pg,logs=await launch(p,lat=la,lon=lo,app=APP)
        await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
        await goto(pg,la,lo,hd=0,speed=0,zoom=2.4,tilt=0,wait=1200)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        # odwzorowanie PL-1992 w aplikacji = PROJ
        js=await pg.evaluate("(P)=>P.map(a=>PL92.fwd(a[0],a[1]))",[list(x) for x in TG])
        err=max(max(abs(a[0]-q[0]),abs(a[1]-q[1])) for a,q in zip(js,[TF.transform(x[1],x[0]) for x in TG]))
        t('PL-1992 w aplikacji zgodne z PROJ (< 1 mm)',err<1e-3,err)
        bk=await pg.evaluate("(P)=>P.map(a=>{const q=PL92.inv(...PL92.fwd(a[0],a[1]));return Math.hypot((q[0]-a[0])*111195,(q[1]-a[1])*70000)})",[list(x) for x in TG])
        t('przeliczenie w obie strony (< 1 mm)',max(bk)<1e-3,bk)
        vq0=await pg.evaluate("vq")
        n0=len(REQ)
        await pg.evaluate("()=>{const e=$('ortoCb');e.checked=true;e.onchange()}")
        r=await waitHR(pg)
        P('stan:',r,'zapytań',len(REQ)-n0)
        st=await pg.evaluate("()=>({vq,w:$('vmap').width,S:$('rot').clientWidth,s:vd&&vd.s,hz:(()=>{const T=ortoPlan(vd.cam,vd.s,$('rot').clientWidth,vd.kx,null);return [T.hz,T.H.filter(h=>h.z==null||h.z===T.hz).length,T.zt]})()})")   # od wersji 223 rysowane są też wczytane kafelki spoza okna – liczymy kafelki bieżącego poziomu
        P('płótno:',st,'przed:',vq0)
        t('przy zdjęciach płótno gęstsze (2× zamiast 1,8× przy ekranie 2×)',vq0==1.8 and st['vq']==2 and st['w']==round(st['S']*2),(vq0,st))
        hz=[int(re.search(r'EPSG:2180:(\d+)&',u).group(1)) for u in REQ if 'HighResolution' in u]
        need=1/(st['s']*st['vq'])
        t('przy dużym przybliżeniu (piksel płótna ok. %.2f m) zdjęcia wysokiej rozdzielczości poziomu 16 (6,6 cm); od wersji 224 pozostałe – grubsza warstwa bazowa'%need,hz and max(hz)==16 and st['hz'][0]==16,(set(hz),need))
        hs=await pg.evaluate("()=>{const e=document.getElementById('ortoHrSt');return e?{t:e.textContent,v:e.style.display!=='none',g:e.closest('[data-g]')?e.closest('[data-g]').dataset.g:null}:null}")
        if hs is not None:t('ustawienia: stan ostrzejszych zdjęć – działają (od wersji 222)',hs['v'] and hs['t'].startswith('Ostre zdjęcia') and hs['g']=='look',hs)
        t('wysoka rozdzielczość: działa (CORS), okno najwyżej 4×4 kafelki (od wersji 224 + najwyżej 16 bazowych)',r['mode']==1 and 0<st['hz'][1]<=16 and hz.count(16)<=16 and len(hz)<=32,(r,st['hz'],len(hz)))
        zs=[int(re.search(r'EPSG:3857:(\d+)&',u).group(1)) for u in REQ[n0:] if 'StandardResolution' in u]
        zexp=min(19,math.ceil(math.log2(156543.03*math.cos(math.radians(la))*st['s']*st['vq'])-.15))
        t('zwykłe zdjęcia: poziom z zapasem (nie niższy niż piksel płótna)',max(zs)==zexp==st['hz'][2],(sorted(set(zs)),zexp,st['hz']))
        await pg.wait_for_timeout(600)
        pts=[list(x) for x in TG]
        q=await pshot(pg,'/tmp/shots/v221_2d.png',pts)
        P('rzuty:',q)
        for i,(x,y) in enumerate(q):t(f'punkt T{i+1} na ekranie',0<x<390 and 60<y<760,(x,y))
        c1_=blob('/tmp/shots/v221_2d.png',q[0][0],q[0][1],14,CYA);m1=blob('/tmp/shots/v221_2d.png',q[0][0],q[0][1],14,MAG)
        P('T1 turkus',c1_,'purpura',m1)
        t('T1: zdjęcie wysokiej rozdzielczości na wierzchu i dokładnie w miejscu punktu (≤ 1,5 px)',c1_ and math.hypot(c1_[0]-q[0][0],c1_[1]-q[0][1])<=1.5 and not m1,(q[0],c1_,m1))
        m2=blob('/tmp/shots/v221_2d.png',q[1][0],q[1][1],14,MAG);c2=blob('/tmp/shots/v221_2d.png',q[1][0],q[1][1],14,CYA)
        t('T2 (pusty kafelek wysokiej rozdzielczości): widać zwykłe zdjęcie we właściwym miejscu',m2 and not c2 and math.hypot(m2[0]-q[1][0],m2[1]-q[1][1])<=1.5,(q[1],m2,c2))
        m3=blob('/tmp/shots/v221_2d.png',q[2][0],q[2][1],14,MAG)
        t('T3 (pusta połowa kafelka): widać zwykłe zdjęcie',m3 and math.hypot(m3[0]-q[2][0],m3[1]-q[2][1])<=1.5,(q[2],m3))
        c4=blob('/tmp/shots/v221_2d.png',q[3][0],q[3][1],14,CYA);m4=blob('/tmp/shots/v221_2d.png',q[3][0],q[3][1],14,MAG)
        t('T4 (pełna połowa kafelka): zdjęcie wysokiej rozdzielczości',c4 and not m4 and math.hypot(c4[0]-q[3][0],c4[1]-q[3][1])<=1.5,(q[3],c4,m4))
        # białe tło: wnętrze pustego kafelka i pustej połowy (bez ostatnich 0,8 m przy granicy) – próbki co 2 px w czworoboku z rzutu rogów
        def quad(r,c,u0,u1):
            P=[at(r,c,u,v) for u,v in ((u0,10),(u1,10),(u1,502),(u0,502))]
            return P
        Q1=await pg.evaluate("(P)=>P.map(a=>{const q=proj(a[0],a[1]);return [q.x,q.y]})",[list(x) for x in quad(r1,c1+1,10,502)])
        Q2=await pg.evaluate("(P)=>P.map(a=>{const q=proj(a[0],a[1]);return [q.x,q.y]})",[list(x) for x in quad(r1+1,c1,10,236)])
        im=Image.open('/tmp/shots/v221_2d.png').convert('RGB')
        def inq(Q,x,y):
            sgn=None
            for i in range(4):
                ax,ay=Q[i];bx,by=Q[(i+1)%4];cr=(bx-ax)*(y-ay)-(by-ay)*(x-ax)
                if sgn is None:sgn=cr>0
                elif (cr>0)!=sgn:return False
            return True
        ui=lambda x,y:x<92 or x>320 or y>740 or y<70   # przyciski po bokach, pasek u góry i na dole
        tot=wh=0
        for Q in (Q1,Q2):
            for yy in range(0,844,2):
                for xx in range(0,390,2):
                    if ui(xx,yy) or not inq(Q,xx,yy):continue
                    tot+=1;p_=im.getpixel((xx*2,yy*2))
                    if min(p_)>=240:wh+=1
        P('białe w pustych miejscach:',wh,'z',tot)
        t('białe tło pustych kafelków nie jest rysowane (widać zwykłe zdjęcia)',tot>500 and wh<=tot*.02,(wh,tot))
        cls=await pg.evaluate("()=>{const o={};for(const [k,v] of ORTO)if(v.hr)o[k]=v.st===3?'pusty':v.m?'maska':'pełny';return o}")
        P('kafelki wysokiej rozdzielczości:',cls)
        BR=blankr()
        def overl(key):   # kafelek zachodzi na pusty prostokąt: 0 – nie, 1 – tak, 2 – tylko skrawkiem węższym niż 32 px (4 komórki maski; tak małej pustki wykrywanie
            # z założenia nie widzi – białe dachy; od wersji 229 dotyczy to grubszych kafelków warstwy zapasowej, rysowanych tylko pod niewczytanymi bazowymi)
            z_,r_,c_=map(int,key[1:].split('/'));T_=512*RES[z_];E_=100000+c_*T_;N_=850000-r_*T_;res=0
            for a0,a1,b0,b1 in BR:
                w_=min(E_+T_,a1)-max(E_,a0);h_=min(N_,b1)-max(N_-T_,b0)
                if w_>0 and h_>0:res=max(res,1 if min(w_,h_)/RES[z_]>=32 else 2)
            return res
        bad=[k_ for k_,v_ in cls.items() for ov_ in [overl(k_)] if ov_!=2 and (v_=='pełny')==(ov_==1) and k_ not in (f'h16/{r1}/{c1+1}',)]
        t('klasyfikacja: pusty / z maską / pełne (od wersji 224 – na każdym poziomie)',cls.get(f'h16/{r1}/{c1+1}')=='pusty' and cls.get(f'h16/{r1+1}/{c1}')=='maska' and cls.get(f'h16/{r1}/{c1}')=='pełny' and not bad,(cls,bad))
        # 3D z obrotem
        await fix(pg,la,lo,35,0);await cam(pg,2.4,50);await pg.wait_for_timeout(2500);await waitHR(pg,20);await pg.wait_for_timeout(800)
        q=await pshot(pg,'/tmp/shots/v221_3d.png',[pts[0]])
        c1_=blob('/tmp/shots/v221_3d.png',q[0][0],q[0][1],16,CYA)
        P('3D: rzut',q[0],'turkus',c1_)
        t('3D z obrotem: zdjęcie wysokiej rozdzielczości zgodne z mapą (≤ 2 px)',c1_ and math.hypot(c1_[0]-q[0][0],c1_[1]-q[0][1])<=2,(q[0],c1_))
        # widok jazdy: poziom 15, okno 4×4
        await cam(pg,1.0,50);await pg.wait_for_timeout(2500);await waitHR(pg,20)
        st=await pg.evaluate("()=>{const sh=vShift($('rot').clientWidth,vd.s,vd.cam),T=ortoPlan(vd.cam,vd.s,$('rot').clientWidth,vd.kx,sh);return {hz:T.hz,n:T.H.filter(h=>h.z==null||h.z===T.hz).length,s:vd.s,vq}}")
        P('widok jazdy:',st)
        nz=await pg.evaluate("""()=>{const seen=new Set(),o=hrTile;hrTile=function(z,r,c,load){if(load)seen.add(z+'/'+r+'/'+c);return o.apply(this,arguments)};
          try{const sh=vShift($('rot').clientWidth,vd.s,vd.cam);ortoPlan(vd.cam,vd.s,$('rot').clientWidth,vd.kx,sh)}finally{hrTile=o}const a=[...seen].map(k=>+k.split('/')[0]);return [a.filter(z=>z===15).length,a.length]}""")   # kafelki zamawiane w jednym planie: okno (poziom 15) i warstwa bazowa
        t('widok jazdy (ok. 2,8 px/m): poziom 15 (13 cm), zamawiane najwyżej 16 kafelków okna (4×4) i 16 bazowych',st['hz']==15 and st['n']>0 and 0<nz[0]<=16 and nz[1]<=32,(st,nz))
        await pg.screenshot(path='/tmp/shots/v221_drive.png')
        # szybka jazda: bez najdrobniejszych kafelków (od wersji 224 ostre zdjęcia są podkładem – zamiast zwykłych, nie dodatkowo)
        st=await pg.evaluate("()=>{const g=gpsOk,lz=HR.lz;gpsOk=Object.assign({},g,{speed:25});const T=ortoPlan(vd.cam,vd.s,$('rot').clientWidth,vd.kx,null);gpsOk=g;HR.lz=lz;return {hz:T.hz,n:T.H.length,L:T.L.length}}")
        t('szybka jazda (90 km/h): najwyżej poziom 14 (oszczędność danych)',0<st['hz']<=14 and st['n']>0,st)
        # oddalenie: ostre zdjęcia grubszego poziomu (od wersji 224)
        st=await pg.evaluate("()=>{const lz=HR.lz;const T=ortoPlan(vd.cam,.6,$('rot').clientWidth,vd.kx,null);HR.lz=lz;return {hz:T.hz,n:T.H.length,L:T.L.length}}")
        t('mapa oddalona (0,6 px/m): ostre zdjęcia grubszego poziomu (13)',st['hz']==13 and st['n']>0,st)
        # bez budynków (także gdy zdjęcia jeszcze nie pokrywają mapy), linie pasów liczone dalej
        rr=await pg.evaluate("""()=>{let b3=0,bl=0,lw=0;const a=bld3Draw,w=llWant;bld3Draw=function(){b3++;return a.apply(this,arguments)};llWant=function(){lw++;return w.apply(this,arguments)};
          const f=vctx.fill;vctx.fill=function(p){if(vecData&&vecData.P&&p===vecData.P.bld)bl++;return f.apply(this,arguments)};
          const of=ortoFull;for(let i=0;i<3;i++){paintVec(vd.cam,null,vd.s);drawMarkers()}
          const T0=ortoPlan;ortoPlan=function(){const r=T0.apply(this,arguments);r.full=false;return r};paintVec(vd.cam,null,vd.s);ortoPlan=T0;drawMarkers();
          bld3Draw=a;llWant=w;vctx.fill=f;return {b3,bl,lw,full:of,tilt:tiltDeg,B:!!(vecData&&vecData.B&&vecData.B.length),bld:!!(vecData&&vecData.P&&vecData.P.bld)}}""")
        P('budynki:',rr)
        t('na zdjęciach bez modeli budynków (także w trakcie wczytywania zdjęć)',rr['b3']==0 and rr['bl']==0 and rr['B'] and rr['bld'] and rr['tilt']>8,rr)
        t('linie pasów liczone dalej pod zdjęciami',rr['lw']>0,rr)
        # noc: zdjęcia wysokiej rozdzielczości też przyciemnione
        await cam(pg,2.4,0);await fix(pg,la,lo,0,0);await pg.wait_for_timeout(2000);await waitHR(pg,20);await pg.wait_for_timeout(600)
        q=await pshot(pg,'/tmp/shots/v221_day.png',[pts[0]])
        def avg(path,x,y):
            im=Image.open(path).convert('RGB');px=[im.getpixel((int(x*2)+dx,int(y*2)+dy)) for dx in range(-40,41,4) for dy in range(-40,41,4)]
            return [sum(c[i] for c in px)/len(px) for i in range(3)]
        ax,ay=q[0][0]+30,q[0][1]+30
        d0=avg('/tmp/shots/v221_day.png',ax,ay)
        await pg.evaluate("()=>{night=true;applyNight()}");await pg.wait_for_timeout(1500)
        await pg.screenshot(path='/tmp/shots/v221_night.png');d1=avg('/tmp/shots/v221_night.png',ax,ay)
        P('dzień/noc',d0,d1)
        t('nocą zdjęcia wysokiej rozdzielczości przyciemnione',sum(d1)<sum(d0)*.75,(d0,d1))
        await pg.evaluate("()=>{night=false;applyNight()}");await pg.wait_for_timeout(500)
        # wyłączenie: płótno wraca do 1,8×, bez nowych zapytań
        await pg.evaluate("()=>{const e=$('ortoCb');e.checked=false;e.onchange()}");await pg.wait_for_timeout(1200)
        n1=len(REQ);await pg.evaluate("()=>{vd=null}");await pg.wait_for_timeout(1200)
        st=await pg.evaluate("()=>({vq,w:$('vmap').width,cap:vqCap,bad:vqPhBad})")
        t('wyłączone: płótno jak dotąd (najwyżej 1,8×), bez zapytań o zdjęcia',st['vq']<=1.8 and st['vq']==min(st['cap'],2) and len(REQ)==n1,(st,len(REQ)-n1))
        t('brak błędów strony',not [l for l in logs if 'pageerror' in l],logs[:5])
        await b.close()
        # --- wszystkie kafelki wysokiej rozdzielczości puste (np. wieś): zwykłe zdjęcia, ostrzejsze zwykłe kafelki zamawiane jak dotąd ---
        cnt={}
        for mode in ('full','blank'):
            M['hr']=mode;REQ.clear()
            b,pg,logs=await launch(p,lat=la,lon=lo,app=APP,ls={'ortoOn':'true'})
            await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
            await pg.reload(wait_until='load');await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
            await goto(pg,la,lo,hd=0,speed=0,zoom=2.4,tilt=0,wait=800)
            await waitHR(pg,30);await pg.evaluate("()=>{vd=null}");await pg.wait_for_timeout(2500)
            r=await pg.evaluate("""()=>{const seen=new Set(),o=ortoTile;ortoTile=function(z,x,y,load){if(load)seen.add(z+'/'+x+'/'+y);return o.apply(this,arguments)};
              let T;try{T=ortoPlan(vd.cam,vd.s,$('rot').clientWidth,vd.kx,[0,0])}finally{ortoTile=o}return {zt:T.zt,n:[...seen].filter(k=>+k.split('/')[0]===T.zt).length}}""")
            cnt[mode]=r['n']
            if mode=='blank':
                cls=await pg.evaluate("()=>{let p=0,n=0;for(const o of ORTO.values())if(o.hr){n++;if(o.st===3)p++}return [p,n]}")
                q=await pshot(pg,'/tmp/shots/v221_blank.png',[pts[0]])
                m1=blob('/tmp/shots/v221_blank.png',q[0][0],q[0][1],14,MAG)
                t('wszystkie kafelki wysokiej rozdzielczości puste: rozpoznane, widać zwykłe zdjęcia',cls[0]==cls[1]>0 and m1,(cls,m1))
            await b.close()
        P('zwykłe kafelki najostrzejszego poziomu potrzebne w tym widoku: przy pełnych zdjęciach wysokiej rozdzielczości',cnt['full'],'przy pustych',cnt['blank'])
        t('pod pełnymi zdjęciami wysokiej rozdzielczości mniej zwykłych kafelków (oszczędność danych)',cnt['full']<cnt['blank'],cnt)
        # --- serwer bez zgody CORS: warstwa wyłącza się sama, zostają zwykłe zdjęcia ---
        # (Playwright podaje odpowiedzi z pominięciem kontroli CORS, więc odmowę przeglądarki odtwarzamy: obrazek z crossOrigin z usługi wysokiej rozdzielczości kończy się błędem, bez sieci)
        M['hr']='mix';REQ.clear()
        b,pg,logs=await launch(p,lat=la,lon=lo,app=APP,ls={'ortoOn':'true'})
        await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
        await pg.add_init_script("""(()=>{const d=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{get(){return d.get.call(this)},set(v){
          if(this.crossOrigin==='anonymous'&&String(v).includes('HighResolution')){window.__blk=(window.__blk||0)+1;setTimeout(()=>{this.onerror&&this.onerror(new Event('error'))},30);return}if(String(v).includes('HighResolution'))window.__prb=(window.__prb||0)+1;d.set.call(this,v)},configurable:true})})()""")
        await pg.reload(wait_until='load');await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
        REQ.clear()
        await goto(pg,la,lo,hd=0,speed=0,zoom=2.4,tilt=0,wait=800)
        for i in range(20):
            await pg.wait_for_timeout(300)
            if await pg.evaluate("HR.mode")==-1:break
        nh=await pg.evaluate("[window.__prb||0,window.__blk||0]");await pg.evaluate("()=>{vd=null}");await fix(pg,la+.0003,lo,0,0);await pg.wait_for_timeout(1500)
        nh2=await pg.evaluate("[window.__prb||0,window.__blk||0]")
        st=await pg.evaluate("()=>({mode:HR.mode,full:ortoFull})")
        q=await pshot(pg,'/tmp/shots/v221_nocors.png',[pts[0]])
        m1=blob('/tmp/shots/v221_nocors.png',q[0][0],q[0][1],14,MAG)
        blk=await pg.evaluate("window.__blk||0")
        P('bez CORS:',st,'sprawdzenia bez CORS / odmowy:',nh,nh2)
        hs=await pg.evaluate("()=>{const e=document.getElementById('ortoHrSt');return e?{t:e.textContent,v:e.style.display!=='none'}:null}")
        if hs is not None:t('ustawienia: stan ostrzejszych zdjęć – niedostępne (od wersji 222)',hs['v'] and hs['t'].startswith('Ostrzejsze zdjęcia niedostępne'),hs)
        t('bez zgody CORS: warstwa wysokiej rozdzielczości wyłączona po jednym sprawdzeniu (bez kolejnych zapytań), widać zwykłe zdjęcia',st['mode']==-1 and nh[0]==1 and nh2==nh and blk>=1 and st['full'] and m1,(st,nh,nh2,blk,m1))
        # odczyt pikseli zabroniony mimo wczytania: też wyłączenie
        r=await pg.evaluate("""()=>new Promise(ok=>{HR.mode=0;HR.prb=0;for(const k of [...ORTO.keys()])if(k[0]==='h')ORTO.delete(k);
          const i=new Image();const c=document.createElement('canvas');c.width=c.height=8;const g=c.getContext('2d');HR.cv=c;HR.g={clearRect(){},drawImage(){},getImageData(){throw new DOMException('x','SecurityError')}};
          const o=hrTile(16,1000,1000,true);setTimeout(()=>ok({mode:HR.mode,st:o?o.st:null}),1500)})""")
        t('odczyt pikseli zabroniony: warstwa wysokiej rozdzielczości wyłączona',r['mode']==-1,r)
        t('brak błędów strony (bez CORS)',not [l for l in logs if 'pageerror' in l],logs[:5])
        await b.close()
    t.end()
if __name__=="__main__":asyncio.run(main())
