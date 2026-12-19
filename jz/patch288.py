# Wersja 288: parking – liczba miejsc z odmianą („1 miejsce”, „3 miejsca”, „24 miejsca”, „40 miejsc”; dotąd zawsze „miejsc”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""(o.cap&&/^\\d+$/.test(o.cap)?' · '+o.cap+' miejsc':'')""","""(o.cap&&/^\\d+$/.test(o.cap)?' · '+plN(+o.cap,'miejsce','miejsca','miejsc'):'')""",3)
rep("""(pk.x.cap?', '+pk.x.cap+' miejsc':'')""","""(pk.x.cap?', '+(/^\\d+$/.test(pk.x.cap)?plN(+pk.x.cap,'miejsce','miejsca','miejsc'):pk.x.cap+' miejsc'):'')""")
rep('<span id="ver">wersja 287<','<span id="ver">wersja 288<')
open(dst,'w').write(s);print('zapisano',dst)
