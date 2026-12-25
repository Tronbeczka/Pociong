# Wersja 546: głos – „co to za miejscowość?”, „jaka to miejscowość?”, „w jakiej jesteśmy miejscowości?” – jak „gdzie jestem”; „radar opadów”
# / „pokaż radar opadów” – włącza radar opadów na mapie, „wyłącz radar opadów” – wyłącza; „ruch na drodze” – jak „czy są korki”;
# „pokaż parkingi” – parkingi (dotąd wszystkie „Nie rozumiem” albo szukanie miejsca)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("co to za (ulica|droga)|jak się nazywa ta (ulica|droga)|jak sie nazywa ta (ulica|droga)|",
    "co to za (ulica|droga)|jak się nazywa ta (ulica|droga)|jak sie nazywa ta (ulica|droga)|(?:co to za|jaka to|jak się nazywa ta|jak sie nazywa ta) (?:miejscowość|miejscowosc|wieś|wies|wioska|miasto|dzielnica|okolica)|(?:w jakiej|jaka to) (?:jesteśmy |jestesmy |jestem )?(?:miejscowości|miejscowosci)|")
rep("    }else if(/(fotoradar|odcinkow\\S* pomiar|kamer\\S* (prędkości|predkosci)|\\bradar)/.test(t)&&!/(pogod|opad|deszcz|burz)/.test(t)){reply(camVoice())",
    "    }else if(/^(?:(?:pokaż|pokaz|włącz|wlacz|wyłącz|wylacz|ukryj|schowaj)\\s+)?radar(?:u)?\\s+(?:opadów|opadow|deszczu|pogody|pogodowy)$/.test(t)){   /* Wersja 546: radar opadów głosem */\n"
    "      const on=!/^(wyłącz|wylacz|ukryj|schowaj)/.test(t),c=$('radOn');if(c&&c.checked!==on){c.checked=on;try{c.onchange()}catch(e){}}reply(on?'Radar opadów włączony.':'Radar opadów wyłączony.')\n"
    "    }else if(/(fotoradar|odcinkow\\S* pomiar|kamer\\S* (prędkości|predkosci)|\\bradar)/.test(t)&&!/(pogod|opad|deszcz|burz)/.test(t)){reply(camVoice())")
rep("|jaki (jest )?ruch|","|jaki (jest )?ruch|^ruch na (?:drodze|trasie|drogach)$|")
rep("|^parking$|^parkingi$)/.test(t)){   // Wersja 310","|^parking$|^parkingi$|^(?:pokaż|pokaz|znajdź|znajdz)\\s+(?:mi\\s+)?parking\\S*$)/.test(t)){   // Wersja 310; 546: „pokaż parkingi”")
rep('<span id="ver">wersja 545<','<span id="ver">wersja 546<')
open(dst,'w').write(s);print('zapisano',dst)
