# Wersja 365: widok mapy głosem – „widok 2D” / „mapa płaska” / „widok z góry” / „wyłącz 3D” i „widok 3D” / „włącz 3D” / „trójwymiarowa”
# (jak przycisk 2D/3D); dotąd „Nie rozumiem”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    else if(/(przybliż|przybliz)/.test(t)){$('zin').click()}""","""    else if(/^((widok|mapa|mapę|mape|tryb|włącz|wlacz|przełącz|przelacz|pokaż|pokaz)\\s+)?(na\\s+|w\\s+)?(2\\s?d|dwa\\s?de|dwuwymiarow\\S*|płask\\S*|plask\\S*|z góry|z gory)$|^(wyłącz|wylacz)\\s+(widok\\s+)?(3\\s?d|trzy\\s?de|trójwymiar\\S*|trojwymiar\\S*)$/.test(t)){   // Wersja 365
      tiltDeg=0;tiltDyn=0;tiltOv=tiltGo=null;ovTilt=null;tiltLbl();applyRot();reply('Widok 2D')}
    else if(/^((widok|mapa|mapę|mape|tryb|włącz|wlacz|przełącz|przelacz|pokaż|pokaz)\\s+)?(na\\s+|w\\s+)?(3\\s?d|trzy\\s?de|trójwymiarow\\S*|trojwymiarow\\S*)$/.test(t)){
      tiltDeg=50;tiltDyn=0;tiltOv=tiltGo=null;ovTilt=null;tiltLbl();applyRot();reply('Widok 3D')}
    else if(/(przybliż|przybliz)/.test(t)){$('zin').click()}""")
rep("|znajdź|znajdz|szukaj|wyszukaj|poszukaj|dzień|dzien|dobry|dobranoc|witaj|witam|elo)$/.test(w[0])){","|znajdź|znajdz|szukaj|wyszukaj|poszukaj|dzień|dzien|dobry|dobranoc|witaj|witam|elo|jedź|jedz|prowadź|prowadz|nawiguj|zawieź|zawiez|zabierz|chcę|chce)$/.test(w[0])){   // (wersja 365: także czasowniki jazdy – „jedź z góry” to nie nazwa miejsca)")
rep('<span id="ver">wersja 364<','<span id="ver">wersja 365<')
open(dst,'w').write(s);print('zapisano',dst)
