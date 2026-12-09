# Wersja 219: zdjęcia lotnicze (ortofotomapa GUGiK, Geoportal WMTS EPSG:3857) jako tło mapy – opcja w Ustawieniach.
# Geoportal jest tu nieosiągalny: kafelki zastępuje generator (szare tło, kreska na brzegu kafelka, purpurowa kropka w znanym punkcie).
# APP=/tmp/app/v219.html VER="wersja 219" python3 t_v219.py
import asyncio,sys,os,json,math,io,re,time
sys.path.insert(0,'/tmp/pwt')
from h import *
from PIL import Image,ImageDraw
t=T()
APP=os.environ.get('APP','/tmp/app/v219.html');VER=os.environ.get('VER','wersja 219')
REQ=[];MODE={'fail':False}
TGT=[None]
def tile_png(z,x,y):
    im=Image.new('RGB',(256,256),(92,104,84));d=ImageDraw.Draw(im)
    for i in range(0,256,32):d.line([(i,0),(i,255)],fill=(100,112,92));d.line([(0,i),(255,i)],fill=(100,112,92))
    d.line([(0,0),(255,0)],fill=(70,80,64));d.line([(0,0),(0,255)],fill=(70,80,64))
    if TGT[0]:
        la,lo=TGT[0];n=2**z
        fx=((lo+180)/360*n-x)*256;fy=((1-math.log(math.tan(math.radians(la))+1/math.cos(math.radians(la)))/math.pi)/2*n-y)*256
        r=5
        if -r<=fx<=256+r and -r<=fy<=256+r:d.ellipse([fx-r,fy-r,fx+r,fy+r],fill=(255,0,255))
    b=io.BytesIO();im.save(b,'JPEG',quality=92);return b.getvalue()
async def geo(route,req):
    u=req.url;REQ.append(u)
    if MODE['fail']:return await route.fulfill(status=500,body='')
    m=re.search(r'TILEMATRIX=EPSG:3857:(\d+)&TILEROW=(\d+)&TILECOL=(\d+)',u)
    if not m or 'LAYER=ORTOFOTOMAPA' not in u or 'TILEMATRIXSET=EPSG:3857' not in u:return await route.fulfill(status=400,body='')
    z,y,x=map(int,m.groups())
    await asyncio.sleep(.03)
    return await route.fulfill(status=200,content_type='image/jpeg',body=tile_png(z,x,y))
async def magenta(pg,path,cx,cy,R=30):
    await pg.screenshot(path=path)
    im=Image.open(path).convert('RGB');W,H=im.size;sc=W/390
    xs=[];ys=[]
    for yy in range(int((cy-R)*sc),int((cy+R)*sc)):
        for xx in range(int((cx-R)*sc),int((cx+R)*sc)):
            if 0<=xx<W and 0<=yy<H:
                r,g,b=im.getpixel((xx,yy))
                if r>180 and b>180 and g<90:xs.append(xx);ys.append(yy)
    if not xs:return None
    return (sum(xs)/len(xs)/sc,sum(ys)/len(ys)/sc,len(xs))
async def projshot(pg,path,R=30):
    for i in range(12):
        q0=await pg.evaluate("(a)=>{const q=proj(a[0],a[1]);return q?[q.x,q.y]:null}",list(TGT[0]))
        await pg.screenshot(path=path)
        q1=await pg.evaluate("(a)=>{const q=proj(a[0],a[1]);return q?[q.x,q.y]:null}",list(TGT[0]))
        if q0 and q1 and abs(q0[0]-q1[0])<.2 and abs(q0[1]-q1[1])<.2:break
        await pg.wait_for_timeout(500)
    m=await magenta(pg,path,q1[0],q1[1],R)
    return q1,m
async def main():
    async with async_playwright() as p:
        la,lo,hd,tg=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        b,pg,logs=await launch(p,lat=la,lon=lo,app=APP)
        await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
        await goto(pg,la,lo,hd=0,speed=0,zoom=2.4,tilt=0,wait=1500)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        r=await pg.evaluate("()=>{const e=$('ortoCb');return e?{on:e.checked,grp:e.closest('[data-g]')?e.closest('[data-g]').dataset.g:null,txt:e.parentElement.textContent.trim()}:null}")
        t('opcja „Zdjęcia lotnicze” w grupie Wygląd i mapa, wyłączona (test zaczyna od rysowanej mapy; od wersji 228 domyślnie włączona – zob. t_v228)',r and r['grp']=='look' and r['on'] is False,r)
        await pg.wait_for_timeout(1500)
        t('wyłączona: brak zapytań do Geoportalu',len(REQ)==0,REQ[:3])
        # punkt kontrolny: 70 m na północ i 50 m na wschód od auta
        k=111195*math.cos(math.radians(la));TGT[0]=(la+25/111195,lo+12/k)
        await pg.evaluate("()=>{const e=$('ortoCb');e.checked=true;e.onchange()}")
        for i in range(30):   # od wersji 229 płótno jest „pełne” od razu (tło zastępcze, gdy zdjęcia się wczytują) – czekamy też na wczytane kafelki
            await pg.wait_for_timeout(300)
            if await pg.evaluate("ortoFull&&ortoOkN>0"):break
        await pg.wait_for_timeout(800)
        st=await pg.evaluate("()=>({full:ortoFull,ok:ortoOkN,err:ortoErrN,n:ORTO.size,ls:localStorage.getItem('ortoOn'),attr:$('attr').textContent,s:vd&&vd.s,vq})")
        P('stan:',st,'zapytań:',len(REQ))
        t('włączona: kafelki z Geoportalu wczytane i pokrywają całą mapę',st['full'] and st['ok']>0 and st['err']==0,st)
        t('zapisana w ustawieniach (localStorage ortoOn=true)',st['ls']=='true')
        ww=await pg.evaluate("()=>{const a=$('attr');a.textContent=vecAttr()+' · teren: Mapzen / AWS · długi dopisek do sprawdzenia zawijania';const r=[innerWidth,document.documentElement.scrollWidth,Math.round(a.getBoundingClientRect().width)];a.textContent=vecAttr();return r}")
        t('długi podpis mapy nie poszerza strony (zawija się)',ww[0]==390 and ww[1]<=390 and ww[2]<=370,ww)
        t('podpis: zdjęcia © GUGiK',('GUGiK' in st['attr']),st['attr'])
        zs=sorted(set(int(re.search(r'EPSG:3857:(\d+)&',u).group(1)) for u in REQ if 'EPSG:3857:' in u))   # od wersji 221 także zdjęcia wysokiej rozdzielczości (EPSG:2180)
        ze=round(math.log2(156543.03*math.cos(math.radians(la))*st['s']*st['vq']))
        P('poziomy kafelków:',zs,'oczekiwany ok.',ze)
        t('poziom zdjęć dobrany do skali mapy (piksel zdjęcia ≈ piksel ekranu; od wersji 221 w górę, najwyżej 19)',zs and max(zs)<=min(19,ze+1) and max(zs)>=ze-2,(zs,ze))
        n1=await pg.evaluate("()=>{const T=ortoPlan(vd.cam,vd.s,$('rot').clientWidth,vd.kx,null);return T.L.length}")
        t('najwyżej 2 × 64 kafelki na płótno',0<n1<=128,n1)
        # wyrównanie: purpurowa kropka na zdjęciu tam, gdzie aplikacja rzutuje ten punkt (2D)
        await pg.wait_for_timeout(800)
        await pg.evaluate("""(a)=>{const o=paintVec;paintVec=function(cam,sh,sp){o.apply(this,arguments);const S=$('rot').clientWidth,s=sp||scaleCur,kx=111195*Math.cos(rad(cam.lat));const c=vctx;c.save();c.setTransform(vq,0,0,vq,0,0);c.fillStyle='#0ff';c.beginPath();c.arc(S/2+s*(a[1]-cam.lon)*kx,S/2-s*(a[0]-cam.lat)*111195+20,4,0,7);c.fill();c.restore()};window.__pvO=o;vd=null}""",list(TGT[0]))
        await pg.wait_for_timeout(800)
        q,m=await projshot(pg,'/tmp/shots/v219_2d.png')
        im=Image.open('/tmp/shots/v219_2d.png').convert('RGB');cx=[];cy=[]
        for yy in range(im.size[1]):
            for xx in range(im.size[0]):
                r_,g_,b_=im.getpixel((xx,yy))
                if r_<60 and g_>200 and b_>200:cx.append(xx/2);cy.append(yy/2)
        cyan=(sum(cx)/len(cx),sum(cy)/len(cy)-20) if cx else None
        P('2D: wzorzec (wzór rysowania mapy)',cyan,'dbg',await pg.evaluate("()=>({vf:[vf.cam.lat,vf.cam.lon],vd:[vd.cam.lat,vd.cam.lon],tr:$('vmap').style.transform,s:[vf.s,vd.s]})"))
        await pg.evaluate("()=>{paintVec=window.__pvO;vd=null}")
        P('2D: rzut',q,'kropka',m)
        t('2D: zdjęcie zgodne z mapą (punkt na zdjęciu ≤ 1,5 px od rzutu aplikacji)',m and math.hypot(m[0]-q[0],m[1]-q[1])<=1.5,(q,m))
        # 3D z obrotem
        await fix(pg,la,lo,35,0);await cam(pg,2.4,50);await pg.wait_for_timeout(2500)
        for i in range(20):
            await pg.wait_for_timeout(300)
            if await pg.evaluate("ortoFull"):break
        await pg.wait_for_timeout(600)
        q,m=await projshot(pg,'/tmp/shots/v219_3d.png',40)
        P('3D: rzut',q,'kropka',m)
        t('3D z obrotem: zdjęcie zgodne z mapą (≤ 2 px)',m and math.hypot(m[0]-q[0],m[1]-q[1])<=2,(q,m))
        # widok jazdy (3D, mniejsze przybliżenie): całe płótno poziom niżej, przy aucie ostre zdjęcia
        n0=len(REQ);await cam(pg,0.4,50);await pg.wait_for_timeout(3000)
        for i in range(20):
            await pg.wait_for_timeout(300)
            if await pg.evaluate("ortoFull"):break
        await pg.wait_for_timeout(1500)
        pl=await pg.evaluate("()=>{const T=ortoPlan(vd.cam,vd.s,$('rot').clientWidth,vd.kx,vShift($('rot').clientWidth,vd.s,vd.cam));return {z:T.z,zt:T.zt,n:T.L.length,full:T.full,s:vd.s}}")
        zr=sorted(set(int(re.search(r'EPSG:3857:(\d+)&',u).group(1)) for u in REQ[n0:] if 'EPSG:3857:' in u))
        P('widok jazdy:',pl,'poziomy zapytań',zr,'zapytań',len(REQ)-n0)
        t('widok jazdy: całe płótno pokryte, przy aucie zdjęcia w pełnej ostrości (poziom docelowy)',pl['full'] and pl['zt']>pl['z'] and pl['zt'] in zr and pl['n']<=128 and pl['s']<2,(pl,zr))
        await pg.screenshot(path='/tmp/shots/v219_drive.png')
        await cam(pg,2.4,50);await pg.wait_for_timeout(1500)
        rr=await pg.evaluate("()=>{let n=0,seq=[];const a=drawRailSet,b=ortoPaint;drawRailSet=function(){seq.push('r');return a.apply(this,arguments)};ortoPaint=function(){seq.push('o');return b.apply(this,arguments)};paintVec(vd.cam,null,vd.s);drawRailSet=a;ortoPaint=b;return {seq:seq.join(''),rail:!!(vecData.P.rail||vecData.P.rsv),full:ortoFull}}")
        t('tory kolejowe rysowane na zdjęciach (po zdjęciach)',rr['rail'] and rr['full'] and rr['seq'].endswith('or'),rr)
        # trasa na zdjęciach
        await plan(pg,51.104,17.0395);await pg.wait_for_timeout(4500)
        await pg.screenshot(path='/tmp/shots/v219_route.png')
        rt=await pg.evaluate("()=>({r:!!route,len:route?Math.round(route.len):0})")
        im=Image.open('/tmp/shots/v219_route.png').convert('RGB');W,H=im.size
        blue=sum(1 for yy in range(0,H,3) for xx in range(0,W,3) if (lambda c:c[2]>170 and c[0]<120 and c[2]-c[1]>40)(im.getpixel((xx,yy))))
        t('trasa rysowana na zdjęciach',rt['r'] and blue>200,(rt,blue))
        # wydajność malowania
        ms=await pg.evaluate("()=>{const a=[];for(let i=0;i<8;i++){const t0=performance.now();paintVec(vd.cam,null,vd.s);a.push(performance.now()-t0)}a.sort((x,y)=>x-y);return a}")
        P('paintVec ze zdjęciami (ms):',[round(x,1) for x in ms])
        t('malowanie mapy ze zdjęciami szybkie (mediana < 40 ms)',ms[4]<40,ms)
        # noc: zdjęcia przyciemnione
        def avg(path):
            im=Image.open(path).convert('RGB');sc=im.size[0]/390;px=[im.getpixel((int(x*sc),int(y*sc))) for x in range(20,370,7) for y in range(330,420,7)]
            return [round(sum(c[i] for c in px)/len(px)) for i in range(3)]
        await pg.screenshot(path='/tmp/shots/v219_day.png');px0=avg('/tmp/shots/v219_day.png')
        await pg.evaluate("()=>{night=true;applyNight()}");await pg.wait_for_timeout(1500)
        await pg.screenshot(path='/tmp/shots/v219_night.png');px1=avg('/tmp/shots/v219_night.png')
        P('piksel dzień/noc',px0,px1)
        t('nocą zdjęcia przyciemnione',sum(px1)<sum(px0)*.75,(px0,px1))
        await pg.evaluate("()=>{night=false;applyNight()}");await pg.wait_for_timeout(800)
        # tryb kafelków (Leaflet)
        await pg.evaluate("()=>{try{endNav()}catch(e){}}")
        await pg.evaluate("()=>setVec(false)");await pg.wait_for_timeout(2500)
        lf=await pg.evaluate("()=>({l:!!(ortoL&&map.hasLayer(ortoL)),osm:map.hasLayer(osm),img:[...document.querySelectorAll('#map img')].filter(i=>i.src.includes('geoportal')).length,attr:$('attr').textContent})")
        t('tryb kafelków: warstwa zdjęć Geoportalu nad OSM',lf['l'] and lf['osm'] and lf['img']>0 and 'GUGiK' in lf['attr'],lf)
        await pg.evaluate("()=>{const e=$('ortoCb');e.checked=false;e.onchange()}");await pg.wait_for_timeout(500)
        lf=await pg.evaluate("()=>({l:!!(ortoL&&map.hasLayer(ortoL)),osm:map.hasLayer(osm),attr:$('attr').textContent})")
        t('tryb kafelków: wyłączenie zdjęć przywraca OSM',not lf['l'] and lf['osm'] and 'GUGiK' not in lf['attr'],lf)
        await pg.evaluate("()=>{const e=$('ortoCb');e.checked=true;e.onchange()}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>setVec(true)");await pg.wait_for_timeout(1500)
        lf=await pg.evaluate("()=>({l:!!(ortoL&&map.hasLayer(ortoL)),osm:map.hasLayer(osm)})")
        t('powrót do mapy wektorowej: warstwa Leaflet zdjęć zdjęta',not lf['l'] and not lf['osm'],lf)
        # wyłączenie w trybie wektorowym
        await goto(pg,la,lo,hd=0,speed=0,zoom=2.4,tilt=0,wait=800)
        await pg.evaluate("()=>{const e=$('ortoCb');e.checked=false;e.onchange()}");await pg.wait_for_timeout(1500)
        n0=len(REQ)
        st=await pg.evaluate("()=>({full:ortoFull,attr:$('attr').textContent,ls:localStorage.getItem('ortoOn')})")
        await pg.evaluate("()=>{vd=null}");await pg.wait_for_timeout(1200)
        t('wyłączona: rysowana mapa wraca, bez nowych zapytań, podpis bez GUGiK',not st['full'] and 'GUGiK' not in st['attr'] and st['ls']=='false' and len(REQ)==n0,(st,len(REQ)-n0))
        m=await magenta(pg,'/tmp/shots/v219_off.png',195,300,190)
        t('wyłączona: zdjęć nie widać',m is None,m)
        # po przeładowaniu – ustawienie zostaje
        await pg.evaluate("()=>{const e=$('ortoCb');e.checked=true;e.onchange()}");await pg.wait_for_timeout(300)
        await pg.reload(wait_until='load');await pg.wait_for_timeout(2500)
        r=await pg.evaluate("()=>({cb:$('ortoCb').checked,on:ortoOn})")
        t('po ponownym uruchomieniu zdjęcia nadal włączone',r['cb'] and r['on'],r)
        t('brak błędów strony',not [l for l in logs if 'pageerror' in l],logs[:5])
        await b.close()
        # Geoportal nie odpowiada (nowe uruchomienie, zdjęcia włączone): rysowana mapa zostaje, jeden komunikat
        MODE['fail']=True;REQ.clear()
        b,pg,logs=await launch(p,lat=la,lon=lo,app=APP,ls={'ortoOn':'true'})
        await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
        await pg.add_init_script("window.__nn=0;addEventListener('DOMContentLoaded',()=>new MutationObserver(()=>{const b=document.body;if(!b)return;const has=(b.innerText||'').includes('Zdjęcia lotnicze niedostępne');if(has&&!window.__on)window.__nn++;window.__on=has}).observe(document.body,{childList:true,subtree:true,characterData:true}))")
        await pg.reload(wait_until='load')
        await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
        await pg.evaluate("()=>{ORTO.clear();ortoVer++;vd=null}")
        await goto(pg,la,lo,hd=0,speed=0,zoom=2.4,tilt=0,wait=1500)
        for i in range(6):
            await pg.wait_for_timeout(500);await fix(pg,la,lo,0,0)
        await pg.evaluate("()=>setZoom(1.2)");await pg.wait_for_timeout(2000)
        st=await pg.evaluate("()=>({full:ortoFull,err:ortoErrN,ok:ortoOkN,w:ortoWarned,nn:window.__nn,data:!!vecData})")
        P('awaria:',st,'zapytań',len(REQ))
        await pg.screenshot(path='/tmp/shots/v219_fail.png')
        t('Geoportal nie odpowiada: rysowana mapa zostaje i jeden komunikat',not st['full'] and st['err']>=8 and st['w'] and st['nn']==1 and st['data'],st)
        t('brak błędów strony (awaria)',not [l for l in logs if 'pageerror' in l],logs[:5])
        await b.close()
    t.end()
asyncio.run(main())
