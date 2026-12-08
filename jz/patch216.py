# Wersja 216: trasa i auto na właściwym pasie – pasy z modułu linii pasów (wersja 206), wybór pasa przed manewrem
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90]);s=s.replace(a,b)
# 1) wynik linii pasów: pasmo pasów w każdej próbce (do ustawienia trasy i auta na pasie)
rep("  return {id:w.id,D,lat0:D.lat,lon0:D.lon,full,L:out,A:AR,zk,near:LL.nearIds.has(w.id)};",
    "  const B={X,Y,OK,RR,LL:LL_,OC,AF:GF.A,AB:GB?GB.A:null,ancF:GF.anc,ancB:GB?GB.anc:'c',two,n:m};   // Wersja 216: pasmo pasów w próbkach – trasa i auto na pasie\n  return {id:w.id,D,lat0:D.lat,lon0:D.lon,full,L:out,A:AR,zk,near:LL.nearIds.has(w.id),B};")
NEW=r"""// ================= Wersja 216: trasa i auto na właściwym pasie =================
// Niebieska linia trasy i auto jadą środkiem pasa, którym trzeba jechać. Pasy są te same co linie pasów na jezdni (wersja 206) – trasa leży dokładnie między
// nimi. Domyślnie skrajny prawy pas (bez buspasa); ok. 200–70 m przed manewrem linia łagodnie przechodzi na pas prowadzący do manewru: ze strzałek pasów
// z OpenStreetMap (najbardziej prawy z właściwych, na rondzie przy zjeździe w lewo lub dalszym – lewy), a bez strzałek przed skrętem w lewo – lewy pas.
// Gdzie linii pasów nie ma (droga 1+1, brak danych, mapa oddalona, wyłączone linie pasów), trasa i auto zostają jak dotąd – na prawej połowie jezdni.
const LLP_ST=4;
function llManLane(st,N,mask){   // pas manewru (0 = lewy) na odcinku z N pasami; null – bez zmiany
  const L=st.lanes;
  if(L&&L.lanes&&L.lanes.length===N&&L.valid&&L.valid.some(Boolean)){
    if(!L.valid.every(Boolean)){
      if((L.side||rbSide(st))==='L'){for(let i=0;i<N;i++)if(L.valid[i])return i}
      for(let i=N-1;i>=0;i--)if(L.valid[i])return i;
    }
    if((L.side||rbSide(st))==='L')return 0;   // rondo: każdy pas wjeżdża na rondo, zjazd w lewo lub dalszy – lewy pas
    return null;
  }
  const d=lnDir(st);
  if((d==='L'||d==='U')&&['turn','end of road','fork','off ramp'].includes(st.type)){let k=0;while(k<N-1&&(mask>>k&1))k++;return k}
  return null;
}
function llPlan(R){
  if(!R||!(R.len>0)||!llOn||laneOn||!LANEW.size||!LL.res.size){if(R)R.llp=null;return null}
  const al=R.along||0,now=performance.now();let P=R.llp;
  if(P&&P.sid===R.sid&&al>=P.a0+40&&al<=P.a0+(P.n-1)*LLP_ST-1000&&((P.ver===LL.ver&&P.lv===laneVer)||now-P.at<700))return P;
  const st=LLP_ST,a0=Math.max(0,al-60),a1=Math.min(R.len,al+1600),n=Math.max(2,Math.ceil((a1-a0)/st)+1);
  const off=new Float32Array(n).fill(NaN),hint=new Map(),man=[];
  if(R.steps)for(let j=1;j<R.steps.length;j++){const s=R.steps[j];if(s.off<a0-10)continue;if(s.off>a1+260)break;if(s.type!=='arrive'&&s.type!=='depart')man.push(s)}
  let mi=0;
  for(let i=0;i<n;i++){
    const a=a0+i*st,p=routeAt(R,a),q1=routeAt(R,Math.max(0,a-5)),q2=routeAt(R,Math.min(R.len,a+5));
    if(dist(q1[0],q1[1],q2[0],q2[1])<3)continue;
    const m=lnMatch(p[0],p[1],bear(q1[0],q1[1],q2[0],q2[1]),8,false);if(!m)continue;
    const w=m.w,r=LL.res.get(w.id);if(!r||!r.B)continue;
    const B=r.B,q=llXY(llFrame(r.D),p[0],p[1]),j0=hint.get(w.id);
    let bj=-1,bd=1e18;for(let j=j0==null?0:Math.max(0,j0-30),je=j0==null?B.n-1:Math.min(B.n-1,j0+30);j<=je;j++){const dx=B.X[j]-q[0],dy=B.Y[j]-q[1],d=dx*dx+dy*dy;if(d<bd){bd=d;bj=j}}   // najbliższa próbka tej drogi (od poprzedniej – trasa idzie wzdłuż)
    if(bj<0||bd>64||!B.OK[bj])continue;hint.set(w.id,bj);
    const dirT=w.ow===-1?!m.fwd:m.fwd,mask=(w.ow===-1?w.xb:dirT?w.xf:w.xb)|0;
    // pasmo naszego kierunku (przesunięcia od osi OSM, w lewo dodatnie): krawężnik ec, oś (albo lewy brzeg) ea; liczba pasów (ułamkowa, gdy pas przybywa)
    let ec,ea,cnt,anc;
    if(!B.two){if(!dirT)continue;ec=-B.RR[bj];ea=B.LL[bj];cnt=B.AF[bj];anc=B.ancF}
    else if(dirT){ec=-B.RR[bj];ea=B.OC[bj];cnt=B.AF[bj];anc=B.ancF}
    else{ec=B.LL[bj];ea=B.OC[bj];cnt=B.AB?B.AB[bj]:0;anc=B.ancB}
    const W=Math.abs(ea-ec);if(!(cnt>=1)||!(W>2.2))continue;
    const N=Math.ceil(cnt-1e-6),f=cnt-(N-1),l=W/cnt,dr=ea>ec?1:-1;
    const cen=k=>anc==='c'?(k>0?ec+dr*(N-1-k+.5)*l:ec+dr*(N-1+f/2)*l):(k<N-1?ea-dr*(k+.5)*l:ea-dr*(N-1+f/2)*l);   // środek pasa k (0 = lewy); pas, który dopiero przybywa, jest węższy
    let kD=N-1;if(anc!=='c'&&f<.999&&N>1)kD=N-2;while(kD>0&&(mask>>kD&1))kD--;   // domyślnie skrajny prawy pełny pas dla zwykłych aut
    let o=cen(kD);
    while(mi<man.length&&man[mi].off<a-4)mi++;
    if(mi<man.length){const s=man[mi],dm=s.off-a;
      if(dm<=200){const k=llManLane(s,N,mask);if(k!=null&&k!==kD){const t=dm<=70?1:llSm((200-dm)/130);o+=(cen(k)-o)*t}}}
    off[i]=dirT?-o:o;   // + w prawo od kierunku jazdy (jak dawny plan pasów); jadąc „pod” kierunek osi OSM jej lewa strona jest naszą prawą
  }
  for(let i=1;i<n-1;i++)if(isNaN(off[i])&&!isNaN(off[i-1])){let b=i;while(b<n&&isNaN(off[b])&&b-i<5)b++;if(b<n&&!isNaN(off[b])&&b-i<5)for(let q=i;q<b;q++)off[q]=off[i-1]+(off[b]-off[i-1])*(q-i+1)/(b-i+1)}   // krótkie przerwy (szew danych) – uzupełnione
  R.llp={sid:R.sid,a0,n,off,ver:LL.ver,lv:laneVer,at:now};return R.llp;
}
function llOffPx(R,al){   // przesunięcie trasy/auta w poprzek jezdni w px (+ w prawo) z planu pasów; null – brak linii pasów w tym miejscu
  const P=R&&R.llp;if(!P)return null;
  const f=(al-P.a0)/LLP_ST;if(f<0||f>P.n-1)return null;
  const i=Math.floor(f),j=Math.min(P.n-1,i+1),t=f-i,a=P.off[i],b=P.off[j];
  if(isNaN(a)&&isNaN(b))return null;
  return (isNaN(a)?b:isNaN(b)?a:a+(b-a)*t)*scaleCur;
}
"""
rep("{const e=$('laneCb');if(e){e.checked=llOn;",NEW+"{const e=$('laneCb');if(e){e.checked=llOn;")
rep("""function lnPlan(R){
  if(!R||!(R.len>0)||!LANEW.size||!laneOn){if(R)R.lp=null;return null}""","""function lnPlan(R){
  if(!laneOn){try{llPlan(R)}catch(e){if(R)R.llp=null;lnFail(e)}}   // Wersja 216: plan pasów z linii pasów na jezdni
  if(!R||!(R.len>0)||!LANEW.size||!laneOn){if(R)R.lp=null;return null}""")
rep("""function lnOffPx(R,al){
""","""function lnOffPx(R,al){
  if(!laneOn)return llOffPx(R,al);   // Wersja 216
""")
rep('<span id="ver">wersja 215<','<span id="ver">wersja 216<')
open(dst,'w').write(s);print('zapisano',dst)
