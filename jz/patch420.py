# Wersja 420: podgląd trasy w planerze (cel wybrany, jeszcze bez „Jedź”) nie mówi wskazówek nawigacji („za 300 metrów skręć…”, pasy,
# przeliczanie) – dopiero po ruszeniu (i wtedy od razu, bez czekania na powtórkę); ostrzeżenia o pociągach, przejazdach i na drodze działają
# jak zawsze
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function say(key,text,vib,short){if(window.preview)return;const now=Date.now();""",
"""function say(key,text,vib,short){if(window.preview)return;if(window.planPend&&/^(n\\d|lane|rerout|faster|detour|nodetour)/.test(key))return;/* Wersja 420: podgląd trasy w planerze – bez wskazówek (bez zapamiętania jako powiedzianych) */const now=Date.now();""")
rep('<span id="ver">wersja 419<','<span id="ver">wersja 420<')
open(dst,'w').write(s);print('zapisano',dst)
