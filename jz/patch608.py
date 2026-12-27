# Wersja 608: „Co nowego” – wpisy 604–607
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [607,'iPhone: w oknie „Zanim ruszysz” przypomnienie, że tryb cichy wycisza też ostrzeżenia aplikacji'],\n"
    " [606,'„Sprawdź telefon przed jazdą”: punkt „Dźwięk ostrzeżeń” z przykładowym ostrzeżeniem do posłuchania (na iPhonie – rada o trybie cichym)'],\n"
    " [605,'Po dojechaniu: „Na miejscu” z nazwą celu na pasku, a głosem „Jesteśmy na miejscu”'],\n"
    " [604,'Zgłoszenie problemu w aplikacji zawiera też wynik „Sprawdź telefon przed jazdą”'],\n")
rep('<span id="ver">wersja 607<','<span id="ver">wersja 608<')
open(dst,'w').write(s);print('zapisano',dst)
