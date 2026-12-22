# Wersja 401: karty tras w planerze z główną drogą – „przez A4 · 25,9 km · przyjazd 18:35” (droga, którą trasa biegnie najdłużej:
# numer drogi, a bez numeru – nazwa ulicy; numery krajowe i wojewódzkie jako DK94 / DW455), jak w popularnych nawigacjach – łatwiej odróżnić
# trasy alternatywne; pokazywana, gdy obejmuje co najmniej jedną czwartą trasy (albo 3 km)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    const km=(r.distance/1000).toFixed(1).replace('.',',')+' km'+""","""    const km=(viaRoad(r)?'przez '+viaRoad(r)+' · ':'')+(r.distance/1000).toFixed(1).replace('.',',')+' km'+""")
rep("""function renderAlts(){""","""// Wersja 401: główna droga trasy – najdłuższy odcinek o tym samym numerze (albo nazwie, gdy bez numeru)
function viaRoad(r){
  if(!r)return '';if(r._vr!=null)return r._vr;
  const st=r.steps;if(!st||!st.length)return (r._vr='');
  const nr=x=>{x=String(x||'').split(';')[0].trim().replace(/\\s+/g,'');return /^\\d{1,2}$/.test(x)?'DK'+x:/^\\d{3}$/.test(x)?'DW'+x:x};
  const m=new Map();
  for(const q of st){const k=nr(q.ref)||String(q.name||'').trim();if(!k)continue;m.set(k,(m.get(k)||0)+(+q.dist||0))}
  let best='',bd=0;for(const [k,d] of m)if(d>bd){best=k;bd=d}
  return (r._vr=best&&bd>=Math.min(3000,(r.distance||0)*.25)?best:'');
}
function renderAlts(){""")
rep('<span id="ver">wersja 400<','<span id="ver">wersja 401<')
open(dst,'w').write(s);print('zapisano',dst)
