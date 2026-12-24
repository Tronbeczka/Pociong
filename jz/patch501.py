# Wersja 501: głos – „czy zdążymy?”, „czy się spóźnimy?”, „ile mamy zapasu?”, „czy zdążę na czas?” (bez godziny w pytaniu; dotąd „Nie rozumiem”):
# w jeździe – według godziny celu (z „Przyjazd na godzinę” albo z „chcę być na …”), w planerze – według „Przyjazd na godzinę”;
# bez godziny celu – podpowiedź „Powiedz na przykład: chcę być na 8:00.”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  async function depV(h,mi,tm,at0,clr){","""  function goalV(){   /* Wersja 501: „czy zdążymy?” bez godziny – godzina celu z „Przyjazd na godzinę” albo z „chcę być na …” (w jeździe) */
    const hm=d=>d.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}),mw=k=>k===1?'minutę':plN(k,'minutę','minuty','minut'),
      fm=k=>k<60?mw(k):(Math.floor(k/60)===1?'godzinę':plN(Math.floor(k/60),'godzinę','godziny','godzin'))+(k%60?' i '+mw(k%60):''),
      none='Nie ma ustawionej godziny przyjazdu. Powiedz na przykład: chcę być na 8:00.';
    const av=($('arrBy')||{}).value,ad=av?new Date(av):null,arr=ad&&isFinite(ad.getTime())&&ad.getTime()>Date.now()?ad:null;
    if(route&&!window.planPend&&!window.planMap&&!window.preview){
      if(!endPt||!(route.len>0))return 'Jesteśmy już w drodze.';
      let g=window.arrGoal;if(g&&dist(endPt.lat,endPt.lon,g.lat,g.lon)>1500)g=null;
      const gt=g?g.t:arr?arr.getTime():null;if(gt==null)return none;
      const eta=new Date(Math.round((Date.now()+routeRem(route)*1000)/60000)*60000),d=Math.round((gt-eta.getTime())/60000),at=new Date(gt);
      if(d>1)return 'Zdążymy na '+hm(at)+' – na miejscu będziemy około '+hm(eta)+', '+fm(d)+' przed czasem.';
      if(d>=-1)return 'Będzie na styk – na miejscu będziemy około '+hm(eta)+'.';
      return 'Nie zdążymy na '+hm(at)+' – na miejscu będziemy około '+hm(eta)+', '+fm(-d)+' po czasie.'}
    if(!arr)return none;
    const ri=$('rinfo').textContent,dt=planRoute.dt instanceof Date?planRoute.dt:null;
    if(route&&dt&&/^Wyjedź (?!teraz)/.test(ri))return 'Zdążysz, jeśli wyjedziesz '+dayPfx(dt,1)+'o '+hm(dt)+' – na '+hm(arr)+' z pięciominutowym zapasem.';
    if(route&&/^Wyjedź teraz/.test(ri))return 'Zdążysz na '+hm(arr)+', jeśli wyjedziesz teraz.';
    if(route&&/^Nie zdążysz/.test(ri))return ri.split(' · ')[0].replace(' ok. ',' około ')+'.';
    return 'Najpierw wybierz cel – wtedy policzę, czy zdążysz na '+hm(arr)+'.'}
  async function depV(h,mi,tm,at0,clr){""")
rep("    }else if((m=t.match(/^(?:wyjazd|wyjeżdżam|wyjezdzam|wyjeżdżamy|wyjezdzamy|ruszam|ruszamy|wyruszam|wyruszamy|jadę|jade|jedziemy)(?:\\s+jutro)?\\s+o\\s+",
    """    }else if(/^(?:czy\\s+(?:zdążę|zdąże|zdaze|zdążymy|zdazymy|zdąrzymy|dojadę|dojade|dojedziemy|dotrę|dotre|dotrzemy)(?:\\s+na\\s+czas|\\s+tam|\\s+do\\s+celu|\\s+na\\s+miejsce)?|czy\\s+(?:się\\s+|sie\\s+)?(?:spóźnię|spoznie|spóźnimy|spoznimy)(?:\\s+się|\\s+sie)?|(?:ile|jaki)\\s+(?:mam|mamy)\\s+(?:zapasu|zapas)(?:\\s+czasu)?)$/.test(t)){reply(goalV())   // Wersja 501: bez godziny w pytaniu
    }else if((m=t.match(/^(?:wyjazd|wyjeżdżam|wyjezdzam|wyjeżdżamy|wyjezdzamy|ruszam|ruszamy|wyruszam|wyruszamy|jadę|jade|jedziemy)(?:\\s+jutro)?\\s+o\\s+""")
rep('<span id="ver">wersja 500<','<span id="ver">wersja 501<')
open(dst,'w').write(s);print('zapisano',dst)
