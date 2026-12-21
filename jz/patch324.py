# Wersja 324: mikrofon – gdy przeglądarka nie pozwoli zacząć słuchania, komunikat „Nie udało się włączyć mikrofonu. Spróbuj jeszcze raz.”
# (dotąd „Słucham…” wisiało kilka sekund bez słuchania); błąd przy tworzeniu rozpoznawania mowy – „Rozpoznawanie mowy jest niedostępne…” zamiast
# błędu strony
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    rec=new SR();rec.lang='pl-PL';rec.interimResults=false;rec.maxAlternatives=1;""",
    """    try{rec=new SR()}catch(e){rec=null;show('Rozpoznawanie mowy jest niedostępne w tej przeglądarce.');return}   // Wersja 324
    rec.lang='pl-PL';rec.interimResults=false;rec.maxAlternatives=1;""")
rep("""    try{rec.start()}catch(e){mic.classList.remove('on');rec=null}""",
    """    try{rec.start()}catch(e){mic.classList.remove('on');rec=null;show('Nie udało się włączyć mikrofonu. Spróbuj jeszcze raz.')}   // Wersja 324: dotąd „Słucham…” bez słuchania""")
rep('<span id="ver">wersja 323<','<span id="ver">wersja 324<')
open(dst,'w').write(s);print('zapisano',dst)
