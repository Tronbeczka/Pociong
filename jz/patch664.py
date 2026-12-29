# Wersja 664: okna (pytania, godziny otwarcia, „Co nowego”) większe przy większym rozmiarze interfejsu – powiększenie całego okna (jak wyszukiwarka),
# więc mieści się w ekranie; na małych ekranach i poziomo – mniej
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("/* ===== END Wersja 663 ===== */\n",
    "/* ===== END Wersja 663 ===== */\n"
    "/* ===== Wersja 664: okna większe przy większym rozmiarze interfejsu (zoom całej nakładki – okno mieści się w ekranie) ===== */\n"
    "body.ui1 #dlg{zoom:1.1}\n"
    "body.ui2 #dlg{zoom:1.2}\n"
    "@media (max-width:340px),(max-height:600px) and (orientation:portrait),(orientation:landscape) and (max-height:540px){body.ui1 #dlg{zoom:1.05}body.ui2 #dlg{zoom:1.1}}\n"
    "/* ===== END Wersja 664 ===== */\n")
rep('<span id="ver">wersja 663<','<span id="ver">wersja 664<')
open(dst,'w').write(s);print('zapisano',dst)
