# Wersja 216: trasa i auto na właściwym pasie (pasy z linii pasów na jezdni – wersja 206). Jazda trasą z danymi o pasach (Traugutta – skręt w prawo, Podwale – w lewo).
# APP=/tmp/app/v216.html VER="wersja 216" python3 t_v216.py
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
t=T()
APP=os.environ.get('APP','/tmp/app/v216.html');VER=os.environ.get('VER','wersja 216')
HELP=r"""()=>{
 window.__rt=null;window.__dbgRt=o=>{window.__rt=o.pts};
 window.__offOf=(lat,lon)=>{const R=route,m=projRoute(R,lat,lon,0,R.pts.length-2),a=routeAt(R,Math.max(0,m.along-3)),b=routeAt(R,Math.min(R.len,m.along+3)),kx=111195*Math.cos(rad(lat));
   const tx=(b[1]-a[1])*kx,ty=(b[0]-a[0])*111195,L=Math.hypot(tx,ty)||1,px=(lon-a[1])*kx,py=(lat-a[0])*111195;return {al:m.along,o:(px*ty-py*tx)/L}};   // + w prawo od kierunku jazdy
 window.__band=(al)=>{const R=route,p=routeAt(R,al),q1=routeAt(R,Math.max(0,al-5)),q2=routeAt(R,Math.min(R.len,al+5));
   const m=lnMatch(p[0],p[1],bear(q1[0],q1[1],q2[0],q2[1]),8,false);if(!m)return null;const w=m.w,r=LL.res.get(w.id);if(!r||!r.B)return null;
   const B=r.B,q=llXY(llFrame(r.D),p[0],p[1]);let bj=-1,bd=1e18;for(let j=0;j<B.n;j++){const dx=B.X[j]-q[0],dy=B.Y[j]-q[1],d=dx*dx+dy*dy;if(d<bd){bd=d;bj=j}}
   if(bd>64||!B.OK[bj])return null;const dirT=w.ow===-1?!m.fwd:m.fwd;let ec,ea,cnt;
   if(!B.two){if(!dirT)return null;ec=-B.RR[bj];ea=B.LL[bj];cnt=B.AF[bj]}else if(dirT){ec=-B.RR[bj];ea=B.OC[bj];cnt=B.AF[bj]}else{ec=B.LL[bj];ea=B.OC[bj];cnt=B.AB?B.AB[bj]:0}
   const sg=dirT?-1:1;return {ec:ec*sg,ea:ea*sg,cnt,id:w.id}};
}"""
SNAP=r"""()=>{const R=route;if(!R||!window.__rt)return null;const al=R.along||0,out=[];
  for(const p of window.__rt){const r=__offOf(p[0],p[1]);if(r.al<al+15||r.al>al+160)continue;if(out.length&&r.al-out[out.length-1].al<8)continue;const b=__band(r.al),b0=__band(r.al-25),b1=__band(r.al+25);
    const stab=!!(b&&b0&&b1&&b0.id===b.id&&b1.id===b.id&&Math.abs(b0.cnt-b.cnt)<.01&&Math.abs(b1.cnt-b.cnt)<.01);out.push({al:Math.round(r.al),o:+r.o.toFixed(2),b,stab})}
  let car=null;if(carGeo){const r=__offOf(carGeo.lat,carGeo.lon);if(Math.abs(r.al-al)<25)car={al:Math.round(r.al),o:+r.o.toFixed(2),b:__band(r.al),rt:null}}
  if(car){let best=null;for(const p of window.__rt){const r=__offOf(p[0],p[1]);if(!best||Math.abs(r.al-car.al)<Math.abs(best.al-car.al))best=r}if(best&&Math.abs(best.al-car.al)<6)car.rt=+best.o.toFixed(2)}
  const st=R.steps||[],man=st.filter(s=>s.off>al).map(s=>({off:Math.round(s.off),type:s.type,mod:s.mod,L:s.lanes?{v:s.lanes.valid,n:s.lanes.lanes.length,side:s.lanes.side||null}:null}));
  return {al:Math.round(al),pts:out,car,man:man.slice(0,2),past:st.filter(s=>s.off<=al+170&&s.type!=='depart').map(s=>Math.round(s.off)),llp:!!R.llp}}"""
async def main():
    async with async_playwright() as p:
        la,lo,hd,tg=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        b,pg,logs=await launch(p,lat=la,lon=lo,app=APP)
        await goto(pg,la,lo,hd=hd,speed=0,zoom=1.8,tilt=0,wait=1500)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        await pg.evaluate(HELP)
        for k in range(4):await fix(pg,la,lo,hd,0);await pg.wait_for_timeout(700)
        await plan(pg,51.104,17.0395);await pg.wait_for_timeout(4000)
        L=await pg.evaluate("route?route.len:0");d=0.0;S=[]
        while d<L-20:
            q=await pg.evaluate("(d)=>{if(!route)return null;const a=routeAt(route,d),b=routeAt(route,Math.min(route.len,d+6));return [a[0],a[1],bear(a[0],a[1],b[0],b[1])]}",d)
            if q is None:break
            await fix(pg,q[0],q[1],q[2],8);await pg.wait_for_timeout(420)
            r=await pg.evaluate(SNAP)
            if r:S.append(r)
            d+=8
        await pg.screenshot(path='/tmp/shots/v216_end.png')
        # ocena
        lane_ok=lane_n=def_ok=def_n=0;bad=[];pre=[];car_ok=car_n=0;carbad=[]
        for r in S:
            for pt in r['pts']:
                bnd=pt['b']
                if not bnd:continue
                cnt=bnd['cnt']
                if abs(cnt-round(cnt))>.01 or round(cnt)<2:continue
                N=round(cnt);ec,ea=bnd['ec'],bnd['ea'];lw=(ea-ec)/cnt;cen=[ec+(i+.5)*lw for i in range(N)]
                dm=min([m['off']-pt['al'] for m in r['man'] if m['off']>=pt['al']] or [1e9]);nm=[m for m in r['man'] if m['off']>=pt['al']]
                if dm<=70 and nm and nm[0]['L']:pre.append((pt['al'],nm[0],N,min(range(N),key=lambda i:abs(pt['o']-cen[i])),pt['o'],[round(c,2) for c in cen]))
                if not pt['stab']:continue   # dalej tylko stały odcinek drogi (bez zmiany liczby pasów i styku dróg w pobliżu)
                if any(0<=pt['al']-o<60 for o in r['past']):continue   # tuż za manewrem trasa dopiero przechodzi na nową drogę
                N=round(cnt);ec,ea=bnd['ec'],bnd['ea'];lw=(ea-ec)/cnt   # od prawego krawężnika (ec) do osi/lewego brzegu (ea)
                cen=[ec+(i+.5)*lw for i in range(N)]   # i=0 – skrajny prawy
                dm=min([m['off']-pt['al'] for m in r['man'] if m['off']>=pt['al']] or [1e9])
                if 70<dm<=210:continue   # przejście na pas manewru – celowo między pasami
                lane_n+=1;dist_c=min(abs(pt['o']-c) for c in cen);i=min(range(N),key=lambda i:abs(pt['o']-cen[i]))
                tol=max(.7,.2*abs(lw))
                if dist_c<=tol:lane_ok+=1
                else:bad.append((r['al'],pt,round(dist_c,2)))
                nm=[m for m in r['man'] if m['off']>=pt['al']]
                if dm>210:
                    def_n+=1
                    if i==0 and dist_c<=tol:def_ok+=1
            c=r['car']
            if c and c['b'] and c['rt'] is not None and abs(c['b']['cnt']-round(c['b']['cnt']))<.01 and round(c['b']['cnt'])>=2:
                car_n+=1
                if abs(c['o']-c['rt'])<=.8:car_ok+=1
                else:carbad.append(c)
        P('próbek trasy na drogach z liniami pasów:',lane_n,'na środku pasa:',lane_ok,'domyślnie (bez manewru):',def_n,def_ok,'przykłady złych:',bad[:4])
        P('przed manewrem (do 70 m):',pre[:12])
        P('auto:',car_n,car_ok,carbad[:3])
        t('trasa na drogach z liniami pasów jest sprawdzona (co najmniej 25 próbek)',lane_n>=25,lane_n)
        t('trasa leży na środku pasa (±20% szerokości pasa) – co najmniej 90% próbek',lane_n and lane_ok>=.9*lane_n,(lane_ok,lane_n,bad[:5]))
        t('bez manewru: skrajny prawy pas – co najmniej 90% próbek',def_n and def_ok>=.9*def_n,(def_ok,def_n))
        left=[x for x in pre if x[1]['L'] and x[1]['L']['n']==x[2] and x[1]['L']['v']==[True,True,False,False]]
        t('przed skrętem w lewo na Podwalu (4 pasy, dwa lewe właściwe): trasa na drugim pasie od lewej',len(left)>=2 and all(x[3]==2 for x in left),left[:6])   # i liczone od prawej: 2 = drugi od lewej przy 4 pasach
        right=[x for x in pre if x[1]['L'] and x[1]['L']['n']==x[2] and x[1]['L']['v']==[False,False,True]]
        t('przed skrętem w prawo na Traugutta (3 pasy, prawy właściwy): trasa na prawym pasie',len(right)>=1 and all(x[3]==0 for x in right),right[:6])
        t('auto jedzie po trasie na tym samym pasie (±0,8 m) – co najmniej 90%',car_n>=5 and car_ok>=.9*car_n,(car_ok,car_n,carbad[:3]))
        # płynność: przesunięcie trasy zmienia się łagodnie
        jumps=[]
        for r in S:
            ps=r['pts']
            for a,b2 in zip(ps,ps[1:]):
                if b2['al']-a['al']<=20 and abs(b2['o']-a['o'])>.45*(b2['al']-a['al'])+.3:jumps.append((a,b2))
        t('linia trasy bez skoków w poprzek (najwyżej ok. 0,45 m na metr)',not jumps,jumps[:4])
        # linie pasów wyłączone: trasa jak dotąd (prawa połowa jezdni), bez planu pasów
        await pg.evaluate("()=>{const e=document.getElementById('laneCb');e.checked=false;e.onchange()}");await pg.wait_for_timeout(1500)
        r=await pg.evaluate("()=>({llp:!!(route&&route.llp),off:route?llOffPx(route,(route.along||0)+50):null})")
        t('wyłączone linie pasów: bez ustawiania trasy na pasie (jak dotąd)',not r['llp'] and r['off'] is None,r)
        t('bez błędów strony',not logs,logs[:5])
        await b.close()
    t.end()
asyncio.run(main())
