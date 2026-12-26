# Wersja 576: przeglądarka nie pozwala zapisywać danych (zablokowane pliki cookie i dane witryn, niektóre tryby prywatne) – w oknie „Zanim ruszysz”
# wyjaśnienie, dlaczego to okno pojawia się przy każdym uruchomieniu, a ustawienia, miejsca i historia znikają po zamknięciu, i co zmienić.
# Dotąd aplikacja w takiej przeglądarce działała, ale bez słowa „zapominała” wszystko.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep('<p id="introLoc" class="iloc" hidden>',
    '<p id="introLs" class="iloc ils" hidden>Przeglądarka nie pozwala zapisywać danych (np. blokuje pliki cookie), więc ustawienia, miejsca i historia znikną po zamknięciu, a to okno pojawi się przy każdym uruchomieniu. Zezwól na pliki cookie w ustawieniach przeglądarki.</p>'
    '<p id="introLoc" class="iloc" hidden>')
rep("/* ===== END Wersja 559 ===== */\n",
    "/* ===== END Wersja 559 ===== */\n"
    "/* ===== Wersja 576: „Zanim ruszysz” – przeglądarka nie zapisuje danych ===== */\n"
    "#intro .iloc.ils{background:#fff3d4;color:#6b4300}\n"
    "body.night #intro .iloc.ils{background:#3b2d10;color:#ffd98a}\n"
    "/* ===== END Wersja 576 ===== */\n")
rep("  let seen=false;try{seen=localStorage.getItem('intro1')==='1'}catch(e){}\n  const el=$('intro');",
    "  let seen=false;try{seen=localStorage.getItem('intro1')==='1'}catch(e){}\n  const el=$('intro');\n"
    "  {let ok=false;try{const k='lsTest576';localStorage.setItem(k,'1');ok=localStorage.getItem(k)==='1';localStorage.removeItem(k)}catch(e){}   /* Wersja 576: czy przeglądarka pozwala zapisywać */\n"
    "   window.lsBlocked=!ok;if(!ok)$('introLs').hidden=false}")
rep('<span id="ver">wersja 575<','<span id="ver">wersja 576<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
