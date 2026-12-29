# Wersja 670: po dojechaniu do celu – „Na miejscu · Apteka X · teraz zamknięte – otwarcie jutro o 08:00” albo „· otwarte do 20:00”, gdy zamyka się w ciągu godziny
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  if(rem<40&&nearR){const nm=arrName(F.to&&F.to.el&&F.to.el.value),cmp=finishTrip();try{arriveSay()}catch(e){}arrivedAt=Date.now();arrivedSub=(nm||'Jesteśmy u celu')+cmp;setBanner('ok','Na miejscu',arrivedSub);clearRoute();",
    "  if(rem<40&&nearR){const nm=arrName(F.to&&F.to.el&&F.to.el.value),cmp=finishTrip();try{arriveSay()}catch(e){}arrivedAt=Date.now();arrivedSub=(nm||'Jesteśmy u celu')+cmp;setBanner('ok','Na miejscu',arrivedSub);try{ohArrived(endPt)}catch(e){}clearRoute();")
rep("// ---- Wersja 635: dotknięcie ikonki miejsca przy trasie na mapie ----",
r"""// ---- Wersja 670: po dojechaniu – stan celu teraz na pasku „Na miejscu” (zamknięte albo zamyka się w ciągu godziny) ----
function ohArrived(E){
  if(!E||(!E.oh&&!osmOk(E.osm)))return;const t0=arrivedAt,sub0=arrivedSub;
  ohFetch(E).then(s=>{
    if(!s||arrivedAt!==t0||arrivedSub!==sub0||route||Date.now()-t0>11000)return;
    const ms=nowT()*1000;let st=null;try{st=ohState(ohP(s),ms)}catch(e){}
    if(!st||st.all||(st.open&&(st.at==null||st.at-ms>3600e3)))return;   // otwarte dłużej niż godzinę – bez dopisku
    const t=ohTxt(st,ms);if(!t)return;
    arrivedSub=sub0+' · '+(st.open?t:'teraz '+t);setBanner('ok','Na miejscu',arrivedSub);
  }).catch(()=>{});
}
// ---- Wersja 635: dotknięcie ikonki miejsca przy trasie na mapie ----""")
rep('<span id="ver">wersja 669<','<span id="ver">wersja 670<')
open(dst,'w').write(s);print('zapisano',dst)
