# Wersja 268: „W pobliżu” w wyszukiwarce bez trasy (jak skróty kategorii w Mapach Google): stacje paliw i ładowarki do 6 km, parkingi do 1 km od auta,
# najbliższe pierwsze; „Prowadź” – plan trasy do wybranego miejsca, dotknięcie nazwy – podgląd miejsca na mapie. Wyniki pamiętane 10 min (do 700 m od miejsca).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
css="""/* ===== Wersja 268: „W pobliżu” w wyszukiwarce ===== */
#srchAlong small.wait{display:block;color:var(--u-ink2);font-size:.88rem;padding:6px 2px}
/* ===== END Wersja 268 ===== */
"""
rep("""/* ===== END Wersja 267 ===== */
""","""/* ===== END Wersja 267 ===== */
"""+css)
rep("""function pdRender(){
  const b=$('srchAlong');if(!b)return;b.innerHTML='';b.style.display='none';
  if(!route||window.preview||window.browse||!route.pts||route.pts.length<2)return;""","""function pdRender(){
  const b=$('srchAlong');if(!b)return;b.innerHTML='';b.style.display='none';
  if(!route&&!window.preview&&!window.browse){nbRender();return}   // Wersja 268: bez trasy – „W pobliżu”
  if(!route||window.preview||window.browse||!route.pts||route.pts.length<2)return;""")
rep("""function pdAddStop(o,nm){""","""// ---- Wersja 268: „W pobliżu” – bez trasy: stacje paliw, ładowarki i parkingi wokół auta ----
const NB_CAT=[['fuel','Stacje paliw','fuel','Stacja paliw'],['charge','Ładowarki','bolt','Ładowarka'],['parking','Parkingi','park','Parking']];
var nbC=null;   // {lat, lon, at, L} – ostatnie wyniki
function nbLoad(p){
  if(nbLoad.busy)return nbLoad.busy;
  const la=p.lat.toFixed(5),lo=p.lon.toFixed(5);
  const q='[out:json][timeout:20];(nwr(around:6000,'+la+','+lo+')[amenity~"^(fuel|charging_station)$"];nwr(around:1000,'+la+','+lo+')[amenity=parking][access!~"private|customers|no"];);out center tags;';
  nbLoad.busy=fetchOverpass(q).then(j=>{
    const L=(j.elements||[]).map(e=>{const t=e.tags||{};return {id:e.id,kind:t.amenity==='fuel'?'fuel':t.amenity==='charging_station'?'charge':'parking',lat:e.lat??(e.center&&e.center.lat),lon:e.lon??(e.center&&e.center.lon),name:(t.name||t.brand)||'',fee:t.fee,cap:t.capacity}}).filter(x=>x.lat!=null);
    nbC={lat:p.lat,lon:p.lon,at:Date.now(),L};
  }).finally(()=>{nbLoad.busy=null});
  return nbLoad.busy;
}
function nbGo(o,nm){   // jak „Prowadź tutaj” w podglądzie miejsca: plan trasy od auta
  pdClose();window.browseIt={title:nm,sub:'',label:nm,lat:o.lat,lon:o.lon};$('brwGo').onclick();
}
function nbRender(){
  const b=$('srchAlong'),p=last;if(!b)return;b.innerHTML='';b.style.display='none';
  if(!p||route||window.preview||window.browse)return;
  const h=document.createElement('b');h.className='h';h.innerHTML=icoSvg('pin');h.append('W pobliżu');
  const ch=document.createElement('div');ch.className='ch';const ls=document.createElement('div');ls.className='ls';
  b.append(h,ch,ls);b.style.display=$('srchIn').value.trim()?'none':'block';
  if(!(nbC&&Date.now()-nbC.at<600000&&dist(nbC.lat,nbC.lon,p.lat,p.lon)<700)){
    const w=document.createElement('small');w.className='wait';w.textContent='Szukam stacji, ładowarek i parkingów w pobliżu…';ls.append(w);
    nbLoad(p).then(()=>{if($('srchBox').style.display!=='none'&&!route&&b.contains(w))nbRender()})
      .catch(()=>{w.textContent='Nie udało się pobrać miejsc w pobliżu – sprawdź połączenie z internetem.'});
    return;
  }
  const cats=NB_CAT.map(([k,t,ic,one])=>({k,t,ic,one,l:nbC.L.filter(o=>o.kind===k).map(o=>({o,d:dist(p.lat,p.lon,o.lat,o.lon)})).sort((x,y)=>x.d-y.d).slice(0,8)})).filter(c=>c.l.length);
  if(!cats.length){const w=document.createElement('small');w.className='wait';w.textContent='W pobliżu nie ma stacji, ładowarek ani parkingów na mapie.';ls.append(w);return}
  const show=c=>{[...ch.children].forEach(x=>x.classList.toggle('on',x.dataset.k===c.k));ls.innerHTML='';
    for(const it of c.l){
      const o=it.o,nm=o.name||c.one,r=document.createElement('div'),tx=document.createElement('div');tx.className='t';
      const sub=fmtD(it.d)+' stąd'+(c.k==='parking'?(o.fee==='yes'?' · płatny':o.fee==='no'?' · bezpłatny':'')+(o.cap&&/^\\d+$/.test(o.cap)?' · '+o.cap+' miejsc':''):'');
      const tb=document.createElement('b'),ts=document.createElement('small');tb.textContent=nm;ts.textContent=sub;tx.append(tb,ts);
      tx.onclick=()=>{pdClose();enterBrowse({title:nm,sub,label:nm,lat:o.lat,lon:o.lon})};
      const a=document.createElement('button');a.type='button';a.className='add';a.textContent='Prowadź';a.setAttribute('aria-label','Prowadź do: '+nm);a.onclick=()=>nbGo(o,nm);
      r.append(tx,a);ls.append(r);
    }};
  cats.forEach(c=>{const x=document.createElement('button');x.type='button';x.dataset.k=c.k;x.innerHTML=icoSvg(c.ic);x.append(c.t+' '+c.l.length);x.onclick=()=>show(c);ch.append(x)});
}
function pdAddStop(o,nm){""")
rep('<span id="ver">wersja 267<','<span id="ver">wersja 268<')
open(dst,'w').write(s);print('zapisano',dst)
