# Wersja 348: przycisk „Wstecz” na Androidzie (i gest cofania) zamyka otwarte okno – od wierzchniego: okno pytania, HUD, osiągnięcia, ustawienia
# (z kategorii najpierw do listy), „Przed nami”, zgłoszenia, wyszukiwarka, historia/statystyki, karta przejazdu i „Gdzie jestem”, szybkie
# ustawienia, planowanie trasy, podgląd miejsca lub trasy. Dotąd „Wstecz” od razu zamykało całą aplikację (koniec ostrzeżeń o pociągach),
# także gdy chciało się tylko zamknąć np. ustawienia. Bez otwartych okien pierwsze „Wstecz” tylko podpowiada („Naciśnij Wstecz jeszcze raz…”),
# drugie w ciągu 3 s zamyka aplikację – przypadkowe dotknięcie w czasie jazdy nie wyłącza ostrzeżeń
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  if(vec&&vecData)$('attr').textContent=vecAttr();
}}}
</script>""","""  if(vec&&vecData)$('attr').textContent=vecAttr();
}}}
// ---- Wersja 348: przycisk „Wstecz” (Android, gest cofania) zamyka otwarte okno, zamiast zamykać aplikację ----
{
  const sh=id=>{const e=$(id);return !!e&&getComputedStyle(e).display!=='none'},op=id=>{const e=$(id);return !!e&&e.classList.contains('open')};
  const P=[   // [otwarte?, zamknij] – od wierzchniego
    [()=>sh('hud'),()=>$('hudX').click()],
    [()=>op('dlg'),()=>{const n=$('dlgNo');(n.style.display==='none'?$('dlgOk'):n).click()}],
    [()=>op('achv'),()=>$('achBack').click()],
    [()=>op('settings'),()=>$('setBack').click()],   // z kategorii – do listy, z listy – zamyka
    [()=>sh('stepList'),()=>stepListClose()],
    [()=>sh('repSheet'),()=>$('repCancel').click()],
    [()=>sh('srchBox'),()=>$('srchX').click()],
    [()=>sh('histbox'),()=>{$('histbox').style.display='none'}],
    [()=>sh('xBoard'),()=>{const B=$('xBoard'),x=$('xBoardX');if(x&&B.contains(x))x.click();else B.style.display='none'}],
    [()=>op('qs'),()=>$('qs').classList.remove('open')],
    [()=>sh('pick'),()=>$('pickx').click()],
    [()=>op('menu'),()=>$('menu').classList.remove('open')],
    [()=>!!window.browse&&sh('brwBack'),()=>$('brwBack').click()],
    [()=>!!window.preview&&!window.browse,()=>$('closeNav').click()],   // podgląd trasy z wybranego startu – z powrotem do planowania
  ];
  const top=()=>P.find(p=>{try{return p[0]()}catch(e){return false}});
  // wpis w historii dodajemy dopiero po pierwszym dotknięciu – Chrome pomija przy cofaniu wpisy dodane bez udziału użytkownika
  const act=()=>{try{return !navigator.userActivation||navigator.userActivation.hasBeenActive}catch(e){return true}};
  const mine=()=>{try{return !!(history.state&&history.state.ppBack)}catch(e){return false}};
  let skip=0,exitT=0;
  const sync=()=>{
    if(!act())return;
    const need=!!top()||Date.now()>exitT;
    if(need&&!mine()){try{history.pushState({ppBack:1},'')}catch(e){}}
    else if(!need&&mine()){skip++;setTimeout(()=>{skip=0},1500);try{history.back()}catch(e){skip=0}}
  };
  addEventListener('popstate',e=>{
    if(skip>0){skip--;return}
    if(e.state&&e.state.ppBack)return;   // „Dalej” w przeglądarce
    const p=top();
    if(p){try{p[1]()}catch(er){}}
    else{exitT=Date.now()+3000;try{evToast('Naciśnij Wstecz jeszcze raz, aby zamknąć aplikację',watchId!=null?'Ostrzeżenia o pociągach przestaną działać.':'',null,3000)}catch(er){}}
    setTimeout(sync,60);
  });
  setInterval(sync,350);window.backSync=sync;
}
</script>""")
rep('<span id="ver">wersja 347<','<span id="ver">wersja 348<')
open(dst,'w').write(s);print('zapisano',dst)
