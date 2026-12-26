# Wersja 583: utrata sygnału GPS (napis „brak sygnału GPS…”, szare auto) – także prędkościomierz przygaszony (pokazuje prędkość szacowaną,
# a nie zmierzoną), a w trybie HUD (odbicie na szybie, gdzie napisu u góry nie widać) – „brak sygnału GPS” nad czasem przyjazdu i przygaszona prędkość.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("    $('hudTrip').textContent=tr?($('bmain').textContent+' · '+$('bsub').textContent):'';\n",
    "    const gl=document.body.classList.contains('gpslost');H.classList.toggle('nogps',gl);   /* Wersja 583: utrata sygnału GPS także w HUD */\n"
    "    $('hudTrip').textContent=(gl?'brak sygnału GPS'+(tr?' · ':''):'')+(tr?($('bmain').textContent+' · '+$('bsub').textContent):'');\n")
rep("/* ===== END Wersja 580 ===== */\n",
    "/* ===== END Wersja 580 ===== */\n"
    "/* ===== Wersja 583: utrata sygnału GPS – prędkościomierz przygaszony, w HUD napis i przygaszona prędkość ===== */\n"
    "body.gpslost #speed{opacity:.5}\n"
    "#hud.nogps #hudSpd,#hud.nogps #hudU{opacity:.4}\n"
    "#hud.nogps #hudTrip{opacity:.95}\n"
    "/* ===== END Wersja 583 ===== */\n")
rep('<span id="ver">wersja 582<','<span id="ver">wersja 583<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
