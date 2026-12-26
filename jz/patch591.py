# Wersja 591: „Sprawdź telefon przed jazdą” – stan każdego wiersza także dla czytnika ekranu: ikona ma rolę obrazka i opis („w porządku”,
# „do sprawdzenia”, „problem”, „informacja”) – dotąd stan był tylko w kolorze i kształcie ikony (ukrytej przed czytnikiem).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("      d.innerHTML='<i>'+icoSvg(x.st==='ok'?'check':x.st==='info'?'info':'warn')+'</i><div><b></b><small></small></div>';\n",
    "      d.innerHTML='<i role=\"img\" aria-label=\"'+({ok:'w porządku',warn:'do sprawdzenia',bad:'problem',info:'informacja'}[x.st]||'')+'\">'+icoSvg(x.st==='ok'?'check':x.st==='info'?'info':'warn')+'</i><div><b></b><small></small></div>';   /* Wersja 591: stan dla czytnika ekranu */\n")
rep('<span id="ver">wersja 590<','<span id="ver">wersja 591<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
