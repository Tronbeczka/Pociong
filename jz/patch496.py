# Wersja 496: głos „kiedy najlepiej wyjechać” / „o której wyjechać” przy ustawionym „Przyjazd na godzinę” – najpierw godzina wyjazdu z planera
# („Wyjedź o 07:34, żeby być na 08:00.”, „Wyjedź teraz…”, „Nie zdążysz…”), potem prognoza pociągów „wtedy”; bez „możesz jechać od razu”
# i bez „wyjazd za ok. X min je omija” (później – spóźnienie)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
i=s.index("  function xDepV(){   /* Wersja 466:");j=s.index("  function xWaitV(full){")
old=s[i:j]
new="""  function xDepV(){   /* Wersja 466: kiedy wyjechać – prognoza trasy w planerze (ta sama co zdanie nad listą przejazdów); 496: z „Przyjazd na godzinę” najpierw godzina wyjazdu */
    const R=route;if(!R||(!window.planPend&&!window.planMap&&!window.preview))return R?'Jesteśmy już w drodze.':'Najpierw wybierz cel – wtedy powiem, kiedy najlepiej wyjechać.';   // podgląd trasy z wybranego startu – też plan
    const hm=d=>d.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}),dt=planRoute.dt instanceof Date?planRoute.dt:null;
    let pre='';{const av=($('arrBy')||{}).value,at=av?new Date(av):null,ri=$('rinfo').textContent;   // Wersja 496: jak zdanie w planerze
      if(at&&isFinite(at.getTime())&&at.getTime()>Date.now()){
        if(dt&&/^Wyjedź (?!teraz)/.test(ri))pre='Wyjedź '+dayPfx(dt,1)+'o '+hm(dt)+', żeby być na '+hm(at)+'. ';
        else if(/^Wyjedź teraz/.test(ri))pre='Wyjedź teraz, żeby być na '+hm(at)+'. ';
        else if(/^Nie zdążysz/.test(ri))pre=ri.split(' · ')[0].replace(' ok. ',' około ')+'. '}}
    if(!Array.isArray(R.xs))return pre+'Sprawdzam jeszcze przejazdy na trasie.';
    if(!R.xs.length)return pre?pre+'Na trasie nie ma przejazdów kolejowych.':'Na trasie nie ma przejazdów kolejowych – możesz jechać od razu.';
    if(!gtfs)return pre+'Rozkład jazdy jest niedostępny – nie wiem, kiedy pociągi przejadą przez przejazdy na trasie.';
    const o=dt?(pre?'Według rozkładu wtedy ':'Przy wyjeździe o '+hm(dt)+' '):'Według rozkładu ';
    if(dt&&dt.getTime()>Date.now()+2*3600e3)return pre+'Prognoza pociągów sięga tylko dwóch godzin naprzód – zapytaj bliżej wyjazdu.';   // jak routeForecast
    if(!R.fcHit)return pre+'Sprawdzam jeszcze rozkład pociągów.';
    const k=R.fcHit.size;
    if(!k)return pre+(dt?o+'na przejazdach nie powinno być pociągów pasażerskich.':'Według rozkładu teraz na przejazdach na trasie nie powinno być pociągów pasażerskich.')+(R.fcCut?' Prognoza obejmuje '+(R.fcCut===1?'najbliższy przejazd':plN(R.fcCut,'najbliższy przejazd','najbliższe przejazdy','najbliższych przejazdów'))+' na trasie.':'');   /* Wersja 480 */
    return pre+o+'możliwy pociąg przy '+(k===1?'jednym przejeździe':(['','','dwóch','trzech','czterech','pięciu','sześciu','siedmiu','ośmiu','dziewięciu','dziesięciu'][k]||k)+' przejazdach')+'.'+(!dt&&!pre&&R.fcShift?' Wyjazd za około '+Math.round(R.fcShift/60)+' minut je omija.':'')+(dt&&R.fcShiftAt?' Wyjazd o '+hm(new Date(R.fcShiftAt*1000))+' je omija.':'')}   // 481; 496: przy przyjeździe na godzinę bez „później”
"""
s=s[:i]+new+s[j:]
rep('<span id="ver">wersja 495<','<span id="ver">wersja 496<')
open(dst,'w').write(s);print('zapisano',dst)
