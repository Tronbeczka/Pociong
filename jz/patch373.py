# Wersja 373: panel „Zgłoś zdarzenie” z telefonem w poziomie na szerszym ekranie (od 800 px) – kafelki w trzech kolumnach: wszystkie sześć zdarzeń
# i przycisk 112 widać bez przewijania (dotąd trzy rzędy po dwa, przycisk 112 pod spodem)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 371 ===== */""","""/* ===== END Wersja 371 ===== */
/* ===== Wersja 373: zgłoszenia w poziomie – trzy kolumny kafelków ===== */
@media (orientation:landscape) and (max-height:540px) and (min-width:800px){
  #repGrid{grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
  #repGrid button{gap:9px;padding:8px 9px;font-size:.9rem}
  #repGrid button span{width:34px;height:34px}
  #repGrid button span .ic{width:19px;height:19px}
}
/* ===== END Wersja 373 ===== */""")
rep('<span id="ver">wersja 372<','<span id="ver">wersja 373<')
open(dst,'w').write(s);print('zapisano',dst)
