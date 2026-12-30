# Wersja 690: Ustawienia → Jazda i bateria: „Przypominaj o e-winiecie przed płatną drogą za granicą” (domyślnie włączone; np. przy rocznej e-winiecie
# można wyłączyć) – bez przypomnienia na ekranie i głosem; informacja w planerze i pozycja na liście „Przed nami” zostają
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  <label style="font-size:.9rem"><input type="checkbox" id="sctWarn" checked> Przypominaj przed wjazdem do strefy</label>""",
    """  <label style="font-size:.9rem"><input type="checkbox" id="sctWarn" checked> Przypominaj przed wjazdem do strefy</label>
  <label style="font-size:.9rem"><input type="checkbox" id="vigWarn" checked> Przypominaj o e-winiecie przed płatną drogą za granicą</label>""")
rep("""  mv('drive',['hudBtn','eco','cvOn','mopOn','pkOn','sctOn','sctWarn']);""","""  mv('drive',['hudBtn','eco','cvOn','mopOn','pkOn','sctOn','sctWarn','vigWarn']);   /* 690: e-winieta */""")
rep("""['sctWarn',()=>{}]].forEach(([id,f])=>{""","""['sctWarn',()=>{}],['vigWarn',()=>{}]].forEach(([id,f])=>{""")
rep("""  const R=route;if(!R||!nav||window.preview||window.browse||R.vgSaid)return;""",
    """  const R=route;if(!R||!nav||window.preview||window.browse||R.vgSaid||!featOn('vigWarn'))return;   // 690: można wyłączyć w ustawieniach""")
rep('<span id="ver">wersja 689<','<span id="ver">wersja 690<')
open(dst,'w').write(s);print('zapisano',dst)
