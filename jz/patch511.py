# Wersja 511: kolor godziny przyjazdu (505) także z przystankiem po drodze („przystanek … · cel HH:MM”); jedna funkcja goalT() – godzina celu
# w czasie jazdy (z ostrzegania albo z „Przyjazd na godzinę”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
i=s.index("    {let gt=null;   /* Wersja 505:");j=s.index("    return}",i)
old=s[i:j]
new="""    {const gt=goalT();   /* Wersja 505: godzina celu w czasie jazdy – godzina przyjazdu zielona (zdążymy) albo czerwona (spóźnienie); 511: goalT() */
     if(gt!=null){sb.textContent=fmtD(rem)+' · przyjazd '+dayPfx(ea);sb.append(goalSpan(gt,ea,eta),route.jamD!=null?' · korek za '+fmtD(route.jamD):'')}}
"""
s=s[:i]+new+s[j:]
rep("""      m.textContent=fmtMin(mins);sb.textContent='przystanek '+ev+' · cel '+eta+(route.jamD!=null?' · korek za '+fmtD(route.jamD):'');return}""",
    """      m.textContent=fmtMin(mins);sb.textContent='przystanek '+ev+' · cel '+eta+(route.jamD!=null?' · korek za '+fmtD(route.jamD):'');
      {const gt=goalT();if(gt!=null){sb.textContent='przystanek '+ev+' · cel ';sb.append(goalSpan(gt,ea,eta),route.jamD!=null?' · korek za '+fmtD(route.jamD):'')}}   // Wersja 511: kolor także z przystankiem
      return}""")
rep("function barTrip(){try{barTrip0()}catch{}}","""function barTrip(){try{barTrip0()}catch{}}
function goalT(){   /* Wersja 511: godzina celu w czasie jazdy (ms) – z ostrzegania (ten sam cel) albo z „Przyjazd na godzinę”; null – brak */
  if(!route||window.planPend||window.planMap||window.preview||!endPt)return null;
  const g=window.arrGoal;if(g&&dist(endPt.lat,endPt.lon,g.lat,g.lon)<=1500)return g.t;
  const v=($('arrBy')||{}).value,d=v?new Date(v):null;return d&&isFinite(d.getTime())&&d.getTime()>Date.now()?d.getTime():null}
function goalSpan(gt,ea,txt){const e=document.createElement('span');e.className='eg '+(Math.round((gt-ea.getTime())/60000)>=-1?'ok':'late');e.textContent=txt;return e}   // 505/511: zielona – zdążymy (także na styk), czerwona – spóźnienie""")
rep('<span id="ver">wersja 510<','<span id="ver">wersja 511<')
open(dst,'w').write(s);print('zapisano',dst)
