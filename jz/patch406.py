# Wersja 406: karty tras – nazwa drogi po dwukropku („przez: Legnicka”), bo nazwy ulic po „przez” wymagałyby odmiany („przez Legnicką”);
# numery dróg bez zmian („przez A4”, „przez DK94”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    const km=(viaRoad(r)?'przez '+viaRoad(r)+' · ':'')+""","""    const km=(viaRoad(r)?(/^(A|S|DK|DW|E)\\d/.test(viaRoad(r))?'przez ':'przez: ')+viaRoad(r)+' · ':'')+""")
rep('<span id="ver">wersja 405<','<span id="ver">wersja 406<')
open(dst,'w').write(s);print('zapisano',dst)
