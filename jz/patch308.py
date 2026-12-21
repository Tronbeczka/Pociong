# Wersja 308: „Brak sygnału GPS” (tunel, wiadukt) nie zasłania podpowiedzi z przyciskami (np. „Pominięto przystanek – Wróć do przystanku”,
# „Jesteś na parkingu – Zapisz”): gdy taka jest na ekranie, informacja o szacowaniu pozycji pojawia się dopiero po jej zamknięciu
# (jeśli sygnału nadal brak). Dotąd nowa informacja zastępowała pytanie i przyciski znikały.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  if(!drOn){drOn=true;try{evToast('📡 Brak sygnału GPS','Szacuję pozycję – ostrzeżenia mniej dokładne.',null,5000)}catch(e){}}""",
    """  if(!drOn){const ask=$('evToast').style.display==='block'&&$('evB').children.length;   // Wersja 308: pytanie z przyciskami na ekranie – informacja poczeka (kolejne przejście pętli)
    if(!ask){drOn=true;try{evToast('📡 Brak sygnału GPS','Szacuję pozycję – ostrzeżenia mniej dokładne.',null,5000)}catch(e){}}}""")
rep('<span id="ver">wersja 307<','<span id="ver">wersja 308<')
open(dst,'w').write(s);print('zapisano',dst)
