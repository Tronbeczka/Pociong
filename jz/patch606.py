# Wersja 606: „Sprawdź telefon przed jazdą” – punkt „Dźwięk ostrzeżeń”: na iPhonie tryb cichy (przełącznik z boku albo przycisk
# czynności) wycisza też ostrzeżenia aplikacji, na Androidzie liczy się głośność multimediów; „Posłuchaj przykładu” – przykładowe ostrzeżenie.
# Strona nie może sprawdzić trybu cichego ani głośności, więc to informacja (nie liczy się do „Do sprawdzenia”).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  // 9) bateria\n  try{const B=batSt&&batSt.b;",
    "  // 8b) dźwięk (Wersja 606): trybu cichego ani głośności strona nie sprawdzi – rada i przykładowe ostrzeżenie do posłuchania\n"
    "  try{if(sndMode()!=='off')A('snd','vol','info','Dźwięk ostrzeżeń',isIOS()?'Tryb cichy na iPhonie (przełącznik z boku albo przycisk czynności) wycisza też ostrzeżenia tej aplikacji – na czas jazdy wyłącz go i ustaw głośność.'"
    ":'Ostrzeżenia grają z głośnością multimediów – ustaw ją przed jazdą.',['Posłuchaj przykładu',()=>alarmDemo()])}catch(e){}\n"
    "  // 9) bateria\n  try{const B=batSt&&batSt.b;")
rep('<span id="ver">wersja 605<','<span id="ver">wersja 606<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
