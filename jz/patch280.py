# Wersja 280: „Co nowego” – po aktualizacji raz krótka lista najważniejszych nowości od ostatnio widzianej wersji (gdy aplikacja spokojnie czeka:
# bez trasy, podglądu i innych okienek), a na żądanie w ustawieniach („O aplikacji” → „Co nowego w aplikacji”). Wiele funkcji z ostatnich wersji
# (lista „Przed nami”, „W pobliżu”, udostępnianie, skróty, polecenia głosowe) było do odkrycia tylko przypadkiem.
# Nowa instalacja – bez listy (wystarcza wstęp); dotychczasowy użytkownik bez zapisanej wersji – nowości od wersji 261.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""<section><h3><i>ℹ️</i>O aplikacji</h3><div class="sc" data-g="about"><div class="sInfo">Przejazd – alert kolejowy. Ostrzeżenia o pociągach na przejazdach kolejowych na Twojej trasie. To wsparcie, nie zabezpieczenie – zawsze rozglądaj się na przejeździe.</div></div></section>""",
    """<section><h3><i>ℹ️</i>O aplikacji</h3><div class="sc" data-g="about"><div class="sInfo">Przejazd – alert kolejowy. Ostrzeżenia o pociągach na przejazdach kolejowych na Twojej trasie. To wsparcie, nie zabezpieczenie – zawsze rozglądaj się na przejeździe.</div><button id="newsOpen" class="sec" type="button">✨ Co nowego w aplikacji</button></div></section>""")
rep("""setInterval(verAsk,60e3);   // po zakończeniu nawigacji""","""setInterval(verAsk,60e3);   // po zakończeniu nawigacji
// ---- Wersja 280: „Co nowego” ----
const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [280,'Ta lista – po każdej większej aktualizacji; zawsze w ustawieniach: „O aplikacji” → „Co nowego”'],
 [279,'Bez internetu: jasny komunikat zamiast powtarzanego „Szukam nowej trasy”; gdy sieć wraca – nowa trasa od razu'],
 [278,'Na długim odcinku: „Proszę jechać autostradą A4 przez 16 kilometrów”; bez zbędnego „jedź prosto” przy zmianie nazwy ulicy'],
 [276,'Mniej fałszywych ostrzeżeń „kończy się prawy pas” na drogach szybkiego ruchu'],
 [275,'Pominięty przystanek: komunikat i „Wróć do przystanku” – trasa sama do niego nie zawraca'],
 [274,'Szukanie miejsca w czasie jazdy nie kończy trasy – „Dodaj przystanek” albo „Nowy cel”'],
 [272,'Jazda pod prąd trasy (zawrócenie, druga jezdnia) – nowa trasa po kilkudziesięciu metrach'],
 [271,'Skróty pod ikoną aplikacji (przytrzymaj ją na ekranie głównym): Do domu, Do pracy, Szukaj, Auto'],
 [270,'„Udostępnij → Przejazd” – miejsca z Map Google, Waze, Map Apple i wiadomości'],
 [269,'Polecenia głosowe „powtórz” i „co przed nami”'],
 [268,'„W pobliżu” w wyszukiwarce: stacje paliw, ładowarki, parkingi'],
 [266,'Dotknij górnego paska: „Przed nami” – manewry, przejazdy z możliwym pociągiem, korki, fotoradary, bramki'],
 [265,'„…, a zaraz potem…” – dwa manewry w jednej zapowiedzi; po której stronie jest cel'],
 [262,'„Po drodze” w wyszukiwarce w czasie jazdy: stacje, ładowarki, MOP-y, parking przy celu'],
 [261,'Przy dużej prędkości zapowiedzi z wyprzedzeniem (2 km, 1 km)'],
];
function newsShow(seen){   // seen – ostatnio widziana wersja (0 – wszystko)
  const L=NEWS.filter(x=>x[0]>seen).sort((a,b)=>b[0]-a[0]),top=L.slice(0,7);
  if(!top.length)return Promise.resolve(false);
  const items=top.map(x=>x[1]).concat(L.length>top.length?['…i więcej drobniejszych poprawek']:[]);
  const pr=dlg({ic:'info',title:'Co nowego w aplikacji',text:items.map(x=>'• '+x).join('\\n'),left:true,ok:'OK',no:false});
  const P=$('dlgP');if(P){P.textContent='';P.style.whiteSpace='normal';for(const x of items){const sp=document.createElement('span');sp.className='nw';sp.textContent=x;P.append(sp)}}   // punkty z odstępem i kropką w kolorze akcentu
  return pr;
}
(function(){   // raz po aktualizacji
  let seen=LSget('seenVer',0);
  if(!seen){let intro=false;try{intro=localStorage.getItem('intro1')==='1'}catch(e){}if(!intro){LSput('seenVer',APPV);return}seen=260}
  if(seen>=APPV||!NEWS.some(x=>x[0]>seen))return;
  let n=0;const iv=setInterval(()=>{
    if(++n>200){clearInterval(iv);return}   // do 10 min – potem przy następnym uruchomieniu
    if(route||window.preview||window.browse||document.hidden||uiBusy()||$('dlg').classList.contains('open')||$('evToast').style.display==='block')return;
    clearInterval(iv);newsShow(seen).then(()=>LSput('seenVer',APPV));
  },3000);
})();
$('newsOpen').onclick=()=>newsShow(0);""")
rep("""  if($('evToast').style.display==='block'&&$('evB').children.length)return true;   // Wersja 274: na ekranie pytanie z przyciskami – podpowiedzi i komunikaty czekają""",
    """  if($('evToast').style.display==='block'&&$('evB').children.length)return true;   // Wersja 274: na ekranie pytanie z przyciskami – podpowiedzi i komunikaty czekają
  if($('dlg').classList.contains('open'))return true;   // Wersja 280: otwarte okienko (np. „Co nowego”) – podpowiedzi czekają""")
css="""/* ===== Wersja 280: „Co nowego” ===== */
#dlg p .nw{display:block;position:relative;padding-left:16px;margin:0 0 9px;text-align:left}
#dlg p .nw:last-child{margin-bottom:0}
#dlg p .nw::before{content:'';position:absolute;left:3px;top:.6em;width:6px;height:6px;border-radius:50%;background:var(--u-acc,#1a73e8)}
/* ===== END Wersja 280 ===== */
"""
rep("""/* ===== END Wersja 272 ===== */
""","""/* ===== END Wersja 272 ===== */
"""+css)
rep('<span id="ver">wersja 279<','<span id="ver">wersja 280<')
open(dst,'w').write(s);print('zapisano',dst)
