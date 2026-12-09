# Wersja 229: przy zdjęciach lotniczych rysowana mapa nie przebija przez zdjęcia (przesuwanie, wczytywanie): pod spodem warstwa zapasowa ostrych zdjęć
# (dwa poziomy grubsza) i gładkie tło w barwie zdjęć; rysowana mapa tylko tam, gdzie zdjęć nie będzie (poza Polską, błędy).
# Generator z t_v221: wysoka rozdzielczość – niebieski szum; zwykłe zdjęcia – szaro-zielone (92,104,84). Rysowana mapa – jasne tło (#ebe8df) i białe drogi.
# APP=/tmp/app/v229.html VER="wersja 229" python3 t_v229.py
import asyncio,sys,os,math,time
sys.path.insert(0,'/tmp/pwt')
from h import *
import t_v221 as G
from PIL import Image
t=T()
APP=os.environ.get('APP','/tmp/app/v229.html');VER=os.environ.get('VER','wersja 229')
W={'slow':0,'hr':'ok','std':'ok'};REQ=[]
async def geo(route,req):
    REQ.append(req.url)
    try:
        if 'HighResolution' in req.url:
            if W['hr']=='err':return await route.fulfill(status=503,body='')
            if W['slow']:await asyncio.sleep(W['slow'])
        elif W['std']=='err':return await route.fulfill(status=503,body='')
        return await G.geo(route,req)
    except Exception:pass
VEC=lambda p:(p[0]>=215 and p[1]>=205 and p[0]-p[2]>=6) or (p[1]>=200 and p[0]>=175 and p[1]-p[2]>=20 and p[1]>=p[0])   # rysowana mapa: beżowe tło, żółtawe drogi, jasna zieleń (biały śnieg i napisy – nie)
def stats(path,y0=220):   # w pasie mapy bez przycisków i auta: udział pikseli rysowanej mapy, tła zastępczego, zwykłych zdjęć (w 3D od y0 – bez nieba i mgiełki przy horyzoncie)
    im=Image.open(path).convert('RGB');n=lt=ph=sd=0
    for y in range(y0,1400,8):
        for x in range(170,640,8):
            if 960<y<1240 and 300<x<480:continue   # auto
            p=im.getpixel((x,y));n+=1
            if VEC(p):lt+=1
            if abs(p[0]-93)<=2 and abs(p[1]-100)<=2 and abs(p[2]-86)<=2:ph+=1   # tło zastępcze #5d6456 (płótno – dokładnie ten kolor)
            elif abs(p[0]-92)<=6 and abs(p[1]-104)<=3 and abs(p[2]-84)<=6:sd+=1   # zwykłe zdjęcia generatora (JPEG)
    return lt/n,ph/n,sd/n
async def boot(p,la,lo,ls=None):
    L={'ortoOn':'true','wxMap':'false'};L.update(ls or {})
    b,pg,logs=await launch(p,lat=la,lon=lo,app=APP,ls=L)
    await pg.evaluate("()=>{ortoOn=false}")   # pierwsze wczytanie (bez podstawionego Geoportalu) nie zamawia zdjęć
    await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
    REQ.clear();await pg.reload(wait_until='domcontentloaded')
    await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
    await pg.evaluate("()=>{if(night){night=false;applyNight()}}")
    return b,pg,logs
PLAN="""()=>{const S=$('rot').clientWidth,sh=vShift(S,vd.s,vd.cam),T=ortoPlan(vd.cam,vd.s,S,vd.kx,sh),P=hrPlan(vd.cam,vd.s,S,vd.kx,sh,tiltDeg>8?1.25:1);
  return {z:P.z,zb:P.zb,zf:P.zf,nf:P.nf,nb:P.nb,nb1:P.nb1,H:T.H.length,full:T.full,pend:T.pend,show:ortoShow,L:T.L.length}}"""
async def main():
    async with async_playwright() as p:
        la,lo,hd,tg=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        G.M['hr']='full'
        # --- 1) przesuwanie przy wolnym wczytywaniu ---
        b,pg,logs=await boot(p,la,lo)
        await goto(pg,la,lo,hd=0,speed=0,zoom=1.0,tilt=0,wait=800);await G.waitHR(pg,40);await pg.wait_for_timeout(1200)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        st=await pg.evaluate(PLAN);P('start:',st)
        t('warstwa zapasowa: dwa poziomy grubsza od bazowej, najwyżej 6 kafelków, wczytana od razu',st['zf']==st['zb']-2 and st['full'],st)
        t('po wczytaniu bazowych zapasowej nie rysujemy (w pustych miejscach bazowych – zwykłe zdjęcia, jak dotąd)',st['nf']==0 and st['nb1']==st['nb'],st)
        # w zasięgu wczytanej warstwy zapasowej, poza wczytanymi bazowymi: zdjęcie (rozmyte), nie tło zastępcze
        tg2=await pg.evaluate("""()=>{const zf=HR.zf,P=hrPlan(vd.cam,vd.s,$('rot').clientWidth,vd.kx,null,1),zb=P.zb;let F=null,Bb=null;
          const ext=(bb,z,r,c)=>{const T=512*HR_RES[z],E=HR_E0+c*T,N=HR_N0-r*T;return bb?[Math.min(bb[0],E),Math.max(bb[1],E+T),Math.min(bb[2],N-T),Math.max(bb[3],N)]:[E,E+T,N-T,N]};
          for(const o of ORTO.values()){if(!o.hr||o.st!==1||o.m)continue;if(o.z===zf)F=ext(F,o.z,o.r,o.c);else if(o.z>zf)Bb=ext(Bb,o.z,o.r,o.c)}
          if(!F||!Bb)return null;const c=PL92.fwd(vd.cam.lat,vd.cam.lon),mE=85,mN=215;   // pół ekranu z zapasem [m]: wschód–zachód 70 m, północ–południe do 205 m (auto niżej)
          const cand=[[Bb[1]+mE+15,c[1]],[Bb[0]-mE-15,c[1]],[c[0],Bb[3]+mN+15],[c[0],Bb[2]-mN-15]].filter(q=>q[0]-mE>=F[0]&&q[0]+mE<=F[1]&&q[1]-mN>=F[2]&&q[1]+mN<=F[3]);
          if(!cand.length)return {none:true,F,Bb,c};const q=cand[0];return {dE:q[0]-c[0],dN:q[1]-c[1],F,Bb,c}}""")
        P('cel w warstwie zapasowej:',tg2)
        if tg2 and not tg2.get('none'):
            W['slow']=4
            await pg.evaluate("(a)=>{enterFree();panN+=a[0];panE+=a[1]}",[tg2['dN'],tg2['dE']]);await pg.wait_for_timeout(1000)
            path='/tmp/shots/v229_fzone.png';await pg.screenshot(path=path);lt,ph,sd=stats(path);st=await pg.evaluate(PLAN)
            P('w warstwie zapasowej:','mapa %.3f tło %.3f'%(lt,ph),st)
            t('poza wczytanymi bazowymi, w zasięgu zapasowej (nowe kafelki 4 s): zdjęcie z warstwy zapasowej, tła zastępczego %.1f%%, rysowanej mapy brak'%(ph*100),ph<.05 and lt<.005 and st['nf']>0,(lt,ph,st))
        else:t('poza wczytanymi bazowymi, w zasięgu zapasowej: znaleziono miejsce do sprawdzenia',False,tg2)
        W['slow']=0
        await pg.evaluate("()=>recenter()");await pg.wait_for_timeout(5500);await G.waitHR(pg,30);await pg.wait_for_timeout(800)
        W['slow']=4
        for i,(dn,de) in enumerate([(450,0),(0,550),(-650,250)]):   # dalej niż wczytane kafelki bazowe (płótno ok. 600 m)
            await pg.evaluate("(a)=>{enterFree();panN+=a[0];panE+=a[1]}",[dn,de]);await pg.wait_for_timeout(900)
            path='/tmp/shots/v229_pan%d.png'%i;await pg.screenshot(path=path);lt,ph,sd=stats(path);st=await pg.evaluate(PLAN)
            P('przesunięcie',i,'jasne %.3f tło %.3f zwykłe %.3f'%(lt,ph,sd),st)
            t('przesunięcie %d (nowe kafelki 4 s): rysowana mapa nie przebija (jej pikseli %.1f%%), bez zwykłych zdjęć'%(i+1,lt*100),lt<.005 and sd<.01 and st['show'],(lt,ph,sd,st))
        # widok 3D: przesunięcie do przodu – daleko przed autem nowe kafelki
        W['slow']=0;await pg.evaluate("()=>recenter()");await pg.wait_for_timeout(1500);await cam(pg,1.0,50);await G.waitHR(pg,30);await pg.wait_for_timeout(1000)
        W['slow']=4;await pg.evaluate("()=>{enterFree();panN+=550}");await pg.wait_for_timeout(1000)
        path='/tmp/shots/v229_pan3d.png';await pg.screenshot(path=path);lt,ph,sd=stats(path,520);st=await pg.evaluate(PLAN)
        P('3D przesunięcie:','mapa %.3f tło %.3f zwykłe %.3f'%(lt,ph,sd),st)
        t('3D, przesunięcie o 550 m (nowe kafelki 4 s): rysowana mapa nie przebija, także daleko (jej pikseli %.1f%%)'%(lt*100),lt<.005 and sd<.01,(lt,ph,sd,st))
        W['slow']=0;await pg.wait_for_timeout(5000)
        st=await pg.evaluate(PLAN);P('po wczytaniu:',st)
        t('po wczytaniu: warstwa bazowa pełna, zapasowej już się nie rysuje',st['full'] and st['nf']==0 and st['nb1']==st['nb'],st)
        # skok w nowe miejsce (poza warstwę zapasową): tło zastępcze, nie rysowana mapa
        W['slow']=4
        await pg.evaluate("()=>{panN+=30000;panE+=2500}");await pg.wait_for_timeout(1200)   # 30 km – nic tam jeszcze nie ma
        path='/tmp/shots/v229_jump.png';await pg.screenshot(path=path);lt,ph,sd=stats(path,520);st=await pg.evaluate(PLAN)
        P('skok 30 km:','jasne %.3f tło %.3f'%(lt,ph),st)
        t('skok o 30 km (nic jeszcze nie ma): gładkie tło w barwie zdjęć zamiast rysowanej mapy',lt<.005 and ph>.5 and st['full'] and st['pend'],(lt,ph,st))
        W['slow']=0;await pg.wait_for_timeout(6000)
        path='/tmp/shots/v229_jump2.png';await pg.screenshot(path=path);lt,ph,sd=stats(path,520)
        t('po wczytaniu skoku: zdjęcia zamiast tła',ph<.03 and lt<.005,(lt,ph))
        t('brak błędów strony',not [l for l in logs if 'pageerror' in l or 'console' in l],logs[:5])
        await b.close()
        # --- 2) zdjęć nie ma (oba rodzaje zwracają błędy): rysowana mapa jak dotąd ---
        W['hr']='err';W['std']='err'
        b,pg,logs=await boot(p,la,lo)
        await goto(pg,la,lo,hd=0,speed=0,zoom=1.0,tilt=0,wait=800);await pg.wait_for_timeout(4000)
        path='/tmp/shots/v229_err.png';await pg.screenshot(path=path);lt,ph,sd=stats(path);st=await pg.evaluate("()=>({full:ortoFull,warned:ortoWarned,errN:ortoErrN})")
        P('błędy:','jasne %.3f tło %.3f'%(lt,ph),st)
        t('Geoportal nie działa: rysowana mapa (zamiast pustego tła)',lt>.5 and ph<.05 and not st['full'],(lt,ph,st))
        await b.close();W['hr']='ok';W['std']='ok'
        # --- 3) poza Polską: rysowana mapa ---
        b,pg,logs=await boot(p,52.5163,13.3777)
        await goto(pg,52.5163,13.3777,hd=0,speed=0,zoom=1.0,tilt=0,wait=800);await pg.wait_for_timeout(3000)
        path='/tmp/shots/v229_de.png';await pg.screenshot(path=path);lt,ph,sd=stats(path);st=await pg.evaluate("()=>({full:ortoFull})")
        P('Berlin:','jasne %.3f tło %.3f'%(lt,ph),st)
        t('poza Polską: rysowana mapa, bez tła zastępczego',lt>.5 and ph<.02 and not st['full'],(lt,ph,st))
        t('brak błędów strony (poza Polską)',not [l for l in logs if 'pageerror' in l or 'console' in l],logs[:5])
        await b.close()
    t.end()
if __name__=='__main__':asyncio.run(main())
