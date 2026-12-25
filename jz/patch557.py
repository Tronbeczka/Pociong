# Wersja 557: brak zgody na lokalizację (albo brak sygnału GPS) – czytelnie w planerze: pole startu podpowiada „Start: wpisz adres (brak GPS)”
# zamiast „Twoja lokalizacja (GPS)”, pod polami komunikat z odnośnikiem „Jak włączyć lokalizację?” (dotąd instrukcja była tylko na
# banerze zasłoniętym przez planer); błąd przy „Jedź” bez startu mówi o braku zgody, a nie o „braku sygnału”; gdy zgoda zostanie
# dana w ustawieniach przeglądarki, GPS włącza się sam – bez odświeżania strony; na banerze „w planerze (pole Start)” zamiast „(pole A)”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
# a) gpsNow – błąd zależnie od przyczyny
rep("    ()=>no(new Error('brak sygnału GPS – włącz lokalizację w przeglądarce')),{enableHighAccuracy:true,timeout:10000,maximumAge:60000})})}",
    "    e=>no(new Error(e&&e.code===1?'brak zgody na lokalizację – wpisz start ręcznie albo zezwól na lokalizację w przeglądarce':'brak sygnału GPS – włącz lokalizację w przeglądarce')),{enableHighAccuracy:true,timeout:10000,maximumAge:60000})})}   /* Wersja 557: brak zgody ≠ brak sygnału */")
# b)+d)+e) błąd GPS: baner, komunikat w planerze, czuwanie nad zmianą zgody
rep("      window.gpsErr=true;setBanner('warn','Brak GPS',gpsErrText(e)+' Możesz wybrać start ręcznie (pole A).');if(e&&e.code!==1)gpsCoarse();if(!last&&!plannerShown)showPlanner()},",
    "      window.gpsErr=true;setBanner('warn','Brak GPS',gpsErrText(e)+' Możesz wpisać start ręcznie w planerze (pole „Start”).');if(e&&e.code!==1)gpsCoarse();if(!last&&!plannerShown)showPlanner();gpsPlanNote(e)},")
rep("$('start').onclick=()=>{exitPreview(true);startGps(false)};",
    """$('start').onclick=()=>{exitPreview(true);startGps(false)};
// ---- Wersja 557: brak GPS w planerze – podpowiedź w polu startu, komunikat z instrukcją, samoczynny powrót GPS po udzieleniu zgody ----
function gpsPlanNote(e){try{
  const ri=$('rinfo');if(window.phFit)window.phFit();
  const tx=e&&e.code===1?'Brak dostępu do lokalizacji – wpisz start ręcznie. ':'Brak sygnału GPS – wpisz start ręcznie albo poczekaj na sygnał. ',cur=ri&&ri.querySelector('.gpsHow');
  if(cur&&cur.parentNode.firstChild.nodeValue===tx){}   // ten sam komunikat już jest – bez ponownego ogłaszania (błąd GPS powtarza się co 20 s)
  else if(ri&&(!ri.textContent.trim()||cur)&&!F.from.pt){
    const sp=document.createElement('span'),b=document.createElement('button');
    sp.textContent=tx;
    b.type='button';b.className='gpsHow';b.textContent='Jak włączyć lokalizację?';b.onclick=()=>dlg({ic:'warn',title:'Jak włączyć lokalizację',text:gpsErrText(e),left:true,ok:'OK',no:false});
    sp.append(b);ri.replaceChildren(sp)}
  if(e&&e.code===1&&!gpsPlanNote.w&&navigator.permissions&&navigator.permissions.query){gpsPlanNote.w=1;   // zgoda dana w ustawieniach przeglądarki – GPS od razu, bez odświeżania
    navigator.permissions.query({name:'geolocation'}).then(st=>{st.addEventListener('change',()=>{if(st.state==='granted'&&window.gpsErr&&!demo){bbEv('gps','zgoda na lokalizację – ponowne włączenie GPS');startGps(true)}})}).catch(()=>{})}
}catch(er){}}
function gpsPlanOk(){try{if(window.phFit)window.phFit();const ri=$('rinfo');if(ri&&ri.querySelector('.gpsHow'))ri.textContent=''}catch(e){}}""")
# f) powrót GPS – komunikat znika, podpowiedź wraca
rep("function onPos(g){window.gpsErr=false;",
    "function onPos(g){if(window.gpsErr){window.gpsErr=false;gpsPlanOk()}window.gpsErr=false;   /* Wersja 557 */")
# c) podpowiedź w polu startu przy braku GPS
rep("  const fit=e=>{const p=P[e.id];if(!p||!cv||!e.clientWidth)return;const cs=getComputedStyle(e);",
    "  const fit=e=>{const p=e.id==='from'&&window.gpsErr?['Start: wpisz adres (brak GPS)','Start: wpisz adres']:P[e.id];if(!p||!cv||!e.clientWidth)return;const cs=getComputedStyle(e);   /* Wersja 557: brak GPS */")
# CSS: odnośnik w komunikacie
rep("/* ===== END Wersja 541 ===== */",
    "/* ===== END Wersja 541 ===== */\n/* ===== Wersja 557 ===== */\n:is(body,body.night) #pick #rinfo .gpsHow{display:inline;padding:0;margin:0;border:0;border-radius:4px;background:none;color:var(--u-acc);font:inherit;font-weight:700;text-decoration:underline;text-underline-offset:2px;cursor:pointer}\n/* ===== END Wersja 557 ===== */")
rep('<span id="ver">wersja 556<','<span id="ver">wersja 557<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
