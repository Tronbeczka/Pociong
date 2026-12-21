# Wersja 305: dotknięcie żółtego ostrzeżenia o danych u góry ekranu („brak danych o pociągach – aplikacja nie ostrzeże”, „brak internetu – pociągi tylko
# wg rozkładu…”, „zegar urządzenia chyba się spóźnia…” itd.) otwiera wyjaśnienie prostymi słowami: co to znaczy i co zrobić (stan wczytywania rozkładu,
# ustawienie czasu w telefonie), z przypomnieniem o znakach i rogatkach; pod spodem dotychczasowe techniczne szczegóły („Stan danych na żywo”: źródła,
# serwery) i „Spróbuj ponownie” (teraz ponawia też wczytanie rozkładu). Ostrzeżenie jest przyciskiem także dla czytnika ekranu i klawiatury.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  $('info').classList.toggle('warn',(!!dq&&!soft)||!!vh);""","""  $('info').classList.toggle('warn',(!!dq&&!soft)||!!vh);
  {const e=$('info'),w=e.classList.contains('warn');if(w!==(e.getAttribute('role')==='button')){if(w){e.setAttribute('role','button');e.tabIndex=0;e.title='Co oznacza to ostrzeżenie?'}else{e.removeAttribute('role');e.removeAttribute('tabindex');e.removeAttribute('title')}}}   // Wersja 305""")
rep("""function infoRefresh(){try{if(lastEvalP&&!demo)infoText(lastEvalP)}catch{}}""","""function infoRefresh(){try{if(lastEvalP&&!demo)infoText(lastEvalP)}catch{}}
// ---- Wersja 305: wyjaśnienie ostrzeżenia o danych (dotknięcie żółtego napisu u góry) ----
async function infoExplain(){
  const e=$('info');if(e.style.display==='none')return;
  if(!e.classList.contains('warn')){if(await dlg({title:'Stan danych na żywo',text:liveWhy(),left:true,ok:'Spróbuj ponownie',no:'Zamknij',ic:'info'}))liveRetry();return}   // zwykła informacja – jak dotąd
  const tx=e.textContent,L=[];
  if(/brak danych o pociągach/.test(tx)){const st=(($('ttstat')||{}).textContent||'').replace(/^Rozkład jazdy: /,'');
    L.push('Rozkład jazdy pociągów nie jest jeszcze wczytany, więc aplikacja nie ostrzeże przed pociągiem na przejeździe.','Rozkład wczytuje się sam, gdy telefon ma internet, i aplikacja ponawia próby.'+(st?' Teraz: '+st+(/[.…]$/.test(st)?'':'.'):''))}
  if(/rozkład jazdy sprzed/.test(tx))L.push('Aplikacja korzysta ze starszego rozkładu z pamięci telefonu, bo nowszego nie udało się pobrać. Pociągi mogą jeździć inaczej – aplikacja ponawia pobieranie.');
  if(/brak internetu – pociągi tylko wg rozkładu/.test(tx))L.push('Bez internetu aplikacja zna tylko rozkład jazdy. Opóźnień nie widać, więc pociąg może przyjechać wcześniej albo później, niż pokazuje aplikacja.');
  if(/brak danych o opóźnieniach/.test(tx))L.push('Serwer opóźnień nie odpowiada. Pociągi są pokazywane według rozkładu, więc godziny mogą się różnić od rzeczywistych.');
  if(/opóźnienia pociągów sprzed/.test(tx))L.push('Ostatnie dane o opóźnieniach są nieaktualne, więc godziny pociągów mogą się różnić. Aplikacja ponawia pobieranie.');
  if(/zegar urządzenia/.test(tx))L.push('Godzina w telefonie różni się od godziny serwera, więc czasy pociągów mogą być przesunięte. Włącz automatyczne ustawianie daty i godziny w ustawieniach telefonu.');
  if(/nie udało się pobrać przejazdów/.test(tx))L.push('Lista przejazdów kolejowych na trasie się nie pobrała – aplikacja ponawia próby. Sprawdź połączenie z internetem.');
  if(/dane o pociągach nieaktualne/.test(tx))L.push('Dane o pociągach dawno się nie odświeżyły – sprawdź połączenie z internetem.');
  if(/głos zablokowany/.test(tx))L.push('Przeglądarka zablokowała mowę. Dotknij dowolnego miejsca na ekranie – komunikaty głosowe znowu zadziałają.');
  if(/problem z wczytaniem mapy/.test(tx))L.push('Mapa nie wczytała się w całości – aplikacja ponawia próby.');
  if(/brak danych o ruchu/.test(tx))L.push('Dane o korkach są chwilowo niedostępne – trasa jest liczona bez nich.');
  if(!L.length)L.push(tx.charAt(0).toUpperCase()+tx.slice(1)+'.');
  L.push('Na przejeździe zawsze patrz na znaki, sygnalizację i rogatki.');
  let det='';try{det=liveWhy()}catch(er){}   // dawne okienko „Stan danych na żywo” – teraz jako szczegóły pod wyjaśnieniem
  if(await dlg({ic:'warn',title:'Co oznacza to ostrzeżenie?',text:L.join('\\n\\n')+(det?'\\n\\nSzczegóły:\\n'+det:''),left:true,ok:'Spróbuj ponownie',no:'Zamknij'})){
    liveRetry();if(!gtfs&&!gKey&&!ttBusy&&!demo)loadTimetable(false)}
}
$('info').addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&$('info').getAttribute('role')==='button'){e.preventDefault();infoExplain()}});""")
rep("""{const el=$('info');if(el)el.onclick=async()=>{
  if(el.style.display==='none')return;
  if(await dlg({title:'Stan danych na żywo',text:liveWhy(),left:true,ok:'Spróbuj ponownie',no:'Zamknij',ic:'info'}))liveRetry();
}}""","""{const el=$('info');if(el)el.onclick=()=>{if(el.style.display!=='none')infoExplain()}}   // Wersja 305: wyjaśnienie ostrzeżenia, a pod nim dawny „Stan danych na żywo” (dotąd same szczegóły techniczne)""")
rep("""/* ===== END Wersja 299 ===== */""","""/* ===== END Wersja 299 ===== */
/* ===== Wersja 305: ostrzeżenie o danych – dotknięcie wyjaśnia ===== */
#info.warn{pointer-events:auto;cursor:pointer}
/* ===== END Wersja 305 ===== */""")
rep('<span id="ver">wersja 304<','<span id="ver">wersja 305<')
open(dst,'w').write(s);print('zapisano',dst)
