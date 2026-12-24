# Wersja 512: „Przed nami” – przy celu podróży z godziną celu także zapas albo spóźnienie: „przyjazd ok. 07:52 · 8 min zapasu”,
# „… · 6 min po czasie”, „… · na styk” (przystanki po drodze – bez zmian)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("      if(it.st.type==='arrive'){const sm=document.createElement('small');T.append(sm);ar={S:sm};slArrUpd(ar,it.al)}   // Wersja 290: godzina przyjazdu",
    "      if(it.st.type==='arrive'){const sm=document.createElement('small');T.append(sm);ar={S:sm,dest:!via};slArrUpd(ar,it.al)}   // Wersja 290: godzina przyjazdu; 512: dest – cel podróży")
rep("  a.S.textContent='przyjazd ok. '+hmR(Date.now()+Math.max(0,routeT(route,xal)-routeT(route,al))*1000);   // Wersja 510: jak dolny pasek (zaokrąglona do minuty)",
    """  const am=Math.round((Date.now()+Math.max(0,routeT(route,xal)-routeT(route,al))*1000)/60000)*60000;
  let gs='';if(a.dest){const gt=goalT();if(gt!=null){const d=Math.round((gt-am)/60000);gs=d>1?' · '+fmtMin(d)+' zapasu':d<-1?' · '+fmtMin(-d)+' po czasie':' · na styk'}}   // Wersja 512: godzina celu
  a.S.textContent='przyjazd ok. '+hmR(am)+gs;   // Wersja 510: jak dolny pasek (zaokrąglona do minuty)""")
rep('<span id="ver">wersja 511<','<span id="ver">wersja 512<')
open(dst,'w').write(s);print('zapisano',dst)
