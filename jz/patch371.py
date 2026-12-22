# Wersja 371: ustawienia z telefonem w poziomie – lista działów w dwóch kolumnach (przy 844×390 widać od razu wszystkie, dotąd 2,5 z 6 i trzeba
# było przewijać); w pionie i na szerokich ekranach w pionie – jak dotąd
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 369 ===== */""","""/* ===== END Wersja 369 ===== */
/* ===== Wersja 371: ustawienia w poziomie – działy w dwóch kolumnach ===== */
@media (orientation:landscape) and (max-height:540px){
  #settings .setList{display:grid;grid-template-columns:1fr 1fr;max-width:min(100%,900px)}
  /* linie między działami: każdy rysuje swoją prawą i dolną krawędź (cień 1 px), zewnętrzne ucina zaokrąglona ramka listy – działają też ukryte działy
     (np. tylko dla właściciela), przy których liczenie „co drugi” się myliło */
  #settings .setList .setRow,#settings .setList .setRow+.setRow{border:0;box-shadow:1px 1px 0 0 var(--line)}
  #settings #achOpen,#settings #sFindW{max-width:min(100%,900px);margin-left:auto;margin-right:auto}
  #settings .setGrp{max-width:min(100%,900px)}
  #settings #sFindW{min-height:42px;margin-bottom:8px}   /* ciaśniej – przy 640×360 widać dwa rzędy działów */
  #settings #achOpen{padding-top:10px;padding-bottom:10px;margin-bottom:10px}
  #settings .setList .setRow{padding-top:10px;padding-bottom:10px}
  #settings .setList .setRow>i{width:34px;height:34px}
}
/* ===== END Wersja 371 ===== */""")
rep('<span id="ver">wersja 370<','<span id="ver">wersja 371<')
open(dst,'w').write(s);print('zapisano',dst)
