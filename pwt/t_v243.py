# Wersja 243: cała mapa do górnej krawędzi ekranu w 3D – także przy oddaleniu, w 3D+, na wyższych ekranach, w trakcie oddalania, obrotu i jazdy.
# APP=/tmp/app/v243.html VER="wersja 243" python3 t_v243.py
import asyncio,sys,os,math,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
from x236soak import geo
import t_v242 as T42
t=T()
APP=os.environ.get('APP','/tmp/app/v243.html');VER=os.environ.get('VER','wersja 243')
T42.APP=APP
REC="""()=>{window.__hz=[];const f=()=>{try{window.__hz.push([window.__sky().hz,Math.round(scaleCur*1000)/1000])}catch(e){};window.__rq=requestAnimationFrame(f)};window.__rq=requestAnimationFrame(f)}"""
STOP="""()=>{cancelAnimationFrame(window.__rq);const a=window.__hz,bad=a.filter(x=>x[0]>=0);return {n:a.length,bad:bad.length,max:Math.max(-1,...a.map(x=>x[0])),first:bad.slice(0,4)}}"""
ST="()=>({s:Math.round(scaleCur*1000)/1000,hz:window.__sky().hz,farEh:Math.round(farEh),F:vdFar?vdFar.F:null,far:getComputedStyle($('vfar')).display,err:errLog.length})"
# punkt mapy w #rot (te same współrzędne co płótno mapy) – położenie liczone przez przeglądarkę (CSS: perspektywa, rotateX, rotate) wobec proj()
PJCHK="""()=>{const c=vf.cam,out=[];
  for(const [dn,de] of [[150,40],[400,-120],[60,0],[900,200]]){
    const la=c.lat+dn/111195,lo=c.lon+de/vf.kx,u=vf.s*de,v=-vf.s*dn,S=$('rot').clientWidth,d=document.createElement('div');
    d.style.cssText='position:absolute;width:2px;height:2px;margin:-1px 0 0 -1px;left:'+(S/2+u)+'px;top:'+(S/2+v)+'px';$('rot').appendChild(d);
    const r=d.getBoundingClientRect(),q=proj(la,lo);d.remove();
    out.push(q?Math.hypot(r.left+r.width/2-q.x,r.top+r.height/2-q.y):999)}
  return out.map(x=>Math.round(x*10)/10)}"""
async def frames(pg,acts):
    await pg.evaluate(REC)
    for a,w in acts:
        if a:await pg.evaluate(a)
        await pg.wait_for_timeout(w)
    return await pg.evaluate(STOP)
async def screen(p,W,H,orto,tilt,lbl):
    b,pg,logs=await launch(p,w=W,h=H,lat=51.0905,lon=17.0680,app=APP,ls={'ortoOn':'true' if orto else 'false','wxMap':'false'},routes=[('https://mapy.geoportal.gov.pl/**',geo)] if orto else None)
    await goto(pg,51.0905,17.0680,hd=200,speed=0,zoom=1,tilt=tilt,wait=1500)
    return b,pg,logs
async def main():
    async with async_playwright() as p:
        # 1) ekran 375×812 (jak u zgłaszającego), zdjęcia, 3D, bez trasy, postój – sytuacja ze zrzutu, skale od bliska do bardzo daleka
        b,pg,logs=await screen(p,375,812,True,50,'812')
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        inf=await pg.evaluate("()=>({P:PERSP,css:getComputedStyle($('view')).perspective})")
        t('ekran 812 px: perspektywa bez zmian (900 px, CSS i obliczenia)',inf['P']==900 and inf['css']=='900px',inf)
        await pg.evaluate("(sc)=>{setZoom(sc/scaleBase)}",.1);await pg.wait_for_timeout(3000)
        r=await pg.evaluate("()=>{const S=$('rot').clientWidth,sh=vShift(S,scaleCur,vf.cam);return {full:ortoFull,warned:ortoWarned,far:vdFar&&vdFar.orto,sh:Math.round(Math.hypot(sh[0],sh[1])),S}}")
        P('zdjęcia 0,1 px/m',json.dumps(r))
        t('zdjęcia przy 0,1 px/m: szczegółowe płótno wysunięte przed auto (dotąd przy oddaleniu wyśrodkowane – sięgało tam, gdzie dane rysowanej mapy), zdjęcia na całym płótnie, dalsza mapa ze zdjęć',
          r['full'] and not r['warned'] and r['far'] and r['sh']>=0.2*r['S'],r)
        bad=[]
        for sc in (4,1,.3,.1,.03):
            await pg.evaluate("(sc)=>{setZoom(sc/scaleBase)}",sc);await pg.wait_for_timeout(2400)
            r=await pg.evaluate(ST);P('812 zdjęcia 3D',json.dumps(r))
            if not(r['hz']==-1 and r['far']=='block' and r['F']==4):bad.append(r)
        t('zdjęcia, 3D, każda skala 4 → 0,03 px/m: dalsza mapa jest, nieba nie ma (dotąd od 0,3 px/m w dół – niebo na górze ekranu)',not bad,bad)
        t('w 3D dalsza mapa ×4',(await pg.evaluate("()=>farF()"))==4)
        # 3D+
        await pg.evaluate("()=>{$('tilt').click()}");await pg.wait_for_timeout(1500)
        bad=[]
        for sc in (2,.3,.05):
            await pg.evaluate("(sc)=>{setZoom(sc/scaleBase)}",sc);await pg.wait_for_timeout(2400)
            r=await pg.evaluate(ST);P('812 zdjęcia 3D+',json.dumps(r))
            if not(r['hz']==-1 and r['far']=='block' and r['F'] and 6.5<=r['F']<=7.5 and r['farEh']<-5):bad.append(r)
        t('zdjęcia, 3D+ (64°): dalsza mapa ok. ×7, jej brzeg ponad ekranem przy każdej skali',not bad,bad)
        r=await frames(pg,[("()=>{setZoom(3/scaleBase)}",2400)]+[("()=>{setZoom(zoomMul/1.45)}",450)]*5+[(None,1500)])
        P('oddalanie przyciskiem',json.dumps(r))
        t('3D+: oddalanie przyciskiem „−” 5 razy z rzędu – w żadnej klatce nieba',r['bad']==0 and r['n']>40,r)
        r=await frames(pg,[("()=>{setZoom(3/scaleBase)}",2400)]+[("()=>{setZoom(zoomMul*.96)}",40)]*50+[(None,1200)])
        P('oddalanie płynne',json.dumps(r))
        t('3D+: płynne oddalanie (jak szczypanie, 2 s) – w żadnej klatce nieba',r['bad']==0 and r['n']>40,r)
        await pg.evaluate("()=>{setZoom(.5/scaleBase)}");await pg.wait_for_timeout(2000)
        await pg.evaluate(REC);await fix(pg,51.0905,17.0680,hd=290,speed=0);await pg.wait_for_timeout(2500);r=await pg.evaluate(STOP)
        P('obrót',json.dumps(r))
        t('3D+: obrót mapy o 90° – w żadnej klatce nieba',r['bad']==0,r)
        d=await pg.evaluate(PJCHK);P('proj − CSS [px]',d)
        t('ekran 812: rzut punktów mapy (proj) zgodny z obrazem przeglądarki (< 1,5 px)',max(d)<1.5,d)
        t('bez błędów (812)',(await pg.evaluate("errLog.length"))==0 and not logs,(await pg.evaluate("errLog.map(e=>[e.s,e.m])"),logs[:3]))
        await b.close()
        # 2) wyższe ekrany: 390×844 i 440×956 (rysowana mapa i zdjęcia), 3D+
        for (W,H,orto) in ((390,844,False),(440,956,True)):
            b,pg,logs=await screen(p,W,H,orto,64,str(H))
            inf=await pg.evaluate("()=>({P:PERSP,css:getComputedStyle($('view')).perspective})")
            exp=round(900*H/812)
            t(f'ekran {H} px: perspektywa {exp} px (CSS = obliczenia)',inf['P']==exp and inf['css']==f'{exp}px',inf)
            bad=[]
            for sc in (3,.3,.05):
                await pg.evaluate("(sc)=>{setZoom(sc/scaleBase)}",sc);await pg.wait_for_timeout(2400)
                r=await pg.evaluate(ST);P(f'{H} 3D+',json.dumps(r))
                if not(r['hz']==-1 and r['far']=='block' and r['farEh']<-5):bad.append(r)
            t(f'ekran {H} px, {"zdjęcia" if orto else "rysowana"}, 3D+: mapa do górnej krawędzi przy każdej skali (dotąd przy 844 px brzeg tuż przy krawędzi, przy 956 px horyzont na ekranie)',not bad,bad)
            r=await frames(pg,[("()=>{setZoom(3/scaleBase)}",2400)]+[("()=>{setZoom(zoomMul*.96)}",40)]*50+[(None,1200)])
            t(f'ekran {H} px: płynne oddalanie – w żadnej klatce nieba',r['bad']==0 and r['n']>40,r)
            d=await pg.evaluate(PJCHK);P('proj − CSS [px]',d)
            t(f'ekran {H} px: proj() zgodny z obrazem przeglądarki przy perspektywie {exp} px',max(d)<1.5,d)
            await pg.evaluate("()=>{$('tilt').click()}");await pg.wait_for_timeout(1500)   # 3D+ → 2D
            r=await pg.evaluate(ST)
            t(f'ekran {H} px, 2D: dalszej mapy nie ma, nieba nie ma',r['far']=='none' and r['hz']==-1,r)
            t(f'bez błędów ({H})',(await pg.evaluate("errLog.length"))==0 and not logs,(await pg.evaluate("errLog.map(e=>[e.s,e.m])"),logs[:3]))
            await b.close()
        # 3) rysowana mapa: własne tło dalszej mapy (wideF) – kafelki z-10/z-12 (tu zastępcze) wczytane, użyte, osobne od tła szczegółowej
        b,pg,logs=await screen(p,390,844,False,64,'wideF')
        Zr=[]
        body=open('/tmp/wro/wro/14_8968_5478.pbf','rb').read()
        async def low(route,req):
            Zr.append(req.url);return await route.fulfill(status=200,content_type='application/x-protobuf',body=body)
        await pg.context.route(re.compile(r'https://tiles\.openfreemap\.org/planet/[^/]+/(5|6|8|10|12)/\d+/\d+\.pbf'),low)
        await pg.evaluate("()=>{wideFFail=0;wideFail=0}")
        await pg.evaluate("(sc)=>{setZoom(sc/scaleBase)}",.25);await pg.wait_for_timeout(5000)
        r=await pg.evaluate("()=>({wf:wideF?{z:wideF.z,P:!!wideF.P}:null,wd:wideD?{z:wideD.z}:null,same:wideF===wideD,used:!!vdFar&&vdFar.wide===wideF,F:vdFar&&vdFar.F})")
        P('wideF',json.dumps(r),'zapytań z-niskich',len(Zr),sorted(set(u.split('/')[-3] for u in Zr)))
        t('rysowana, 3D+ przy 0,25 px/m: dalsza mapa ma własne tło z-10 (skala dalszej mapy 0,034), szczegółowa – z-12; dalsza go używa',
          r['wf'] and r['wf']['z']==10 and r['wf']['P'] and r['wd'] and r['wd']['z']==12 and not r['same'] and r['used'],r)
        await pg.evaluate("(sc)=>{setZoom(sc/scaleBase)}",.015);await pg.wait_for_timeout(5000)
        r=await pg.evaluate("()=>({wf:wideF?wideF.z:null,used:!!vdFar&&vdFar.wide===wideF,hz:window.__sky().hz})")
        t('przy 0,015 px/m – tło dalszej mapy z-6 (skala dalszej 0,002), nieba nie ma',r['wf']==6 and r['used'] and r['hz']==-1,r)
        t('bez błędów (tło dalszej mapy)',(await pg.evaluate("errLog.length"))==0 and not logs,(await pg.evaluate("errLog.map(e=>[e.s,e.m])"),logs[:3]))
        await b.close()
        # 4) jazda autostradą z trasą: 3D przy 78 km/h (widok kierowcy), potem 3D+ – każda klatka
        for orto,tdeg in ((False,50),(True,64)):
            b,pg,logs,at,dd=await T42.scene(p,orto,tdeg)
            await pg.evaluate("()=>{window.__pfN=0}")
            await pg.evaluate(REC)
            for i in range(16):
                la,lo,h=at(dd);await fix(pg,la,lo,h,30);await pg.wait_for_timeout(500);dd+=30*0.5*2.4
            r=await pg.evaluate(STOP);r['F']=await pg.evaluate("vdFar&&vdFar.F");r['pf']=await pg.evaluate("window.__pfN");r['tilt']=await pg.evaluate("tiltE()")
            P('jazda',orto,tdeg,json.dumps(r))
            t(f'jazda 108 km/h z trasą, {"zdjęcia 3D+" if orto else "rysowana 3D (widok kierowcy)"}: w żadnej klatce nieba, dalsza mapa przemalowywana',r['bad']==0 and r['n']>60 and r['pf']>=1,r)
            t(f'bez błędów (jazda {tdeg}°)',(await pg.evaluate("errLog.length"))==0 and not logs,(await pg.evaluate("errLog.map(e=>[e.s,e.m])"),logs[:3]))
            await b.close()
        # 5) poziomo (844×390): perspektywa wg dłuższego boku, 3D+ bez nieba
        b,pg,logs=await screen(p,844,390,True,64,'land')
        r=await pg.evaluate(ST);inf=await pg.evaluate("()=>PERSP")
        t('poziomo 844×390, 3D+: bez nieba, perspektywa 935 px',r['hz']==-1 and inf==935,(r,inf))
        await b.close()
    t.end()
if __name__=="__main__":asyncio.run(main())
