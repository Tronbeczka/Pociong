# Wersja 410: kilka wyznaczeń trasy naraz (np. wybór celu i zaraz „Unikaj autostrad”, „Jedź” w trakcie liczenia, polecenie głosowe) – liczy
# się ostatnie: wcześniejsze kończą się jego wynikiem i nie nadpisują trasy, kart tras ani komunikatów starszym wynikiem, który przyszedł później
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""async function planRoute(){
  window.planPend=false;
  const info=t=>{$('rinfo').textContent=t};""","""// Wersja 410: liczy się ostatnie wyznaczenie trasy – starsze, gdy skończą się później, oddają wynik ostatniego (bez zmian na ekranie)
function planRoute(){window.planPend=false;const seq=planRoute.seq=(planRoute.seq||0)+1;const p=planRouteRun(seq);planRoute.cur=p;return p}
async function planRouteRun(seq){
  const info=t=>{$('rinfo').textContent=t},old=()=>seq!==planRoute.seq;""")
rep("""      info('Szukam: '+q.slice(0,40)+'…');let l=null,er=null;try{l=sugMerge(locSug(q),await geocode(q))}catch(e){er=e;l=locSug(q)}
""","""      info('Szukam: '+q.slice(0,40)+'…');let l=null,er=null;try{l=sugMerge(locSug(q),await geocode(q))}catch(e){er=e;l=locSug(q)}
      if(old())return planRoute.cur;
""")
rep("""    const a=F.from.pt||await gpsNow(), b=F.to.pt;
""","""    const a=F.from.pt||await gpsNow(), b=F.to.pt;
    if(old())return planRoute.cur;
""")
rep("""    let r;try{r=await fetchRoute(a,b,null,true)}finally{const dt=depTime;depTime=null;planRoute.dt=dt}
""","""    const dtL=depTime;let r;try{r=await fetchRoute(a,b,null,true)}finally{depTime=null;if(!old())planRoute.dt=dtL}
    if(old())return planRoute.cur;
""")
rep("""    if(!chosen&&opts.x===true&&r.alts&&r.alts.length>1){info('Porównuję trasy pod kątem przejazdów kolejowych…');try{const q=await pickFewerCrossings(r);r=q.r;pickNote=q.note}catch(e){}}
""","""    if(!chosen&&opts.x===true&&r.alts&&r.alts.length>1){info('Porównuję trasy pod kątem przejazdów kolejowych…');try{const q=await pickFewerCrossings(r);r=q.r;pickNote=q.note}catch(e){}
      if(old())return planRoute.cur}
""")
rep("""  }catch(e){info('Błąd: '+netErr(e));return false}
}
// podgląd trasy z wybranego startu""","""  }catch(e){if(old())return planRoute.cur;info('Błąd: '+netErr(e));return false}
}
// podgląd trasy z wybranego startu""")
rep('<span id="ver">wersja 409<','<span id="ver">wersja 410<')
open(dst,'w').write(s);print('zapisano',dst)
