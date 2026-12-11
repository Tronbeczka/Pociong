# Wersja 241: większe bazowe przybliżenie mapy przy aucie (prośba użytkownika: „Bazowe przybliżenie auta powinno być większe”).
# Przybliżenie w czasie jazdy zależy od prędkości (do 25 km/h 2,8 px/m, do 50 – 2,05, do 80 – 1,5, do 110 – 1,1, szybciej 0,85; przed skrętem ×1,25).
# Teraz domyślnie wszystkie te wartości są ×1,45 (tyle, co jedno naciśnięcie „+”), a w Ustawienia → Wygląd i mapa można wybrać
# „Przybliżenie mapy w czasie jazdy”: małe (jak dotąd), średnie (nowe domyślne), duże (×2,1), bardzo duże (×3).
# Ręczne „+/−” i „do auta” działają jak dotąd – „do auta” wraca do wybranego przybliżenia. Ustawienie działa od razu, także na zdjęciach lotniczych.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  <select id="sigDens" class="sec">""","""  <select id="zoomSel" class="sec"><option value="1">Przybliżenie mapy w czasie jazdy: małe</option><option value="1.45">Przybliżenie mapy w czasie jazdy: średnie</option><option value="2.1">Przybliżenie mapy w czasie jazdy: duże</option><option value="3">Przybliżenie mapy w czasie jazdy: bardzo duże</option></select>
  <select id="sigDens" class="sec">""")
rep("""mv('look',['night','mapmode','ortoCb','ortoHrSt','theme',""","""mv('look',['night','mapmode','ortoCb','ortoHrSt','zoomSel','theme',""")
rep("""var freeCam=false,panE=0,panN=0,savedTilt=50,zoomMul=1,rotOff=0,scaleBase=1,zoomBase=17;""","""var freeCam=false,panE=0,panN=0,savedTilt=50,zoomMul=1,rotOff=0,scaleBase=1,zoomBase=17;
// Wersja 241: bazowe przybliżenie przy aucie (mnożnik przybliżenia zależnego od prędkości) – domyślnie ×1,45 (dotąd ×1), do wyboru w ustawieniach
const ZOOM_PREFS=[1,1.45,2.1,3];
var zoomPref=(()=>{try{const v=parseFloat(localStorage.getItem('zoomPref'));return ZOOM_PREFS.includes(v)?v:1.45}catch(e){return 1.45}})();""")
rep("""  scaleBase=kmh>110?.85:kmh>80?1.1:kmh>50?1.5:kmh>25?2.05:2.8;if(nav&&nav.i>0&&nav.d<170&&nav.d>5)scaleBase*=1.25;""",
"""  scaleBase=(kmh>110?.85:kmh>80?1.1:kmh>50?1.5:kmh>25?2.05:2.8)*zoomPref;if(nav&&nav.i>0&&nav.d<170&&nav.d>5)scaleBase*=1.25;   // Wersja 241: × wybrane bazowe przybliżenie""")
rep("""$('sigDens').value=sigDens;$('sigDens').onchange=""","""$('zoomSel').value=String(zoomPref);
$('zoomSel').onchange=()=>{   // Wersja 241: od razu – bez czekania na następny odczyt GPS
  const v=parseFloat($('zoomSel').value);if(!ZOOM_PREFS.includes(v))return;
  const o=zoomPref;zoomPref=v;try{localStorage.setItem('zoomPref',String(v))}catch(e){}
  scaleBase*=v/o;if(vec&&!ovw)scaleTgt=clampS(scaleBase*zoomMul);
};
$('sigDens').value=sigDens;$('sigDens').onchange=""")
rep('<span id="ver">wersja 240<','<span id="ver">wersja 241<')
open(dst,'w').write(s);print('zapisano',dst)
