# Wersja 263: poprawka – brakujące wskazówki z TomTom (domyślny serwer tras). Kody manewrów, których aplikacja nie znała, były pomijane: wjazd na autostradę
# / drogę ekspresową (ENTER_MOTORWAY, ENTER_FREEWAY, ENTER_HIGHWAY, ENTRANCE_RAMP), przystanki po drodze (WAYPOINT_REACHED/LEFT/RIGHT), jazda prosto na złożonym
# skrzyżowaniu (STRAIGHT), zmiana jezdni na równoległą i z powrotem (SWITCH_PARALLEL_ROAD, SWITCH_MAIN_ROAD), prom (TAKE_FERRY), „zawróć, jeśli to możliwe”
# (TRY_MAKE_UTURN). Strona wjazdu i rozwidlenia – z kąta skrętu podanego przez TomTom.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const TT_MAN={DEPART:['depart',''],""","""const TT_MAN={STRAIGHT:['continue','straight'],ENTER_MOTORWAY:['on ramp','?'],ENTER_FREEWAY:['on ramp','?'],ENTER_HIGHWAY:['on ramp','?'],ENTRANCE_RAMP:['on ramp','?'],   // Wersja 263
 SWITCH_PARALLEL_ROAD:['fork','?'],SWITCH_MAIN_ROAD:['fork','?'],TAKE_FERRY:['ferry',''],TRY_MAKE_UTURN:['turn','uturn'],WAYPOINT_REACHED:['arrive',''],WAYPOINT_LEFT:['arrive','left'],WAYPOINT_RIGHT:['arrive','right'],
 DEPART:['depart',''],""")
rep("""    return {type:m[0],mod:m[1],exit:x.roundaboutExitNumber,""","""    return {type:m[0],mod:m[1]==='?'?ttSide(x):m[1],exit:x.roundaboutExitNumber,""")
rep("""function ttRoute(r){""","""function ttSide(x){const a=x.turnAngleInDecimalDegrees;return typeof a!=='number'?'':a>10?'slight right':a<-10?'slight left':''}   // Wersja 263: strona z kąta skrętu
function ttRoute(r){""")
rep("""   case 'end of road':txt='Na końcu drogi skręć '+adv;ic=sharp?(L?'shleft':'shright'):(L?'left':'right');break;""",
"""   case 'end of road':txt='Na końcu drogi skręć '+adv;ic=sharp?(L?'shleft':'shright'):(L?'left':'right');break;
   case 'ferry':txt='Wjedź na prom';ic='straight';break;   // Wersja 263 (TomTom: TAKE_FERRY)""")
rep("""   case 'end of road':return 'Na końcu drogi proszę skręcić '+side;
  }""","""   case 'end of road':return 'Na końcu drogi proszę skręcić '+side;
   case 'ferry':return 'Proszę wjechać na prom';
  }""")
rep('<span id="ver">wersja 262<','<span id="ver">wersja 263<')
open(dst,'w').write(s);print('zapisano',dst)
