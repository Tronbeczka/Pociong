# Wersja 712: terminy auta – w ustawieniach (Samochód) „Koniec OC” i „Termin przeglądu” (pola daty); od 14 dni przed terminem do 30 dni po nim aplikacja
# raz dziennie przypomina okienkiem „📅 Koniec OC za 5 dni” / „jutro” / „dziś” / „OC – termin minął wczoraj” (przegląd tak samo), nie w czasie jazdy i nie
# na innych okienkach; daty w kopii danych (stan przypomnień – nie); zmiana daty pozwala przypomnieć jeszcze tego samego dnia
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""text-transform:uppercase;text-align:center"></label>
<label><span>Ślad za autem</span><select id="trailSel"></select></label>""",
    """text-transform:uppercase;text-align:center"></label>
<label><span>Koniec OC</span><input id="dtOC" type="date" autocomplete="off"></label>
<label><span>Termin przeglądu</span><input id="dtPrz" type="date" autocomplete="off"></label>
<div class="sInfo" id="dtInfo">Przypomnienie 14 dni przed terminem, potem raz dziennie – nie w czasie jazdy.</div>
<label><span>Ślad za autem</span><select id="trailSel"></select></label>""")
rep("""/* ===== END Wersja 698 ===== */""","""/* ===== END Wersja 698 ===== */
/* ===== Wersja 712: terminy OC i przeglądu – pola daty w ustawieniach ===== */
#settings label>input[type=date]{flex:0 0 auto;width:158px;max-width:54%;min-height:40px;padding:6px 8px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--tx);font:inherit;font-size:.95rem;color-scheme:light}
body.night #settings label>input[type=date]{color-scheme:dark}
#settings #dtInfo{padding:0 0 12px}
/* ===== END Wersja 712 ===== */""")
rep("""$('newsOpen').onclick=()=>newsShow(0);""","""$('newsOpen').onclick=()=>newsShow(0);
// Wersja 712: terminy auta – koniec OC i termin przeglądu (z ustawień); przypomnienie od 14 dni przed do 30 dni po terminie, raz dziennie dla każdej daty
const DT_K=[['dtOC','OC','Koniec OC','OC – termin minął'],['dtPrz','przegląd','Przegląd techniczny','Termin przeglądu minął']];
function dtDays(v){   // 'RRRR-MM-DD' → ile dni od dziś (0 – dziś, −1 – wczoraj); null – brak albo zła data
  const m=/^(\\d{4})-(\\d{2})-(\\d{2})$/.exec(v||'');if(!m)return null;
  const d=new Date(+m[1],+m[2]-1,+m[3]);if(isNaN(d.getTime())||d.getMonth()!==+m[2]-1)return null;
  const t=new Date();t.setHours(0,0,0,0);return Math.round((d-t)/864e5);
}
function dtTitle(k,n){   // „📅 Koniec OC za 5 dni”, „… jutro”, „… dziś”, „📅 OC – termin minął wczoraj”, „… 3 dni temu”
  const K=DT_K.find(x=>x[0]===k);if(!K)return '';
  return '📅 '+(n>=0?K[2]+(n===0?' dziś':n===1?' jutro':' za '+n+' dni'):K[3]+(n===-1?' wczoraj':' '+(-n)+' dni temu'));
}
function dtCheck(){   // raz dziennie dla każdej daty; nie w czasie jazdy i nie na innych okienkach (spróbuje przy następnym sprawdzeniu)
  if(window.preview||window.browse||document.hidden)return false;
  if(gpsOk&&Date.now()-gpsOk.t<20000&&(gpsOk.speed||0)>3)return false;
  if(uiBusy()||$('dlg').classList.contains('open')||$('evToast').style.display==='block')return false;
  const t=new Date(),day=t.getFullYear()+'-'+String(t.getMonth()+1).padStart(2,'0')+'-'+String(t.getDate()).padStart(2,'0'),said=LSget('dtSaid',{});
  for(const K of DT_K){const v=LSget(K[0],''),n=dtDays(v);if(n==null||n>14||n<-30)continue;
    if(said[K[0]]===day+'|'+v)continue;
    said[K[0]]=day+'|'+v;LSput('dtSaid',said);
    evToast(dtTitle(K[0],n),'Termin: '+sctDate(v)+'. Datę zmienisz w ustawieniach (Samochód).',null,12000);
    try{bbEv('termin',K[1]+' '+n)}catch(e){}
    return true}   // jedno okienko naraz – drugie przy następnym sprawdzeniu
  return false;
}
{for(const [id] of DT_K){const e=$(id);if(!e)continue;const v=LSget(id,'');e.value=typeof v==='string'?v:'';
  e.onchange=()=>{const x=/^\\d{4}-\\d{2}-\\d{2}$/.test(e.value)?e.value:'';LSput(id,x);const s=LSget('dtSaid',{});delete s[id];LSput('dtSaid',s)}}   // nowa data – przypomnienie może przyjść jeszcze dziś
 let n=0;const iv=setInterval(()=>{n++;if(n<4)return;try{dtCheck()}catch(e){}if(n>120)clearInterval(iv)},5000);   // od 20 s po starcie co 5 s przez 10 min
 setInterval(()=>{try{dtCheck()}catch(e){}},600000)}   // potem co 10 min (np. aplikacja otwarta przez noc)""")
rep("""const NOX=/^(ownTok|ownFail|errlog|lastpos|resume|tilePrune|seenVer|verAsk|pwaAsk|chkAsk|sctSaid)$/;""","""const NOX=/^(ownTok|ownFail|errlog|lastpos|resume|tilePrune|seenVer|verAsk|pwaAsk|chkAsk|sctSaid|dtSaid)$/;   /* 712: stan przypomnień o terminach */""")
rep('<span id="ver">wersja 711<','<span id="ver">wersja 712<')
open(dst,'w').write(s);print('zapisano',dst)
