# Wersja 220: podpowiedzi adresów – gdy Photon (komoot) nie odpowiada, wyszukiwarka TomTom (ten sam klucz co trasy); to samo dla adresu przytrzymanego miejsca
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90]);s=s.replace(a,b)
rep("""async function geocode(q){
  const b=last?{lat:last.lat,lon:last.lon}:{lat:52.0,lon:19.4};
  const r=await fetchT('https://photon.komoot.io/api/?q='+encodeURIComponent(q)+'&limit=6&lat='+b.lat+'&lon='+b.lon);""",
"""// Wersja 220: Photon to jeden bezpłatny serwer i bywa niedostępny – wtedy wyszukiwarka TomTom; po awarii Photon jest pomijany przez 5 minut
var phoDown=0;
async function geocode(q){
  const b=last?{lat:last.lat,lon:last.lon}:{lat:52.0,lon:19.4};
  if(Date.now()>=phoDown){try{return await geoPhoton(q,b)}catch(e){phoDown=Date.now()+5*60e3;errNote('podpowiedzi Photon',e)}}
  return await geoTT(q,b);
}
function ttAddr(a,poi){   // tytuł i opis wyniku TomTom w tym samym kształcie co z Photona
  a=a||{};const st=a.streetName||'',num=a.streetNumber||'',city=a.municipality||'';
  let title=st?st+(num?' '+num:''):'';
  if(poi)title=title?title+' – '+poi:poi;
  if(!title)title=a.municipalitySubdivision||city||a.freeformAddress||'';
  return {title,city,sub:[title===city?'':city,a.postalCode,a.countrySubdivision].filter(Boolean).join(', ')};
}
async function geoTT(q,b){
  const r=await fetchT('https://api.tomtom.com/search/2/search/'+encodeURIComponent(q)+'.json?key='+encodeURIComponent(ttKey||TT_DEFAULT)+'&typeahead=true&limit=6&language=pl-PL&lat='+b.lat+'&lon='+b.lon,null,10000);
  if(!r.ok)throw new Error('HTTP '+r.status);
  const j=await r.json();
  return (j.results||[]).filter(x=>x.position).map(x=>{const t=ttAddr(x.address,x.poi&&x.poi.name);
    return {lat:x.position.lat,lon:x.position.lon,title:t.title,sub:t.sub,label:t.title+(t.city&&t.city!==t.title?', '+t.city:'')}}).filter(x=>x.title);
}
async function geoPhoton(q,b){
  const r=await fetchT('https://photon.komoot.io/api/?q='+encodeURIComponent(q)+'&limit=6&lat='+b.lat+'&lon='+b.lon,null,5000);""")
rep("""async function revGeo(lat,lon){
  const r=await fetchT('https://photon.komoot.io/reverse?lon='+lon.toFixed(6)+'&lat='+lat.toFixed(6));if(!r.ok)throw new Error('HTTP '+r.status);""",
"""async function revGeo(lat,lon){   // Wersja 220: gdy Photon nie odpowiada – TomTom
  if(Date.now()>=phoDown){try{return await revPhoton(lat,lon)}catch(e){phoDown=Date.now()+5*60e3;errNote('adres Photon',e)}}
  const r=await fetchT('https://api.tomtom.com/search/2/reverseGeocode/'+lat.toFixed(6)+','+lon.toFixed(6)+'.json?key='+encodeURIComponent(ttKey||TT_DEFAULT)+'&language=pl-PL',null,10000);
  if(!r.ok)throw new Error('HTTP '+r.status);
  const j=await r.json(),a=((j.addresses||[])[0]||{}).address;if(!a)return '';
  const t=ttAddr(a);return t.title&&t.title!==t.city?t.title+(t.city?', '+t.city:''):t.city||t.title;
}
async function revPhoton(lat,lon){
  const r=await fetchT('https://photon.komoot.io/reverse?lon='+lon.toFixed(6)+'&lat='+lat.toFixed(6),null,5000);if(!r.ok)throw new Error('HTTP '+r.status);""")
rep("    try{const r=await geocode(q);if(tok===sugTok)showSug(r,k)}","    try{const r=await geocode(q);if(tok===sugTok){showSug(r,k);if(/^Podpowiedzi niedostępne/.test($('rinfo').textContent))$('rinfo').textContent=''}}")
rep("Adresy: Photon ·","Adresy: Photon / TomTom ·")
rep('<span id="ver">wersja 219<','<span id="ver">wersja 220<')
open(dst,'w').write(s);print('zapisano',dst)
