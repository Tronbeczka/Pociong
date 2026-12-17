# Wersja 262: „Po drodze” w wyszukiwarce (jak „Szukaj po drodze” w Mapach Google i Waze): w czasie jazdy z trasą – stacje paliw, ładowarki i MOP-y przed autem
# (odległość po trasie, ile od trasy) oraz parkingi przy celu; „Przystanek” dodaje miejsce jako przystanek (nowa trasa przez nie, cel bez zmian),
# „Prowadź” przy parkingu prowadzi do niego (jak propozycja z wersji 258); dotknięcie nazwy pokazuje miejsce na mapie.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
css="""/* ===== Wersja 262: „Po drodze” w wyszukiwarce ===== */
#srchAlong{display:none;margin-top:12px}
#srchAlong b.h{display:block;font-size:.8rem;font-weight:600;color:var(--u-ink2);margin:0 0 7px}
#srchAlong b.h .ic{width:14px;height:14px;margin-right:6px;vertical-align:-2px}
#srchAlong .ch{display:flex;flex-wrap:wrap;gap:7px}
#srchAlong .ch button{display:inline-flex;align-items:center;gap:6px;padding:8px 13px 8px 10px;border-radius:999px;background:var(--u-surf2);color:var(--u-ink);font-weight:600;font-size:.9rem;border:1px solid var(--u-hair);box-shadow:none}
#srchAlong .ch button .ic{width:17px;height:17px}
#srchAlong .ch button.on{background:var(--u-accSoft);border-color:var(--u-acc);color:var(--u-ink)}
#srchAlong .ls{margin-top:6px;max-height:42vh;overflow:auto}
#srchAlong .ls>div{display:flex;align-items:center;gap:10px;padding:10px 2px;border-bottom:1px solid var(--u-hair)}
#srchAlong .ls>div:last-child{border-bottom:0}
#srchAlong .ls .t{flex:1;min-width:0;cursor:pointer}
#srchAlong .ls .t b{display:block;font-weight:600;font-size:1rem;line-height:1.25;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#srchAlong .ls .t small{display:block;color:var(--u-ink2);font-size:.86rem;margin-top:1px}
#srchAlong .ls button.add{flex:none;display:inline-flex;align-items:center;gap:5px;padding:9px 13px;border-radius:999px;background:var(--u-acc);color:#fff;font-weight:700;font-size:.88rem;box-shadow:none}
#srchAlong .ls button.add .ic{width:15px;height:15px}
/* ===== END Wersja 262 ===== */
"""
rep("""/* ===== END Wersja 256 ===== */
</style>""","""/* ===== END Wersja 256 ===== */
"""+css+"""</style>""")
rep("""<div id="srchSug"></div>""","""<div id="srchAlong"></div><div id="srchSug"></div>""")
rep("""$('srchfab').addEventListener('click',()=>renderFavs());""","""$('srchfab').addEventListener('click',()=>renderFavs());
// ---- Wersja 262: po drodze – stacje, ładowarki, MOP-y przed autem i parkingi przy celu ----
const PD_CAT=[['fuel','Stacje paliw','fuel','Stacja paliw'],['charge','Ładowarki','bolt','Ładowarka'],['mop','MOP-y','mop','MOP'],['parking','Parkingi przy celu','park','Parking']];
function pdList(kind){   // [{o, d – droga po trasie, off – odległość od trasy, goal – parking: odległość od celu}]
  if(!route||!route.pts||route.pts.length<2||!poi.length)return [];
  if((kind==='mop')&&!featOn('mopOn'))return [];
  const out=[];
  for(const o of poi){if(o.kind!==kind||o.lat==null)continue;
    if(!o.ra||o.ra.sid!==route.sid){const m=projRoute(route,o.lat,o.lon,0,route.pts.length-2);o.ra={sid:route.sid,al:m.along,off:m.off}}
    if(kind==='parking'){if(endPt)out.push({o,d:o.ra.al-(route.along||0),off:o.ra.off,goal:dist(o.lat,o.lon,endPt.lat,endPt.lon)});continue}
    const d=o.ra.al-(route.along||0);if(d<150||o.ra.off>(kind==='mop'?250:300))continue;
    out.push({o,d,off:o.ra.off});
  }
  out.sort(kind==='parking'?(a,b)=>a.goal-b.goal:(a,b)=>a.d-b.d);
  return out.slice(0,8);
}
function pdClose(){$('srchBox').style.display='none';$('srchSug').innerHTML='';try{$('srchIn').blur()}catch(e){}}
function pdRender(){
  const b=$('srchAlong');if(!b)return;b.innerHTML='';b.style.display='none';
  if(!route||window.preview||window.browse||!route.pts||route.pts.length<2)return;
  const cats=PD_CAT.map(([k,t,ic,one])=>({k,t,ic,one,l:pdList(k)})).filter(c=>c.l.length);
  if(!cats.length)return;
  const h=document.createElement('b');h.className='h';h.innerHTML=icoSvg('route');h.append('Po drodze');
  const ch=document.createElement('div');ch.className='ch';const ls=document.createElement('div');ls.className='ls';
  b.append(h,ch,ls);b.style.display=$('srchIn').value.trim()?'none':'block';
  const show=c=>{[...ch.children].forEach(x=>x.classList.toggle('on',x.dataset.k===c.k));ls.innerHTML='';
    for(const it of c.l){
      const o=it.o,nm=o.name||c.one,r=document.createElement('div'),tx=document.createElement('div');tx.className='t';
      const sub=c.k==='parking'?Math.max(10,Math.round(it.goal/10)*10)+' m od celu'+(o.fee==='yes'?' · płatny':o.fee==='no'?' · bezpłatny':'')+(o.cap&&/^\\d+$/.test(o.cap)?' · '+o.cap+' miejsc':'')
        :'za '+fmtD(it.d)+(it.off>=60?' · '+Math.round(it.off/10)*10+' m od trasy':'')+(c.k==='mop'&&o.svc?' · stacja':'');
      const tb=document.createElement('b'),ts=document.createElement('small');tb.textContent=nm;ts.textContent=sub;tx.append(tb,ts);
      tx.onclick=()=>{pdClose();enterBrowse({title:nm,sub,label:nm,lat:o.lat,lon:o.lon})};
      const a=document.createElement('button');a.type='button';a.className='add';
      if(c.k==='parking'){a.textContent='Prowadź';a.setAttribute('aria-label','Prowadź do parkingu: '+nm);a.onclick=()=>{pdClose();parkGo(o)}}
      else{a.innerHTML=icoSvg('plus');a.append('Przystanek');a.setAttribute('aria-label','Dodaj jako przystanek: '+nm);a.onclick=()=>{pdClose();pdAddStop(o,nm)}}
      r.append(tx,a);ls.append(r);
    }};
  cats.forEach(c=>{const x=document.createElement('button');x.type='button';x.dataset.k=c.k;x.innerHTML=icoSvg(c.ic);x.append(c.t+' '+c.l.length);x.onclick=()=>show(c);ch.append(x)});
}
function pdAddStop(o,nm){   // przystanek przed dalszymi przystankami na trasie; nowa trasa przez niego (cel bez zmian)
  const p=last;if(!route||!endPt||!p||rerouting)return;
  const s={lat:o.lat,lon:o.lon,label:nm},al=o.ra&&o.ra.sid===route.sid?o.ra.al:projRoute(route,o.lat,o.lon,0,route.pts.length-2).along;
  let k=0;while(k<viaList.length){const v=viaList[k],m=projRoute(route,v.lat,v.lon,0,route.pts.length-2);if(m.along>al)break;k++}
  viaList.splice(k,0,s);viaPt=viaList[0];
  const old=route;old.lastRr=Date.now();rerouting=true;navUpdate();
  fetchRoute({lat:p.lat,lon:p.lon},endPt,(p.speed||0)>2?lastH:null).then(x=>{
    if(route===old){setRoute(x.geometry.coordinates,x.duration,x.steps,x.jam,x.delay,x.inc);route.lastRr=Date.now();say('viaAdd','Dodano przystanek: '+nm,[60])}
  }).catch(()=>{const j=viaList.indexOf(s);if(j>=0)viaList.splice(j,1);viaPt=viaList[0]||null;try{note('Nie mogę dodać przystanku','Brak połączenia z serwerem tras – prowadzę dalej jak dotąd')}catch{}}).finally(()=>{rerouting=false;if(route)navUpdate()});
}
$('srchfab').addEventListener('click',()=>{try{pdRender()}catch(e){}});
$('srchIn').addEventListener('input',()=>{const b=$('srchAlong');if(b)b.style.display=$('srchIn').value.trim()||!b.firstChild?'none':'block'});""")
# dolny pasek: przystanek z listy przystanków (rzut na trasę) – działa też bez kroku „przystanek” w trasie (TomTom, przystanek dodany w czasie jazdy)
rep("""    const st=route.steps,vi=st&&st.length>2?st.findIndex((x,k)=>x.type==='arrive'&&k<st.length-1&&x.off>al+30):-1;
    if(vi>=0){const mv=Math.max(1,Math.round(Math.max(0,routeT(route,st[vi].off)-routeT(route,al))/60)),""","""    const va=viaAhead(route,al);   // Wersja 262
    if(va!=null){const mv=Math.max(1,Math.round(Math.max(0,routeT(route,va)-routeT(route,al))/60)),""")
rep("""function barTrip(){try{barTrip0()}catch{}}""","""function barTrip(){try{barTrip0()}catch{}}
function viaAhead(R,al){   // Wersja 262: miejsce najbliższego przystanku na trasie (m od startu) – z listy przystanków (rzut na trasę), a bez niej z kroku „przystanek”
  const v=viaList&&viaList[0];
  if(v&&R.pts&&R.pts.length>1){if(!R.vpr||R.vpr.v!==v){const m=projRoute(R,v.lat,v.lon,0,R.pts.length-2);R.vpr={v,al:m.along,off:m.off}}
    if(R.vpr.off<150&&R.vpr.al>al+30)return R.vpr.al}
  const st=R.steps;if(st&&st.length>2){const x=st.find((q,k)=>q.type==='arrive'&&k<st.length-1&&q.off>al+30);if(x)return x.off}
  return null;
}""")
rep('<span id="ver">wersja 261<','<span id="ver">wersja 262<')
open(dst,'w').write(s);print('zapisano',dst)
