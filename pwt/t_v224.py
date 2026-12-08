# Wersja 224: ostra ortofotomapa (wysoka rozdzielczość) jest podkładem całej mapy; zwykłe zdjęcia tylko tam, gdzie ostrych nie ma.
# Generator kafelków z t_v221: zwykłe zdjęcia – szaro-zielone tło (92,104,84) z kratką i PURPUROWE kropki; wysoka rozdzielczość – niebieski szum i TURKUSOWE kropki.
# Świat „pół na pół”: na wschód od linii E (układ PL-1992) zdjęć wysokiej rozdzielczości nie ma (białe tło) – tam mają być zwykłe zdjęcia, bez białego paska na granicy.
# Awarie: Geoportal (wysoka rozdzielczość) zwraca błędy albo nie odpowiada – po chwili zwykłe zdjęcia.
# APP=/tmp/app/v224.html VER="wersja 224" python3 t_v224.py
import asyncio,sys,os,json,math,io,re,time
sys.path.insert(0,'/tmp/pwt')
from h import *
import t_v221 as G
from PIL import Image,ImageDraw
from pyproj import Transformer
t=T()
APP=os.environ.get('APP','/tmp/app/v224.html');VER=os.environ.get('VER','wersja 224')
TF=Transformer.from_crs('EPSG:4326','EPSG:2180',always_xy=True)
G.RES.update({13:1889.8847321428573*.00028,12:4724.711830357143*.00028,11:9449.423660714287*.00028,10:23623.559151785714*.00028,9:47247.11830357143*.00028,8:94494.23660714286*.00028})
W={'cut':None,'slow':0,'hr':'ok'}
REQ=[];HOLES=[]
_hr0=G.hr_png
def hr_png(z,r,c):
    b=_hr0(z,r,c)
    if W['cut'] is None:return b
    T=512*G.RES[z];E0=100000+c*T;u=(W['cut']-E0)/T*512   # kolumna piksela granicy
    if u>=512:return b
    im=Image.open(io.BytesIO(b)).convert('RGB')
    if u<=0:im=Image.new('RGB',(512,512),(255,255,255))
    else:ImageDraw.Draw(im).rectangle([int(u),0,511,511],fill=(255,255,255))
    o=io.BytesIO();im.save(o,'JPEG',quality=90);return o.getvalue()
G.hr_png=hr_png
async def geo(route,req):
    REQ.append(req.url)
    try:
        if 'HighResolution' in req.url:
            if W['hr']=='err':return await route.fulfill(status=503,body='')
            if W['hr']=='hang':
                await asyncio.sleep(25);return await route.fulfill(status=503,body='')
            if W['slow']:await asyncio.sleep(W['slow'])
        return await G.geo(route,req)
    except Exception as e:
        pass
STDC=lambda p:abs(p[0]-92)<=10 and abs(p[1]-104)<=10 and abs(p[2]-84)<=10   # tło zwykłych zdjęć z generatora
def stdpx(path,y0=160,y1=1480):
    im=Image.open(path).convert('RGB');W_,H_=im.size;n=0;tot=0
    for y in range(y0,y1,6):
        for x in range(120,W_-140,6):
            tot+=1
            if STDC(im.getpixel((x,y))):n+=1
    return n,tot
nstd=lambda:len([u for u in REQ if 'StandardResolution' in u])
nhr=lambda:len([u for u in REQ if 'HighResolution' in u])
PLAN="""()=>{const S=$('rot').clientWidth,sh=vShift(S,vd.s,vd.cam),T=ortoPlan(vd.cam,vd.s,S,vd.kx,sh),P=hrPlan(vd.cam,vd.s,S,vd.kx,sh,tiltDeg>8?1.25:1);
  let nB=0;for(const h of T.H)if(h.z===P.zb)nB++;
  return {z:P.z,zb:P.zb,H:T.H.length,nB,nb:P.nb,nb1:P.nb1,lv:[...new Set(T.H.map(h=>h.z))],L:T.L.length,full:T.full,s:vd.s,vq,mode:HR.mode,hrN:HR.n}}"""
async def boot(p,la,lo,wu='load'):
    b,pg,logs=await launch(p,lat=la,lon=lo,app=APP,ls={'ortoOn':'true','wxMap':'false'})
    await pg.evaluate("()=>{ortoOn=false}")   # pierwsze wczytanie strony (jeszcze bez podstawionego Geoportalu – zdjęcia wysokiej rozdzielczości zawodzą) nie zamawia już zdjęć; liczą się zapytania po przeładowaniu
    await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
    REQ.clear()
    await pg.reload(wait_until=wu);await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
    await pg.evaluate("()=>{if(night){night=false;applyNight()}}")   # tryb dzienny niezależnie od godziny testu
    return b,pg,logs
async def settleHR(pg,n=40):
    r=None
    for i in range(n):
        await pg.wait_for_timeout(300)
        r=await pg.evaluate("()=>{let a=0,b=0;for(const o of ORTO.values())if(o.hr){if(o.st===0)a++;else b++}return {busy:a,done:b,mode:HR.mode,full:ortoFull}}")
        if r['busy']==0 and r['done']>0 and r['full']:break
    await pg.wait_for_timeout(800);return r
def fringe(path,x0,x1,y0,y1):   # wiersze z białym paskiem (≥4 białe piksele z rzędu) w pasie x0..x1 (piksele zrzutu)
    im=Image.open(path).convert('RGB');n=0;tot=0
    for y in range(y0,y1,4):
        tot+=1;run=0;hit=False
        for x in range(x0,x1):
            p=im.getpixel((x,y))
            if min(p)>=235:
                run+=1
                if run>=4:hit=True;break
            else:run=0
        if hit:n+=1
    return n,tot
async def main():
    async with async_playwright() as p:
        la,lo,hd,tg=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        k=111195*math.cos(math.radians(la))
        T1=(la+40/111195,lo-20/k);G.TG.extend([T1]);G.M['hr']='full'
        # --- 1) wszędzie ostre zdjęcia: bez zwykłych ---
        REQ.clear()
        b,pg,logs=await boot(p,la,lo)
        await goto(pg,la,lo,hd=0,speed=0,zoom=1.0,tilt=50,wait=800)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        await settleHR(pg)
        st=await pg.evaluate(PLAN)
        await pg.screenshot(path='/tmp/shots/v224_3d.png');n,tot=stdpx('/tmp/shots/v224_3d.png')
        HOLES.append(st)
        P('widok jazdy:',st,'zapytania: zwykłe',nstd(),'wysoka rozdz.',nhr(),'piksele zwykłych zdjęć:',n,'/',tot)
        t('ostre zdjęcia jako podkład: zwykłe zdjęcia ani razu nie zamawiane (od uruchomienia aplikacji)',nstd()==0 and nhr()>0,(nstd(),nhr()))
        t('na ekranie nie widać zwykłych zdjęć (3D, także daleko)',n<=tot*.002,(n,tot))
        t('warstwa bazowa: poziom 13, najwyżej 16 kafelków, i szczegółowa 15 – razem najwyżej 32',st['zb']==13 and 0<st['nB']<=16 and st['z']==15 and 15 in st['lv'] and st['H']<=32 and st['full'] and st['L']==0,st)
        # przesunięcie mapy: nowe kafelki z opóźnieniem 3 s – bez zwykłych zdjęć (stare kafelki bazowe, gdzie ich brak – mapa)
        W['slow']=3;REQ.clear()
        await pg.evaluate("()=>{enterFree();panN+=150;panE+=90}");await pg.wait_for_timeout(1500)
        await pg.screenshot(path='/tmp/shots/v224_pan.png');n,tot=stdpx('/tmp/shots/v224_pan.png')
        P('po przesunięciu: piksele zwykłych zdjęć',n,'/',tot,'zapytania o zwykłe',nstd(),'o ostre',nhr())
        t('po przesunięciu mapy (ostre wczytują się 3 s): bez zwykłych zdjęć – ani na ekranie, ani w zapytaniach',n<=tot*.002 and nstd()==0 and nhr()>0,(n,tot,nstd(),nhr()))
        await pg.wait_for_timeout(4500);await settleHR(pg,20)
        await pg.screenshot(path='/tmp/shots/v224_pan2.png');n,tot=stdpx('/tmp/shots/v224_pan2.png')
        st=await pg.evaluate(PLAN)
        HOLES.append(st)
        P('po wczytaniu:',st,'piksele zwykłych',n,'zapytania o zwykłe',nstd())
        t('po wczytaniu przesuniętej mapy: same ostre zdjęcia',n<=tot*.002 and nstd()==0 and st['full'],(n,tot,nstd(),st))
        W['slow']=0
        await pg.evaluate("()=>recenter()");await pg.wait_for_timeout(1000)
        # 2D duże przybliżenie: okno szczegółowe obejmuje ekran, punkt kontrolny ostry i na miejscu
        await cam(pg,1.6,0);await pg.wait_for_timeout(2500);await settleHR(pg,30)   # ok. 4,5 px/m (od wersji 225 przybliżenie 2,4 daje na zdjęciach 6,7 px/m)
        st=await pg.evaluate(PLAN)
        q=await G.pshot(pg,'/tmp/shots/v224_2d.png',[list(T1)]);c=G.blob('/tmp/shots/v224_2d.png',q[0][0],q[0][1],14,G.CYA)
        n,tot=stdpx('/tmp/shots/v224_2d.png')
        HOLES.append(st)
        P('2D:',st,'punkt',q[0],'turkus',c,'piksele zwykłych',n)
        t('2D (4,5 px/m): szczegółowy poziom 15 (okno wokół środka ekranu), bazowy grubszy; punkt kontrolny ostry i na miejscu (≤1,5 px); bez zwykłych zdjęć',st['z']==15 and 0<st['zb']<15 and c and math.hypot(c[0]-q[0][0],c[1]-q[0][1])<=1.5 and n<=tot*.002,(st,q,c,n))
        # mocne oddalenie: baza z grubszych poziomów (10–12), nadal bez zwykłych zdjęć
        REQ.clear();await cam(pg,.25,0);await pg.wait_for_timeout(2500);await settleHR(pg,30)
        st=await pg.evaluate(PLAN);await pg.screenshot(path='/tmp/shots/v224_far.png');n,tot=stdpx('/tmp/shots/v224_far.png')
        HOLES.append(st)
        P('oddalenie:',st,'piksele zwykłych',n,'zapytania o zwykłe',nstd())
        t('oddalenie: baza z grubszego poziomu (≤12), bez zwykłych zdjęć',0<st['zb']<=12 and n<=tot*.002 and nstd()==0 and st['nB']<=16,(st,n,nstd()))
        REQ.clear();await cam(pg,.07,0);await pg.wait_for_timeout(2500);await settleHR(pg,30)
        st=await pg.evaluate(PLAN);await pg.screenshot(path='/tmp/shots/v224_far2.png');n,tot=stdpx('/tmp/shots/v224_far2.png')
        HOLES.append(st)
        P('duże oddalenie:',st,'piksele zwykłych',n,'zapytania o zwykłe',nstd())
        t('duże oddalenie: okno szczegółowe z poziomu 10–12, baza grubsza; bez zwykłych zdjęć',10<=st['z']<=12 and 8<=st['zb']<st['z'] and n<=tot*.002 and nstd()==0 and st['nB']<=16,(st,n,nstd()))
        t('brak błędów strony',not [l for l in logs if 'pageerror' in l],logs[:5])
        await b.close()
        # --- 2) na wschód od linii brak ostrych zdjęć: tam zwykłe, bez białego paska na granicy ---
        E,N=TF.transform(lo,la);W['cut']=E+30   # 30 m na wschód od auta
        T2=(la+40/111195,lo+55/k);G.TG.append(T2)   # 55 m na wschód – brak ostrych
        REQ.clear()
        b,pg,logs=await boot(p,la,lo)
        await goto(pg,la,lo,hd=0,speed=0,zoom=1.0,tilt=0,wait=800)
        await settleHR(pg)
        await pg.wait_for_timeout(1500)
        q=await G.pshot(pg,'/tmp/shots/v224_cut.png',[list(T1),list(T2)])
        c1=G.blob('/tmp/shots/v224_cut.png',q[0][0],q[0][1],10,G.CYA);m1=G.blob('/tmp/shots/v224_cut.png',q[0][0],q[0][1],10,G.MAG)
        c2=G.blob('/tmp/shots/v224_cut.png',q[1][0],q[1][1],10,G.CYA);m2=G.blob('/tmp/shots/v224_cut.png',q[1][0],q[1][1],10,G.MAG)
        st=await pg.evaluate(PLAN)
        HOLES.append(st)
        P('pół na pół:',st,'T1',q[0],c1,m1,'T2',q[1],c2,m2,'zapytania o zwykłe',nstd())
        t('tam, gdzie są ostre zdjęcia – ostre (T1)',c1 and not m1,(c1,m1))
        t('tam, gdzie ich nie ma – zwykłe zdjęcia (T2)',m2 and not c2 and nstd()>0,(c2,m2,nstd()))
        bx=int(q[0][0]*2+(30+20)*2.8*2)   # granica (piksele zrzutu)
        fr=fringe('/tmp/shots/v224_cut.png',bx-60,bx+60,300,960)
        P('granica x≈',bx,'wiersze z białym paskiem',fr)
        t('na granicy ostrych i zwykłych zdjęć bez białego paska',fr[0]<=fr[1]*.1,fr)
        t('brak błędów strony (pół na pół)',not [l for l in logs if 'pageerror' in l],logs[:5])
        await b.close()
        W['cut']=None
        # --- 3) awarie warstwy wysokiej rozdzielczości: błędy / brak odpowiedzi – po chwili zwykłe zdjęcia ---
        for mode,lim in (('err',3000),('hang',6500)):
            W['hr']=mode;REQ.clear()
            b,pg,logs=await boot(p,la,lo,'domcontentloaded')   # zawieszone obrazki opóźniają zdarzenie load
            await goto(pg,la,lo,hd=0,speed=0,zoom=1.0,tilt=0,wait=300)
            t0=time.time();seen=None
            while time.time()-t0<12:
                await pg.wait_for_timeout(250)
                await pg.screenshot(path='/tmp/shots/v224_'+mode+'.png');n,tot=stdpx('/tmp/shots/v224_'+mode+'.png')
                if n>tot*.5:seen=time.time()-t0;break
            P(mode,': zwykłe zdjęcia widać po',seen,'s; zapytania o ostre',nhr(),'tryb',await pg.evaluate("HR.mode"))
            t('ostre zdjęcia '+('zwracają błędy' if mode=='err' else 'nie odpowiadają')+' – zwykłe zdjęcia widać po najwyżej '+str(lim/1000)+' s',seen is not None and seen*1000<=lim,seen)
            t('brak błędów strony ('+mode+')',not [l for l in logs if 'pageerror' in l],logs[:5])
            await b.close()
        W['hr']='ok'
        t('każdy widoczny wczytany kafelek bazowy jest rysowany (bez dziur pod oknem)',all(h['nB']==h['nb1'] for h in HOLES),[(h['zb'],h['nB'],h['nb1']) for h in HOLES])
    t.end()
if __name__=='__main__':asyncio.run(main())
