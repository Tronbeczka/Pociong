# Wersja 564: pamięć urządzenia (IndexedDB), która nie odpowiada – mapa i rozkład i tak się wczytują. Otwarcie bazy ma limit 6 s; gdy go
# przekroczy, aplikacja przez minutę korzysta tylko z sieci (bez pamięci podręcznej), potem próbuje znowu. Dotąd zawieszone otwarcie bazy
# (znane błędy przeglądarek, uszkodzona pamięć strony) blokowało kafelki mapy i pobieranie rozkładu bez końca – pusta mapa, brak pociągów.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("function idb(){if(idbP)return idbP;idbP=new Promise((ok,no)=>{const r=indexedDB.open('przejazdy',1);r.onupgradeneeded=()=>r.result.createObjectStore('kv');r.onsuccess=()=>{const d=r.result;d.onclose=d.onversionchange=()=>{idbP=null;try{d.close()}catch(e){}};ok(d)};r.onerror=()=>{idbP=null;no(r.error)}});return idbP}",
    """var idbDeadUntil=0;   /* Wersja 564: baza nie odpowiedziała – do tej chwili tylko sieć */
function idb(){if(idbP)return idbP;
  if(Date.now()<idbDeadUntil)return Promise.reject(new Error('pamięć urządzenia (IndexedDB) nie odpowiada'));
  idbP=new Promise((ok,no)=>{let fin=false;
    const to=setTimeout(()=>{if(fin)return;fin=true;idbP=null;idbDeadUntil=Date.now()+60000;try{bbEv('idb','pamięć urządzenia nie odpowiada (6 s) – przez minutę tylko sieć')}catch(e){}no(new Error('pamięć urządzenia (IndexedDB) nie odpowiada'))},6000);
    const r=indexedDB.open('przejazdy',1);r.onupgradeneeded=()=>r.result.createObjectStore('kv');
    r.onsuccess=()=>{const d=r.result;d.onclose=d.onversionchange=()=>{idbP=null;try{d.close()}catch(e){}};clearTimeout(to);
      if(fin){idbP=Promise.resolve(d);idbDeadUntil=0;return}fin=true;ok(d)};   // spóźnione otwarcie – baza przyda się następnym razem
    r.onerror=()=>{clearTimeout(to);if(fin)return;fin=true;idbP=null;no(r.error)}});
  return idbP}""")
rep('<span id="ver">wersja 563<','<span id="ver">wersja 564<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
