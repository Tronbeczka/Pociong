# Wersja 719: „Co nowego” – wpisy 715–718
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [718,'Promy na trasie: „Wjedź na prom” i „Zjedź z promu”, czas rejsu na karcie trasy, koszt paliwa bez rejsu; w czasie rejsu aplikacja nie przelicza trasy'],\n"
    " [717,'Zimowe limity prędkości z mapy (np. w Finlandii zimą 100 zamiast 120 na autostradach) i inne niższe limity w części roku; na przełomie pór roku – szary znak'],\n"
    " [716,'„Przepisy za granicą”: opłaty naliczane z kamer w Norwegii i Szwecji – rachunek dla auta z polską rejestracją przysyła EPASS24; w Norwegii warto wcześniej zarejestrować auto (epass24.com)'],\n"
    " [715,'Więcej krajów na północy: Łotwa, Estonia, Finlandia, Szwecja i Norwegia – kraje na trasie, granice, limity prędkości, alkohol, opony zimowe, różnica czasu'],\n")
rep('<span id="ver">wersja 718<','<span id="ver">wersja 719<')
open(dst,'w').write(s);print('zapisano',dst)
