# Wersja 223: ostre zdjęcia (wysoka rozdzielczość) nie znikają po ruszeniu mapy, zmianie przybliżenia ani w szybkiej jeździe – wczytane kafelki są rysowane dalej.
# Generator kafelków z t_v221 (zwykłe zdjęcia: purpurowa kropka w punkcie kontrolnym; wysoka rozdzielczość: turkusowa). Nowe kafelki wysokiej rozdzielczości
# zamówione po ruszeniu mapy odpowiadają z opóźnieniem 4 s – przez ten czas punkt kontrolny ma być nadal turkusowy (ostre zdjęcie już wczytane).
# APP=/tmp/app/v223.html VER="wersja 223" python3 t_v223.py
import asyncio,sys,os,json,math,io,re,time
sys.path.insert(0,'/tmp/pwt')
from h import *
import t_v221 as G
from PIL import Image
from pyproj import Transformer
t=T()
APP=os.environ.get('APP','/tmp/app/v223.html');VER=os.environ.get('VER','wersja 223')
SLOW={'on':False,'n':0}
async def geo(route,req):
    if SLOW['on'] and 'HighResolution' in req.url:
        SLOW['n']+=1;await asyncio.sleep(4)
    return await G.geo(route,req)
async def main():
    async with async_playwright() as p:
        la,lo,hd,tg=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        k=111195*math.cos(math.radians(la))
        T1=(la+40/111195,lo-20/k);G.TG.extend([T1]);G.M['hr']='full'
        b,pg,logs=await launch(p,lat=la,lon=lo,app=APP,ls={'ortoOn':'true'})
        await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
        await pg.reload(wait_until='load');await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
        await goto(pg,la,lo,hd=0,speed=0,zoom=5/2.8,tilt=0,wait=800)   # 5 px/m (od wersji 225 na zdjęciach można przybliżyć bardziej – test zakłada dawną granicę)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        r=await G.waitHR(pg,40);await pg.wait_for_timeout(800)
        P('wczytane:',r)
        async def look(tag,R=14):
            q=await G.pshot(pg,f'/tmp/shots/v223_{tag}.png',[list(T1)])
            c=G.blob(f'/tmp/shots/v223_{tag}.png',q[0][0],q[0][1],R,G.CYA);m=G.blob(f'/tmp/shots/v223_{tag}.png',q[0][0],q[0][1],R,G.MAG)
            return q[0],c,m
        q,c,m=await look('start')
        P('na starcie: rzut',q,'turkus',c,'purpura',m)
        t('na starcie: ostre zdjęcie w punkcie kontrolnym',c and not m and math.hypot(c[0]-q[0],c[1]-q[1])<=1.5,(q,c,m))
        # 1) przesunięcie mapy palcem: 60 m na południe – punkt kontrolny wychodzi poza okno zamawianych kafelków, ale zostaje na ekranie
        SLOW['on']=True;SLOW['n']=0
        await pg.evaluate("()=>{enterFree();panN-=60}");await pg.wait_for_timeout(1500)
        st=await pg.evaluate("()=>{const S=$('rot').clientWidth,T=ortoPlan(vd.cam,vd.s,S,vd.kx,[0,0]);return {hz:T.hz,H:T.H.length,cam:[vd.cam.lat,vd.cam.lon]}}")
        q,c,m=await look('pan')
        P('po przesunięciu: rzut',q,'turkus',c,'purpura',m,'stan',st,'nowe zapytania (opóźnione)',SLOW['n'])
        t('po przesunięciu mapy: punkt na ekranie, poza oknem nowych kafelków',0<q[0]<390 and 70<q[1]<800 and SLOW['n']>0,(q,SLOW['n']))
        t('po przesunięciu mapy: dalej ostre zdjęcie (bez powrotu do rozmytego)',c and not m,(c,m))
        # 2) zmiana przybliżenia (inny poziom kafelków), nowe kafelki opóźnione
        await pg.evaluate("()=>{recenter()}");await pg.wait_for_timeout(1200)
        n0=SLOW['n'];lz0=await pg.evaluate("HR.lz")
        need=.2 if lz0==16 else .32   # z dala od progu z histerezą (płótno bywa malowane w skali o ~10% innej niż ustawiona)
        sd=await pg.evaluate("(m)=>1/(m*vq)",need)
        await pg.evaluate("(sd)=>{setZoom(sd/scaleBase)}",sd);await pg.wait_for_timeout(2500)
        st=await pg.evaluate("()=>{const S=$('rot').clientWidth,T=ortoPlan(vd.cam,vd.s,S,vd.kx,[0,0]);return {hz:T.hz,lz:HR.lz,lv:[...new Set(T.H.map(h=>h.z))],s:vd.s,vq}}")
        q,c,m=await look('zoom',10)
        P('zmiana przybliżenia: poziom przed',lz0,'po',st,'nowe zapytania',SLOW['n']-n0,'turkus',c,'purpura',m)
        t('po zmianie przybliżenia: nowy poziom, punkt kontrolny dalej ostry, bez zwykłych zdjęć (od wersji 224 pod wczytywanymi kafelkami zawsze ostra warstwa bazowa – poprzedni poziom już nie jest potrzebny)',st['lz']!=lz0 and c and not m,(lz0,st,SLOW['n']-n0,c,m))
        # 3) szybka jazda: nowych kafelków nie zamawiamy, ale wczytane zostają
        st=await pg.evaluate("()=>{const g=gpsOk,lz=HR.lz;gpsOk=Object.assign({},g,{speed:25});const S=$('rot').clientWidth,T=ortoPlan(vd.cam,vd.s,S,vd.kx,[0,0]);gpsOk=g;HR.lz=lz;return {hz:T.hz,n:T.H.length}}")
        t('szybka jazda: najwyżej poziom 14 (od wersji 224 ostre zdjęcia są podkładem), wczytane ostre zdjęcia dalej rysowane',0<st['hz']<=14 and st['n']>0,st)
        # 4) malowanie z wyprzedzeniem przy oddalaniu (mniejsza skala): wczytane kafelki zostają
        st=await pg.evaluate("()=>{const S=$('rot').clientWidth,T=ortoPlan(vd.cam,vd.s*.55,S,vd.kx,[0,0]);return {hz:T.hz,n:T.H.length}}")
        t('oddalanie (malowanie w mniejszej skali): wczytane ostre zdjęcia dalej rysowane',st['n']>0,st)
        # 5) poziom z histerezą: drobna zmiana przybliżenia przy progu nie przełącza poziomu
        st=await pg.evaluate("""()=>{const S=$('rot').clientWidth,kx=vd.kx,c=vd.cam,out=[];HR.lz=15;
          for(const m of [.112,.108,.1,.12,.125,.135]){const s=1/(m*vq);const T=ortoPlan(c,s,S,kx,[0,0]);out.push([m,T.hz])}return out}""")
        P('poziomy przy zmianie przybliżenia (m/piksel → poziom):',st)
        t('poziom z histerezą (12% za progiem 0,115 m)',[x[1] for x in st]==[15,15,16,16,16,15],st)
        st=await pg.evaluate("()=>{const S=$('rot').clientWidth,T=ortoPlan(vd.cam,vd.s,S,vd.kx,[0,0]);let n=0;for(const o of ORTO.values())if(o.hr&&o.st===1)n++;return {drawn:T.H.length,cached:n}}")
        t('rysowanych kafelków wysokiej rozdzielczości najwyżej 32 (od wersji 224: 16 bazowych + 16 okna; więcej spowalnia malowanie)',0<st['drawn']<=32,st)
        # 6) pamięć: najwyżej 40 kafelków wysokiej rozdzielczości, rysowane zostają
        st=await pg.evaluate("()=>{let n=0;for(const o of ORTO.values())if(o.hr)n++;return n}")
        t('pamięć kafelków wysokiej rozdzielczości ograniczona (od wersji 224 najwyżej 56 przed przycięciem do 48)',st<=56,st)
        t('brak błędów strony',not [l for l in logs if 'pageerror' in l],logs[:5])
        await b.close()
    t.end()
if __name__=='__main__':asyncio.run(main())
