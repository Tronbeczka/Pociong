# Wersja 228: zdjęcia lotnicze (ortofotomapa) domyślną mapą – włączone na start; raz włączone także tym, którzy mieli je wyłączone
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("var ortoOn=LSget('ortoOn',false)===true,ortoShow=false,",
"""function ortoDefault(){   // Wersja 228: zdjęcia lotnicze są domyślną mapą. Przy pierwszym uruchomieniu tej wersji włączamy je raz wszystkim – także tym,
  // którzy wcześniej je wyłączyli; potem wybór w ustawieniach znów jest zapamiętywany (wyłączone zostają wyłączone)
  try{if(LSget('ortoDef228',false)!==true){LSput('ortoDef228',true);LSput('ortoOn',true);return true}}catch(e){}
  return LSget('ortoOn',true)===true;
}
var ortoOn=ortoDefault(),ortoShow=false,""")
rep('<span id="ver">wersja 227<','<span id="ver">wersja 228<')
open(dst,'w').write(s);print('zapisano',dst)
