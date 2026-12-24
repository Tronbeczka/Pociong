# Wersja 507: tablica przejazdu otwarta z listy przejazdów w planerze – godziny na liście od razu odświeżone (dotąd co 30 s: lista mogła
# pokazać minutę wcześniej niż „Będziesz tu ok. …” na tablicy)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function showBoard(c,o){   // Wersja 456: o – {R, al}: przejazd z listy w planerze (trasa i miejsce na niej)
""","""function showBoard(c,o){   // Wersja 456: o – {R, al}: przejazd z listy w planerze (trasa i miejsce na niej)
  if(o&&$('pick').style.display!=='none')try{rxRefresh()}catch(e){}   // Wersja 507: lista i tablica – ta sama minuta
""")
rep('<span id="ver">wersja 506<','<span id="ver">wersja 507<')
open(dst,'w').write(s);print('zapisano',dst)
