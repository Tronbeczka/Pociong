# Wersja 517: godzina z „Przyjazd na godzinę” w czasie jazdy – tylko gdy pasuje do tej jazdy (najwyżej 3 h po przewidywanym przyjeździe):
# zostawiona w planerze godzina na jutro 8:00 nie daje już „15 godzin i 49 minut przed czasem” w „czy zdążymy”, zielonej godziny na pasku
# ani „15 h 49 min zapasu” w „Przed nami”; godzina podana głosem w jeździe („chcę być na …”) – zawsze
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  const v=($('arrBy')||{}).value,d=v?new Date(v):null;return d&&isFinite(d.getTime())&&d.getTime()>Date.now()?d.getTime():null}""",
    """  return arrByT()}
function arrByT(){   /* Wersja 517: „Przyjazd na godzinę” w czasie jazdy – tylko gdy pasuje do tej jazdy (najwyżej 3 h po przewidywanym przyjeździe); null – brak */
  const v=($('arrBy')||{}).value,d=v?new Date(v):null;if(!d||!isFinite(d.getTime())||d.getTime()<=Date.now())return null;
  try{if(route&&route.len>0&&d.getTime()-(Date.now()+routeRem(route)*1000)>3*3600e3)return null}catch(e){}
  return d.getTime()}""")
rep("""  if(!g){const v=($('arrBy')||{}).value,d=v?new Date(v):null;if(!d||!isFinite(d.getTime())||d.getTime()<=Date.now())return;
    g=window.arrGoal={t:d.getTime(),lat:endPt.lat,lon:endPt.lon,w:null}}""",
    """  if(!g){const at=arrByT();if(at==null)return;   // 517: tylko godzina pasująca do tej jazdy
    g=window.arrGoal={t:at,lat:endPt.lat,lon:endPt.lon,w:null}}""")
rep("      const gt=g?g.t:arr?arr.getTime():null;if(gt==null)return none;",
    "      const gt=g?g.t:arrByT();if(gt==null)return none;   // 517")
rep("    else{const v=($('arrBy')||{}).value,d=v?new Date(v):null;if(d&&isFinite(d.getTime())&&d.getTime()>Date.now())goal={t:d.getTime(),lat:endPt.lat,lon:endPt.lon}}}catch(e){}",
    "    else{const at=arrByT();if(at!=null)goal={t:at,lat:endPt.lat,lon:endPt.lon}}}catch(e){}   // 517")
rep('<span id="ver">wersja 516<','<span id="ver">wersja 517<')
open(dst,'w').write(s);print('zapisano',dst)
