# Wersja 561: mapa i trasa pobrane do jazdy bez internetu – prośba do przeglądarki o pamięć trwałą (navigator.storage.persist) przy ręcznym
# pobieraniu („Pobierz mapę okolicy”, „Pobierz trasę offline”, przycisk w planerze): bez niej przeglądarka może po cichu usunąć pobrane
# kafelki i rozkład, gdy w telefonie brakuje miejsca; pytamy tylko raz na urządzenie i tylko przy świadomym pobieraniu
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("$('dlmap').onclick=async()=>{   // Wersja 215: to samo co „Pobierz trasę offline” w Ustawieniach – całość\n  if(!route||$('dlmap').disabled)return;$('dlmap').disabled=true;",
    """// ---- Wersja 561: pamięć trwała dla danych pobranych do jazdy bez internetu (pytamy przy ręcznym pobieraniu; gdy już jest – nic) ----
function askPersist(){try{const S=navigator.storage;if(!S||!S.persist||!S.persisted)return;
  S.persisted().then(p=>p||S.persist().then(ok=>{try{bbEv('storage','pamięć trwała: '+(ok?'tak':'nie'))}catch(e){}})).catch(()=>{})}catch(e){}}
$('dlmap').onclick=async()=>{   // Wersja 215: to samo co „Pobierz trasę offline” w Ustawieniach – całość
  if(!route||$('dlmap').disabled)return;askPersist();$('dlmap').disabled=true;""")
rep("  if(b.disabled)return;const c=(vf&&vf.cam)||last;if(!c){st('Brak pozycji – poczekaj na GPS albo wybierz miejsce lupką.');return}\n  b.disabled=true;",
    "  if(b.disabled)return;const c=(vf&&vf.cam)||last;if(!c){st('Brak pozycji – poczekaj na GPS albo wybierz miejsce lupką.');return}\n  askPersist();b.disabled=true;   /* Wersja 561 */")
rep("  if(!route||!(route.len>0)){st('Najpierw wyznacz trasę, potem pobierz ją offline.');return}\n  b.disabled=true;",
    "  if(!route||!(route.len>0)){st('Najpierw wyznacz trasę, potem pobierz ją offline.');return}\n  askPersist();b.disabled=true;   /* Wersja 561 */")
rep('<span id="ver">wersja 560<','<span id="ver">wersja 561<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
