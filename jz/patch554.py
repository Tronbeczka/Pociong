# Wersja 554: „Co nowego” – wpisy 552 i 553
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [553,'Powiedz „zapory nie działają” albo „awaria przejazdu” – aplikacja zapyta, czy zgłosić awarię najbliższego przejazdu'],\n"
    " [552,'Odcinki płatne na trasie: „odcinki płatne: ok. 42 km” w planerze, znaczek „Opłaty” przy trasie, głosem „czy trasa jest płatna?”'],\n")
rep('<span id="ver">wersja 553<','<span id="ver">wersja 554<')
open(dst,'w').write(s);print('zapisano',dst)
