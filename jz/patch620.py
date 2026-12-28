# Wersja 620: dotknięcie napisu „Strefa czystego transportu” na mapie – komunikat o strefie (miasto, od kiedy obowiązuje – jeśli dopiero
# zacznie, wymaganie) z przyciskiem „Zasady” (strona miasta w nowej karcie)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("    drawSct.lab={x:x+w/2,y:y+h/2,w,t};\n","    drawSct.lab={x:x+w/2,y:y+h/2,w,h,t,z:lab.z};\n")
rep("  else if(altTap(x,y)){}\n  else $('xBoard').style.display='none';\n};",
    "  else if(altTap(x,y)){}\n  else if(sctTap(x,y)){}   // Wersja 620: napis strefy czystego transportu\n  else $('xBoard').style.display='none';\n};")
rep("// ---- Wersja 616: podgląd miejsca w strefie",
r"""// ---- Wersja 620: dotknięcie napisu strefy na mapie – informacja i zasady miasta ----
function sctTap(x,y){
  const L=drawSct.lab;if(!L||!L.z||Math.abs(x-L.x)>L.w/2+6||Math.abs(y-L.y)>L.h/2+8)return false;
  const z=L.z,tx='Wjadą tylko auta spełniające jej wymagania (normy emisji spalin).';
  evToast('🌿 Strefa czystego transportu'+(z.city?' – '+z.city:''),(sctFut(z)?'Obowiązuje od '+sctDate(z.sd)+'. ':'')+tx,
    z.web?[['Zasady',()=>{try{window.open(z.web,'_blank','noopener')}catch(e){}}],['OK',()=>{}]]:null,10000);
  return true;
}
// ---- Wersja 616: podgląd miejsca w strefie""")
rep('<span id="ver">wersja 619<','<span id="ver">wersja 620<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
