# Wersja 335: „Co nowego” – wersje 333 i 334
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [334,'W nagłej sytuacji: „najbliższy szpital”, „gdzie jest apteka”, „wezwij pomoc” (karta z miejscem i „Zadzwoń 112”)'],
 [333,'Powiedz „unikaj autostrad” albo „bez dróg płatnych” – w czasie jazdy od razu nowa trasa; także „jedź do Krakowa bez autostrad”'],
""")
rep('<span id="ver">wersja 334<','<span id="ver">wersja 335<')
open(dst,'w').write(s);print('zapisano',dst)
