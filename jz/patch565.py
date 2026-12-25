# Wersja 565: podgląd dojazdu znajomego (link „śledź”) – zapytanie o pozycję z limitem czasu 8 s: gdy połączenie „wisi”, po chwili pojawia się
# „Brak połączenia – próbuję ponownie…”, a kolejne próby nie ustawiają się w kolejce za zawieszonymi (dotąd mogły wisieć bez końca i pasek
# stał na starej pozycji bez żadnej informacji)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("      const r=await fetch(db+'/trk/'+code+'.json');if(!r.ok)throw 0;const o=await r.json();",
    "      const r=await fetchT(db+'/trk/'+code+'.json',{cache:'no-store'},8000);if(!r.ok)throw 0;const o=await r.json();   /* Wersja 565: limit czasu */")
rep("  async function poll(){\n    try{\n      const r=await fetchT(db+'/trk/'+code+'.json'",
    "  let pBusy=false;async function poll(){if(pBusy)return;pBusy=true;try{await poll0()}finally{pBusy=false}}   /* Wersja 565: bez nakładania się zapytań */\n  async function poll0(){\n    try{\n      const r=await fetchT(db+'/trk/'+code+'.json'")
rep('<span id="ver">wersja 564<','<span id="ver">wersja 565<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
