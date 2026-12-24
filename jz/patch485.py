# Wersja 485: przyjazd na godzinę w czasie jazdy – ostrzeżenie głosem (i krótko na ekranie), gdy zaczniemy się spóźniać (korek, wolniejsza jazda):
# raz po przekroczeniu 3 min, potem co kolejne 10 min; spóźnienie znane już przy starcie (albo w odpowiedzi „chcę być na …”) nie jest ostrzeżeniem;
# godzina z „Przyjazd na godzinę” albo z polecenia „chcę być na 8:00” w czasie jazdy; inny cel albo koniec trasy – bez ostrzeżeń
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("function clearRoute(){window.planPend=false;","function clearRoute(){window.planPend=false;window.arrGoal=null;")
rep("function stopSim(){clearInterval(sim);sim=null}\n","""function stopSim(){clearInterval(sim);sim=null}
window.arrGoal=null;   /* Wersja 485: przyjazd na godzinę w czasie jazdy – {t: godzina (ms), lat, lon: cel, w: spóźnienie przy ostatnim ostrzeżeniu (min), null – jeszcze nie sprawdzone} */
function arrChk(){try{
  if(!route||!endPt||!(route.len>0)||window.planPend||window.preview||window.planMap||rerouting)return;
  let g=window.arrGoal;
  if(g&&dist(endPt.lat,endPt.lon,g.lat,g.lon)>1500)g=window.arrGoal=null;   // inny cel (parking obok celu – ten sam)
  if(!g){const v=($('arrBy')||{}).value,d=v?new Date(v):null;if(!d||!isFinite(d.getTime())||d.getTime()<=Date.now())return;
    g=window.arrGoal={t:d.getTime(),lat:endPt.lat,lon:endPt.lon,w:null}}
  const eta=Date.now()+routeRem(route)*1000,late=Math.round((eta-g.t)/60000);
  if(g.w==null){g.w=late>=3?late:0;return}   // pierwsze sprawdzenie: spóźnienie znane już przy starcie nie jest ostrzeżeniem
  if(late<=0){g.w=0;return}   // znów na czas – następne spóźnienie znów ostrzeżemy
  if(late>=3&&late>=(g.w?g.w+10:3)){g.w=late;
    const hm=x=>new Date(x).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}),mw=k=>k===1?'minutę':plN(k,'minutę','minuty','minut'),
      mt=k=>k<60?mw(k):(Math.floor(k/60)===1?'godzinę':plN(Math.floor(k/60),'godzinę','godziny','godzin'))+(k%60?' i '+mw(k%60):'');
    say('late'+late,'Uwaga: dojedziemy około '+hm(eta)+' – '+mt(late)+' po czasie.',[120,80,120],'Spóźnienie '+late+' min');   // klucz z minutami – kolejne ostrzeżenie nie ginie w 20 s
    try{evToast('⏰ Spóźnienie','Przyjazd ok. '+hm(eta)+' – '+late+' min po czasie (cel '+hm(g.t)+')',null,8000)}catch(e){}}
}catch(e){}}
setInterval(arrChk,15000);
""")
rep("""      const eta=new Date(n+routeRem(route)*1000),d=Math.round((at.getTime()-eta.getTime())/60000),mw=k=>k===1?'minutę':plN(k,'minutę','minuty','minut'),""",
    """      if(at.getTime()>=n-60000)window.arrGoal={t:at.getTime(),lat:endPt.lat,lon:endPt.lon,w:null};   // Wersja 485: ostrzeżenie, gdy zaczniemy się spóźniać
      const eta=new Date(n+routeRem(route)*1000),d=Math.round((at.getTime()-eta.getTime())/60000),mw=k=>k===1?'minutę':plN(k,'minutę','minuty','minut'),""")
rep('<span id="ver">wersja 484<','<span id="ver">wersja 485<')
open(dst,'w').write(s);print('zapisano',dst)
