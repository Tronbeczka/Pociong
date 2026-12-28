# Wersja 631: ładowarki na listach „W pobliżu” i „Po drodze” – złącza i największa moc z OpenStreetMap, np. „CCS, Type 2 · do 150 kW”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""name:(t.name||t.brand)||'',fee:t.fee,cap:t.capacity,oh:t.opening_hours}}).filter(x=>x.lat!=null);""",
    """name:(t.name||t.brand)||'',fee:t.fee,cap:t.capacity,oh:t.opening_hours,ev:t.amenity==='charging_station'?evInfo(t):''}}).filter(x=>x.lat!=null);""",2)   # 631: złącza ładowarki
rep("""        :'za '+fmtD(it.d)+(it.off>=60?' · '+Math.round(it.off/10)*10+' m od trasy':'')+(c.k==='mop'&&o.svc?' · stacja':'');""",
    """        :'za '+fmtD(it.d)+(it.off>=60?' · '+Math.round(it.off/10)*10+' m od trasy':'')+(c.k==='mop'&&o.svc?' · stacja':'')+(c.k==='charge'&&o.ev?' · '+o.ev:'');   // 631: złącza i moc""")
rep("""      const sub=fmtD(it.d)+' stąd'+(c.k==='parking'?(o.fee==='yes'?' · płatny':o.fee==='no'?' · bezpłatny':'')+(o.cap&&/^\\d+$/.test(o.cap)?' · '+plN(+o.cap,'miejsce','miejsca','miejsc'):''):'');""",
    """      const sub=fmtD(it.d)+' stąd'+(c.k==='parking'?(o.fee==='yes'?' · płatny':o.fee==='no'?' · bezpłatny':'')+(o.cap&&/^\\d+$/.test(o.cap)?' · '+plN(+o.cap,'miejsce','miejsca','miejsc'):''):'')+(c.k==='charge'&&o.ev?' · '+o.ev:'');   // 631: złącza i moc""")
rep("// ---- Wersja 268: „W pobliżu” – bez trasy: stacje paliw, ładowarki i parkingi wokół auta ----\n",r"""// ---- Wersja 631: ładowarka – złącza i największa moc z tagów OSM („CCS, Type 2 · do 150 kW”) ----
const EV_S=[['type2_combo','CCS'],['tesla_supercharger_ccs','CCS'],['chademo','CHAdeMO'],['type2','Type 2'],['type2_cable','Type 2'],['tesla_supercharger','Tesla'],['tesla_destination','Tesla'],
  ['type1_combo','CCS1'],['type1','Type 1'],['schuko','gniazdko 230 V'],['typee','gniazdko 230 V']];
function evInfo(t){
  if(!t)return '';const L=[];let kw=0;
  const pw=x=>{for(const y of String(x||'').split(';')){const m=/^\s*(\d{1,4}(?:[.,]\d+)?)\s*kW\s*$/i.exec(y);if(m){const w=parseFloat(m[1].replace(',','.'));if(w>kw&&w<=1000)kw=w}}};
  for(const[k,n]of EV_S){const v=t['socket:'+k];if(v==null||/^\s*(no|0)\s*$/i.test(String(v)))continue;if(!L.includes(n))L.push(n);pw(t['socket:'+k+':output'])}
  if(!kw)pw(t['charging_station:output']);
  return L.slice(0,3).join(', ')+(kw?(L.length?' · ':'')+'do '+String(Math.round(kw*10)/10).replace('.',',')+' kW':'');
}
// ---- Wersja 268: „W pobliżu” – bez trasy: stacje paliw, ładowarki i parkingi wokół auta ----
""")
rep('<span id="ver">wersja 630<','<span id="ver">wersja 631<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
