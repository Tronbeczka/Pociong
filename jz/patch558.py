# Wersja 558: legenda „Znaki na mapie” (Ustawienia → Znaki na mapie): co oznaczają znaki przejazdów (zwykły, bez zapór i świateł, kropki z daleka),
# pociągi, fotoradary, znaki i sygnalizacja, zgłoszenia kierowców, miejsca przy trasie, szpilki i kolory korków. Ikony rysują te same funkcje
# co mapa (dostały opcjonalne płótno), więc legenda wygląda dokładnie jak mapa – także nocą i z wybranym wyglądem pociągu.
# Znajdziesz ją też w szukaniu ustawień („legenda”, „ikony”, „oznaczenia”).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
# 1) funkcje rysujące – opcjonalne płótno (domyślnie nakładka mapy, jak dotąd)
rep("const mk=$('mk'), mx=mk.getContext('2d');","const mk=$('mk'), mx=mk.getContext('2d'), mxMain=mx;   /* Wersja 558: mxMain – nakładka mapy dla funkcji rysujących na wskazanym płótnie (legenda) */")
rep("function drawXDot(o,big){   // Wersja 178: przejazd jako mała kropka (mapa oddalona albo znak nakładałby się na bliższy)\n",
    "function drawXDot(o,big,g){const mx=g||mxMain;   // Wersja 178: przejazd jako mała kropka (mapa oddalona albo znak nakładałby się na bliższy); 558: g – inne płótno\n")
rep("function drawXMark(o,rank){\n","function drawXMark(o,rank,g){const mx=g||mxMain;   /* Wersja 558: g – inne płótno (legenda) */\n")
rep("function drawTrainSkin(x,y,r,o){\n","function drawTrainSkin(x,y,r,o,g){const mx=g||mxMain;   /* Wersja 558 */\n")
rep("function startMark(x,y,k){\n","function startMark(x,y,k,g){const mx=g||mxMain;   /* Wersja 558 */\n")
rep("function pin(x,y,k,col){\n","function pin(x,y,k,col,g){const mx=g||mxMain;   /* Wersja 558 */\n")
# 2) dział ustawień
rep("</select></label></div></section>\n<section><h3><i>🔊</i>Głos i dźwięk</h3>",
    "</select></label></div></section>\n<section><h3><i>🗺️</i>Znaki na mapie</h3><div class=\"sc\" data-g=\"legend\"><div class=\"sInfo\">Tak wyglądają oznaczenia na mapie. Dane mogą być niepełne – na przejeździe zawsze patrz na znaki, sygnalizację i rogatki.</div><div id=\"lgBody\" tabindex=\"0\" role=\"region\" aria-label=\"Legenda – znaki na mapie\"></div></div></section>\n<section><h3><i>🔊</i>Głos i dźwięk</h3>")
rep("    ['look','palette','Wygląd i mapa','Motyw, noc, rozmiar interfejsu, znaki na mapie, radar',/^(Wygląd|Radar)/,''],\n",
    "    ['look','palette','Wygląd i mapa','Motyw, noc, rozmiar interfejsu, znaki na mapie, radar',/^(Wygląd|Radar)/,''],\n    ['legend','map','Znaki na mapie','Legenda: przejazdy, pociągi, fotoradary, znaki, korki, zgłoszenia',/^Znaki na mapie/,''],   /* Wersja 558 */\n")
rep("drive:['#2fb36b','#157a41'],","drive:['#2fb36b','#157a41'],legend:['#f05a4f','#b3261e'],")
rep("'🔋':'bolt','📊':'chart',","'🔋':'bolt','📊':'chart','🗺':'map',")
rep("mikrof:'polecenia glosowe',","mikrof:'polecenia glosowe',legend:'znaki na mapie',ikon:'znaki na mapie',oznacz:'znaki na mapie',symbol:'znaki na mapie',")
rep("  setCat('');\n  // ---- Wersja 283: szukanie w ustawieniach ----",
    "  {const sc0=setCat;setCat=k=>{sc0(k);if(k==='legend')try{lgRender()}catch(e){errNote('legenda',e)}}}   /* Wersja 558: legenda rysowana przy otwarciu (noc, wybrany pociąg) */\n  setCat('');\n  // ---- Wersja 283: szukanie w ustawieniach ----")
# 3) rysowanie legendy
rep("function pin(x,y,k,col,g){",
"""// ---- Wersja 558: legenda – każda ikona narysowana tą samą funkcją co na mapie ----
function lgRender(){
  const B=$('lgBody');if(!B)return;
  const dpr=Math.min(3,window.devicePixelRatio||1),S=44,pal=PAL[night?'night':'day'];
  B.style.setProperty('--lgMap',pal.bg);
  const row=(t,d,draw)=>{const r=document.createElement('div');r.className='lgRow';
    const cv=document.createElement('canvas');cv.width=Math.round(S*dpr);cv.height=Math.round(S*dpr);cv.setAttribute('aria-hidden','true');
    const c=cv.getContext('2d');if(c){c.setTransform(dpr,0,0,dpr,0,0);c.save();try{draw(c)}catch(e){}c.restore()}
    const tx=document.createElement('span'),b=document.createElement('b');b.textContent=t;tx.append(b);
    if(d){const sm=document.createElement('small');sm.textContent=d;tx.append(sm)}
    r.append(cv,tx);return r};
  const hd=t=>{const h=document.createElement('div');h.className='lgH';h.setAttribute('role','heading');h.setAttribute('aria-level','3');h.textContent=t;return h};
  const at=(sc,x,y,f)=>c=>{c.translate(x,y);c.scale(sc,sc);f(c)};
  const X=nb=>({p:{x:0,y:0,k:15/17},c:{nb},d:1e9});
  const tr=c=>{if(trainSkin!=='classic'){c.translate(22,22);c.scale(.8,.8);drawTrainSkin(0,0,11,{hd:-curRot},c);return}
    c.beginPath();c.arc(22,22,11,0,6.2832);c.fillStyle=(gKey||feedUrl)?'#f6e05e':'#fff';c.fill();c.lineWidth=3.1;c.strokeStyle='#000';c.stroke()};
  const L=[hd('Przejazdy kolejowe'),
    row('Przejazd kolejowy','Dotknij znaku, żeby zobaczyć najbliższe pociągi. Pod znakiem: odległość i za ile minut pociąg.',at(.7,20,39,c=>drawXMark(X(false),null,c))),
    row('Przejazd bez zapór i świateł','Żółte tło i napis „bez zapór!” – zwolnij i rozejrzyj się szczególnie uważnie.',at(.7,20,39,c=>drawXMark(X(true),null,c))),
    row('Przejazd widoczny z daleka','Po przybliżeniu mapy kropka zmienia się w znak.',at(1.7,22,22,c=>drawXDot(X(false),true,c))),
    row('Przejazd bez zapór – z daleka','',at(1.7,22,22,c=>drawXDot(X(true),true,c))),
    hd('Pociągi'),
    row('Pociąg','Położenie wyliczone z rozkładu jazdy i opóźnień – przybliżone.',tr),
    row('Pociąg z karty u dołu ekranu','Niebieska obwódka i nazwa: ten, który najwcześniej dojedzie do przejazdu na Twojej drodze.',c=>{tr(c);c.setTransform(dpr,0,0,dpr,0,0);c.beginPath();c.arc(22,22,17,0,6.2832);c.lineWidth=3;c.strokeStyle='#1a73e8';c.stroke()}),
    hd('Na drodze'),
    row('Fotoradar','',at(1.25,22,22,c=>camGfx(c,12,false))),
    row('Odcinkowy pomiar prędkości','Przy przybliżeniu: początek i koniec odcinka.',at(1.25,22,22,c=>camGfx(c,12,true))),
    row('Sygnalizacja świetlna','',at(1.35,22,22,c=>sgGfx(c,11,'lights'))),
    row('Znak STOP','Na trasie – tylko te, które dotyczą Twojego kierunku jazdy.',at(1.35,22,22,c=>sgGfx(c,11,'stop'))),
    row('Ustąp pierwszeństwa','',at(1.35,22,22,c=>sgGfx(c,11,'give_way'))),
    row('Przejście dla pieszych','',at(1.35,22,22,c=>sgGfx(c,11,'crossing'))),
    row('Próg zwalniający','',at(1.35,22,23,c=>sgGfx(c,11,'bump'))),
    row('Roboty drogowe na trasie','Z danych o ruchu drogowym.',at(1.35,22,23,c=>sgGfx(c,11,'works'))),
    row('Zdarzenie drogowe na trasie','Z danych o ruchu drogowym.',at(1.35,22,23,c=>sgGfx(c,11,'accident'))),
    hd('Zgłoszenia kierowców')];
  for(const k in EV_TYPES){const T=EV_TYPES[k];if(T.hid)continue;L.push(row(T.n,'',at(1.15,22,22,c=>evGfx(c,14,k))))}
  L.push(hd('Przy trasie'),
    row('Parking','Przy celu podróży.',at(1.6,22,22,c=>poiGfx(c,8.5,'parking'))),
    row('Stacja paliw','',at(1.6,22,22,c=>poiGfx(c,8.5,'fuel'))),
    row('Ładowarka do aut elektrycznych','',at(1.6,22,22,c=>poiGfx(c,8.5,'charge'))),
    row('MOP – miejsce obsługi podróżnych','',at(1.2,22,22,c=>poiGfx(c,8.5,'mop'))),
    row('Bramki – punkt poboru opłat','',at(1.6,22,22,c=>poiGfx(c,8.5,'toll'))),
    hd('Trasa'),
    row('Cel podróży','',c=>pin(22,40,.95,null,c)),
    row('Przystanek po drodze','',c=>pin(22,40,.95,'#7c4dff',c)),
    row('Start trasy','W podglądzie trasy, gdy start jest wpisany ręcznie.',c=>startMark(22,22,1.1,c)),
    row('Trasa i korki','Niebieska – ruch płynny, żółta – gęsty ruch, pomarańczowa – wolno, czerwona – korek, bordowa – stój albo droga zamknięta.',c=>{
      const C=[pal.route,JC[1],JC[2],JC[3],JC[4]];c.lineWidth=6;c.lineCap='round';
      for(let i=0;i<5;i++){c.beginPath();c.moveTo(8+i*5.6,36-i*5.6);c.lineTo(8+(i+1)*5.6,36-(i+1)*5.6);c.strokeStyle=C[i];c.stroke()}}));
  B.replaceChildren(...L);
}
function pin(x,y,k,col,g){""")
# 4) wygląd
rep("/* ===== END Wersja 557 ===== */",
"""/* ===== END Wersja 557 ===== */
/* ===== Wersja 558 ===== */
#lgBody:focus{outline:none}
#lgBody:focus-visible{outline:2px solid var(--acc);outline-offset:4px;border-radius:10px}
#lgBody .lgH{margin:16px 0 2px;font-size:.8rem;font-weight:700;color:var(--mut)}
#lgBody .lgH:first-child{margin-top:10px}
#lgBody .lgRow{display:flex;align-items:center;gap:12px;padding:8px 0;border-bottom:1px solid var(--line)}
#lgBody .lgRow:last-child{border-bottom:0}
#lgBody .lgRow canvas{flex:none;width:44px;height:44px;border-radius:12px;background:var(--lgMap,#ebe8df);box-shadow:inset 0 0 0 1px var(--line)}
#lgBody .lgRow>span{display:flex;flex-direction:column;gap:2px;min-width:0}
#lgBody .lgRow b{font-weight:600;font-size:.95rem;line-height:1.25;color:var(--tx)}
#lgBody .lgRow small{font-size:.82rem;line-height:1.35;color:var(--mut)}
/* ===== END Wersja 558 ===== */""")
rep('<span id="ver">wersja 557<','<span id="ver">wersja 558<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
