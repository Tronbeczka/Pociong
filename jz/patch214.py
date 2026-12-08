# Wersja 214: aplikacja na ekranie głównym (PWA) – opis aplikacji i ikony, service worker (strona z sieci, bez sieci z pamięci telefonu), przycisk „Dodaj do ekranu głównego”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90]);s=s.replace(a,b)
rep('<meta name="theme-color" content="#0f7a3e">','''<meta name="theme-color" content="#0f7a3e">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" sizes="48x48" href="ikony/favicon-48.png">
<link rel="apple-touch-icon" href="ikony/apple-touch-icon.png">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Przejazd">
<meta name="apple-mobile-web-app-status-bar-style" content="default">''')
rep('''  <button id="about" class="sec">O dokładności danych</button>''','''  <button id="about" class="sec">O dokładności danych</button>
  <button id="pwaInst" class="sec">Dodaj aplikację do ekranu głównego</button>''')
rep("""  mv('about',['about','report','bbList']);""","""  mv('about',['about','pwaInst','report','bbList']);""")
NEW=r"""
// ================= Wersja 214: aplikacja na ekranie głównym =================
// Opis aplikacji (manifest.webmanifest) i ikony pozwalają dodać ją do ekranu głównego: uruchamia się wtedy z ikony, bez paska przeglądarki. Service worker (sw.js)
// trzyma w telefonie kopię strony: z siecią zawsze ładuje się najnowsza wersja, bez sieci – zapisana. Przycisk w Ustawieniach → O aplikacji: na Androidzie
// (Chrome, Edge, Samsung) otwiera okno instalacji przeglądarki, gdzie indziej (iPhone – Safari) mówi, jak dodać ikonę; w uruchomionej z ikony aplikacji jest ukryty.
let pwaEvt=null;
function pwaStandalone(){try{return navigator.standalone===true||matchMedia('(display-mode: standalone)').matches||matchMedia('(display-mode: fullscreen)').matches}catch(e){return false}}
function pwaBtn(){const b=$('pwaInst');if(b)b.style.display=pwaStandalone()?'none':''}
window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();pwaEvt=e;pwaBtn()});
window.addEventListener('appinstalled',()=>{pwaEvt=null;pwaBtn();note('Aplikacja jest na ekranie głównym','Uruchamiaj ją z ikony – otworzy się bez paska przeglądarki.')});
$('pwaInst').onclick=async()=>{
  if(pwaEvt){const e=pwaEvt;pwaEvt=null;try{await e.prompt();await e.userChoice}catch(err){}pwaBtn();return}
  const ua=navigator.userAgent||'',ios=/iPhone|iPad|iPod/.test(ua)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
  dlg({ic:'info',title:'Dodaj do ekranu głównego',left:true,ok:'Rozumiem',no:false,text:ios?
    'W Safari dotknij „Udostępnij” (kwadrat ze strzałką w górę), przewiń w dół i wybierz „Do ekranu początkowego”, potem „Dodaj”.':
    'W menu przeglądarki (⋮ w prawym górnym rogu) wybierz „Zainstaluj aplikację” albo „Dodaj do ekranu głównego”.'});
};
pwaBtn();
if('serviceWorker' in navigator&&(location.protocol==='https:'||location.hostname==='localhost'||location.hostname==='127.0.0.1')){
  const reg=()=>{try{navigator.serviceWorker.register('sw.js').catch(()=>{})}catch(e){}};
  if(document.readyState==='complete')reg();else window.addEventListener('load',reg);
}
"""
# na końcu głównego skryptu
i=s.rindex('</script>');s=s[:i]+NEW+s[i:]
rep('<span id="ver">wersja 213<','<span id="ver">wersja 214<')
open(dst,'w').write(s);print('zapisano',dst)
