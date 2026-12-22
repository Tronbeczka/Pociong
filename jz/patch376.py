# Wersja 376: „Co nowego” – przykładowe ostrzeżenie; przykład „Test ostrzeżenia” w pomocy głosowej
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [375,'Sprawdź przed jazdą, jak wygląda i brzmi ostrzeżenie o pociągu: Ustawienia → Głos i dźwięk → „Pokaż przykładowe ostrzeżenie” albo powiedz „test ostrzeżenia”'],
""")
rep("['Głośniej','Ciszej','Wycisz','Wycisz nawigację','Włącz głos']","['Głośniej','Ciszej','Wycisz','Wycisz nawigację','Włącz głos','Test ostrzeżenia']")
rep('<span id="ver">wersja 375<','<span id="ver">wersja 376<')
open(dst,'w').write(s);print('zapisano',dst)
