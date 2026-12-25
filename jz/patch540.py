# Wersja 540: tekst nie powiększa się sam po obróceniu telefonu do poziomu (iPhone: Safari bez „text-size-adjust” powiększa czcionki
# w poziomie, a przyciski i paski mają stałe rozmiary – napisy wychodziłyby poza nie); ręczne powiększanie strony działa jak dotąd
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("/* ===== END Wersja 536 ===== */",
    "/* ===== END Wersja 536 ===== */\n"
    "/* ===== Wersja 540 ===== */\n"
    "html{-webkit-text-size-adjust:100%;text-size-adjust:100%}\n"
    "/* ===== END Wersja 540 ===== */")
rep('<span id="ver">wersja 539<','<span id="ver">wersja 540<')
open(dst,'w').write(s);print('zapisano',dst)
