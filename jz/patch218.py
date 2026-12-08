# Wersja 218: przycisk „Dodaj aplikację do ekranu głównego” zawsze widoczny (w aplikacji z ikony – potwierdzenie), powiadomienie o nowej wersji aplikacji
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90]);s=s.replace(a,b)
rep("""function pwaBtn(){const b=$('pwaInst');if(b)b.style.display=pwaStandalone()?'none':''}""",
"""function pwaBtn(){   // Wersja 218: przycisk zawsze widoczny; w aplikacji uruchomionej z ikony – tylko potwierdzenie (dotąd był wtedy ukryty)
  const b=$('pwaInst');if(!b)return;b.style.display='';b.textContent=pwaStandalone()?'Aplikacja jest na ekranie głównym':'Dodaj aplikację do ekranu głównego';
}""")
rep("""$('pwaInst').onclick=async()=>{
  if(pwaEvt){""","""$('pwaInst').onclick=async()=>{
  if(pwaStandalone()){dlg({ic:'check',title:'Aplikacja jest na ekranie głównym',text:'Korzystasz z aplikacji uruchomionej z ikony. Nowe wersje wczytują się same – gdy jakaś będzie, aplikacja zapyta o odświeżenie.',ok:'OK',no:false});return}
  if(pwaEvt){""")
NEW=r"""
// ================= Wersja 218: powiadomienie o nowej wersji aplikacji =================
// Strona otwarta w przeglądarce potrafi zostać na starej wersji (telefon trzyma kartę w pamięci całymi dniami), więc nowe funkcje „nie przychodzą”. Aplikacja
// sprawdza mały plik wersja.json (numer opublikowanej wersji): ok. 20 s po uruchomieniu, po każdym powrocie do aplikacji (najwyżej co 30 min) i co 3 godziny.
// Gdy jest nowsza wersja, pyta o odświeżenie – nigdy w czasie nawigacji (dopiero po jej zakończeniu) ani gdy otwarte jest inne okienko. „Później” – nie pyta
// o tę wersję do następnego uruchomienia; po „Odśwież” nie pyta ponownie przez 15 min (gdyby serwer jeszcze przez chwilę podawał starą stronę).
const APPV=(()=>{const m=/(\d+)/.exec(($('ver')||{}).textContent||'');return m?+m[1]:0})();
let verAt=0,verNew=0,verSkip=0,verAsking=false;
async function verCheck(force){
  const now=Date.now();if(!force&&now-verAt<30*60e3)return;verAt=now;
  if(navigator.onLine===false||!/^https?:$/.test(location.protocol))return;
  try{const r=await fetch('wersja.json?t='+now,{cache:'no-store'});if(!r.ok)return;const j=await r.json(),v=Math.floor(+j.v||0);if(v>APPV)verNew=v}catch(e){return}
  verAsk();
}
async function verAsk(){
  if(!verNew||verNew<=verSkip||verAsking||document.hidden)return;
  if(route||window.preview)return;   // w czasie nawigacji nie przeszkadzamy
  const d=$('dlg');if(d&&d.classList.contains('open'))return;
  let la=null;try{la=JSON.parse(localStorage.getItem('verAsk')||'null')}catch(e){}
  if(la&&la.v===verNew&&Date.now()-la.at<15*60e3)return;
  verAsking=true;
  const ok=await dlg({ic:'info',title:'Nowa wersja aplikacji',text:'Jest wersja '+verNew+' (masz '+APPV+'). Odświeżyć teraz? Ustawienia i zapisane dane zostaną.',ok:'Odśwież',no:'Później'});
  verAsking=false;
  if(ok){try{localStorage.setItem('verAsk',JSON.stringify({v:verNew,at:Date.now()}))}catch(e){}location.reload()}else verSkip=verNew;
}
setTimeout(()=>verCheck(true),20000);
setInterval(()=>verCheck(false),3*3600e3);
setInterval(verAsk,60e3);   // po zakończeniu nawigacji
document.addEventListener('visibilitychange',()=>{if(!document.hidden){verCheck(false);setTimeout(verAsk,1500)}});
"""
i=s.rindex('</script>');s=s[:i]+NEW+s[i:]
rep('<span id="ver">wersja 217<','<span id="ver">wersja 218<')
open(dst,'w').write(s);print('zapisano',dst)
