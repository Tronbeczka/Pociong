# Wersja 293: kontrast w nocy – przyciski w kolorze akcentu z białym napisem („Dodaj” w „Po drodze”, „Prowadź” przy oglądanym miejscu,
# przycisk główny na karcie przejazdu, znacznik wybranej trasy w planie): tło #2563eb (5,2:1) zamiast jasnego #6aa9ff / #3b82f6 (2,4:1 / 3,7:1).
# Znalezione przeglądem axe-core 4 w trybie nocnym (lista „Po drodze”).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 289 ===== */""","""/* ===== END Wersja 289 ===== */
/* ===== Wersja 293: kontrast białych napisów na akcencie w nocy ===== */
body.night #srchAlong .ls button.add,body.night #brwGo,body.night #xBoard button.pri,body.night #pick .alt.on .rck{background:#2563eb;color:#fff}
/* ===== END Wersja 293 ===== */""")
rep('<span id="ver">wersja 292<','<span id="ver">wersja 293<')
open(dst,'w').write(s);print('zapisano',dst)
