# Wersja 660: święto, a godziny z OSM bez reguły na święta – na listach („W pobliżu”, „Po drodze”, ulubione, ostatnie cele) i w okienku ikonki na mapie
# szary dopisek „święto – godziny niepewne” („przyjazd w święto – godziny niepewne”) zamiast pustki
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("/* ===== END Wersja 658 ===== */\n",
    "/* ===== END Wersja 658 ===== */\n"
    "/* ===== Wersja 660: święto – „godziny niepewne” na listach (szary) ===== */\n"
    "#srchAlong .ls .t small .oh.unk,#srchFavs>div>span small.oh.unk,#srchRec>div>span small.oh.unk{color:var(--u-ink2)}\n"
    "/* ===== END Wersja 660 ===== */\n")
rep("function ohWeekEl(W){",
r"""function ohLine(s,ms,arr){   // Wersja 660: stan do list – {t, c: on/off/unk}; święto bez reguły PH – „święto – godziny niepewne” (szary); null – nie wiadomo
  if(!s)return null;let st=null;try{st=ohState(ohP(s),ms)}catch(e){}
  const t=ohTxt(st,ms,arr);if(t)return {t,c:st.open?'on':'off'};
  let hz='';try{hz=ohHolTxt(s,ms)}catch(e){}
  return hz?{t:arr?'przyjazd w święto – godziny niepewne':'święto – godziny niepewne',c:'unk'}:null;
}
function ohWeekEl(W){""")
rep("  let st=null;try{st=ohState(ohP(s),ms)}catch(e){}\n  const t=ohTxt(st,ms,arr);if(!t)return '';\n  const sp=document.createElement('span');sp.className='oh '+(st.open?'on':'off');sp.textContent=t;el.append(' · ',sp);return t;\n}",
    "  const L=ohLine(s,ms,arr);if(!L)return '';   // 660: także święto bez reguły PH\n  const sp=document.createElement('span');sp.className='oh '+L.c;sp.textContent=L.t;el.append(' · ',sp);return L.t;\n}")
# ulubione (637)
rep("    if(osmOk(f.osm))ohFetch(f).then(z=>{if(!z||!sp.isConnected)return;const ms=nowT()*1000;let st=null;try{st=ohState(ohP(z),ms)}catch(e){}const t=ohTxt(st,ms);if(!t)return;\n      const ft=document.createElement('span'),m=document.createElement('small');ft.className='ft';ft.textContent=f.title;m.className='oh '+(st.open?'on':'off');m.textContent=t;sp.textContent='';sp.append(ft,m)}).catch(()=>{});   // 637",
    "    if(osmOk(f.osm))ohFetch(f).then(z=>{if(!z||!sp.isConnected)return;const L=ohLine(z,nowT()*1000);if(!L)return;   // 660: ohLine\n      const ft=document.createElement('span'),m=document.createElement('small');ft.className='ft';ft.textContent=f.title;m.className='oh '+L.c;m.textContent=L.t;sp.textContent='';sp.append(ft,m)}).catch(()=>{});   // 637")
# ostatnie cele (640)
rep("    if(osmOk(r.osm))ohFetch({osm:r.osm}).then(z=>{if(!z||!sp.isConnected)return;const ms=nowT()*1000;let st=null;try{st=ohState(ohP(z),ms)}catch(e){}const t=ohTxt(st,ms);if(!t)return;   // 640: stan pod nazwą, nad miejscowością\n      const m=document.createElement('small');m.className='oh '+(st.open?'on':'off');m.textContent=t;tb.after(m)}).catch(()=>{});",
    "    if(osmOk(r.osm))ohFetch({osm:r.osm}).then(z=>{if(!z||!sp.isConnected)return;const L=ohLine(z,nowT()*1000);if(!L)return;   // 640: stan pod nazwą, nad miejscowością; 660: ohLine\n      const m=document.createElement('small');m.className='oh '+L.c;m.textContent=L.t;tb.after(m)}).catch(()=>{});")
# ikonka na mapie (635)
rep("  const oh=o.oh&&eta!=null?ohStr(o.oh,eta*1000,eta>nowT()+60):'';if(oh)P.push(oh);",
    "  const oh=o.oh&&eta!=null?ohLine(o.oh,eta*1000,eta>nowT()+60):null;if(oh)P.push(oh.t);   // 660: ohLine")
rep('<span id="ver">wersja 659<','<span id="ver">wersja 660<')
open(dst,'w').write(s);print('zapisano',dst)
