# Wersja 728: jazda z przyczepą (Ustawienia → Samochód; domyślnie wyłączona) – znak ograniczenia prędkości z limitem dla zestawu (niższym z limitu drogi
# i limitu auta z przyczepą) i znaczkiem przyczepy; upomnienia i zapowiedzi zmian limitu według limitu zestawu. W Polsce (art. 20 ust. 3 PoRD): 80 na
# autostradach, drogach ekspresowych i dwujezdniowych z co najmniej 2 pasami w każdą stronę, 70 na innych drogach (w zabudowie limity drogi – zwykle niższe);
# za granicą – Niemcy, Czechy, Słowacja, Austria, Węgry, Słowenia, Chorwacja, Włochy (ÖAMTC, ADAC, ARBÖ; zestaw do 3,5 t i – gdzie inne – cięższy; Słowacja
# cięższy – 80, źródła się różnią); w innych krajach z przyczepą limit dla samochodu na szaro (bez upomnień); przypomnienie przed granicą – „Limity
# z przyczepą: …” (w kraju bez danych – jak dotąd); planer – wiersz „Z przyczepą:” w ramce „Przepisy za granicą”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
TRL_INFO='W Polsce auto z przyczepą może jechać najwyżej 80 km/h na autostradach, drogach ekspresowych i dwujezdniowych (co najmniej 2 pasy w każdą stronę), a na innych drogach poza obszarem zabudowanym – 70. Znak z przyczepką pokazuje limit dla zestawu. Limity zestawu aplikacja zna też w Niemczech, Czechach, na Słowacji, w Austrii, na Węgrzech, w Słowenii, Chorwacji i we Włoszech – w innych krajach znak z limitem dla samochodu jest szary.'
rep("""<div class="sInfo" id="dtInfo">Przypomnienie 14 dni przed terminem, potem raz dziennie – nie w czasie jazdy.</div>""",
    """<div class="sInfo" id="dtInfo">Przypomnienie 14 dni przed terminem, potem raz dziennie – nie w czasie jazdy.</div>
<label style="font-size:.9rem"><input type="checkbox" id="trlOn"> Jazda z przyczepą – limity prędkości dla zestawu</label>
<label style="font-size:.9rem" id="trlHvL" class="trlOff"><input type="checkbox" id="trlHv"> Zestaw cięższy niż 3,5 t (suma dopuszczalnych mas auta i przyczepy)</label>
<div class="sInfo" id="trlInfo">"""+TRL_INFO+"""</div>""")
ICO="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 10'%3E%3Cpath d='M.6 7.2h3.6' stroke='%2314171c' stroke-width='1.4' stroke-linecap='round'/%3E%3Crect x='4' y='.8' width='11.4' height='6.4' rx='1.3' fill='%2314171c'/%3E%3Ccircle cx='9.6' cy='7.9' r='1.75' fill='%2314171c' stroke='%23fff' stroke-width='.8'/%3E%3C/svg%3E"
rep('#lim.imp::after{content:"~";right:-5px;top:-5px;',
    '#lim.trl::before{content:"";position:absolute;left:-8px;top:-6px;width:25px;height:17px;box-sizing:border-box;border-radius:9px;background:#fff url("'+ICO+'") center/15px 10px no-repeat;border:2px solid #d93025;box-shadow:0 1px 3px rgba(0,0,0,.28)}   /* Wersja 728: jazda z przyczepą */\n#settings label.trlOff{display:none!important}   /* 728: „cięższy niż 3,5 t” – tylko przy włączonej przyczepie (label ma display:flex!important) */\n#lim.imp::after{content:"~";right:-5px;top:-5px;')
rep("""  spUnc=false;   // 717
  const m=spMatch(D,x,y,hd,maxd);if(!m)return undefined;const w=m.w,sbB=m.sbB;""",
    """  spUnc=false;spW=null;   // 717; 728: spW – dopasowana droga (klasa dla limitu z przyczepą)
  const m=spMatch(D,x,y,hd,maxd);if(!m)return undefined;const w=m.w,sbB=m.sbB;spW=w;""")
rep("""    v=spPick(D,x,y,hd,22);if(v===undefined)v=null;
  }
  let imp=v!=null&&v!==0&&spUnc;   // Wersja 717: limit sezonowy niepewny (przełom pór roku) – szary znak, bez upomnień
  if(v===0){""",
    """    v=spPick(D,x,y,hd,22);if(v===undefined)v=null;else w=spW;
  }
  let imp=v!=null&&v!==0&&spUnc;   // Wersja 717: limit sezonowy niepewny (przełom pór roku) – szary znak, bez upomnień
  const tr=trlOn()?trlCC(p.lat,p.lon):undefined,tk=tr!==undefined&&!!TRL_C[tr];   // Wersja 728: jazda z przyczepą – kraj (null – poza obsługiwanymi) i czy znamy tam limity zestawu
  let tc=tk&&w?trlCap(tr,trlCls(w,tr)):null;
  if(v===0&&tc!=null){v=tc;imp=false}   // 728: droga bez ograniczenia (np. niemiecka autostrada) – z przyczepą limit zestawu
  if(v===0){""")
rep("""function updLimit(p){
  let v=null;""","""function updLimit(p){
  let v=null,w=null;""")
rep("""  if(v==null){const dv=limDefault(p);if(dv!=null){v=dv;imp=true}}   // brak tagu maxspeed: przepisy domyślne (zabudowa 50, poza nią 90)
  const now=Date.now();
  if(v!=null){limV=v;limShow=now;limImp=imp}
  const on=limV!=null&&now-limShow<10000;
  $('lim').style.display=on?'flex':'none';$('lim').classList.toggle('imp',on&&limImp);""",
    """  if(v==null){const dv=limDefault(p);if(dv!=null){v=dv;imp=true}}   // brak tagu maxspeed: przepisy domyślne (zabudowa 50, poza nią 90)
  if(tk&&!w)tc=trlCap(tr,'r');   // 728: bez danych o drodze – jak na innych drogach poza zabudową (najniższy limit zestawu)
  if(v==null&&tc!=null&&w&&w.mw){v=tc;imp=true}   // 728: droga szybkiego ruchu bez limitu w danych – limit zestawu (na szaro)
  if(v!=null&&tc!=null&&v>tc){v=tc;if(w&&w.v!=null)imp=false}   // 728: limit zestawu niższy niż dla samochodu (pewny, gdy droga i jej limit są z mapy)
  if(v!=null&&tr!==undefined&&!tk)imp=true;   // 728: z przyczepą w kraju, w którym nie znamy limitów zestawu – limit dla samochodu na szaro
  const now=Date.now();
  if(v!=null){limV=v;limShow=now;limImp=imp}
  const on=limV!=null&&now-limShow<10000;
  $('lim').style.display=on?'flex':'none';$('lim').classList.toggle('imp',on&&limImp);$('lim').classList.toggle('trl',on&&tr!==undefined);   // 728: znaczek przyczepy""")
rep("""  const v=spPick(D,x,y,hd,16);return v==null||v===0||spUnc?null:v;""",
    """  const v=spPick(D,x,y,hd,16);let r=v==null||v===0||spUnc?null:v;
  if(trlOn()&&v!==undefined){const tr=trlCC(lat,lon);if(!TRL_C[tr])return null;const c=trlCap(tr,trlCls(spW,tr));if(v===0||(r!=null&&r>c))r=c}   // Wersja 728: z przyczepą – limit zestawu; w kraju bez danych – bez zapowiedzi
  return r;""")
rep("""mw:t.highway==='motorway'||(t.highway==='trunk'&&t.motorroad==='yes')?1:0,""","""mw:t.highway==='motorway'||(t.highway==='trunk'&&t.motorroad==='yes')?1:0,mo:t.highway==='motorway'?1:0,""")
rep("""var spUnc=false;   // Wersja 717""","""var spW=null;   // Wersja 728: droga dopasowana w ostatnim spPick (autostrada, droga ekspresowa, jezdnia jednokierunkowa, pasy)
var spUnc=false;   // Wersja 717""")
rep("""  return 'Limity: '+(CTRY_LIM_T[k]||CTRY_LIM[k]||'')+'.'+(VIG_RB[k]?""",
    """  return (trlOn()&&TRL_C[k]?'Limity z przyczepą: '+trlTx(k)+'.':'Limity: '+(CTRY_LIM_T[k]||CTRY_LIM[k]||'')+'.')+(VIG_RB[k]?""")   # 728: w kraju bez danych o przyczepie – bez dopisku (okienko ma 4 wiersze; szary znak i planer mówią o tym)
rep("""const RG_C={PL:1,DE:1,AT:1,SI:1,SK:1,HU:1,LU:1};""",
    """const TRL_C={   // Wersja 728: auto osobowe z przyczepą – a: [autostrada, droga ekspresowa, inne drogi poza obszarem zabudowanym]; b – zestaw cięższy niż 3,5 t (gdy inne); t – opis do planera
  PL:{a:[80,80,70],t:'80 na autostradach, drogach ekspresowych i dwujezdniowych (co najmniej 2 pasy w każdą stronę), 70 na innych drogach poza obszarem zabudowanym'},   // art. 20 ust. 3 PoRD; 80 także na dwujezdniowej – trlCls
  DE:{a:[80,80,80],t:'80 poza obszarem zabudowanym, także na autostradach'},
  CZ:{a:[80,80,80],t:'80 poza obszarem zabudowanym, także na drogach ekspresowych i autostradach'},
  SK:{a:[90,90,90],b:[80,80,80],t:'90 poza obszarem zabudowanym i na autostradach (zestaw cięższy niż 3,5 t – 80, źródła się różnią)'},   // ÖAMTC, ADAC; cięższy – ostrożnie 80
  AT:{a:[100,100,80],b:[80,80,70],t:'zestaw do 3,5 t – 80 poza obszarem zabudowanym, 100 na drogach ekspresowych i autostradach (przyczepa do 750 kg – 100 także poza obszarem zabudowanym); cięższy – 70 poza obszarem zabudowanym, 80 na drogach ekspresowych i autostradach'},   // ADAC (4 przypadki)
  HU:{a:[80,70,70],t:'70 poza obszarem zabudowanym i na drogach ekspresowych, 80 na autostradach'},
  SI:{a:[100,100,90],b:[80,80,80],t:'zestaw do 3,5 t – 90 poza obszarem zabudowanym, 100 na drogach ekspresowych i autostradach; cięższy – 80'},
  HR:{a:[90,80,80],t:'80 poza obszarem zabudowanym i na drogach ekspresowych, 90 na autostradach'},
  IT:{a:[80,70,70],t:'70 poza obszarem zabudowanym i na drogach ekspresowych, 80 na autostradach'}};
function trlOn(){const e=$('trlOn');return !!(e&&e.checked)}   // Wersja 728: jazda z przyczepą (Ustawienia → Samochód)
function trlHv(){const e=$('trlHv');return !!(e&&e.checked)}   // zestaw cięższy niż 3,5 t
function trlCC(la,lo){const c=ctryAt(la,lo);return c||(isFinite(la)&&isFinite(lo)&&ctryBd(la,lo)<=3000?'PL':null)}   // kraj; przy granicy (do 3 km) – jak w Polsce (jak limDefCtry); dalej poza obsługiwanymi – null
function trlCls(w,cc){return w.mo?'mo':w.mw?'ex':cc==='PL'&&w.ow&&!w.jn&&w.ln>=2?'ex':'r'}   // klasa drogi: autostrada, droga ekspresowa (w Polsce też dwujezdniowa z ≥ 2 pasami w naszą stronę), inna
function trlCap(cc,c){const T=TRL_C[cc];if(!T)return null;const A=(trlHv()&&T.b)||T.a;return c==='mo'?A[0]:c==='ex'?A[1]:A[2]}
function trlTx(k){const T=TRL_C[k];if(!T)return '';const A=(trlHv()&&T.b)||T.a;return A[2]===A[0]?A[2]+' poza zabudową i na autostradach':A[2]+' poza zabudową, '+A[0]+' na autostradach'}   // krótko – do przypomnienia przed granicą
const RG_C={PL:1,DE:1,AT:1,SI:1,SK:1,HU:1,LU:1};""")
rep("""    const s1=lab('Limity prędkości:',CTRY_LIM[k]+'.');C.append(s1);""",
    """    const s1=lab('Limity prędkości:',CTRY_LIM[k]+'.');C.append(s1);
    if(trlOn()){const s8=lab('Z przyczepą:',TRL_C[k]?TRL_C[k].t+'.':'limitów dla auta z przyczepą aplikacja tu nie zna – mogą być niższe niż dla samochodu (znak na szaro).');s8.className='trl';C.append(s8)}   // Wersja 728""")
rep("""['sctOn',()=>{try{renderAlts()}catch(e){}try{if(route)sctRouteSet(route)}catch(e){}}],['sctWarn',()=>{}],['vigWarn',()=>{}],['rgWarn',()=>{}]].forEach(([id,f])=>{const e=$(id);if(!e)return;e.checked=LSget(id,true);e.onchange=()=>{LSput(id,e.checked);f()}});""",
    """['sctOn',()=>{try{renderAlts()}catch(e){}try{if(route)sctRouteSet(route)}catch(e){}}],['sctWarn',()=>{}],['vigWarn',()=>{}],['rgWarn',()=>{}]].forEach(([id,f])=>{const e=$(id);if(!e)return;e.checked=LSget(id,true);e.onchange=()=>{LSput(id,e.checked);f()}});
{const a=$('trlOn'),h=$('trlHv'),hl=$('trlHvL');   // Wersja 728: jazda z przyczepą – domyślnie wyłączona; „cięższy niż 3,5 t” widać tylko przy włączonej
  if(a&&h&&hl){a.checked=LSget('trlOn',false);h.checked=LSget('trlHv',false);hl.classList.toggle('trlOff',!a.checked);
    const u=()=>{LSput('trlOn',a.checked);LSput('trlHv',h.checked);hl.classList.toggle('trlOff',!a.checked);try{if(planRoute&&planRoute.r)renderAlts()}catch(e){}};
    a.onchange=u;h.onchange=u}}""")
rep("""['car','car','Samochód','Model, lakier, tablica, ślad, wygląd pociągów',/^Samochód/,''],""","""['car','car','Samochód','Model, lakier, tablica, jazda z przyczepą, ślad, wygląd pociągów',/^Samochód/,''],   /* 728: przyczepa */""")
rep('<span id="ver">wersja 727<','<span id="ver">wersja 728<')
open(dst,'w').write(s);print('zapisano',dst)
