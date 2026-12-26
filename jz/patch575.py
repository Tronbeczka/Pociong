# Wersja 575: utrata sygnału GPS w czasie jazdy po trasie – stały napis u góry ekranu („brak sygnału GPS – pozycja szacowana”, a po zakończeniu
# szacowania „brak sygnału GPS od 2 min”) jako ostrzeżenie, z wyjaśnieniem po dotknięciu. Dotąd o utracie sygnału mówił tylko komunikat na 5 s
# na początku szacowania pozycji, a po ok. 100 s auto stawało bez żadnej informacji. Napis pojawia się po 15 s bez odczytu, tylko gdy auto
# jechało (na postoju telefon może nie podawać nowych odczytów) i tylko przy widocznej aplikacji (po powrocie do aplikacji – 15 s na pierwszy odczyt).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("function onPos(g){if(window.gpsErr)",
    "var gpsAt=0,gpsVisAt=Date.now();   /* Wersja 575: chwila ostatniego przyjętego odczytu GPS i powrotu do aplikacji (zegar telefonu) */\n"
    "function onPos(g){if(window.gpsErr)")
rep("gpsOk={lat:c.latitude,lon:c.longitude,t,h:heading,speed,acc};",
    "gpsOk={lat:c.latitude,lon:c.longitude,t,h:heading,speed,acc};gpsAt=Date.now();")
rep("var dr=null,drOn=false;",
    "var dr=null,drOn=false;\n"
    "/* Wersja 575: napis u góry przy utracie sygnału GPS w czasie jazdy po trasie */\n"
    "document.addEventListener('visibilitychange',()=>{if(!document.hidden)gpsVisAt=Date.now()});\n"
    "function gpsLostTxt(){\n"
    "  if(navigator.webdriver&&!window.__gpsLostTest)return '';   // testy podają pozycję ręcznie – przerwa między odczytami nie oznacza utraty sygnału\n"
    "  if(watchId==null||demo||sim||window.preview||!route||!nav||!gpsOk||!(gpsOk.speed>=3)||!gpsAt)return '';   // tylko w jeździe po trasie i gdy auto jechało\n"
    "  const now=Date.now();if(now-Math.max(gpsAt,gpsVisAt)<15000)return '';\n"
    "  const s=(now-gpsAt)/1000;\n"
    "  return drOn?'brak sygnału GPS – pozycja szacowana':'brak sygnału GPS od '+(s<90?Math.round(s)+' s':Math.round(s/60)+' min');\n"
    "}")
rep("  const offP=off&&!demo&&!/brak internetu/.test(dq);",
    "  const offP=off&&!demo&&!/brak internetu/.test(dq);\n"
    "  let gl='';try{gl=gpsLostTxt()}catch(e){}   /* Wersja 575 */")
rep("  $('info').classList.toggle('warn',(!!dq&&!soft)||!!vh||offP);",
    "  $('info').classList.toggle('warn',(!!dq&&!soft)||!!vh||offP||!!gl);")
rep("  const parts=[offP?'brak internetu':'',dq,",
    "  const parts=[gl,offP?'brak internetu':'',dq,")
rep("  if(/(^| · )brak internetu( · |$)/.test(tx))L.push(",
    "  if(/sygnału GPS/.test(tx))L.push('Telefon od kilkunastu sekund nie podaje pozycji z GPS – na przykład w tunelu, pod wiaduktem, na parkingu podziemnym albo gdy lokalizacja została wyłączona. Przez ok. półtorej minuty aplikacja szacuje pozycję na trasie z ostatniej prędkości, a potem czeka na sygnał. W tym czasie ostrzeżenia mogą się spóźniać albo nie pojawić.');   /* Wersja 575 */\n"
    "  if(/(^| · )brak internetu( · |$)/.test(tx))L.push(")
rep('<span id="ver">wersja 574<','<span id="ver">wersja 575<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
