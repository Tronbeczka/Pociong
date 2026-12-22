# Wersja 402: dwa szybkie „Wstecz” (np. w kategorii ustawień – najpierw do listy, zaraz potem zamknięcie) nie zamykają aplikacji – wpis
# w historii wraca od razu po obsłudze „Wstecz”, a nie po 60 ms (znalezione testem „małpy”: drugie „Wstecz” w tym czasie wychodziło z aplikacji)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    setTimeout(sync,60);
  });""","""    try{sync()}catch(er){}setTimeout(sync,60);   // Wersja 402: od razu (i jeszcze raz po chwili, gdy okno zamyka się z animacją)
  });""")
rep('<span id="ver">wersja 401<','<span id="ver">wersja 402<')
open(dst,'w').write(s);print('zapisano',dst)
