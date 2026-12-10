# Wersja 240: górny baner w czasie nawigacji – gdy po manewrze nie ma kolejnego („Potem: …”), np. na ostatnim odcinku do celu, pod wskazówką
# pokazywał się sam dopisek stanu przejazdów bez tytułu: „Cel podróży / W najbliższych 1,2 km wg danych, które mamy” (niepełne zdanie)
# albo „Cel podróży / za 800 m” (wyglądało jak odległość do celu, a dotyczyło przejazdu kolejowego).
# Teraz pełne zdanie: „Brak przejazdów kolejowych w najbliższych 1,2 km” / „Przejazd kolejowy za 800 m”; odległość do dalekiego przejazdu
# także w km („za 1,5 km” zamiast „za 1500 m”).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function setBanner(level,big,sub){bannerLv=level;""","""function setBanner(level,big,sub,navSub){bannerLv=level;""")
rep("""  if(level==='ok'&&nav){$('bicon').innerHTML=nav.icon;$('big').textContent=nav.txt;$('sub').textContent=nav.then||sub;$('dist').textContent=nav.dist}""",
"""  if(level==='ok'&&nav){$('bicon').innerHTML=nav.icon;$('big').textContent=nav.txt;$('sub').textContent=nav.then||(navSub!=null?nbsp(navSub):sub);$('dist').textContent=nav.dist}   // Wersja 240: navSub – pełne zdanie o przejazdach pod wskazówką (bez tytułu stanu sam dopisek był niezrozumiały)""")
rep("""else setBanner('ok','0 przejazdów kolejowych',wide?'W najbliższych '+fmtKm(Math.max(warnDist,1200))+' wg danych, które mamy':'W pobliżu wg danych, które mamy');""",
"""else setBanner('ok','0 przejazdów kolejowych',wide?'W najbliższych '+fmtKm(Math.max(warnDist,1200))+' wg danych, które mamy':'W pobliżu wg danych, które mamy',wide?'Brak przejazdów kolejowych w najbliższych '+fmtKm(Math.max(warnDist,1200)):'Brak przejazdów kolejowych w pobliżu');""")
rep("""}else{xNearId=null;setBanner('ok','Przejazd w oddali',`za ${n} m`)}""","""}else{xNearId=null;setBanner('ok','Przejazd w oddali','za '+fmtKm(n),'Przejazd kolejowy za '+fmtKm(n))}""")
rep('<span id="ver">wersja 239<','<span id="ver">wersja 240<')
open(dst,'w').write(s);print('zapisano',dst)
