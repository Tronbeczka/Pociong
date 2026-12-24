# Wersja 498: „ile do celu” w czasie jazdy z godziną celu („Przyjazd na godzinę” albo „chcę być na 8:00”) – także zapas albo spóźnienie:
# „Przyjazd o 07:52 – 8 minut przed czasem.”, „… – 6 minut po czasie.”, „… – na styk.”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  return 'Do celu '+zw+' '+km+', około '+tt+'. Przyjazd '+dayPfx(ea,1)+'o '+ea.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})+'.';",
    """  let gs='';{const g=window.arrGoal;   /* Wersja 498: godzina celu w czasie jazdy – zapas albo spóźnienie (jak „czy zdążymy”) */
    if(g&&!window.planPend&&!window.preview&&!window.planMap&&dist(endPt.lat,endPt.lon,g.lat,g.lon)<=1500){const d=Math.round((g.t-ea.getTime())/60000),mw=k=>k===1?'minutę':plN(k,'minutę','minuty','minut'),
      fm=k=>k<60?mw(k):(Math.floor(k/60)===1?'godzinę':plN(Math.floor(k/60),'godzinę','godziny','godzin'))+(k%60?' i '+mw(k%60):'');gs=d>1?' – '+fm(d)+' przed czasem':d<-1?' – '+fm(-d)+' po czasie':' – na styk'}}
  return 'Do celu '+zw+' '+km+', około '+tt+'. Przyjazd '+dayPfx(ea,1)+'o '+ea.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})+gs+'.';""")
rep('<span id="ver">wersja 497<','<span id="ver">wersja 498<')
open(dst,'w').write(s);print('zapisano',dst)
