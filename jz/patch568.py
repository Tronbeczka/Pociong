# Wersja 568: ekran włączony w czasie jazdy – blokada wygaszania (Screen Wake Lock) ponawiana, gdy system ją zwolni przy widocznej stronie
# (np. tryb oszczędzania baterii), a gdy przeglądarka w ogóle jej nie ma (iPhone z iOS 15 – 16.3, starsze przeglądarki) – przy starcie
# jazdy wyraźna wskazówka, jak ustawić wygaszanie ekranu w telefonie (pierwszy raz okno, potem krótki komunikat raz na uruchomienie).
# Dotąd na takich telefonach ekran gasł po 30 s – 5 min, przeglądarka wstrzymywała GPS i ostrzeżenia o pociągach nie docierały, bez
# żadnej informacji. Odmowa blokady przez przeglądarkę (rzadka, np. przy oszczędzaniu baterii) – jak dotąd bez okna, tylko w dzienniku jazdy.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  if(!quiet)beep();try{if(navigator.wakeLock)await navigator.wakeLock.request('screen')}catch(e){}",
    "  if(!quiet)beep();await wakeOn(!quiet);   /* Wersja 568 */")
rep("async function startGps(quiet){",
    """// ---- Wersja 568: ekran włączony w czasie jazdy (Screen Wake Lock z ponawianiem; bez niej – wskazówka, jak ustawić wygaszanie ekranu) ----
let wlS=null,wlWarned=false;
async function wakeOn(user){   // user: start jazdy dotknięciem – tylko wtedy wskazówka
  if(!navigator.wakeLock){if(user)wakeWarn();return false}
  if(wlS&&!wlS.released)return true;
  try{const S=await navigator.wakeLock.request('screen');wlS=S;
    S.addEventListener('release',()=>{if(wlS===S)wlS=null;   // system zwolnił blokadę – przy widocznej stronie w czasie jazdy prosimy znowu
      setTimeout(()=>{if(document.visibilityState==='visible'&&watchId!=null&&!wlS)wakeOn(false)},1000)});
    return true}
  catch(e){if(user)try{bbEv('ekran','blokada wygaszania odrzucona: '+((e&&e.name)||e))}catch(er){}return false}   // odmowa (rzadka) – jak dotąd bez okna
}
function wakeWarn(){
  if(wlWarned||demo)return;wlWarned=true;
  const t1='Ekran może się wygasić w czasie jazdy',
    t2='Ta przeglądarka nie potrafi sama utrzymać włączonego ekranu. Gdy ekran zgaśnie, GPS się zatrzyma i ostrzeżenia o pociągach nie dotrą. '
      +(isIOS()?'Na czas jazdy ustaw: Ustawienia → Ekran i jasność → Blokada automatyczna → Nigdy.':'Na czas jazdy ustaw dłuższy czas wygaszania ekranu w ustawieniach telefonu (Wyświetlacz → Wygaszanie ekranu).');
  try{bbEv('ekran','brak blokady wygaszania w przeglądarce – wskazówka')}catch(e){}
  if(!LSget('wlInfo',false)){LSput('wlInfo',true);dlg({ic:'warn',title:t1,text:t2,left:true,ok:'Rozumiem',no:false})}   // pierwszy raz – okno
  else note(t1,t2);
}
async function startGps(quiet){""")
rep("    try{if(navigator.wakeLock&&watchId!=null)navigator.wakeLock.request('screen').catch(()=>{})}catch(e){}\n    if(hiddenAt&&Date.now()-hiddenAt>15000",
    "    if(watchId!=null)wakeOn(false);   /* Wersja 568: po powrocie do aplikacji – blokada wygaszania od nowa */\n    if(hiddenAt&&Date.now()-hiddenAt>15000")
rep('<span id="ver">wersja 567<','<span id="ver">wersja 568<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
