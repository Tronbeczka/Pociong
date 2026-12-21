# Wersja 346: tryb HUD z telefonem w poziomie (tak najczęściej leży na desce rozdzielczej) – odległość z ikoną i prędkość obok siebie,
# komunikat pod nimi, rozmiary od wysokości ekranu; dotąd przy 844×390 prędkość była ucięta u dołu, a komunikat („Pociąg za 40 s”) poza ekranem
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 345 ===== */""","""/* ===== END Wersja 345 ===== */
/* ===== Wersja 346: HUD w poziomie ===== */
@media (orientation:landscape){
  #hudBody{flex-direction:row;flex-wrap:wrap;justify-content:space-evenly;align-content:space-evenly;align-items:center;column-gap:6vw;
    padding:calc(env(safe-area-inset-top,0px) + 54px) calc(env(safe-area-inset-right,0px) + 24px) calc(env(safe-area-inset-bottom,0px) + 14px) calc(env(safe-area-inset-left,0px) + 24px)}
  #hudBody>div:last-child{flex-basis:100%}
  #hudTop{gap:4vh}
  #hudIc{width:22vh;height:22vh;max-width:150px;max-height:150px}
  #hudDist{font-size:16vh}
  #hudSpd{font-size:34vh}
  #hudU{font-size:5vh;margin-top:-1vh}
  #hudMsg{font-size:8vh}
  #hudSub{font-size:5vh;margin-top:1vh}
}
/* ===== END Wersja 346 ===== */""")
rep('<span id="ver">wersja 345<','<span id="ver">wersja 346<')
open(dst,'w').write(s);print('zapisano',dst)
