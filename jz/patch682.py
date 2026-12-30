# Wersja 682: e-winieta – planer: gdy wybrana trasa prowadzi płatną (według OpenStreetMap) drogą w Czechach albo na Słowacji (oznaczenia D…, R…)
# albo na Węgrzech (M…, trasa w granicach Węgier) – notatka „potrzebna jest e-winieta, kupiona przed wjazdem” z oficjalnymi sklepami (edalnice.cz,
# eznamka.sk); polskie odcinki płatne (A…, S…) i drogi bez opłat (np. chorwackie D…, ukraińskie M…) – bez notatki
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep('<div id="sctinfo"></div>','<div id="sctinfo"></div><div id="vginfo"></div>')
rep("/* ===== END Wersja 681 ===== */\n",
    "/* ===== END Wersja 681 ===== */\n"
    "/* ===== Wersja 682: e-winieta – notatka w planerze ===== */\n"
    "#pick #vginfo{margin:10px 2px 0;font-size:.88rem;line-height:1.38;color:var(--u-ink2)}\n"
    "#pick #vginfo:empty{display:none}\n"
    "#pick #vginfo b{color:var(--u-ink);font-weight:700}\n"
    "#pick #vginfo a{color:var(--u-acc);font-weight:600}\n"
    "/* ===== END Wersja 682 ===== */\n")
rep("""  try{sctNote(sel)}catch(e){}   // Wersja 609""","""  try{sctNote(sel)}catch(e){}   // Wersja 609
  try{vgNote(sel)}catch(e){}   // Wersja 682: e-winieta""")
rep("""function sctNote(r){""","""// ---- Wersja 682: e-winieta – płatne (toll w OSM) drogi w Czechach i na Słowacji (D…, R…) oraz na Węgrzech (M…) ----
function vigOf(r){   // {cs: [„D1”, …], hu: [„M1”, …]} albo null; tylko odcinki płatne (klasa „toll” z serwera tras)
  const st=r&&r.steps;if(!Array.isArray(st))return null;const cs=new Set(),hu=new Set();
  for(const x of st){if(!x||!(x.tl>0)||!x.ref)continue;
    for(const f of String(x.ref).split(/\\s*[;,]\\s*/)){const g=f.replace(/\\s+/g,'').toUpperCase();if(/^[DR]\\d{1,2}$/.test(g))cs.add(g);else if(/^M\\d{1,2}$/.test(g))hu.add(g)}}
  if(hu.size){const co=r.geometry&&r.geometry.coordinates;if(!Array.isArray(co)||!co.some(p=>p&&p[1]>45.7&&p[1]<48.6&&p[0]>16.1&&p[0]<22.9))hu.clear()}   // „M” – tylko na Węgrzech (np. płatna M1 na Białorusi – nie)
  return cs.size||hu.size?{cs:[...cs].slice(0,4),hu:[...hu].slice(0,4)}:null;
}
function vgNote(r){   // notatka pod kartami (wybrana trasa)
  const el=$('vginfo');if(!el)return;el.textContent='';const v=vigOf(r);if(!v)return;
  const lst=L=>L.length>1?L.slice(0,-1).join(', ')+' i '+L[L.length-1]:L[0],B=t=>{const b=document.createElement('b');b.textContent=t;return b},
    A=(h,t)=>{const a=document.createElement('a');a.href=h;a.target='_blank';a.rel='noopener';a.textContent=t;return a};
  if(v.cs.length)el.append('Trasa prowadzi płatn'+(v.cs.length>1?'ymi drogami ':'ą drogą ')+lst(v.cs)+' za granicą – w Czechach i na Słowacji potrzebna jest ',B('e‑winieta'),
    ', kupiona przed wjazdem na płatny odcinek. Oficjalne sklepy: ',A('https://edalnice.cz/','edalnice.cz'),' (Czechy), ',A('https://eznamka.sk/','eznamka.sk'),' (Słowacja).');
  if(v.hu.length)el.append((v.cs.length?' ':'')+'Na Węgrzech (autostrad'+(v.hu.length>1?'y ':'a ')+lst(v.hu)+') potrzebna jest ',B('e‑winieta'),' (e‑matrica), kupiona przed wjazdem na autostradę.');
}
function sctNote(r){""")
rep('<span id="ver">wersja 681<','<span id="ver">wersja 682<')
open(dst,'w').write(s);print('zapisano',dst)
