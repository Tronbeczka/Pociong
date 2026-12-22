# Wersja 369: planowanie trasy z telefonem w poziomie – po wyznaczeniu trasy dwie kolumny: po lewej adresy i opcje, po prawej wynik (czas,
# odległość, trasy do wyboru, przejazdy, pogoda); dotąd przy 640×360 wynik był dopiero po przewinięciu pod przyciskiem „Jedź”. Bez trasy i w pionie –
# jak dotąd (jedna kolumna; przeglądarki bez :has() – też jedna kolumna)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 355 ===== */""","""/* ===== END Wersja 355 ===== */
/* ===== Wersja 369: planowanie w poziomie – dwie kolumny po wyznaczeniu trasy ===== */
#rtL,#rtR{display:contents}
@media (orientation:landscape) and (max-height:540px){
  :is(body,body.night) #pick .box:has(#rinfo:not(:empty)){max-width:min(calc(100% - 2*max(env(safe-area-inset-left,0px),env(safe-area-inset-right,0px))),940px)}   /* poza wcięciem ekranu (wersja 239) */
  #rt:has(#rinfo:not(:empty)){display:flex;gap:22px;align-items:flex-start}
  #rt:has(#rinfo:not(:empty))>#rtL,#rt:has(#rinfo:not(:empty))>#rtR{display:block;flex:1 1 0;min-width:0}
  #rt:has(#rinfo:not(:empty))>#rtR>#rinfo{margin-top:0}
}
/* ===== END Wersja 369 ===== */""")
rep("""  <div id="rt">\n""","""  <div id="rt"><div id="rtL">\n""")
rep("""    <div id="rinfo"></div><div id="altlist"></div>""","""    </div><div id="rtR"><div id="rinfo"></div><div id="altlist"></div>""")
rep("""<small id="dlst"></small>\n  </div>\n  <div class="row" id="goRow">""","""<small id="dlst"></small></div>\n  </div>\n  <div class="row" id="goRow">""")
rep("""rt=$('rt');if(pc&&lb&&lb.classList.contains('lbl')&&rt){rt.append(lb,pc);""","""rt=$('rt');if(pc&&lb&&lb.classList.contains('lbl')&&rt){($('rtR')||rt).append(lb,pc);""")
rep('<span id="ver">wersja 368<','<span id="ver">wersja 369<')
open(dst,'w').write(s);print('zapisano',dst)
