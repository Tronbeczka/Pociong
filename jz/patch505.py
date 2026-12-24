# Wersja 505: dolny pasek w czasie jazdy z godziną celu („Przyjazd na godzinę” albo „chcę być na …”) – godzina przyjazdu zielona, gdy zdążymy
# (także na styk), czerwona przy spóźnieniu (od 2 min); bez godziny celu – jak dotąd; tekst bez zmian (kolor to tylko dodatkowa wskazówka)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("    m.textContent=fmtMin(mins);sb.textContent=fmtD(rem)+' · przyjazd '+dayPfx(ea)+eta+(route.jamD!=null?' · korek za '+fmtD(route.jamD):'');return}",
    """    m.textContent=fmtMin(mins);sb.textContent=fmtD(rem)+' · przyjazd '+dayPfx(ea)+eta+(route.jamD!=null?' · korek za '+fmtD(route.jamD):'');
    {let gt=null;   /* Wersja 505: godzina celu w czasie jazdy – godzina przyjazdu zielona (zdążymy) albo czerwona (spóźnienie) */
     if(!window.planPend&&!window.planMap&&endPt){const g=window.arrGoal;if(g&&dist(endPt.lat,endPt.lon,g.lat,g.lon)<=1500)gt=g.t;
       else{const v=($('arrBy')||{}).value,d=v?new Date(v):null;if(d&&isFinite(d.getTime())&&d.getTime()>Date.now())gt=d.getTime()}}
     if(gt!=null){const k=Math.round((gt-ea.getTime())/60000)>=-1?'ok':'late',e=document.createElement('span');e.className='eg '+k;e.textContent=eta;
       sb.textContent=fmtD(rem)+' · przyjazd '+dayPfx(ea);sb.append(e,route.jamD!=null?' · korek za '+fmtD(route.jamD):'')}}
    return}""")
rep("/* ===== END Wersja 504 ===== */\n","""/* ===== END Wersja 504 ===== */
/* ===== Wersja 505 ===== */
#bsub .eg{font-weight:700}
#bsub .eg.ok{color:#137333}
#bsub .eg.late{color:#c5221f}
body.night #bsub .eg.ok{color:#81c995}
body.night #bsub .eg.late{color:#f28b82}
/* ===== END Wersja 505 ===== */
""")
rep('<span id="ver">wersja 504<','<span id="ver">wersja 505<')
open(dst,'w').write(s);print('zapisano',dst)
