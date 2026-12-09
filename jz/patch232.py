# Wersja 232: przyciski i karty nad zdjęciami lotniczymi – ciemne, lekko przejrzyste „szkło” zamiast białych kart (w dzień; nocą wygląd bez zmian, już ciemny)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
HUD=['#setfab','#repfab','#sndfab','#srchfab','#mic','#compass','#tilt','#recenter','#zoomb','#bar','#speed','#info','#then','#tcard','#sig']
P='body.orto:not(.night) '
css='''/* ===== Wersja 232: przyciski i karty na zdjęciach lotniczych ===== */
/* Białe karty z niebieskimi znakami pasowały do jasnej rysowanej mapy; na zdjęciach (zieleń, asfalt, dachy) wyglądały jak naklejki. Gdy mapę tworzą zdjęcia
   (klasa body.orto – ustawia ortoUI), przyciski i karty są ciemne i lekko przejrzyste, z jasnym tekstem; kolory ostrzeżeń jak nocą. Baner przejazdu (zielony,
   pomarańczowy, czerwony), znak ograniczenia prędkości i arkusze (planowanie trasy, ustawienia) bez zmian. Nocą wygląd nocny (już ciemny). Bez rozmycia tła
   (backdrop-filter) – nad mapą rysowaną co klatkę kosztowałoby to wydajność telefonu. */
'''+',\n'.join(P+h for h in HUD)+'''{
 --u-surf:rgba(25,30,37,.86);--u-surf2:rgba(255,255,255,.11);--u-ink:#f2f5f9;--u-ink2:#b7c1ce;--u-hair:rgba(255,255,255,.14);--u-acc:#8ec0ff;--u-accSoft:rgba(142,192,255,.18);
 --u-sh1:0 1px 2px rgba(0,0,0,.35),0 6px 18px rgba(0,0,0,.34);--u-sh2:0 2px 6px rgba(0,0,0,.35),0 14px 36px rgba(0,0,0,.42)}
body.orto:not(.night) #info.warn{background:rgba(64,47,12,.92);color:#ffd98a;box-shadow:0 0 0 1px rgba(245,165,36,.5),0 3px 10px rgba(0,0,0,.4)}
body.orto:not(.night) #info.warn::before{background:#f5a524}
body.orto:not(.night) #bmain{color:#5fd68a}
body.orto:not(.night) #bar.warn #bmain{color:#ffb74d}
body.orto:not(.night) #bar.bad #bmain{color:#ff6b60}
body.orto:not(.night) #speed.over{background:rgba(94,27,22,.93)}
body.orto:not(.night) #speed.over #spd{color:#ff8a80}
body.orto:not(.night) #tcard.near #tmeta2 b{color:#ff8a80}
body.orto:not(.night) #attr{background:rgba(18,22,28,.62);color:#d3dae3}
/* ===== END Wersja 232 ===== */
'''
rep("/* ===== END Wersja 231 ===== */\n</style>","/* ===== END Wersja 231 ===== */\n"+css+"</style>")
# przełącznik wyglądu: włączany od razu, gdy zdjęcia pokrywają mapę; wyłączany po 2 s bez zdjęć (bez mrugania przy krótkiej przerwie), od razu po wyłączeniu zdjęć
a="var ortoOn=ortoDefault(),"
i=s.index(a);j=s.index("\n",i)
s=s[:j+1]+'''var ortoUIon=false,ortoUIw=false,ortoUIt=0;
function ortoUI(on){   // Wersja 232: wygląd przycisków i kart nad zdjęciami lotniczymi (klasa body.orto)
  ortoUIw=!!on;
  if(on){if(ortoUIt){clearTimeout(ortoUIt);ortoUIt=0}if(!ortoUIon){ortoUIon=true;document.body.classList.add('orto')}return}
  if(!ortoUIon||ortoUIt)return;
  ortoUIt=setTimeout(()=>{ortoUIt=0;if(!ortoUIw){ortoUIon=false;document.body.classList.remove('orto')}},ortoOn?2000:0);
}
if(ortoOn)ortoUI(true);   // od pierwszej klatki (zdjęcia są domyślne) – bez przeskoku z białych kart
'''+s[j+1:]
a="  ortoFull=OF;ortoShow=!!(OT&&(ortoShow?OT.cov>=.3:OT.cov>=.6));"
i=s.index(a);assert s.count(a)==1;j=s.index("\n",i)
s=s[:j+1]+"  ortoUI(OF);   // Wersja 232: ciemne przyciski i karty, gdy mapę tworzą zdjęcia\n"+s[j+1:]
rep("""function ortoLeaf(){   // tryb kafelków (Leaflet): zdjęcia nad mapą OSM (poza Polską widać OSM)
""","""function ortoLeaf(){   // tryb kafelków (Leaflet): zdjęcia nad mapą OSM (poza Polską widać OSM)
  if(!vec)ortoUI(!!(ortoOn&&rasterOn));   // Wersja 232: wygląd przycisków jak przy zdjęciach (w trybie wektorowym ustawia go paintVec)
""")
rep('<span id="ver">wersja 231<','<span id="ver">wersja 232<')
open(dst,'w').write(s);print('zapisano',dst)
