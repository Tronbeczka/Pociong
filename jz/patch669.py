# Wersja 669: planer – przy każdej trasie (także alternatywnej) koszt paliwa „· paliwo ok. 58 zł” (energia: „· prąd ok. 12 zł”), gdy w opcjach paliwa jest spalanie i cena
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("      (isFinite(r.duration)?' · <span class=\"arr\" data-dur=\"'+Math.round(r.duration)+'\">przyjazd '+altArr(r.duration)+'</span>':'');   // Wersja 400; 411: odświeżana",
    "      (isFinite(r.duration)?' · <span class=\"arr\" data-dur=\"'+Math.round(r.duration)+'\">przyjazd '+altArr(r.duration)+'</span>':'')+altFuel(r);   // Wersja 400; 411: odświeżana; 669: koszt paliwa")
rep("function fuelNeedTxt(n){",
    "function altFuel(r){   // Wersja 669: „ · paliwo ok. 58 zł” przy trasie w planerze (długość trasy × spalanie × cena); '' – brak spalania albo ceny\n"
    "  if(!(fuel.cons>0&&fuel.price>0)||!r||!(r.distance>0))return '';const z=r.distance/1000*fuel.cons/100*fuel.price;\n"
    "  return ' · '+(fuel.ev?'prąd':'paliwo')+' ok. '+(z<10?z.toFixed(1).replace('.',','):String(Math.round(z)))+' zł'}\n"
    "function fuelNeedTxt(n){")
rep("  fuelSave();fuelPlan();\n});","  fuelSave();fuelPlan();try{renderAlts()}catch(e){}   // 669: koszt przy trasach od razu\n});")
rep("$('fuelType').onchange=()=>{fuel.ev=$('fuelType').value==='1';fuelSave();evUI();fuelPlan()};","$('fuelType').onchange=()=>{fuel.ev=$('fuelType').value==='1';fuelSave();evUI();fuelPlan();try{renderAlts()}catch(e){}};   // 669")
rep('<span id="ver">wersja 668<','<span id="ver">wersja 669<')
open(dst,'w').write(s);print('zapisano',dst)
