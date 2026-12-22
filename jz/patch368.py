# Wersja 368: podgląd manewru z listy „Przed nami” – podpis, co widać na mapie: „Podgląd: Skręć w lewo” + „Świdnicka · za 930 m · mapa sama wróci
# do jazdy” (na pasku u góry nadal jest bieżąca wskazówka, więc bez podpisu nie było jasne, które skrzyżowanie pokazuje mapa)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""      r.onclick=()=>{stepListClose();try{ptFly(q[0],q[1])}catch(e){}};""",
    """      r.onclick=()=>{const t1=(T.querySelector('b')||{}).textContent||'',sub=(T.querySelector('small')||{}).textContent||'',dd=D.textContent;stepListClose();
        let ok=false;try{ok=ptFly(q[0],q[1])}catch(e){}
        if(ok)try{evToast('📍 Podgląd: '+t1,[sub,dd?'za '+dd:'','mapa sama wróci do jazdy'].filter(Boolean).join(' · '),null,5000)}catch(e){}};   /* Wersja 368: co pokazuje mapa */""")
rep('<span id="ver">wersja 367<','<span id="ver">wersja 368<')
open(dst,'w').write(s);print('zapisano',dst)
