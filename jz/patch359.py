# Wersja 359: propozycja dodania aplikacji do ekranu głównego – raz, przy trzecim uruchomieniu w przeglądarce (nie z ikony), gdy auto stoi, nie ma
# trasy i ekran jest wolny: „Dodaj aplikację do ekranu głównego” z przyciskami „Dodaj” (okno instalacji przeglądarki, na iPhonie – instrukcja)
# i „Nie teraz”. Z ikony aplikacja działa na pełnym ekranie, bez paska przeglądarki, a „Wstecz” i wygaszanie ekranu zachowują się pewniej;
# dotąd jedyną drogą był przycisk w ustawieniach („O aplikacji”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("['🏥','hosp','info'],['💊','pill','info']];","['🏥','hosp','info'],['💊','pill','info'],['📲','down','info']];")
rep("""window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();pwaEvt=e;pwaBtn()});""","""window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();pwaEvt=e;pwaBtn()});
// Wersja 359: propozycja dodania do ekranu głównego – raz, przy trzecim uruchomieniu w przeglądarce, gdy auto stoi i ekran jest wolny
{
  let n=0;try{n=(+localStorage.getItem('runs')||0)+1;localStorage.setItem('runs',String(n))}catch(e){}
  const ios=()=>{const ua=navigator.userAgent||'';return /iPhone|iPad|iPod/.test(ua)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1)};
  let k=0;
  window.pwaAskTry=()=>{   // true – pokazano albo nie ma czego proponować (koniec prób)
    try{
      if(pwaStandalone()||LSget('pwaAsk',0)||n<3)return true;
      if(!pwaEvt&&!ios())return true;   // przeglądarka nie pozwala zainstalować (np. aplikacja już jest albo przeglądarka tego nie obsługuje)
      if(route||window.preview||window.browse||demo||uiBusy())return false;
      const g=typeof gpsOk!=='undefined'&&gpsOk;if(g&&Date.now()-g.t<15000&&(g.speed||0)>3)return false;   // w czasie jazdy – później
      LSput('pwaAsk',Date.now());
      evToast('📲 Dodaj aplikację do ekranu głównego','Uruchomisz ją jednym dotknięciem, na pełnym ekranie, bez paska przeglądarki.',[['Dodaj',()=>$('pwaInst').click()],['Nie teraz',()=>{}]],15000);
      return true;
    }catch(e){return true}
  };
  const loop=()=>{if(window.pwaAskTry()||++k>24)return;setTimeout(loop,5000)};   // najwyżej ok. 2 min prób, potem przy następnym uruchomieniu
  setTimeout(loop,20000);
}""")
rep('<span id="ver">wersja 358<','<span id="ver">wersja 359<')
open(dst,'w').write(s);print('zapisano',dst)
