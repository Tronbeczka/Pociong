# Wersja 460: ustawienia – wiersze bez pojedynczych ikon: „Tryb HUD”, „Zapamiętaj miejsce parkowania” i „Pokaż zaparkowane auto” miały ikonę
# (z emoji), a pozostałe wiersze tych list – nie (tekst przesunięty, nierówna lista); teraz wszystkie wiersze list jednakowe
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep('<button id="hudBtn" class="sec">🪟 Tryb HUD (odbicie na szybie)</button>','<button id="hudBtn" class="sec">Tryb HUD (odbicie na szybie)</button>')
rep('<button id="parkSave" class="sec">🅿️ Zapamiętaj miejsce parkowania</button>','<button id="parkSave" class="sec">Zapamiętaj miejsce parkowania</button>')
rep('<button id="parkShow" class="sec">🅿️ Pokaż zaparkowane auto</button>','<button id="parkShow" class="sec">Pokaż zaparkowane auto</button>')
rep('<span id="ver">wersja 459<','<span id="ver">wersja 460<')
open(dst,'w').write(s);print('zapisano',dst)
