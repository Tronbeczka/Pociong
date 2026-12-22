# Wersja 392: pola przystanków w planerze zgodne z trasą. Przystanek osiągnięty, pominięty (sam albo „pomiń przystanek”) znika z pól planera,
# a dodany w czasie jazdy (głosem, z „Po drodze”) – pojawia się w nich. Dotąd pola zostawały stare: po dojechaniu do przystanku kolejne
# wyznaczenie trasy (np. „jedź do domu” albo „Jedź” w planerze) znów prowadziło przez ten przystanek – zawracało do niego – a przystanek dodany
# głosem znikał. Przystanki z planera mają też nazwę w trasie („Pominięto przystanek: Rynek” zamiast „Przystanek po drodze”).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    {const rest=['via','via2','via3'].filter(k=>F[k].pt).map(k=>({lat:F[k].pt.lat,lon:F[k].pt.lon})),ord=[];let cur=a;""",
"""    {const rest=['via','via2','via3'].filter(k=>F[k].pt).map(k=>({lat:F[k].pt.lat,lon:F[k].pt.lon,label:F[k].pt.label})),ord=[];let cur=a;""")
rep("""    if(dv<60||(dv<c.off+60&&Math.abs(ra-c.al)<40)){viaList.shift();viaPt=viaList[0]||null;try{viaSay()}catch(e){}}   // osiągnięty – dalsze przeliczenia już bez niego
    else if(ra>c.al+200&&dv>c.off+120){viaList.shift();viaPt=viaList[0]||null;try{viaSkip(v)}catch(e){}}   // pominięty – przeliczenia nie zawracają do niego""",
"""    if(dv<60||(dv<c.off+60&&Math.abs(ra-c.al)<40)){viaList.shift();viaPt=viaList[0]||null;try{viaToFields()}catch(e){}try{viaSay()}catch(e){}}   // osiągnięty – dalsze przeliczenia już bez niego
    else if(ra>c.al+200&&dv>c.off+120){viaList.shift();viaPt=viaList[0]||null;try{viaToFields()}catch(e){}try{viaSkip(v)}catch(e){}}   // pominięty – przeliczenia nie zawracają do niego""")
rep("""  const v=viaList.shift();viaPt=viaList[0]||null;
  const old=route;old.lastRr=Date.now();rerouting=true;navUpdate();""","""  const v=viaList.shift();viaPt=viaList[0]||null;try{viaToFields()}catch(e){}
  const old=route;old.lastRr=Date.now();rerouting=true;navUpdate();""")
rep("""  }).catch(()=>{viaList.unshift(v);viaPt=viaList[0];try{note('Nie mogę pominąć przystanku',""","""  }).catch(()=>{viaList.unshift(v);viaPt=viaList[0];try{viaToFields()}catch(e){}try{note('Nie mogę pominąć przystanku',""")
rep("""  viaList.splice(k,0,s);viaPt=viaList[0];""","""  viaList.splice(k,0,s);viaPt=viaList[0];try{viaToFields()}catch(e){}""")
rep("""}).catch(()=>{const j=viaList.indexOf(s);if(j>=0)viaList.splice(j,1);viaPt=viaList[0]||null;""","""}).catch(()=>{const j=viaList.indexOf(s);if(j>=0)viaList.splice(j,1);viaPt=viaList[0]||null;try{viaToFields()}catch(e){}""")
rep("""function viaDrop(){""","""// Wersja 392: pola przystanków w planerze = przystanki przed autem (nazwy z pól zostają; nowe – z nazwą przystanku)
function viaToFields(){
  const K=['via','via2','via3'],old=K.map(k=>F[k].pt?{pt:F[k].pt,v:F[k].el.value}:null).filter(Boolean);
  const same=(a,b)=>Math.abs(a.lat-b.lat)<1e-5&&Math.abs(a.lon-b.lon)<1e-5;
  const L=viaList.slice(0,3).map(v=>old.find(x=>same(x.pt,v))||{pt:{lat:v.lat,lon:v.lon,label:v.label||'Przystanek'},v:v.label||'Przystanek'});
  K.forEach((k,i)=>{const it=L[i];F[k].el.value=it?it.v:'';F[k].pt=it?it.pt:null});
  $('via2w').style.display=L.length>=2?'flex':'none';$('via3w').style.display=L.length>=3?'flex':'none';$('addvia').style.display=L.length>=3?'none':'';
}
function viaDrop(){""")
rep('<span id="ver">wersja 391<','<span id="ver">wersja 392<')
open(dst,'w').write(s);print('zapisano',dst)
