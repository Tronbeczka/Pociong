# Wersja 222: na zdjęciach lotniczych trasa (i auto) na właściwym pasie – w prawdziwych metrach – i o szerokości mieszczącej się w pasie
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90]);s=s.replace(a,b)

# --- czy zdjęcia rzeczywiście pokrywają mapę (z histerezą): pokrycie płótna zwykłymi zdjęciami ---
rep("var ortoOn=LSget('ortoOn',false)===true,ortoVer=0,ortoFull=false,","var ortoOn=LSget('ortoOn',false)===true,ortoShow=false,ortoVer=0,ortoFull=false,")
rep("""  const L=[],want=[];let full=true;
  const tiles=(z,R,fine)=>{""","""  const L=[],want=[];let full=true,inN=0,okN=0;   // Wersja 222: inN/okN – kafelki płótna w zasięgu zdjęć / pokryte zdjęciem
  const tiles=(z,R,fine)=>{""")
rep("""      if(w1<ORTO_BB[0]||w0>ORTO_BB[2]||n0<ORTO_BB[1]||n1>ORTO_BB[3]){if(!fine)full=false;continue}   // poza zasięgiem zdjęć
      if(HP.st){const s1=HP.st(n0,w0),s2=HP.st(n0,w1),s3=HP.st(n1,w0),s4=HP.st(n1,w1);   // Wersja 221: zwykły kafelek pod zdjęciami wysokiej rozdzielczości
        if(s1===2&&s2===2&&s3===2&&s4===2)continue;   // w całości pod pełnymi – niepotrzebny (miejsce i tak pokryte)""",
"""      if(w1<ORTO_BB[0]||w0>ORTO_BB[2]||n0<ORTO_BB[1]||n1>ORTO_BB[3]){if(!fine)full=false;continue}   // poza zasięgiem zdjęć
      if(!fine)inN++;
      if(HP.st){const s1=HP.st(n0,w0),s2=HP.st(n0,w1),s3=HP.st(n1,w0),s4=HP.st(n1,w1);   // Wersja 221: zwykły kafelek pod zdjęciami wysokiej rozdzielczości
        if(s1===2&&s2===2&&s3===2&&s4===2){if(!fine)okN++;continue}   // w całości pod pełnymi – niepotrzebny (miejsce i tak pokryte)""")
rep("""      const o=ortoTile(z,x,y,false);
      if(o&&o.st===1){L.push({img:o.img,sx:0,sy:0,sw:256,sh:256,dx,dy,dw,dh});continue}
      if(fine)continue;   // ostrzejszy kafelek jeszcze się wczytuje – pod spodem zostaje zwykły""","""      const o=ortoTile(z,x,y,false);
      if(o&&o.st===1){L.push({img:o.img,sx:0,sy:0,sw:256,sh:256,dx,dy,dw,dh});if(!fine)okN++;continue}
      if(fine)continue;   // ostrzejszy kafelek jeszcze się wczytuje – pod spodem zostaje zwykły""")
rep("""        if(p&&p.st===1){const f=256/(1<<d);L.push({img:p.img,sx:(x-(ax<<d))*f,sy:(y-(ay<<d))*f,sw:f,sh:f,dx,dy,dw,dh});got=true;break}}
      if(!got)full=false;""","""        if(p&&p.st===1){const f=256/(1<<d);L.push({img:p.img,sx:(x-(ax<<d))*f,sy:(y-(ay<<d))*f,sw:f,sh:f,dx,dy,dw,dh});got=true;okN++;break}}
      if(!got)full=false;""")
rep("  return {L,full,z,zt,H:HP.H,hz:HP.z};","  return {L,full,z,zt,H:HP.H,hz:HP.z,cov:inN?okN/inN:0};")
rep("  const OT=ortoOn?ortoPlan(cam,s,S,kx,sh):null,OF=!!(OT&&OT.full);ortoFull=OF;",
    "  const OT=ortoOn?ortoPlan(cam,s,S,kx,sh):null,OF=!!(OT&&OT.full);ortoFull=OF;ortoShow=!!(OT&&(ortoShow?OT.cov>=.3:OT.cov>=.6));   // Wersja 222: ortoShow – zdjęcia widać (trasa w prawdziwych szerokościach pasów)")
rep("ortoErrN=0;ortoOkN=0;ortoFull=false;ortoVer++;vd=null;if(vec)sizeV();","ortoErrN=0;ortoOkN=0;ortoFull=false;ortoShow=false;ortoVer++;vd=null;if(vec)sizeV();")

# --- trasa ---
rep("""  const Rr=rw('tr',scaleCur),def=singleLane?0:Rr/4,lc=laneCur==null?def:laneCur;
  try{lnPlan(R)}catch(e){R.lp=null}   // plan pasów""","""  const pm=!!(ortoShow&&!ovs);   // Wersja 222: na zdjęciach lotniczych – trasa na prawdziwym pasie, szerokość jak na zdjęciu (przegląd z góry – jak dotąd)
  const Rr=rw('tr',scaleCur),def=pm?0:singleLane?0:Rr/4,lc=laneCur==null?def:laneCur;
  if(pm)try{olPlan(R)}catch(e){R.olp=null;errNote('pas na zdjęciach',e)}
  try{lnPlan(R)}catch(e){R.lp=null}   // plan pasów""")
rep("const offAt=d=>{const p=singleLane?null:lnOffPx(R,ca+d);",
    "const offAt=pm?(d=>{const p=olOffPx(R,ca+d),w=Math.min(1,d/45);return lc*(1-w)+(p==null?lc:p)*w}):d=>{const p=singleLane?null:lnOffPx(R,ca+d);")
rep("  const lw=routeLw(scaleCur,Rr);",
    "  const pmW=pm?(olLwAt(R,ca+10)||3.25):0,lw=pm?Math.max(4.5,.72*pmW*scaleCur)/1.3:routeLw(scaleCur,Rr);   // Wersja 222: na zdjęciach linia z obrysem zajmuje ok. 72% szerokości pasa\n  if(window.__dbgRt2)window.__dbgRt2({pm,lw,pmW,lc,ca});   // hak testowy")
rep("  const lfAt=d=>{const q=singleLane?null:lnAt(R,ca+d);",
    "  const lfAt=pm?(d=>{const w=olLwAt(R,ca+d);return w?Math.round(w/pmW*25)/25:1}):d=>{const q=singleLane?null:lnAt(R,ca+d);")
rep("for(const [wm,al] of [[3.3,.10],[2.2,.16]])for(const r of runs){","for(const [wm,al] of pm?[[1.3/.72,.2]]:[[3.3,.10],[2.2,.16]])for(const r of runs){   // na zdjęciach: poświata na szerokość pasa")
rep("mx.lineWidth=lw*wm*(r.lf<1?r.lf*.72:1)*Math.max(.3,Math.min(1.25,r.ks/r.n));mx.stroke();","mx.lineWidth=lw*wm*(pm?r.lf:r.lf<1?r.lf*.72:1)*Math.max(.3,Math.min(1.25,r.ks/r.n));mx.stroke();")
rep("  const layers=[[lw*1.55,dm&&!ovs?pal.rcaseD:pal.rcase],[lw*1.02,pal.route]];",
    "  const layers=pm?[[lw*1.3,pal.rcaseD],[lw,pal.route]]:[[lw*1.55,dm&&!ovs?pal.rcaseD:pal.rcase],[lw*1.02,pal.route]];   // Wersja 222: na zdjęciach cienki ciemny obrys")
# --- strzałka skrętu na jezdni ---
rep("offF=dd=>{const p=singleLane?null:lnOffPx(route,dd);return (p==null?(singleLane?0:Rr/4):p)/scaleCur}",
    "offF=dd=>{if(ortoShow){const p=olOffPx(route,dd);return p==null?0:p/scaleCur}const p=singleLane?null:lnOffPx(route,dd);return (p==null?(singleLane?0:Rr/4):p)/scaleCur}")
rep("kk=Math.max(.4,Math.min(1.25,pts[Math.floor(n/2)].k)),w=Math.max(5,Math.min(13,Rr*.3))*kk;",
    "kk=Math.max(.4,Math.min(1.25,pts[Math.floor(n/2)].k)),w=(ortoShow?Math.max(3,Math.min(13,.3*(olLwAt(route,at)||3.25)*scaleCur)):Math.max(5,Math.min(13,Rr*.3)))*kk;   // Wersja 222: na zdjęciach strzałka mieści się w pasie")
# --- trasy alternatywne (planer otwarty w czasie jazdy): na zdjęciach węższe od wybranej, jak na mapie ---
rep("  const aw=Math.max(4.2,routeLw(vf.s,rw('tr',vf.s))*.68);   // wybrana trasa jest zawsze wyraźnie szersza od alternatyw",
    "  const aw=(ortoShow&&!(window.preview||(tiltE()<8&&scaleCur<.45)))?Math.max(3,.72*3.25*vf.s*.68):Math.max(4.2,routeLw(vf.s,rw('tr',vf.s))*.68);   // wybrana trasa jest zawsze wyraźnie szersza od alternatyw (Wersja 222: na zdjęciach – od linii na pasie)")
# --- auto ---
rep("""function laneTarget(Rr){
  let tgt=Rr/4;""","""function laneTarget(Rr){
  if(ortoShow&&route&&carAl!=null){try{olPlan(route)}catch(e){route.olp=null}const p=olOffPx(route,carAl+5);return p==null?0:p}   // Wersja 222: na zdjęciach – prawdziwy pas
  let tgt=Rr/4;""")
rep("{const le=singleLane?null:leAtPx(c[0],c[1],brg);if(le!=null)tg=le}","{const le=(singleLane||ortoShow)?null:leAtPx(c[0],c[1],brg);if(le!=null)tg=le}")
# --- bez przycinania trasy pod mostami na zdjęciach ---
rep("""function routeCutBegin(){   // przycięcie rysowania trasy do obszaru poza jezdniami mostów, pod którymi trasa przejeżdża; zwraca 1, gdy trzeba wywołać routeCutEnd
  let on=0;""","""function routeCutBegin(){   // przycięcie rysowania trasy do obszaru poza jezdniami mostów, pod którymi trasa przejeżdża; zwraca 1, gdy trzeba wywołać routeCutEnd
  if(ortoShow)return 0;   // Wersja 222: na zdjęciach bez przycinania (mosty z mapy są szersze niż na zdjęciu)
  let on=0;""")

NEW=r"""
// ================= Wersja 222: trasa na właściwym pasie na zdjęciach lotniczych =================
// Rysowana mapa pokazuje drogi ok. 2,4 raza szersze niż w rzeczywistości, więc przesunięcia trasy na pas i jej szerokość były dobrane do tych szerokości.
// Na zdjęciu jezdnia ma prawdziwą szerokość: trasa stała na środku drogi albo na poboczu i zakrywała kilka pasów. Teraz (gdy widać zdjęcia) położenie liczymy
// w prawdziwych metrach: oś drogi z OSM leży na środku jezdni, pasy mają typową szerokość dla klasy drogi, środek pasa k (0 = lewy w naszym kierunku) leży
// (−N/2 + pasy przeciwne + pasy środkowe + k + ½) · szerokość pasa na prawo od osi (N – wszystkie pasy). Pas: skrajnie prawy dostępny dla aut (bez buspasa),
// przed skrętem – pas manewru (jak na mapie). Droga bez danych o pasach: dwukierunkowa – środek prawej połowy, jednokierunkowa lub serwisowa – środek drogi.
// Linia trasy z obrysem ma ok. 72% szerokości pasa (zmieści się w nim także przy lekkim przesunięciu zdjęcia względem OSM).
var OLP_ST=4;
var olLW=k=>k==='mw'||k==='mwl'?3.6:k==='pr'?3.4:k==='sc'?3.25:k==='tr'?3.1:k==='rs'?2.9:2.7;   // typowa szerokość pasa [m] dla klasy drogi
function olPlan(R){
  if(!R||!(R.len>0))return null;
  const al=R.along||0,now=performance.now();let P=R.olp;
  if(P&&P.sid===R.sid&&P.sf===R.snapFor&&al>=P.a0+40&&al<=P.a0+(P.n-1)*OLP_ST-1000&&(P.lv===laneVer||now-P.at<700))return P;
  const st=OLP_ST,a0=Math.max(0,al-60),a1=Math.min(R.len,al+1600),n=Math.max(2,Math.ceil((a1-a0)/st)+1);
  const off=new Float32Array(n).fill(NaN),lw=new Float32Array(n).fill(NaN),man=[];
  if(R.steps)for(let j=1;j<R.steps.length;j++){const s=R.steps[j];if(s.off<a0-10)continue;if(s.off>a1+260)break;if(s.type!=='arrive'&&s.type!=='depart')man.push(s)}
  let mi=0;
  for(let i=0;i<n;i++){
    const a=a0+i*st,p=dAt(R,a),q1=dAt(R,Math.max(0,a-5)),q2=dAt(R,Math.min(R.len,a+5));
    if(dist(q1[0],q1[1],q2[0],q2[1])<3)continue;
    const brg=bear(q1[0],q1[1],q2[0],q2[1]),m=LANEW.size?lnMatch(p[0],p[1],brg,6,false):null;
    if(m){const w=m.w,fwd=m.fwd,nt=fwd?w.nf:w.nb,no=fwd?w.nb:w.nf,mask=(fwd?w.xf:w.xb)|0,W=olLW(w.k);
      if(nt>=1){
        let kD=nt-1;while(kD>0&&(mask>>kD&1))kD--;   // skrajnie prawy pas dla zwykłych aut
        const cen=k=>(-w.N/2+no+w.c+k+.5)*W;let o=cen(kD);
        while(mi<man.length&&man[mi].off<a-4)mi++;
        if(mi<man.length){const s=man[mi],dm=s.off-a;if(dm<=200){const k=llManLane(s,nt,mask);if(k!=null&&k!==kD){const t=dm<=70?1:llSm((200-dm)/130);o+=(cen(k)-o)*t}}}
        // punkt trasy leży na osi drogi z kafelków mapy (uproszczonej, z dokładnością do ok. 0,5 m); przesunięcie liczymy od osi drogi w OSM (tej samej, co na zdjęciu)
        const g=w.g,ii=m.i,kq=111195*Math.cos(rad(p[0])),ax=(g[2*ii+1]-p[1])*kq,ay=(g[2*ii]-p[0])*111195,dx=(g[2*ii+3]-p[1])*kq-ax,dy=(g[2*ii+2]-p[0])*111195-ay,L2=dx*dx+dy*dy;
        let sd=0;if(L2>.01){let tt=-(ax*dx+ay*dy)/L2;tt=tt<0?0:tt>1?1:tt;const L=Math.sqrt(L2),qx=ax+dx*tt,qy=ay+dy*tt;let ux=dx/L,uy=dy/L;if(!fwd){ux=-ux;uy=-uy}sd=-qx*uy+qy*ux;if(Math.abs(sd)>3)sd=0}   // sd – punkt trasy względem osi OSM, + w prawo
        off[i]=o-sd;lw[i]=W;continue}}
    const r=roadAt(p[0],p[1],rad(brg));
    if(r){const W=olLW(r.c);off[i]=(r.o||r.c==='sv')?0:W/2;lw[i]=W}
  }
  for(let i=1;i<n-1;i++)if(isNaN(off[i])&&!isNaN(off[i-1])){let b=i;while(b<n&&isNaN(off[b])&&b-i<5)b++;if(b<n&&!isNaN(off[b])&&b-i<5)for(let q=i;q<b;q++){const t=(q-i+1)/(b-i+1);off[q]=off[i-1]+(off[b]-off[i-1])*t;lw[q]=lw[i-1]+(lw[b]-lw[i-1])*t}}   // krótkie przerwy – uzupełnione
  R.olp={sid:R.sid,sf:R.snapFor,a0,n,off,lw,lv:laneVer,at:now};return R.olp;
}
function olAt(R,al,A){const P=R&&R.olp;if(!P)return null;const f=(al-P.a0)/OLP_ST;if(f<0||f>P.n-1)return null;
  const i=Math.floor(f),j=Math.min(P.n-1,i+1),t=f-i,a=P[A][i],b=P[A][j];if(isNaN(a)&&isNaN(b))return null;return isNaN(a)?b:isNaN(b)?a:a+(b-a)*t}
function olOffPx(R,al){const o=olAt(R,al,'off');return o==null?null:o*scaleCur}   // przesunięcie trasy/auta w poprzek jezdni [px], + w prawo
function olLwAt(R,al){return olAt(R,al,'lw')}   // szerokość pasa [m]
function ortoHrSt(){   // stan ostrzejszych zdjęć (wysoka rozdzielczość) pod przełącznikiem w ustawieniach
  const e=$('ortoHrSt');if(!e)return;
  const t=!ortoOn?'':HR.mode===1?'Ostre zdjęcia (piksel 5–10 cm) są używane przy aucie tam, gdzie Geoportal je ma – zwykle w miastach.':HR.mode<0?'Ostrzejsze zdjęcia niedostępne: Geoportal nie pozwala aplikacji ich sprawdzić. Zostają zwykłe zdjęcia.':'';
  if(e.textContent!==t)e.textContent=t;e.style.display=t?'':'none';
}
"""
i=s.rindex('// ================= Wersja 221: ostrzejsze zdjęcia');s=s[:i]+NEW+s[i:]

# --- stan ostrzejszych zdjęć w ustawieniach (czy Geoportal pozwala ich używać) ---
rep('  <label><input type="checkbox" id="ortoCb"> Zdjęcia lotnicze zamiast rysowanej mapy (Geoportal, tylko Polska; zużywa więcej danych)</label>',
    '  <label><input type="checkbox" id="ortoCb"> Zdjęcia lotnicze zamiast rysowanej mapy (Geoportal, tylko Polska; zużywa więcej danych)</label>\n  <div class="sInfo" id="ortoHrSt" style="display:none"></div>')
rep("mv('look',['night','mapmode','ortoCb','theme',","mv('look',['night','mapmode','ortoCb','ortoHrSt','theme',")
rep("function ortoBump(){if(!ortoTm)ortoTm=setTimeout(()=>{ortoTm=null;ortoVer++},180)}",
    "function ortoBump(){if(!ortoTm)ortoTm=setTimeout(()=>{ortoTm=null;ortoVer++;ortoHrSt()},180)}")
rep("ortoErrN=0;ortoOkN=0;ortoFull=false;ortoShow=false;ortoVer++;vd=null;if(vec)sizeV();","ortoErrN=0;ortoOkN=0;ortoFull=false;ortoShow=false;ortoVer++;vd=null;if(vec)sizeV();ortoHrSt();")

rep('<span id="ver">wersja 221<','<span id="ver">wersja 222<')
open(dst,'w').write(s);print('zapisano',dst)
