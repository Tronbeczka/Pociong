# Wersja 360: pamięć w długiej jeździe – sterta rosła o ok. 45 MB z każdym przejazdem tej samej trasy (26 km: 63 → 113 → 158 MB), bo stare dane
# mapy (cała okolica: geometria dróg i budynków, siatki, ścieżki) zostawały w pamięci przez dwie podręczne pamięci:
# • wyniki linii pasów ruchu (LL.res) – każdy wynik trzymał dane mapy, dla których go policzono (zamiast tego: numer danych i ich układ odniesienia);
#   wyniki dla dróg, które wypadły z pamięci pasów (daleko za nami), są teraz usuwane razem z nimi
# • znaki przejść dla pieszych (sg.zD) – każdy trzymał dane mapy z ostatniego dopasowania do jezdni (teraz numer danych)
# Do tego po zmianie mapy zwalniana jest siatka linii pasów starej mapy, a licznik obszarów w diagnostyce pamięta numer, nie dane
# Na telefonie rosnąca pamięć kończy się zamknięciem karty przez system albo spowolnieniem po kilku godzinach jazdy
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const LL={nearIds:new Set()","""let vecUidN=0;const duid=D=>D?(D.uid||(D.uid=++vecUidN)):0;   // Wersja 360: numer danych mapy – pamięci podręczne trzymają numer, a nie całe (duże) dane
const LL={nearIds:new Set()""")
rep("  return {id:w.id,D,lat0:D.lat,lon0:D.lon,full,L:out,A:AR,zk,near:LL.nearIds.has(w.id),B};",
    "  return {id:w.id,du:duid(D),F:llFrame(D),lat0:D.lat,lon0:D.lon,full,L:out,A:AR,zk,near:LL.nearIds.has(w.id),B};   // Wersja 360: bez odwołania do całych danych mapy")
rep("    LL.res.set(id,r||{id,none:1,D,full:false});done++;LL.n++;","    LL.res.set(id,r||{id,none:1,du:duid(D),full:false});done++;LL.n++;")
rep("const r=LL.res.get(w.id);if(r&&(r.D===D||r.full)&&","const r=LL.res.get(w.id);if(r&&(r.du===duid(D)||r.full)&&")
rep("    const B=r.B,q=llXY(llFrame(r.D),p[0],p[1]),j0=hint.get(w.id);","    const B=r.B,q=llXY(r.F,p[0],p[1]),j0=hint.get(w.id);")
rep("""  if(sg.zD===D)return sg.zr;
  sg.zD=D;sg.zr=null;""","""  if(sg.zD===duid(D))return sg.zr;
  sg.zD=duid(D);sg.zr=null;   // Wersja 360: numer danych mapy zamiast samych danych (znaki trzymały stare mapy w pamięci)""")
rep("""  if(!drop)return;
  lnGrid.clear();for(const w of LANEW.values())lnIdx(w);""","""  if(!drop)return;
  for(const id of [...LL.res.keys()])if(!LANEW.has(id)){LL.res.delete(id);LL.nearIds.delete(id)}   // Wersja 360: linie pasów dróg daleko za nami
  lnGrid.clear();for(const w of LANEW.values())lnIdx(w);""")
rep("setInterval(()=>{try{const D=vecData;if(!D||!D.ST||D===d3Acc.last)return;d3Acc.last=D;",
    "setInterval(()=>{try{const D=vecData;if(LL.ixD&&LL.ixD!==D&&!LL.Q.length){LL.ix=null;LL.ixD=null;LL.ixB=null}   /* Wersja 360: siatka linii pasów starej mapy */if(!D||!D.ST||duid(D)===d3Acc.last)return;d3Acc.last=duid(D);")
rep('<span id="ver">wersja 359<','<span id="ver">wersja 360<')
open(dst,'w').write(s);print('zapisano',dst)
