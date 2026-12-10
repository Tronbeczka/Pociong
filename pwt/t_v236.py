# Wersja 236: poprawki z przeglądu – światła auta nocą (poświata tuż za autem, miękka; snop z miękkimi brzegami), cień auta przy niskim słońcu, ponowne próby
# pobrania ograniczeń prędkości, przyciski przeglądania mapy na zdjęciach, pomiar szybkości ze zdjęciami.
# APP=/tmp/app/v236.html VER="wersja 236" python3 t_v236.py
import asyncio,sys,os,math,time,urllib.parse
sys.path.insert(0,'/tmp/pwt')
from h import *
import t_v221 as G
t=T()
APP=os.environ.get('APP','/tmp/app/v236.html');VER=os.environ.get('VER','wersja 236')
XL,XO=51.1378168,17.0679643
GEOM="""const el=$('carIcon'),q0=proj(carGeo.lat,carGeo.lon),D=carTopD||carTopBuild(),Lm=(parseFloat(el.style.width)||el.offsetWidth||96)/(vf.s*q0.k),Wm=Lm*D.W/D.L;
  const h=rad(carHdG),fE=Math.sin(h),fN=Math.cos(h),rE=Math.cos(h),rN=-Math.sin(h),cl=111195*Math.cos(rad(carGeo.lat));
  const P=(a,b)=>proj(carGeo.lat+(fN*a+rN*b)/111195,carGeo.lon+(fE*a+rE*b)/cl);
  const k=mk.width/innerWidth,px=q=>{if(!q)return null;const d=mx.getImageData(Math.round(q.x*k),Math.round(q.y*k),1,1).data;return [d[0],d[1],d[2],d[3]]};"""
BEAM="""(brk)=>{const W=innerWidth,H=innerHeight;if(brk)$('carIcon').classList.add('brk');mx.clearRect(0,0,W,H);carBeams();"""+GEOM+"""
  const rear=tiltDeg>8&&!carTopOn,bk=rear?Lm*.04:-Lm*.47,fr=rear?Lm*.8:Lm*.47;
  const glow=[0,.2,.4,.6,.8,1.0,1.2].map(f=>px(P(bk-Lm*f,0))),across=[0,.25,.5,.75,1,1.25,1.5].map(r=>px(P(bk-Lm*.2,Wm*r)));
  const beam=[0,.4,.8,1.2,1.6,2.0,2.4,2.8].map(r=>px(P(fr+Lm*1.3,Wm*r)));
  mx.clearRect(0,0,W,H);if(brk)$('carIcon').classList.remove('brk');return {rear,glow,across,beam,Lm:Math.round(Lm*10)/10}}"""
async def main():
    async with async_playwright() as p:
        k=111195*math.cos(math.radians(XL));A=math.radians(320)
        at=lambda D:(XL+D*math.cos(A)/111195,XO+D*math.sin(A)/k)
        la,lo,hd,tg=roadpos(*at(-210),['tertiary']);hd=(math.degrees(math.atan2((XO-lo)*k,(XL-la)*111195))+360)%360;DST=at(700)
        # --- 1) światła nocą ---
        b,pg,logs=await launch(p,lat=la,lon=lo,app=APP,night=True)
        await goto(pg,la,lo,hd=hd,speed=0,zoom=1.6,tilt=0,wait=1000)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        await plan(pg,DST[0],DST[1]);await pg.wait_for_timeout(4000)
        for _ in range(3):await fix(pg,la,lo,hd,12);await pg.wait_for_timeout(400)
        for nm,zoom,tilt in (('3D',2.4,50),('2D',2.2,0)):
            await cam(pg,zoom,tilt);await pg.wait_for_timeout(1800)
            for brk in (False,True):
                r=await pg.evaluate(BEAM,brk);P(nm,'hamowanie' if brk else '',r)
                gl=[x[3] for x in r['glow']];ac=[x[3] for x in r['across']];bm=[x[3] for x in r['beam']]
                if nm=='3D':
                    t('3D%s: poświata lamp zaczyna się tuż za tyłem auta (najmocniejsza przy aucie, potem słabnie do zera)'%(' (hamowanie)' if brk else ''),r['rear'] and gl[0]>0 and gl[1]>=gl[2]>=gl[3]>=gl[4] and gl[-1]==0 and all(x[0]>=200 and x[1]<=80 for x in r['glow'] if x[3]>0),gl)
                else:
                    t('2D%s: poświata za tylnym zderzakiem, słabnie do zera'%(' (hamowanie)' if brk else ''),(not r['rear']) and gl[0]>0 and gl[1]>=gl[2]>=gl[3]>=gl[4] and gl[-1]==0,gl)
                t('%s%s: poświata miękka w poprzek (bez ostrej krawędzi): co najmniej 4 różne poziomy, na końcu zero'%(nm,' (hamowanie)' if brk else ''),len(set(ac))>=4 and ac[-1]==0 and ac[0]>ac[2],ac)
                if not brk:
                    lv=[x for x in bm];steps=sum(1 for i in range(1,len(lv)) if lv[i]<lv[i-1])
                    t('%s: snop reflektorów z miękkimi brzegami (jasność maleje schodkami na boki, na końcu zero)'%nm,bm[0]>0 and bm[-1]==0 and steps>=3,bm)
                else:g3=gl
            if nm=='3D':t3=r
        t('brak błędów strony (noc)',not [l for l in logs if 'pageerror' in l or 'console' in l],logs[:5])
        await b.close()
        # --- 2) cień auta od słońca ---
        b,pg,logs=await launch(p,lat=la,lon=lo,app=APP)
        await goto(pg,la,lo,hd=hd,speed=0,zoom=2.4,tilt=50,wait=800)
        sh=await pg.evaluate("""()=>{const o={},keep=window.sunPos;try{for(const el of [5,12,25,45]){window.sunPos=()=>({el,az:150});carShKey='?';carShadow();o[el]=$('carIcon').style.filter}}finally{window.sunPos=keep;carShKey='?';carShadow()}return o}""")
        P('cień:',sh)
        import re as _re
        def par(f):   # przeglądarka może zapisać kolor na początku: drop-shadow(rgba(0, 0, 0, 0.13) -12px 5px 4px)
            px_=[float(x) for x in _re.findall(r'(-?[\d.]+)px',f or '')];al=_re.search(r'rgba\(0, ?0, ?0, ?([\d.]+)\)',f or '')
            return (px_[0],px_[1],px_[2],float(al.group(1))) if len(px_)>=3 and al else None
        q={k:par(v) for k,v in sh.items()}
        t('cień auta: przy niskim słońcu blady (≤ 0,15), przy wysokim wyraźniejszy (≥ 0,35)',q['5'] and q['45'] and q['5'][3]<=.15 and q['45'][3]>=.35 and q['5'][3]<q['12'][3]<q['25'][3]<=q['45'][3],q)
        t('cień auta: przesunięcie przy niskim słońcu najwyżej 22 px (dotąd ok. 30 px przy 9 m)',q['5'] and math.hypot(q['5'][0],q['5'][1])<=22,q)
        await b.close()
        # --- 3) ograniczenia prędkości: ponowna próba po nieudanym zapytaniu ---
        a,o,h2,tg2=roadpos(51.1175,16.9900,('primary',))
        b,pg,logs=await launch(p,lat=a,lon=o,app=APP)   # od razu w miejscu z limitem w OSM (60) – pierwsze zapytanie o limity jest o to miejsce
        n=[0];tf=[None]
        async def ovh(route,req):
            q=urllib.parse.parse_qs(req.post_data or '').get('data',[req.post_data or ''])[0]
            if '"maxspeed"' in q and n[0]<3:   # pierwsze zapytanie o limity: wszystkie trzy serwery zawodzą
                n[0]+=1;tf[0]=time.time()
                return await route.fulfill(status=503,body='')
            return await route.fallback()
        await pg.route(lambda u:'/api/interpreter' in u,ovh)
        await pg.reload(wait_until='domcontentloaded');await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
        await goto(pg,a,o,hd=h2,speed=2,zoom=2.0,tilt=50,wait=1500)
        s0=await pg.evaluate("()=>({sp:!!(vecData&&vecData.spOk),lim:$('limv').textContent,imp:$('lim').classList.contains('imp')})")
        t0=time.time();s1=None
        for i in range(30):
            await pg.wait_for_timeout(1000)
            s1=await pg.evaluate("()=>({sp:!!(vecData&&vecData.spOk),lim:$('limv').textContent,imp:$('lim').classList.contains('imp')})")
            if s1['sp'] and not s1['imp']:break
        dt=time.time()-tf[0] if tf[0] else None
        P('limity:',s0,s1,'od nieudanego zapytania',dt and round(dt,1),'s, nieudanych zapytań',n[0])
        t('nieudane zapytanie o limity: ponowna próba po ok. 15 s, potem limit z OSM na ekranie (60, bez czekania na GPS)',n[0]==3 and not s0['sp'] and s1['sp'] and not s1['imp'] and s1['lim']=='60' and dt is not None and 14<=dt<=35,(s0,s1,n[0],dt))
        await b.close()
        # --- 4) przyciski przeglądania na zdjęciach, pomiar szybkości ---
        b,pg,logs=await launch(p,lat=la,lon=lo,app=APP,ls={'ortoOn':'true'})
        await pg.evaluate("()=>{ortoOn=false}");await pg.context.route('https://mapy.geoportal.gov.pl/**',G.geo);await pg.reload(wait_until='domcontentloaded')
        await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
        await goto(pg,la,lo,hd=hd,speed=0,zoom=1.2,tilt=0,wait=800);await G.waitHR(pg,40)
        c=await pg.evaluate("()=>{const o={};for(const id of ['brwFav','brwBack','brwGo']){const e=$(id);e.style.display='block';o[id]=getComputedStyle(e).backgroundColor;e.style.display=''}return {o,cls:document.body.classList.contains('orto')}}")
        P('przyciski:',c)
        t('zdjęcia: „Zapisz to miejsce” i „Wróć” ciemne, „Jedź tutaj” bez zmian (niebieski)',c['cls'] and c['o']['brwFav'].startswith('rgba(25, 30, 37') and c['o']['brwBack'].startswith('rgba(25, 30, 37') and c['o']['brwGo']=='rgb(26, 115, 232)',c)
        await pg.evaluate("()=>{OWNER=true;$('fpsOn').checked=true;$('fpsOn').onchange()}");await cam(pg,1.0,50)   # licznik klatek i pomiar – tryb właściciela
        for i in range(4):await fix(pg,la,lo,hd,8);await pg.wait_for_timeout(800)
        rep=await pg.evaluate("()=>{const H=PF.hist;return {w:window.ortoPaint!==PF.orig.get('ortoPaint').f,txt:(pfReport()||'').split('\\n').filter(l=>/zdjęcia lotnicze|auto/.test(l))}}")
        await pg.evaluate("()=>{$('fpsOn').checked=false;$('fpsOn').onchange();OWNER=false}")
        P('pomiar:',rep)
        t('pomiar szybkości: osobna pozycja „mapa: zdjęcia lotnicze”',rep['w'] and any('zdjęcia lotnicze' in l for l in rep['txt']),rep)
        t('brak błędów strony',not [l for l in logs if 'pageerror' in l or 'console' in l],logs[:5])
        await b.close()
    t.end()
if __name__=='__main__':asyncio.run(main())
