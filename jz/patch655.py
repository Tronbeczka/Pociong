# Wersja 655: święto, a godziny z OpenStreetMap nie mówią nic o świętach (bez PH) – zamiast pustki szara pigułka „Dziś święto – w inne piątki 08:00–20:00”
# (dotknięcie – cały tydzień) i w planerze „Cel: przyjazd w święto – w inne piątki 08:00–20:00”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("/* ===== END Wersja 654 ===== */\n",
    "/* ===== END Wersja 654 ===== */\n"
    "/* ===== Wersja 655: święto bez godzin na święta – szara pigułka i szary napis w planerze ===== */\n"
    "#brwOh.unk{background:#eef1f5;color:#3c4656}\n"
    "body.night #brwOh.unk{background:#2b303a;color:#d5dbe5}\n"
    "#pick #ohinfo.unk{color:var(--u-ink2)}\n"
    "/* ===== END Wersja 655 ===== */\n")
rep("function ohWeekEl(W){",
r"""const OH_DAYP=['niedziele','poniedziałki','wtorki','środy','czwartki','piątki','soboty'];
function ohHolTxt(s,ms){   // Wersja 655: w chwili ms święto, a w godzinach z OSM nie ma reguły na święta (PH) – „w inne piątki 08:00–20:00” (zwykłe godziny tego dnia tygodnia); '' – nie dotyczy
  const P=ohP(s);if(!P||P.all||P.ph)return '';
  const d=new Date(ms),x=ohDay(P,d.getFullYear(),d.getMonth(),d.getDate());
  if(x.ru||!plHol(d.getFullYear()).has((d.getMonth()+1)*100+d.getDate()))return '';
  const W=ohWeek(s,ms),r=W&&W.L&&W.L[0];return r?'w inne '+OH_DAYP[d.getDay()]+' '+r.h.join(', '):'';
}
function ohWeekEl(W){""")
rep("      const t=ohTxt(st,ms);if(!t){e.style.display='none';return}\n      const T=t[0].toUpperCase()+t.slice(1),c=st.open?'on':'off';",
    "      let t=ohTxt(st,ms),c=st&&st.open?'on':'off';\n"
    "      if(!t){const hz=ohHolTxt(s,ms);if(hz){t='dziś święto – '+hz;c='unk'}}   // Wersja 655: święto bez reguły PH\n"
    "      if(!t){e.style.display='none';return}\n"
    "      const T=t[0].toUpperCase()+t.slice(1);")
rep("    let t=ohTxt(st,arr,1);if(!t)return;\n    if(!st.open&&s0&&s0.open&&!s0.all&&s0.at!=null&&s0.at<=arr)",
    "    let t=ohTxt(st,arr,1),hu=false;\n"
    "    if(!t){const hz=ohHolTxt(s,arr);if(hz){t='przyjazd w święto – '+hz;hu=true}}   // Wersja 655: święto bez reguły PH\n"
    "    if(!t)return;\n"
    "    if(!hu&&!st.open&&s0&&s0.open&&!s0.all&&s0.at!=null&&s0.at<=arr)")
rep("    el.className=st.open?'on':'off';el.innerHTML=icoSvg('clock');",
    "    el.className=hu?'unk':st.open?'on':'off';el.innerHTML=icoSvg('clock');")
rep('<span id="ver">wersja 654<','<span id="ver">wersja 655<')
open(dst,'w').write(s);print('zapisano',dst)
