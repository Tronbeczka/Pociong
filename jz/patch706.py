# Wersja 706: „Co nowego” – wpisy 702–705
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [705,'Przypomnienie przed granicą krótsze – limity, e-winieta i zakaz ostrzeżeń o fotoradarach mieszczą się w okienku (pełne zasady – w planerze)'],\n"
    " [704,'E-winiety w Rumunii (rovinieta) i Bułgarii – w planerze z oficjalnym sklepem, znaczek na karcie trasy i przypomnienie przed granicą'],\n"
    " [703,'Więcej krajów: Chorwacja, Włochy, Bośnia i Hercegowina, Serbia, Rumunia, Bułgaria – kraje na trasie, granice, limity prędkości, alkohol, opony zimowe, różnica czasu; nadmorskie miasta rozpoznawane pewniej'],\n"
    " [702,'„Przepisy za granicą” w planerze: także limit alkoholu w każdym kraju (w Czechach, na Słowacji i na Węgrzech 0,0 ‰), a przy Litwie – że czas jest tam o godzinę późniejszy'],\n")
rep('<span id="ver">wersja 705<','<span id="ver">wersja 706<')
open(dst,'w').write(s);print('zapisano',dst)
