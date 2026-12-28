# Wersja 617: przyciski podglądu miejsca („Prowadź tutaj”, „Zapisz to miejsce”, „Wróć do mojej pozycji (GPS)”) nie nachodzą na siebie –
# dotąd każdy miał najwyżej połowę szerokości ekranu (left:50%), dłuższy napis łamał się na dwie linie i przycisk zachodził na sąsiedni
# (o 9 px na 390 px szerokości, o 29 px na 320 px); teraz szerokość według napisu (najwyżej między kolumnami przycisków mapy), na wąskim
# ekranie mniejsza czcionka,
# a gdy napis i tak się zawinie (np. duży interfejs na wąskim ekranie) – wyższe przyciski przesuwają się w górę (brwStack)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("/* ===== END Wersja 612 ===== */",
    "/* ===== END Wersja 612 ===== */\n/* ===== Wersja 617: przyciski podglądu miejsca nie nachodzą na siebie ===== */\n"
    "#brwGo,#brwFav,#brwBack{width:max-content;max-width:calc(100vw - 148px);box-sizing:border-box}   /* między kolumnami przycisków mapy (po ok. 74 px z każdej strony) */\n"
    "body.ui1 #brwGo,body.ui1 #brwFav,body.ui1 #brwBack{max-width:calc((100vw - 148px)/1.15)}\n"
    "body.ui2 #brwGo,body.ui2 #brwFav,body.ui2 #brwBack{max-width:calc((100vw - 148px)/1.3)}\n"
    "@media (max-width:360px){#brwGo,#brwFav,#brwBack{font-size:.94rem;padding-left:16px;padding-right:16px}}\n"
    "/* ===== END Wersja 617 ===== */")
rep("  try{sctPlace(it)}catch(e){}   // Wersja 616: miejsce w strefie czystego transportu\n",
    "  try{sctPlace(it)}catch(e){}   // Wersja 616: miejsce w strefie czystego transportu\n"
    "  setTimeout(()=>{try{brwStack()}catch(e){}},420);   // Wersja 617: przyciski bez nachodzenia (po animacji wejścia – położenia bez przesunięcia)\n")
rep("function enterBrowse(it){\n",
r"""// Wersja 617: przyciski podglądu jeden nad drugim, bez nachodzenia – według faktycznej wysokości (zawinięty napis, powiększony interfejs)
function brwStack(){
  if(!window.browse)return;
  const A=$('brwBack'),B=$('brwFav'),C=$('brwGo');if(!A||!B||!C)return;
  B.style.bottom='';C.style.bottom='';   // najpierw położenie z arkusza stylów
  const z=e=>{const v=parseFloat(getComputedStyle(e).zoom);return isFinite(v)&&v>0?v:1};
  const put=(lo,up)=>{if(getComputedStyle(lo).display==='none'||getComputedStyle(up).display==='none')return;
    const a=lo.getBoundingClientRect(),b=up.getBoundingClientRect();if(b.bottom>a.top-8)up.style.bottom=((innerHeight-a.top+10)/z(up))+'px'};
  put(A,B);put(B,C);
}
addEventListener('resize',()=>{if(window.browse)setTimeout(()=>{try{brwStack()}catch(e){}},120)});
function enterBrowse(it){
""")
rep("setTimeout(()=>{$('brwFav').innerHTML=icoSvg('star')+'Zapisz to miejsce'},1500);",
    "setTimeout(()=>{$('brwFav').innerHTML=icoSvg('star')+'Zapisz to miejsce';try{brwStack()}catch(e){}},1500);")
rep('<span id="ver">wersja 616<','<span id="ver">wersja 617<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
