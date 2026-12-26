# Wersja 592: tryb HUD bez sygnału GPS (583) – napis „km/h” przygaszony słabiej (do 50% zamiast 40%): kontrast 5,3:1 zamiast 3,65:1 (axe:
# color-contrast; drobny tekst wymaga co najmniej 4,5:1). Sama prędkość zostaje przygaszona jak dotąd (duże cyfry – wystarcza 3:1).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("#hud.nogps #hudSpd,#hud.nogps #hudU{opacity:.4}\n",
    "#hud.nogps #hudSpd{opacity:.4}\n#hud.nogps #hudU{opacity:.5}   /* Wersja 592: drobny napis – kontrast co najmniej 4,5:1 */\n")
rep('<span id="ver">wersja 591<','<span id="ver">wersja 592<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
