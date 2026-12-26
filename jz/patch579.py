# Wersja 579: GPS po powrocie do aplikacji – gdy przez 10 s od powrotu (ekran włączony, aplikacja znowu na wierzchu) nie przyjdzie żaden odczyt,
# śledzenie pozycji uruchamia się od nowa (niektóre przeglądarki po wstrzymaniu w tle nie wznawiają go same – auto stało w miejscu do ponownego
# otwarcia aplikacji). Gdy odczyt przychodzi normalnie – nic się nie zmienia. Ten sam sposób obsługi błędów i te same ustawienia co przy starcie GPS.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("var gpsAt=0,gpsVisAt=Date.now();   /* Wersja 575: chwila ostatniego przyjętego odczytu GPS i powrotu do aplikacji (zegar telefonu) */",
    "var gpsAt=0,gpsVisAt=Date.now(),gpsErrCb=null;   /* Wersja 575: chwila ostatniego przyjętego odczytu GPS i powrotu do aplikacji (zegar telefonu); 579: gpsErrCb – obsługa błędów GPS ze startu (do ponownego uruchomienia śledzenia) */")
rep("  watchId=navigator.geolocation.watchPosition(onPos,\n    e=>{",
    "  watchId=navigator.geolocation.watchPosition(onPos,\n    gpsErrCb=e=>{")
rep("var dr=null,drOn=false;\n",
    "var dr=null,drOn=false;\n"
    "/* Wersja 579: po powrocie do aplikacji bez odczytu przez 10 s – śledzenie pozycji od nowa */\n"
    "function gpsRewatch(){\n"
    "  if(watchId==null||!navigator.geolocation||!gpsErrCb)return false;\n"
    "  try{navigator.geolocation.clearWatch(watchId)}catch(e){}\n"
    "  gpsTo=0;watchId=navigator.geolocation.watchPosition(onPos,gpsErrCb,{enableHighAccuracy:true,maximumAge:1000,timeout:20000});\n"
    "  try{bbEv('gps','śledzenie pozycji od nowa – brak odczytu po powrocie do aplikacji')}catch(e){}\n"
    "  return true;\n"
    "}\n"
    "document.addEventListener('visibilitychange',()=>{\n"
    "  clearTimeout(gpsRewatch.t);if(document.hidden||watchId==null)return;\n"
    "  const t0=Date.now();gpsRewatch.t=setTimeout(()=>{\n"
    "    if(document.hidden||watchId==null||demo||sim||gpsAt>=t0)return;   // odczyt przyszedł – wszystko w porządku\n"
    "    if(navigator.webdriver&&!window.__gpsRewatchTest)return;   // testy podają pozycję ręcznie\n"
    "    gpsRewatch()},10000)});\n")
rep('<span id="ver">wersja 578<','<span id="ver">wersja 579<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
