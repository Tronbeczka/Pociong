# Wersja 429: widok całej trasy (trasa na mapie z planera, podgląd z wybranego startu, przegląd trasy w czasie jazdy) – przejazdy kolejowe
# na trasie widać na mapie także po oddaleniu (kropki: czerwone – z zaporami lub światłami, żółte – bez zapór); dotąd po oddaleniu mapy
# rysowany był tylko przejazd tuż przy aucie, więc w podglądzie nie było widać, gdzie na trasie są przejazdy
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  if(camP)for(const c of xAll.values()){
    if(Math.abs(c.lat-camP.lat)>.14||Math.abs(c.lon-camP.lon)>.22)continue;
    const dc=carP?dist(carP.lat,carP.lon,c.lat,c.lon):1e9;
    if(!xZoomOk()&&dc>300)continue;   // z daleka (mapa oddalona) przejazdów nie rysujemy – pojawiają się po przybliżeniu; najbliższe zawsze widać""","""  const rxI=xRouteIds();   // Wersja 429: przejazdy na trasie w widoku całej trasy
  if(camP)for(const c of xAll.values()){
    const onR=!!rxI&&rxI.has(c.id);
    if(!onR&&(Math.abs(c.lat-camP.lat)>.14||Math.abs(c.lon-camP.lon)>.22))continue;
    const dc=carP?dist(carP.lat,carP.lon,c.lat,c.lon):1e9;
    if(!xZoomOk()&&dc>300&&!onR)continue;   // z daleka (mapa oddalona) przejazdów nie rysujemy – pojawiają się po przybliżeniu; najbliższe zawsze widać""")
rep("""function drawXDot(o,big){""","""function xRouteIds(){   /* Wersja 429: przejazdy na trasie w widoku całej trasy (trasa na mapie z planera, podgląd z wybranego startu, przegląd trasy) –
     rysowane także po oddaleniu mapy; zbiór liczony raz na trasę */
  const R=route;if(!R||!R.xs||!R.xs.length||!(window.planMap||window.preview||(ovw&&freeCam)))return null;
  if(!R._xi||R._xiA!==R.xs||R._xiN!==R.xs.length){R._xi=new Set(R.xs.map(c=>c.id));R._xiA=R.xs;R._xiN=R.xs.length}return R._xi}
function drawXDot(o,big){""")
rep('<span id="ver">wersja 428<','<span id="ver">wersja 429<')
open(dst,'w').write(s);print('zapisano',dst)
