# Wersja 638: komunikat „Cel może być zamknięty, gdy dojedziemy” – raz na cel (przez 30 min), a nie raz na trasę: po zmianie trasy
# (zjazd z trasy, objazd korka) nie powtarza się
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  const R=route,E=endPt;if(!R||!E||!nav||window.preview||window.browse||window.planPend||R.ohSaid||(!E.oh&&!E.osm))return;""",
    """  const R=route,E=endPt;if(!R||!E||!nav||window.preview||window.browse||window.planPend||R.ohSaid||(!E.oh&&!E.osm))return;
  const key=(+E.lat).toFixed(5)+','+(+E.lon).toFixed(5),ok=()=>!(ohArrive.k===key&&Date.now()-ohArrive.t<18e5);if(!ok())return;   // 638: raz na cel (30 min) – także po zmianie trasy""")
rep("""    if(!x||route!==R||endPt!==E||R.ohSaid||R.len-(R.along||0)<300)return;""","""    if(!x||route!==R||endPt!==E||R.ohSaid||!ok()||R.len-(R.along||0)<300)return;""")
rep("""    R.ohSaid=1;""","""    R.ohSaid=1;ohArrive.k=key;ohArrive.t=Date.now();""")
rep('<span id="ver">wersja 637<','<span id="ver">wersja 638<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
