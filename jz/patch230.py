# Wersja 230: mniej połączeń z zewnątrz – Overpass po kolei (nie do trzech serwerów naraz), bez kafelków rzeźby terenu pod zdjęciami lotniczymi
import sys,re
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
a=s.index("// zapytanie idzie równolegle do trzech serwerów, wygrywa najszybszy\nfunction fetchOverpass(q,ms,tag){")
b=s.index("// ---- Szybka ścieżka: kafelki wektorowe MVT z CDN (OpenFreeMap, dane OpenMapTiles/OSM) ----")
s=s[:a]+open('/tmp/v230/ovp.js').read()+s[b:]
rep("""  if(terrK==='off'||window.ecoOn||lite||!vec||!vecData||demSt.busy||Date.now()<demSt.next)return;   // tryb oszczędny i uproszczona mapa: bez rzeźby""",
"""  if(terrK==='off'||window.ecoOn||lite||!vec||!vecData||demSt.busy||Date.now()<demSt.next)return;   // tryb oszczędny i uproszczona mapa: bez rzeźby
  if(ortoOn&&ortoFull)return;   // Wersja 230: pod zdjęciami lotniczymi rzeźby nie widać – kafelków wysokości do niej nie pobieramy (profil trasy i strome zjazdy – osobno)""")
# (tło z grubszych kafelków zostaje także pod zdjęciami: z niego są nazwy miejscowości przy oddaleniu – drawPlaces)
rep("r.h+' – '+(r.s==null?'czeka na odpowiedź':r.s+' ('+sec(r.ms)+')')","r.h+' – '+(r.s==null?(r.on===0?'zapasowy (pytany, gdy poprzedni zawiedzie)':'czeka na odpowiedź'):r.s+' ('+sec(r.ms)+')')")   # Wersja 230: serwer jeszcze niepytany
rep('<span id="ver">wersja 229<','<span id="ver">wersja 230<')
open(dst,'w').write(s);print('zapisano',dst)
