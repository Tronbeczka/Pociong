# Wersja 482: głos w czasie jazdy – „chcę być na 8:00”: czy zdążymy i z jakim zapasem (dotąd „Jesteśmy już w drodze.”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    if(route&&!window.planPend&&!window.planMap&&!window.preview)return 'Jesteśmy już w drodze.';
    if(!F.to.pt""","""    if(route&&!window.planPend&&!window.planMap&&!window.preview){   /* Wersja 482: w czasie jazdy – czy zdążymy na tę godzinę (przyjazd jak w „ile do celu”) */
      if(!endPt||!(route.len>0))return 'Jesteśmy już w drodze.';
      const n=Date.now(),hm=d=>d.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}),at=new Date(n);at.setHours(h,mi,0,0);
      if(at.getTime()-n>18*3600e3)at.setDate(at.getDate()-1);else if(n-at.getTime()>6*3600e3)at.setDate(at.getDate()+1);   // o 0:10 „na 23:40” – wczoraj (już po czasie); o 23:00 „na 1:00” – jutro
      const eta=new Date(n+routeRem(route)*1000),d=Math.round((at.getTime()-eta.getTime())/60000),mw=k=>k===1?'minutę':plN(k,'minutę','minuty','minut'),
        fm=k=>k<60?mw(k):(Math.floor(k/60)===1?'godzinę':plN(Math.floor(k/60),'godzinę','godziny','godzin'))+(k%60?' i '+mw(k%60):'');
      if(at.getTime()<n-60000)return 'Jest już po '+hm(at)+'. Na miejscu będziemy około '+hm(eta)+'.';
      if(d>1)return 'Zdążymy – na miejscu będziemy około '+hm(eta)+', '+fm(d)+' przed czasem.';
      if(d>=-1)return 'Będzie na styk – na miejscu będziemy około '+hm(eta)+'.';
      return 'Nie zdążymy – na miejscu będziemy około '+hm(eta)+', '+fm(-d)+' po czasie.'}
    if(!F.to.pt""")
rep('<span id="ver">wersja 481<','<span id="ver">wersja 482<')
open(dst,'w').write(s);print('zapisano',dst)
