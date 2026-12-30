# Wersja 692: winiety także w Austrii (A…, S…), Słowenii (A…, H…) i Szwajcarii (A…, N…) – kraj z obrysów (691), tylko odcinki płatne według OpenStreetMap
# i punkty co najmniej 1,5 km od granicy; planer: zdanie z oficjalnym sklepem (shop.asfinag.at – z uwagą o 18 dniach dla rocznej i dwumiesięcznej
# kupionej przez internet, evinjeta.dars.si, e-vignette.ch), znaczek „E-winieta” na karcie; w czasie jazdy: „Przed nami” („winieta – Austria”…)
# i przypomnienie ok. 20 km wcześniej
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
NB='\u2011'
rep("""function vigOf(r){   // {cs: [„D1”, …], hu: [„M1”, …], km} albo null; tylko odcinki płatne (klasa „toll” z serwera tras); 686: km – długość tych odcinków
  const st=r&&r.steps;if(!Array.isArray(st))return null;const cs=new Set(),hu=new Set();let kc=0,kh=0;
  for(const x of st){if(!x||!(x.tl>0)||!x.ref)continue;let c=0,h=0;
    for(const f of String(x.ref).split(/\\s*[;,]\\s*/)){const g=f.replace(/\\s+/g,'').toUpperCase();if(/^[DR]\\d{1,2}$/.test(g)){cs.add(g);c=1}else if(/^M\\d{1,2}$/.test(g)){hu.add(g);h=1}}
    const k=x.tl*(x.dist||0);if(c)kc+=k;else if(h)kh+=k}
  if(hu.size){const co=r.geometry&&r.geometry.coordinates;if(!Array.isArray(co)||!co.some(p=>p&&p[1]>45.7&&p[1]<48.6&&p[0]>16.1&&p[0]<22.9)){hu.clear();kh=0}}   // „M” – tylko na Węgrzech (np. płatna M1 na Białorusi – nie)
  return cs.size||hu.size?{cs:[...cs].slice(0,4),hu:[...hu].slice(0,4),km:(kc+kh)/1000}:null;
}""","""const VIG_C={   // Wersja 692: kraje z winietą rozpoznawane po obrysach: oznaczenia dróg, opis w „Przed nami”, przypomnienie
  at:{re:/^[AS]\\d{1,2}$/,nm:'winieta – Austria',w:'winieta',tx:'W Austrii potrzebna jest winieta, kupiona przed wjazdem na autostradę (shop.asfinag.at).'},
  si:{re:/^[AH]\\d{1,2}$/,nm:'e"""+NB+"""winieta – Słowenia',w:'e-winieta',tx:'W Słowenii potrzebna jest e"""+NB+"""winieta, kupiona przed wjazdem na autostradę (evinjeta.dars.si).'},
  ch:{re:/^[AN]\\d{1,2}$/,nm:'winieta – Szwajcaria',w:'winieta',tx:'W Szwajcarii potrzebna jest winieta, kupiona przed wjazdem na autostradę (e-vignette.ch).'}};
const VIG_K=k=>k==='AT'?'at':k==='SI'?'si':k==='CH'?'ch':'';
function stepAtFn(r){   // Wersja 692: trasa z planera (OSRM) – punkt [lat, lon] w odległości od startu liczonej sumą długości kroków
  const co=r&&r.geometry&&r.geometry.coordinates;if(!Array.isArray(co)||co.length<2||!Array.isArray(r.steps))return null;
  if(!r._cum){const c=[0];for(let i=1;i<co.length;i++)c.push(c[i-1]+dist(co[i-1][1],co[i-1][0],co[i][1],co[i][0]));r._cum=c}
  const C=r._cum,G=C[C.length-1],S=r.steps.reduce((a,x)=>a+((x&&x.dist)||0),0)||1;
  return o=>{const d=Math.max(0,Math.min(G,o/S*G));let lo=0,hi=C.length-1;while(hi-lo>1){const m=(lo+hi)>>1;if(C[m]<d)lo=m;else hi=m}
    const f=C[hi]>C[lo]?(d-C[lo])/(C[hi]-C[lo]):0;return [co[lo][1]+(co[hi][1]-co[lo][1])*f,co[lo][0]+(co[hi][0]-co[lo][0])*f]};
}
function vigOf(r){   // {cs: [„D1”, …], hu: [„M1”, …], at, si, ch, km} albo null; tylko odcinki płatne (klasa „toll” z serwera tras); 686: km – długość tych odcinków; 692: Austria, Słowenia, Szwajcaria
  const st=r&&r.steps;if(!Array.isArray(st))return null;const cs=new Set(),hu=new Set(),O={at:new Set(),si:new Set(),ch:new Set()};let kc=0,kh=0,ko=0,off=0,pos=null;
  for(const x of st){const o0=off;off+=(x&&x.dist)||0;if(!x||!(x.tl>0)||!x.ref)continue;let c=0,h=0,oc=0;
    for(const f of String(x.ref).split(/\\s*[;,]\\s*/)){const g=f.replace(/\\s+/g,'').toUpperCase();
      if(/^[DR]\\d{1,2}$/.test(g)){cs.add(g);c=1}else if(/^M\\d{1,2}$/.test(g)){hu.add(g);h=1}
      else if(/^[ASHN]\\d{1,2}$/.test(g)){if(pos===null)pos=stepAtFn(r)||false;let K='';   // 692: kraj w głębi (≥ 1,5 km od granicy) – w połowie, ćwierci albo trzech ćwierciach kroku
        if(pos)for(const q of [.5,.25,.75]){const p=pos(o0+(x.dist||0)*q),k=ctrySure(p[0],p[1]);if(k){K=VIG_K(k);break}}
        if(K&&VIG_C[K].re.test(g)){O[K].add(g);oc=1}}}
    const k=x.tl*(x.dist||0);if(c)kc+=k;else if(h)kh+=k;else if(oc)ko+=k}
  if(hu.size){const co=r.geometry&&r.geometry.coordinates;if(!Array.isArray(co)||!co.some(p=>p&&p[1]>45.7&&p[1]<48.6&&p[0]>16.1&&p[0]<22.9)){hu.clear();kh=0}}   // „M” – tylko na Węgrzech (np. płatna M1 na Białorusi – nie)
  return cs.size||hu.size||O.at.size||O.si.size||O.ch.size?{cs:[...cs].slice(0,4),hu:[...hu].slice(0,4),at:[...O.at].slice(0,4),si:[...O.si].slice(0,4),ch:[...O.ch].slice(0,4),km:(kc+kh+ko)/1000}:null;
}""")
rep("""function vigRef(s,la,lo){   // Wersja 683: płatny krok trasy na drodze z e-winietą → {ref, hu} albo null (M… – tylko w granicach Węgier)
  if(!s||!(s.tl>0)||!s.ref)return null;
  for(const f of String(s.ref).split(/\\s*[;,]\\s*/)){const g=f.replace(/\\s+/g,'').toUpperCase();
    if(/^[DR]\\d{1,2}$/.test(g))return {ref:g,hu:false};
    if(/^M\\d{1,2}$/.test(g)&&la>45.7&&la<48.6&&lo>16.1&&lo<22.9)return {ref:g,hu:true}}
  return null;
}""","""function vigRef(s,la,lo){   // Wersja 683: płatny krok trasy na drodze z e-winietą → {ref, hu, c} albo null (M… – tylko w granicach Węgier); 692: c – 'cs', 'hu', 'at', 'si', 'ch'
  if(!s||!(s.tl>0)||!s.ref)return null;let K;
  for(const f of String(s.ref).split(/\\s*[;,]\\s*/)){const g=f.replace(/\\s+/g,'').toUpperCase();
    if(/^[DR]\\d{1,2}$/.test(g))return {ref:g,hu:false,c:'cs'};
    if(/^M\\d{1,2}$/.test(g)&&la>45.7&&la<48.6&&lo>16.1&&lo<22.9)return {ref:g,hu:true,c:'hu'};
    if(/^[ASHN]\\d{1,2}$/.test(g)){if(K===undefined)K=VIG_K(ctrySure(la,lo));if(K&&VIG_C[K].re.test(g))return {ref:g,hu:false,c:K}}}   // 692: Austria, Słowenia, Szwajcaria
  return null;
}""")
rep("""      if(s.tl>0&&s.ref){const p=routeAt(R,Math.min(R.len,s.off+Math.min(s.dist||0,400)));g=vigRef(s,p[0],p[1])}
      if(g&&!(prev&&prev.ref===g.ref))R._vg.push({al:s.off,ref:g.ref,hu:g.hu});prev=g}}""",
    """      if(s.tl>0&&s.ref)for(const f of [0,.5,.25,.75]){const p=routeAt(R,Math.min(R.len,s.off+(f?(s.dist||0)*f:Math.min(s.dist||0,400))));g=vigRef(s,p[0],p[1]);if(g)break}   // 692: kraj w głębi kroku
      if(g&&!(prev&&prev.ref===g.ref))R._vg.push({al:s.off,ref:g.ref,hu:g.hu,c:g.c});prev=g}}""")
rep("""  const k=x.ref+(x.hu?'H':'');if(vgAhead.k===k&&Date.now()-vgAhead.t<108e5){R.vgSaid=1;return}""",
    """  const k=x.ref+(x.c||(x.hu?'hu':''));if(vgAhead.k===k&&Date.now()-vgAhead.t<108e5){R.vgSaid=1;return}""")
rep("""  evToast('🎫 Płatna droga '+x.ref+' za '+fmtD(d),x.hu?""","""  evToast('🎫 Płatna droga '+x.ref+' za '+fmtD(d),VIG_C[x.c]?VIG_C[x.c].tx:x.hu?""")
rep("""  try{say('vig'+R.sid,'Za '+sayDist(d)+' płatna droga – potrzebna e-winieta.',[60],""","""  try{say('vig'+R.sid,'Za '+sayDist(d)+' płatna droga – potrzebna '+(VIG_C[x.c]?VIG_C[x.c].w:'e-winieta')+'.',[60],""")
rep("""sm.textContent=it.v.hu?'e"""+NB+"""winieta (e"""+NB+"""matrica) – Węgry':'e"""+NB+"""winieta – Czechy, Słowacja'""",
    """sm.textContent=VIG_C[it.v.c]?VIG_C[it.v.c].nm:it.v.hu?'e"""+NB+"""winieta (e"""+NB+"""matrica) – Węgry':'e"""+NB+"""winieta – Czechy, Słowacja'""")
rep("""x='płatna droga '+it.v.ref+', potrzebna e-winieta'""","""x='płatna droga '+it.v.ref+', potrzebna '+(VIG_C[it.v.c]?VIG_C[it.v.c].w:'e-winieta')""")
rep("""vgT.cs.concat(vgT.hu)""","""vgT.cs.concat(vgT.hu,vgT.at||[],vgT.si||[],vgT.ch||[])""")
rep("""  if(v.hu.length)el.append((v.cs.length?' ':'')+'Na Węgrzech (autostrad'+(v.hu.length>1?'y ':'a ')+lst(v.hu)+') potrzebna jest ',B('e"""+NB+"""winieta'),' (e"""+NB+"""matrica), kupiona przed wjazdem na autostradę.');""",
    """  if(v.hu.length)el.append((v.cs.length?' ':'')+'Na Węgrzech (autostrad'+(v.hu.length>1?'y ':'a ')+lst(v.hu)+') potrzebna jest ',B('e"""+NB+"""winieta'),' (e"""+NB+"""matrica), kupiona przed wjazdem na autostradę.');
  for(const [k,kr,h,ht,ex] of [['at','W Austrii','https://shop.asfinag.at/','shop.asfinag.at',' Uwaga: roczna i dwumiesięczna kupione przez internet są ważne dopiero od 18. dnia.'],   // Wersja 692
    ['si','W Słowenii','https://evinjeta.dars.si/','evinjeta.dars.si',''],['ch','W Szwajcarii','https://www.e-vignette.ch/','e-vignette.ch','']])
    if(v[k]&&v[k].length)el.append((el.childNodes.length?' ':'')+kr+' ('+lst(v[k])+') potrzebna jest ',B(k==='si'?'e"""+NB+"""winieta':'winieta'),', kupiona przed wjazdem na autostradę. Oficjalny sklep: ',A(h,ht),'.'+ex);""")
rep('<span id="ver">wersja 691<','<span id="ver">wersja 692<')
open(dst,'w').write(s);print('zapisano',dst)
