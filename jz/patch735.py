# Wersja 735: „Co nowego” – wpisy 732–734
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [734,'Planer z włączoną jazdą z przyczepą: przy czasie trasy dopisek „z przyczepą”'],\n"
    " [733,'Jazda z przyczepą – limity zestawu w prawie wszystkich obsługiwanych krajach: doszły Belgia, Luksemburg, Szwecja, Norwegia, Finlandia, Litwa, Łotwa i kraje bałkańskie'],\n"
    " [732,'Grecja: od 1 stycznia 2026 w miastach 30 km/h (szersze ulice 50) – poprawione limity w planerze, w przypomnieniu przed granicą i na znaku'],\n")
rep('<span id="ver">wersja 734<','<span id="ver">wersja 735<')
open(dst,'w').write(s);print('zapisano',dst)
