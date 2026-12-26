# Wersja 597: „Co nowego” – wpisy 594–596
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [596,'Gdy telefon podaje tylko przybliżoną lokalizację (np. wyłączona „dokładna lokalizacja”), aplikacja o tym mówi i podpowiada, jak to zmienić – bez tego ostrzeżenia nie działają'],\n"
    " [595,'„Sprawdź telefon przed jazdą” pokazuje też, czy masz najnowszą wersję aplikacji – a jeśli nie, przycisk „Odśwież”'],\n"
    " [594,'iPhone z systemem starszym niż iOS 18.4: aplikacja nie zachęca do dodania na ekran główny, bo tam ekran może gasnąć w czasie jazdy'],\n")
rep('<span id="ver">wersja 596<','<span id="ver">wersja 597<')
open(dst,'w').write(s);print('zapisano',dst)
