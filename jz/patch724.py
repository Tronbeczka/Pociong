# Wersja 724: karta trasy w planerze – znaczek „Zielona Karta” (jak „E-winieta”: kolor ostrzeżenia, w podpowiedzi kraje), gdy trasa prowadzi przez kraj,
# w którym polskie OC wystarcza tylko z Zieloną Kartą (GC_C: Macedonia Północna, Albania) – ostrzeżenie widoczne od razu, bez rozwijania ramki
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""(sctAv.includes(r)?'<em class="tg sct" title="Trasa omija strefę czystego transportu">'+icoSvg('leaf')+'Omija strefę</em>':'');   /* 552; 623 */""",
    """(sctAv.includes(r)?'<em class="tg sct" title="Trasa omija strefę czystego transportu">'+icoSvg('leaf')+'Omija strefę</em>':'')+
      (g=>g?'<em class="tg toll" title="Zielona Karta: '+g+'">Zielona Karta</em>':'')(((ctryList(r)||{}).L||[]).filter(k=>GC_C[k]).map(k=>CTRY_NM[k]).join(', '));   /* 552; 623; 724: Zielona Karta */""")
rep('<span id="ver">wersja 723<','<span id="ver">wersja 724<')
open(dst,'w').write(s);print('zapisano',dst)
