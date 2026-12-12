# Wersja 242: bez mgły w widoku 3D – dalsza mapa pod szczegółową, niebo tylko nad jej brzegiem (zwykle ponad ekranem).
# APP=/tmp/app/v242.html VER="wersja 242" python3 t_v242.py
import asyncio,sys,os,math,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
from x236soak import geo
t=T()
Z12=[]
APP=os.environ.get('APP','/tmp/app/v242.html');VER=os.environ.get('VER','wersja 242')
INFO="""()=>{const e=$('sky'),r=e.getBoundingClientRect(),f=$('vfar'),fs=getComputedStyle(f),tb=$('top').getBoundingClientRect().bottom;
  return {hz:window.__sky().hz,skyH:Math.round(r.height),top:Math.round(tb),fdisp:fs.display,fop:fs.opacity,ftr:f.style.transform,tilt:tiltE(),sc:scaleCur,
    far:vdFar?{z:vdFar.z,keys:vdFar.keys?vdFar.keys.length:0,zs:vdFar.keys?[...new Set(vdFar.keys.map(k=>+k.split('/')[0]))]:[],orto:vdFar.orto}:null,nz:null}}"""
# udział jasnych, beżowych pikseli (kolor dawnej mgły) w pasie pod górnym paskiem – na zdjęciach lotniczych mgła była jasna, zdjęcia są ciemne
async def scene(p,orto,tdeg,night=False,wh=None):
    import osrm
    a,o,hd,_=roadpos(51.1637,16.9720,('motorway',))
    k=111195*math.cos(math.radians(a))
    d=6000;ta,to=a+d*math.cos(math.radians(hd))/111195,o+d*math.sin(math.radians(hd))/k
    b2,b3,_,_=roadpos(ta,to,('motorway',))
    j=osrm.osrm(f'https://router.project-osrm.org/route/v1/driving/{o},{a};{b3},{b2}?x')
    co=[(c[1],c[0]) for c in j['routes'][0]['geometry']['coordinates']]
    cum,at=poly(co)
    kw={'w':wh[0],'h':wh[1]} if wh else {}
    b,pg,logs=await launch(p,lat=co[0][0],lon=co[0][1],app=APP,night=night,ls={'ortoOn':'true' if orto else 'false','wxMap':'false'},**kw)
    Z12.clear();pg.on('request',lambda q:Z12.append(q.url) if re.search(r'openfreemap\.org/planet/[^/]+/12/',q.url) else None)
    if orto:await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
    await pg.evaluate("""()=>{window.__pfN=0;const o=window.paintFar;if(o)window.paintFar=function(){window.__pfN++;return o.apply(this,arguments)}}""")
    la,lo,h=at(0)
    await goto(pg,la,lo,hd=h,speed=0,zoom=1,tilt=tdeg,wait=1500)
    await plan(pg,co[-1][0],co[-1][1]);await pg.wait_for_timeout(2500)
    await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}setZoom(1);updRecenter();window.__pfN=0}")
    dd=50
    for i in range(14):
        la,lo,h=at(dd);await fix(pg,la,lo,h,21.7);await pg.wait_for_timeout(420);dd+=21.7*0.42*2.4
    await pg.evaluate("()=>{$('evToast').style.display='none'}")
    await pg.wait_for_timeout(1800)
    return b,pg,logs,at,dd
async def lightfrac(pg,y0,y1):
    shot=await pg.screenshot()
    from PIL import Image
    import io
    im=Image.open(io.BytesIO(shot)).convert('RGB');W,H=im.size;sc=W/390
    n=0;m=0
    for y in range(int(y0*sc),int(y1*sc),6):
        for x in range(0,int(W*0.75),6):   # bez prawej kolumny przycisków
            r,g,b=im.getpixel((x,y));n+=1
            if r>200 and g>200 and b>190:m+=1
    return m/max(1,n)
async def main():
    async with async_playwright() as p:
        # 1) zdjęcia lotnicze, 3D z nachyleniem w ruchu (ok. 58,6° przy 78 km/h)
        b,pg,logs,at,dd=await scene(p,True,50)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        r=await pg.evaluate(INFO);P('zdjęcia 3D',json.dumps(r))
        t('zdjęcia, 3D przy 78 km/h: bez mgły i bez nieba (mapa sięga ponad ekran)',r['hz']==-1 and r['skyH']==0,r)
        t('dalsza mapa widoczna (pod szczegółową), powiększona ×4',r['fdisp']=='block' and r['fop']=='1' and re.search(r'scale\((4|4\.\d+|3\.9\d*)\)',r['ftr']) is not None,r['ftr'])
        zs=r['far']['zs'] if r['far'] else []
        t('dalsza mapa na zdjęciach: grubszy poziom kafelków + ostrzejszy tuż za brzegiem szczegółowej, najwyżej 64 + 25',r['far'] and r['far']['orto'] and len(zs)>=2 and max(zs)<=17 and r['far']['keys']<=64+25+40,r['far'])
        lf=await lightfrac(pg,r['top']+8,844*.4)
        P('jasne piksele pod paskiem',round(lf,3))
        t('pas pod górnym paskiem (do 40% wysokości): zdjęcia, nie jasna mgła (jasnych pikseli < 5%)',lf<.05,round(lf,3))
        n=await pg.evaluate("()=>window.__pfN")
        t('dalsza mapa przemalowywana rzadko (ok. 13 s jazdy: najwyżej 8 razy)',n<=8,n)
        # trasa nie blednie w oddali
        c=await pg.evaluate("""()=>{let n=0,m=0;const o=window.fcol;window.fcol=function(h,f,bg){n++;if(f<.97)m++;return o.apply(this,arguments)};try{drawMarkers()}finally{window.fcol=o}return [n,m]}""")
        t('linia trasy w widoku kierowcy nie blednie w oddali (kolor bez mieszania z tłem)',c[0]>0 and c[1]==0,c)
        await b.close()
        # 2) zdjęcia, 3D+ (64°): ewentualne niebo tylko pod górnym paskiem
        b,pg,logs,at,dd=await scene(p,True,64)
        r=await pg.evaluate(INFO);P('zdjęcia 3D+',json.dumps(r))
        t('zdjęcia, 3D+ (64°): niebo najwyżej w pasku górnym (brzeg dalszej mapy pod paskiem)',r['hz']<0 or r['hz']+14<=r['top'],r)
        lf=await lightfrac(pg,r['top']+8,844*.4)
        t('3D+: pod górnym paskiem zdjęcia, nie mgła (jasnych pikseli < 5%)',lf<.05,round(lf,3))
        await b.close()
        # 3) rysowana mapa, 3D i 3D+; noc
        for tdeg,night in ((50,False),(64,False),(64,True)):
            b,pg,logs,at,dd=await scene(p,False,tdeg,night)
            r=await pg.evaluate(INFO);P('rysowana',tdeg,night,json.dumps(r))
            t(f'rysowana mapa, {"3D+" if tdeg==64 else "3D"}{" nocą" if night else ""}: dalsza mapa widoczna, niebo najwyżej pod górnym paskiem',r['fdisp']=='block' and r['fop']=='1' and (r['hz']<0 or r['hz']+14<=r['top']) and r['far'] and not r['far']['orto'],r)
            if tdeg==50 and not night:
                t('rysowana: dalsza mapa zamawia tło z-12 (drogi główne, tereny, wody dalej niż szczegółowe dane; w testach kafelków z-12 nie ma)',len(Z12)>0,len(Z12))
                # gałąź z tłem z-12: podstawiamy kopię szczegółowych danych jako tło i przemalowujemy dalszą mapę
                w=await pg.evaluate("""()=>{const D=vecData;wideD={P:D.P,lat:D.lat,lon:D.lon,z:12,tx:0,ty:0};vdFar=null;return new Promise(res=>setTimeout(()=>res({ok:!!vdFar&&vdFar.wide===wideD,err:errLog.length}),900))}""")
                t('rysowana: dalsza mapa z tłem z-12 i szczegółowymi danymi maluje się bez błędów',w['ok'] and w['err']==0,w)
            if night:
                t('noc: brak błędów',not [l for l in logs if l.startswith('pageerror')] and await pg.evaluate("()=>errLog.length")==0,[l for l in logs][:3])
            await b.close()
        # 4) 2D: bez dalszej mapy i bez nieba; pogoda „mgła” bez zasłony; podpis ustawienia
        b,pg,logs,at,dd=await scene(p,False,0)
        r=await pg.evaluate(INFO)
        t('2D: dalsza mapa ukryta, bez nieba',r['fdisp']=='none' and (r['hz']==-1),r)
        wx=await pg.evaluate("""()=>{const W=innerWidth,H=innerHeight;$('wxMap').checked=true;const k0=wxNow;wxNow={kd:'mgła',t:Date.now()};mx.clearRect(0,0,W,H);drawWx();
          const r=Math.min(2,window.devicePixelRatio||1),k=mk.width/W,d=mx.getImageData(Math.round(W*.3*k),Math.round(H*.1*k),1,1).data;wxNow=k0;$('wxMap').checked=false;return d[3]}""")
        t('pogoda „mgła”: bez szarej zasłony na górze ekranu (piksel przezroczysty)',wx==0,wx)
        lab=await pg.evaluate("()=>$('dmCb').parentElement.textContent.trim()")
        t('ustawienie: „Widok kierowcy podczas trasy (szersze drogi, strzałki na trasie)” – bez „mgła”',lab=='Widok kierowcy podczas trasy (szersze drogi, strzałki na trasie)',lab)
        await pg.evaluate("()=>{$('tilt').click()}");await pg.wait_for_timeout(1500)   # 2D → 3D
        r=await pg.evaluate(INFO)
        t('po przełączeniu na 3D dalsza mapa wraca',r['fdisp']=='block' and r['fop']=='1',r)
        t('bez błędów strony i aplikacji',not [l for l in logs if l.startswith('pageerror')] and await pg.evaluate("()=>errLog.length")==0,([l for l in logs][:3],await pg.evaluate("()=>errLog.slice(0,3)")))
        await b.close()
        # 5) poziomo, 3D+: bez mgły i bez nieba (dalsza mapa pokrywa górę ekranu także obok górnego paska)
        b,pg,logs,at,dd=await scene(p,True,64,False,(844,390))
        r=await pg.evaluate(INFO);P('poziomo 3D+',json.dumps(r))
        t('poziomo (3D+): bez nieba i mgły na górze ekranu (obok górnego paska widać mapę)',r['hz']==-1 and r['skyH']==0 and r['fdisp']=='block',(r['fdisp'],r['hz'],r['skyH']))
        await b.close()
        # 6) gdy szczegółowa mapa sięga daleko ponad ekran, dalszej nie malujemy (oszczędność baterii)
        b,pg,logs,at,dd=await scene(p,False,50)
        g=await pg.evaluate("""()=>new Promise(res=>{tiltDeg=20;tiltDyn=0;applyRot();   // mniejsze nachylenie (bez dodatku za prędkość): brzeg szczegółowej mapy wysoko nad ekranem
          setTimeout(()=>res({e:window.__sky().edge,need:farNeed,disp:getComputedStyle($('vfar')).display,hz:window.__sky().hz}),2500)})""")
        P('mniejsze nachylenie',g)
        t('mniejsze nachylenie (20°): szczegółowa mapa sięga ponad ekran – dalsza ukryta (nie jest malowana), bez nieba',g['e']<-160 and g['disp']=='none' and not g['need'] and g['hz']==-1,g)
        await b.close()
    t.end()
if __name__=="__main__":asyncio.run(main())
