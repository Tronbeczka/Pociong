# Wersja 686: karty tras w planerze – znaczek „E-winieta” przy trasie z płatną drogą z e-winietą (Czechy, Słowacja, Węgry; w opisie – oznaczenia dróg),
# a „Opłaty” tylko za inne odcinki płatne (np. polskie autostrady); dzięki temu przy wyborze trasy widać, która wymaga e-winiety
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function vigOf(r){   // {cs: [„D1”, …], hu: [„M1”, …]} albo null; tylko odcinki płatne (klasa „toll” z serwera tras)
  const st=r&&r.steps;if(!Array.isArray(st))return null;const cs=new Set(),hu=new Set();
  for(const x of st){if(!x||!(x.tl>0)||!x.ref)continue;
    for(const f of String(x.ref).split(/\\s*[;,]\\s*/)){const g=f.replace(/\\s+/g,'').toUpperCase();if(/^[DR]\\d{1,2}$/.test(g))cs.add(g);else if(/^M\\d{1,2}$/.test(g))hu.add(g)}}
  if(hu.size){const co=r.geometry&&r.geometry.coordinates;if(!Array.isArray(co)||!co.some(p=>p&&p[1]>45.7&&p[1]<48.6&&p[0]>16.1&&p[0]<22.9))hu.clear()}   // „M” – tylko na Węgrzech (np. płatna M1 na Białorusi – nie)
  return cs.size||hu.size?{cs:[...cs].slice(0,4),hu:[...hu].slice(0,4)}:null;
}""","""function vigOf(r){   // {cs: [„D1”, …], hu: [„M1”, …], km} albo null; tylko odcinki płatne (klasa „toll” z serwera tras); 686: km – długość tych odcinków
  const st=r&&r.steps;if(!Array.isArray(st))return null;const cs=new Set(),hu=new Set();let kc=0,kh=0;
  for(const x of st){if(!x||!(x.tl>0)||!x.ref)continue;let c=0,h=0;
    for(const f of String(x.ref).split(/\\s*[;,]\\s*/)){const g=f.replace(/\\s+/g,'').toUpperCase();if(/^[DR]\\d{1,2}$/.test(g)){cs.add(g);c=1}else if(/^M\\d{1,2}$/.test(g)){hu.add(g);h=1}}
    const k=x.tl*(x.dist||0);if(c)kc+=k;else if(h)kh+=k}
  if(hu.size){const co=r.geometry&&r.geometry.coordinates;if(!Array.isArray(co)||!co.some(p=>p&&p[1]>45.7&&p[1]<48.6&&p[0]>16.1&&p[0]<22.9)){hu.clear();kh=0}}   // „M” – tylko na Węgrzech (np. płatna M1 na Białorusi – nie)
  return cs.size||hu.size?{cs:[...cs].slice(0,4),hu:[...hu].slice(0,4),km:(kc+kh)/1000}:null;
}""")
rep("""(r.tollKm>=1?'<em class="tg toll" title="Odcinki płatne: ok. '+Math.round(r.tollKm)+' km">Opłaty</em>':'')""",
    """(vgT=>((r.tollKm||0)-(vgT?vgT.km:0)>=1?'<em class="tg toll" title="Odcinki płatne: ok. '+Math.round((r.tollKm||0)-(vgT?vgT.km:0))+' km">Opłaty</em>':'')+(vgT?'<em class="tg toll" title="Płatne drogi z e-winietą: '+vgT.cs.concat(vgT.hu).join(', ')+'">E-winieta</em>':''))(vigOf(r))""")
rep('<span id="ver">wersja 685<','<span id="ver">wersja 686<')
open(dst,'w').write(s);print('zapisano',dst)
