# Wersja 685: e-winieta w planerze – notatka jako ramka z przyciskiem „Trasa bez dróg płatnych” (włącza opcję „Bez dróg płatnych” i od razu liczy trasę
# od nowa, jak przełącznik w „Więcej opcji”); gdy opcja już jest włączona – sama notatka
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("/* ===== END Wersja 682 ===== */\n",
    "/* ===== END Wersja 682 ===== */\n"
    "/* ===== Wersja 685: e-winieta – ramka z przyciskiem ===== */\n"
    "#pick #vginfo{padding:10px 12px;border-radius:14px;background:var(--u-surf2);color:var(--u-ink)}\n"
    "#pick #vginfo .vgAv{display:flex;align-items:center;justify-content:center;margin-top:9px;min-height:40px;padding:8px 14px;border-radius:999px;font-size:.88rem;font-weight:700;background:var(--u-acc);color:#fff;box-shadow:none}\n"
    "body.night #pick #vginfo .vgAv{color:#0b1220}\n"
    "#pick #vginfo a{color:#1558b0}\n"
    "body.night #pick #vginfo a{color:var(--u-acc)}\n"
    "/* ===== END Wersja 685 ===== */\n")
rep("""  if(v.hu.length)el.append((v.cs.length?' ':'')+'Na Węgrzech (autostrad'+(v.hu.length>1?'y ':'a ')+lst(v.hu)+') potrzebna jest ',B('e\u2011winieta'),' (e\u2011matrica), kupiona przed wjazdem na autostradę.');
}""","""  if(v.hu.length)el.append((v.cs.length?' ':'')+'Na Węgrzech (autostrad'+(v.hu.length>1?'y ':'a ')+lst(v.hu)+') potrzebna jest ',B('e\u2011winieta'),' (e\u2011matrica), kupiona przed wjazdem na autostradę.');
  const av=$('avToll');if(av&&!av.checked){const b=document.createElement('button');b.type='button';b.className='vgAv';b.textContent='Trasa bez dróg płatnych';   // Wersja 685
    b.onclick=()=>{av.checked=true;try{av.onchange()}catch(e){}};el.append(b)}
}""")
rep('<span id="ver">wersja 684<','<span id="ver">wersja 685<')
open(dst,'w').write(s);print('zapisano',dst)
