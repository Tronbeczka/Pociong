# Wersja 306: „Co nowego” – wpis dla wersji 305 (wyjaśnienie żółtego ostrzeżenia o danych)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [303,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [305,'Dotknij żółtego ostrzeżenia u góry ekranu – wyjaśni, co oznacza i co zrobić'],
 [303,""")
rep('<span id="ver">wersja 305<','<span id="ver">wersja 306<')
open(dst,'w').write(s);print('zapisano',dst)
