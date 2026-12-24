# Wersja 527: głos – inne słowa dla znanych poleceń (dotąd „Nie rozumiem” albo szukanie miejsca): „objazd”, „zmień trasę”, „pokaż
# alternatywy” – inne trasy; „stop nawigacja” – koniec trasy; „powiększ”, „bliżej”, „pomniejsz” – przybliżenie i oddalenie mapy;
# „pokaż przejazdy” – przejazdy kolejowe na trasie; z trasą, zanim przejazdy się wczytają – „Przejazdy na trasie jeszcze się wczytują.”
# (dotąd „Nie ma wyznaczonej trasy”), a gdy się nie udało – „Nie udało się wczytać przejazdów na trasie.”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("|om(iń|in|inąć|inac) kor(ek|ki)|lepsz\\S* (trasa|trasę|trase|drog\\S*))/.test(t)){   // Wersja 329",
    "|om(iń|in|inąć|inac) kor(ek|ki)|lepsz\\S* (trasa|trasę|trase|drog\\S*)|^(?:(?:jakiś|jakis|znajdź|znajdz|szukaj|pokaż|pokaz) )?objazd\\S*$|^(?:zmień|zmien) (?:trasę|trase|drogę|droge)$|^(?:(?:pokaż|pokaz) )?(?:trasy )?alternatyw\\S*$)/.test(t)){   // Wersja 329; 527: „objazd”, „zmień trasę”, „pokaż alternatywy”")
rep("|stop trasa|anuluj (trasę|trase|nawigacj|prowadzenie)|","|stop trasa|^stop (?:nawigacj\\S*|prowadzeni\\S*|trasy|trasę|trase)$|anuluj (trasę|trase|nawigacj|prowadzenie)|")
rep("    else if(/(przybliż|przybliz)/.test(t)){$('zin').click()}",
    "    else if(/(przybliż|przybliz|^(?:powiększ|powieksz)(?: mapę| mape)?$|^(?:bliżej|blizej)$)/.test(t)){$('zin').click()}   /* 527: także „powiększ”, „bliżej” */")
rep("    else if(/(oddal)/.test(t)){$('zout').click()}",
    "    else if(/(oddal|^pomniejsz(?: mapę| mape)?$)/.test(t)){$('zout').click()}   /* 527: także „pomniejsz” */")
rep("|^lista\\s+przejazd\\S*(?:\\s+kolejow\\S*)?$|","|^lista\\s+przejazd\\S*(?:\\s+kolejow\\S*)?$|^(?:pokaż|pokaz)\\s+przejazd\\S*(?:\\s+kolejow\\S*)?(?:\\s+(?:na\\s+trasie|przed\\s+nami))?$|")
rep("    if(!route||!route.xs)return 'Nie ma wyznaczonej trasy';",
    "    if(!route)return 'Nie ma wyznaczonej trasy';\n    if(!route.xs)return route.xsErr?'Nie udało się wczytać przejazdów na trasie.':'Przejazdy na trasie jeszcze się wczytują.';   /* 527: dotąd „Nie ma wyznaczonej trasy” także przy wyznaczonej */")
rep("    fc();if(!gtfs)setTimeout(fc,9000);   // rozkład jazdy może jeszcze się wczytywać\n  }catch(e){}\n}\n",
    "    fc();if(!gtfs)setTimeout(fc,9000);   // rozkład jazdy może jeszcze się wczytywać\n  }catch(e){if(R&&!R.xs)R.xsErr=true}   /* 527: przejazdów nie udało się wczytać */\n}\n")
rep('<span id="ver">wersja 526<','<span id="ver">wersja 527<')
open(dst,'w').write(s);print('zapisano',dst)
