# Wersja 424: obrót telefonu przy widoku całej trasy (trasa na mapie z planera, podgląd z wybranego startu, przegląd trasy w czasie jazdy,
# trasa za planerem) – widok dopasowany od nowa do nowego kształtu ekranu (dotąd zostawał stary i po obrocie część trasy wypadała poza ekran);
# nie wtedy, gdy mapę przesunięto albo przybliżono ręcznie. Trasa na mapie z planera: dotknięcie dolnego paska pokazuje całą trasę z trasami
# do wyboru (dotąd przełączało na auto, a drugie dotknięcie – na przegląd bez tras do wyboru, który po 16 s sam wracał do auta)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  if(!vec||!route||!route.pts||route.pts.length<3||window.browse||window.preview||demo)return;""","""  if(!vec||!route||!route.pts||route.pts.length<3||window.browse||window.preview||demo)return;
  if(window.planMap){fitFly(false);return}   /* Wersja 424: trasa na mapie z planera – cała trasa z trasami do wyboru, bez powrotu do auta */""")
rep("""$('ovBtn').onclick=routeOverview;""","""(()=>{   /* Wersja 424: obrót telefonu (zmiana wielkości okna) przy widoku całej trasy – dopasowanie od nowa; po ręcznym przesunięciu
     lub przybliżeniu mapy (przypięcie zdjęte) – bez zmian */
  let tm=0,w0=innerWidth,h0=innerHeight;
  addEventListener('resize',()=>{clearTimeout(tm);tm=setTimeout(()=>{const w=innerWidth,h=innerHeight;if(Math.abs(w-w0)<20&&Math.abs(h-h0)<20)return;w0=w;h0=h;
    try{if(!route||!vec||window.browse||demo||!freeCam||!(ovw||(panGlide&&panGlide.keep)))return;
      const full=!!(window.planMap||window.preview||$('pick').style.display!=='none');if(!fitFly(!full)&&!full&&ovw)ovAuto()}catch(e){}},350)});   // przegląd w jeździe: powrót do auta po 16 s jak zwykle
})();
$('ovBtn').onclick=routeOverview;""")
rep('<span id="ver">wersja 423<','<span id="ver">wersja 424<')
open(dst,'w').write(s);print('zapisano',dst)
