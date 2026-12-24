# Wersja 509: „Co nowego” – wpis 508
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [505,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [508,'„Wznowić trasę?” po ponownym otwarciu aplikacji pamięta też godzinę przyjazdu'],
 [505,""")
rep('<span id="ver">wersja 508<','<span id="ver">wersja 509<')
open(dst,'w').write(s);print('zapisano',dst)
