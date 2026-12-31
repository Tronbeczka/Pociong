# Wersja 705: przypomnienie przed granicą (696) krótsze – okienko ma najwyżej 4 linie, a z limitami Rumunii i zdaniem o e-winiecie albo z zakazem ostrzeżeń
# o fotoradarach (Niemcy) koniec był ucięty („…”). Teraz „Limity: 50 w zabudowie, 90 poza, 130 na autostradach.” (bez dróg ekspresowych – pełne limity w ramce
# „Przepisy za granicą” w planerze) i krótkie zdanie o e-winiecie albo fotoradarach; tekst w jednej funkcji bdTx (sprawdzany na ekranie 320 px)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
i=s.index("  evToast('🏁 Za '+fmtD(d)+': '+(CTRY_NM[x.to]||x.to),'Limity prędkości: '+CTRY_LIM[x.to]+'.'");j=s.index(",null,9000);",i)+len(",null,9000);")
assert s.count("  evToast('🏁 Za '+fmtD(d)+': '+(CTRY_NM[x.to]||x.to),'Limity prędkości: '+CTRY_LIM[x.to]+'.'")==1
s=s[:i]+"  evToast('🏁 Za '+fmtD(d)+': '+(CTRY_NM[x.to]||x.to),bdTx(x.to),null,9000);   // 705: krótszy tekst (mieści się w 4 liniach)"+s[j:]
rep("""function bdAhead(al){""","""const CTRY_LIM_T={PL:'50 w zabudowie, 90 poza, 140 na autostradach',CZ:'50 w zabudowie, 90 poza, 130 na autostradach',SK:'50 w zabudowie, 90 poza, 130 na autostradach',   // Wersja 705: limity do przypomnienia przed granicą
  DE:'50 w zabudowie, 100 poza, autostrady zwykle bez limitu',AT:'50 w zabudowie, 100 poza, 130 na autostradach',HU:'50 w zabudowie, 90 poza, 130 na autostradach',
  SI:'50 w zabudowie, 90 poza, 130 na autostradach',CH:'50 w zabudowie, 80 poza, 120 na autostradach',LT:'50 w zabudowie, 90 poza, 130 na autostradach (zimą 110)',
  HR:'50 w zabudowie, 90 poza, 130 na autostradach',IT:'50 w zabudowie, 90 poza, 130 na autostradach (w deszczu 110)',BA:'50 w zabudowie, 80 poza, 130 na autostradach',
  RS:'50 w zabudowie, 80 poza, 130 na autostradach',RO:'50 w zabudowie, 90 poza, 130 na autostradach',BG:'50 w zabudowie, 90 poza, 140 na autostradach'};
function bdTx(k){   // Wersja 705: drugi wiersz przypomnienia przed granicą – limity i (Rumunia, Bułgaria) e-winieta albo (Niemcy, Szwajcaria) fotoradary
  return 'Limity: '+(CTRY_LIM_T[k]||CTRY_LIM[k]||'')+'.'+(VIG_RB[k]?' Potrzebna e‑winieta'+VIG_RB[k].ex+'.':'')+(CAM_BAN[k]?' Fotoradary: bez ostrzeżeń (zakaz).':'');   // szczegóły – w planerze
}
function bdAhead(al){""")
rep('<span id="ver">wersja 704<','<span id="ver">wersja 705<')
open(dst,'w').write(s);print('zapisano',dst)
