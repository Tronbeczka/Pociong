# Wersja 635: dotknięcie ikonki stacji paliw, ładowarki, MOP-u albo parkingu przy celu na mapie (w czasie jazdy z trasą) – komunikat z nazwą,
# odległością („za 3,2 km”), godzinami otwarcia w chwili dojazdu, złączami ładowarki; „Dodaj przystanek” (stacja, ładowarka, MOP) albo „Prowadź” (parking)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    C.push({x:q.x,y:q.y,u,kind:o.kind,box:[q.x-bw,q.y-b,q.x+bw,q.y+b],key:'poi'+(o.id!=null?o.id:o.lat.toFixed(5)+','+o.lon.toFixed(5)),pr:d});""",
    """    C.push({x:q.x,y:q.y,u,kind:o.kind,box:[q.x-bw,q.y-b,q.x+bw,q.y+b],key:'poi'+(o.id!=null?o.id:o.lat.toFixed(5)+','+o.lon.toFixed(5)),pr:d,o});   // 635: o – do dotknięcia""")
rep("""  const R=placeRouteSigns(),PO=placePoi(),A=placeAreaSigns();""","""  const R=placeRouteSigns(),PO=placePoi(),A=placeAreaSigns();drawSignsAll.po=PO;   // 635: ikonki miejsc do dotknięcia""")
rep("""  else if(sctTap(x,y)){}   // Wersja 620: napis strefy czystego transportu""","""  else if(sctTap(x,y)){}   // Wersja 620: napis strefy czystego transportu
  else if(poiTap(x,y)){}   // Wersja 635: ikonka stacji, ładowarki, MOP-u, parkingu""")
rep("// ---- Wersja 268: „W pobliżu” – bez trasy: stacje paliw, ładowarki i parkingi wokół auta ----\n",r"""// ---- Wersja 635: dotknięcie ikonki miejsca przy trasie na mapie ----
function poiTap(x,y){
  const R=route;if(!R||window.preview||window.browse||!R.pts||R.pts.length<2)return false;
  let best=null,bd=1e9;
  for(const it of drawSignsAll.po||[]){if(!it.o||it.kind==='toll'||!poi.includes(it.o))continue;const d=Math.hypot(it.x-x,it.y-y);if(d<Math.max(24,it.u*2.4)&&d<bd){bd=d;best=it}}
  if(!best)return false;
  const o=best.o,k=o.kind,one=k==='fuel'?'Stacja paliw':k==='charge'?'Ładowarka':k==='mop'?'MOP':'Parking',nm=o.name||one;
  if(!o.ra||o.ra.sid!==R.sid){const m=projRoute(R,o.lat,o.lon,0,R.pts.length-2);o.ra={sid:R.sid,al:m.along,off:m.off}}
  const P=[];let eta=null;
  if(k==='parking'&&endPt){P.push(Math.max(10,Math.round(dist(o.lat,o.lon,endPt.lat,endPt.lon)/10)*10)+' m od celu');eta=xEtaS(R,R.len);
    if(o.fee==='yes')P.push('płatny');else if(o.fee==='no')P.push('bezpłatny');if(o.cap&&/^\d+$/.test(o.cap))P.push(plN(+o.cap,'miejsce','miejsca','miejsc'))}
  else{const d=o.ra.al-(R.along||0);if(d>20&&o.ra.off<300){P.push('za '+fmtD(d));eta=xEtaS(R,o.ra.al)}else{const c=last||{lat:o.lat,lon:o.lon};P.push(fmtD(dist(c.lat,c.lon,o.lat,o.lon))+' stąd');eta=nowT()}}
  if(k==='charge'&&o.ev)P.push(o.ev);
  if(k==='mop'&&o.svc)P.push('stacja');
  const oh=o.oh&&eta!=null?ohStr(o.oh,eta*1000,eta>nowT()+60):'';if(oh)P.push(oh);
  $('xBoard').style.display='none';
  evToast({fuel:'⛽ ',charge:'🔌 ',mop:'🛣 ',parking:'🅿 '}[k]+nm,P.join(' · '),k==='parking'?[['Prowadź',()=>parkGo(o)],['OK',()=>{}]]:[['Dodaj przystanek',()=>pdAddStop(o,nm)],['OK',()=>{}]],12000);
  return true;
}
// ---- Wersja 268: „W pobliżu” – bez trasy: stacje paliw, ładowarki i parkingi wokół auta ----
""")
rep('<span id="ver">wersja 634<','<span id="ver">wersja 635<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
