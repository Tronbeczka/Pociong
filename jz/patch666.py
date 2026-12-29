# Wersja 666: podsumowanie po dojechaniu do celu – „Paliwo (szacunkowo): ok. 9,4 l · ok. 58 zł” (albo energia w kWh), ze spalania i ceny z opcji paliwa
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("   ['Postoje i korki',Math.round(tr.stop/60)+' min'],['Przejazdy kolejowe',String(tr.xs.size)]].concat(tr.xw>=5?",
    "   ['Postoje i korki',Math.round(tr.stop/60)+' min'],['Przejazdy kolejowe',String(tr.xs.size)]].concat(tripFuel(tr)).concat(tr.xw>=5?")
rep("function showReport(tr,dur){",
r"""function tripFuel(tr){   // Wersja 666: [[„Paliwo (szacunkowo)”, „ok. 9,4 l · ok. 58 zł”]] – ze spalania (i ceny) z opcji paliwa; [] – brak danych albo krótka jazda
  if(!(fuel.cons>0)||!(tr.dist>=500))return [];
  const q=tr.dist/1000*fuel.cons/100,f=x=>x<10?x.toFixed(1).replace('.',','):String(Math.round(x));
  return [[(fuel.ev?'Energia':'Paliwo')+' (szacunkowo)','ok. '+f(q)+(fuel.ev?' kWh':' l')+(fuel.price>0?' · ok. '+f(q*fuel.price)+' zł':'')]];
}
function showReport(tr,dur){""")
rep('<span id="ver">wersja 665<','<span id="ver">wersja 666<')
open(dst,'w').write(s);print('zapisano',dst)
