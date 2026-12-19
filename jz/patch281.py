# Wersja 281: dostępność listy „Przed nami” i stopki planu trasy (przegląd axe-core 4 na 9 ekranach, w dzień i w nocy – jedyne naruszenie było tutaj):
# przewijana lista dostępna z klawiatury (fokus, opis), przejazdy na liście jako przyciski (Enter/Spacja – tablica przejazdu), górny pasek przy trasie
# jest przyciskiem (nazwa – widoczna wskazówka, opis „Przed nami – lista…”, Enter/Spacja otwiera), Escape zamyka listę, fokus wraca na pasek.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  const L=document.createElement('div');L.className='slL';""","""  const L=document.createElement('div');L.className='slL';L.tabIndex=0;L.setAttribute('aria-label','Kolejne manewry i zdarzenia na trasie');   // Wersja 281: przewijanie z klawiatury""")
rep("""      r.className='x';r.onclick=()=>{stepListClose();try{showBoard(c)}catch(e){}};   // dotknięcie – tablica przejazdu (najbliższe pociągi)""",
    """      r.className='x';r.onclick=()=>{stepListClose();try{showBoard(c)}catch(e){}};   // dotknięcie – tablica przejazdu (najbliższe pociągi)
      r.setAttribute('role','button');r.tabIndex=0;r.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();r.onclick()}};   // Wersja 281""")
rep("""  e.append(H,L);e.style.display='flex';
}""","""  e.append(H,L);e.style.display='flex';
  try{L.focus({preventScroll:true})}catch(er){}   // Wersja 281: czytnik ekranu i klawiatura od razu w liście
}""")
rep("""function stepListClose(){const e=$('stepList');if(e)e.style.display='none'}""","""function stepListClose(){const e=$('stepList');if(!e)return;const was=e.style.display==='flex';e.style.display='none';if(was&&e.contains(document.activeElement))try{$('banner').focus({preventScroll:true})}catch(er){}}   // fokus wraca na pasek (wersja 281)
// ---- Wersja 281: górny pasek przy trasie jako przycisk listy (klawiatura, czytnik ekranu); Escape zamyka listę ----
function slA11y(){
  const b=$('banner');if(!b)return;const on=!!(route&&nav&&!window.preview&&!window.browse&&bannerLv==='ok');
  if(on){if(b.getAttribute('role')!=='button'){b.setAttribute('role','button');b.tabIndex=0;b.title='Przed nami – lista kolejnych manewrów i zdarzeń na trasie'}}   // nazwa – widoczna wskazówka, opis – co otwiera
  else if(b.getAttribute('role')){b.removeAttribute('role');b.removeAttribute('tabindex');b.removeAttribute('title')}
}
setInterval(slA11y,1500);
$('banner').addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&$('banner').getAttribute('role')==='button'){e.preventDefault();$('banner').click()}});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&$('stepList').style.display==='flex'){e.preventDefault();stepListClose()}});""")
rep("#pick .pkFoot{display:block;margin:8px 2px 14px;font-size:.72rem;line-height:1.4;color:var(--u-ink2);opacity:.85;text-align:left}",
    "#pick .pkFoot{display:block;margin:8px 2px 14px;font-size:.72rem;line-height:1.4;color:var(--u-ink2);opacity:1;text-align:left}")   # stopka planu: kontrast 4,3 → 6 (bez przezroczystości; #pick p ma .72)
rep('<span id="ver">wersja 280<','<span id="ver">wersja 281<')
open(dst,'w').write(s);print('zapisano',dst)
