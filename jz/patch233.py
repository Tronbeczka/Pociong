# Wersja 233: auta dopracowane graficznie – widok z tyłu (ikona) i z góry: cieniowanie, szyby z odbiciem, miękki cień, światła z kloszem; ten sam rozmiar i kształt
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
# 1) generator widoku z tyłu (genCar) i wygładzanie aut rysowanych osobno (carPolish)
a=s.index("// ---- Nowe modele (odblokowywane osiągnięciami) ----\nfunction genCar(o){")
b=s.index("Object.assign(CARS,{",a)
s=s[:a]+open('/tmp/v232/rear.js').read()+s[b:]
# 2) parametry modeli: lampy pionowe (van, terenówka, dostawczak), wydech
for n,add in [("n:'Miejski',svg:genCar({","ex:1,"),("n:'Kombi',svg:genCar({","ex:1,"),("n:'Van',svg:genCar({","lt:'tall',"),("n:'Terenówka',svg:genCar({","lt:'tall',ex:1,"),
              ("n:'Maluszek',svg:genCar({","ex:1,"),("n:'Coupe',svg:genCar({","ex:2,"),("n:'Kabriolet',svg:genCar({","ex:2,"),("n:'Nocny Jeździec',svg:genCar({","ex:2,"),
              ("n:'Limuzyna',svg:genCar({","ex:2,"),("n:'Pomocnik',svg:genCar({","ex:1,"),("n:'Dostawczak',svg:genCar({","lt:'tall',"),("n:'Złoty Rydwan',svg:genCar({","ex:2,"),
              ("n:'Staruszek',svg:genCar({","ex:1,")]:
    rep(n,n+add)
# 3) modele podstawowe w nowym rysunku (te same wymiary i kolory co dotąd); rysowane osobno – miękki cień i cieniowanie
a="""});
// ---- Osiągnięcia ----"""
rep(a,"""});
// Wersja 233: modele podstawowe w nowym rysunku (wymiary jak w dotychczasowych ikonach); ciężarówka, autobus, kamper, motocykl i strzałka – dotychczasowe z cieniowaniem
CARS.sedan.svg=genCar({bw:34,by:34,rw:23,rt:15,sl:6,ww:15,wy:52,ex:1,c1:'#2b6cb0',c2:'#3d82cc'});
CARS.suv.svg=genCar({bw:37,by:28,rw:30,rt:8,sl:4,ww:18,wy:48,lt:'tall',ex:1,c1:'#2f6f4f',c2:'#3d8b64'});
CARS.silver.svg=genCar({bw:37,by:30,rw:29,rt:11,sl:4,ww:17,wy:50,c1:'#b4bac4',c2:'#d6dbe2',x:'<rect x="23" y="8" width="54" height="2.4" rx="1.2" fill="#8d95a1"/><rect x="23" y="8" width="54" height="1" rx=".5" fill="#fff" opacity=".35"/>'});
CARS.sport.svg=genCar({bw:38,by:42,rw:20,rt:26,sl:7,ww:17,wy:54,ex:2,c1:'#d62828',c2:'#e04a4a',x:'<rect x="22" y="37.6" width="56" height="4" rx="2" fill="#d62828"/><rect x="22" y="37.6" width="56" height="4" rx="2" fill="#000" opacity=".38"/><rect x="23" y="37.8" width="54" height=".9" rx=".45" fill="#fff" opacity=".3"/>'});
CARS.taxi.svg=genCar({bw:34,by:34,rw:23,rt:15,sl:6,ww:15,wy:52,ex:1,c1:'#f2c200',c2:'#ffd740',x:'<rect x="39" y="5.5" width="22" height="8" rx="2" fill="#fff" stroke="#222" stroke-width="1"/><text x="50" y="12.1" font-size="6" font-weight="700" text-anchor="middle" fill="#222" font-family="Arial">TAXI</text>'});
CARS.pickup.svg=genCar({bw:40,by:30,rw:28,rt:8,sl:6,ww:18,wy:52,lt:'tall',ex:1,c1:'#8a3a24',c2:'#a64b31',x:'<rect x="17" y="33" width="66" height="13" rx="3" fill="#000" opacity=".2"/><rect x="17" y="33" width="66" height=".9" rx=".45" fill="#fff" opacity=".22"/><rect x="44" y="35" width="12" height="2.2" rx="1.1" fill="#000" opacity=".45"/>'});
CARS.truck.svg=carPolish(CARS.truck.svg,'#e8ebef');CARS.bus.svg=carPolish(CARS.bus.svg,'#1d8a5a');CARS.camper.svg=carPolish(CARS.camper.svg,'#e8ebef');
CARS.moto.svg=carPolish(CARS.moto.svg,null);CARS.arrow.svg=carPolish(CARS.arrow.svg,'#4285f4');
// ---- Osiągnięcia ----""")
# 4) carSvg: każda ikona z własnymi id gradientów
rep("function carSvg(k){const c=CARS[k],cc=CCOLS[colOf(k)];if(!c.c||!cc)return c.svg;return c.svg.split(c.c[0]).join(cc[0]).split(c.c[1]).join(cc[1])}",
"var carSvgN=0;\nfunction carSvg(k){const c=CARS[k],cc=CCOLS[colOf(k)],id='k'+(++carSvgN);if(!c.c||!cc)return c.svg.split('__ID__').join(id);return c.svg.split(c.c[0]).join(cc[0]).split(c.c[1]).join(cc[1]).split('__ID__').join(id)}   // Wersja 233: id gradientów osobne dla każdej ikony")
# 5) widok z góry
a=s.index("function carTopSvg(k){")
b=s.index("function carTopBuild(){",a)
s=s[:a]+open('/tmp/v232/top.js').read()+s[b:]
# 6) cień ikony: miękki cień jest teraz w rysunku (pod kołami) – cień CSS lżejszy i bliżej auta
rep("#carIcon{position:absolute;left:50%;top:var(--cy,68%);width:96px;height:77px;transform:translate(-50%,-80%);z-index:500;pointer-events:none;filter:drop-shadow(0 5px 5px #0009)}",
"#carIcon{position:absolute;left:50%;top:var(--cy,68%);width:96px;height:77px;transform:translate(-50%,-80%);z-index:500;pointer-events:none;filter:drop-shadow(0 2px 2.5px rgba(0,0,0,.45))}   /* Wersja 233: miękki cień pod kołami jest w rysunku auta */")
rep("body.nofix #carIcon{opacity:.4;filter:grayscale(1) drop-shadow(0 5px 5px #0009)!important}","body.nofix #carIcon{opacity:.4;filter:grayscale(1) drop-shadow(0 2px 2.5px rgba(0,0,0,.45))!important}")
rep("#carTopW{position:absolute;left:0;top:0;width:0;height:0;overflow:visible;pointer-events:none;display:none;filter:drop-shadow(0 1px 1.5px #000b)}",
"#carTopW{position:absolute;left:0;top:0;width:0;height:0;overflow:visible;pointer-events:none;display:none;filter:drop-shadow(0 .5px .8px rgba(0,0,0,.55))}")
rep('<span id="ver">wersja 232<','<span id="ver">wersja 233<')
open(dst,'w').write(s);print('zapisano',dst)
