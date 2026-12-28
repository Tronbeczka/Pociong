# Wersja 633: w czasie jazdy – gdy cel jest teraz otwarty, ale będzie zamknięty, gdy dojedziemy (np. przez korek): jeden komunikat na trasę
# „⏰ Cel może być zamknięty, gdy dojedziemy” – „Otwarte do 20:00, przyjazd ok. 20:05 (godziny z OpenStreetMap).” (sprawdzane co minutę)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  try{sctAhead(r.along)}catch(e){}   // Wersja 610: strefa czystego transportu przed nami""",
    """  try{sctAhead(r.along)}catch(e){}   // Wersja 610: strefa czystego transportu przed nami
  try{ohArrive()}catch(e){}   // Wersja 633: cel zamknięty, gdy dojedziemy""")
rep("// ---- Wersja 268: „W pobliżu” – bez trasy: stacje paliw, ładowarki i parkingi wokół auta ----\n",r"""// ---- Wersja 633: w czasie jazdy – cel otwarty teraz, ale zamknięty, gdy dojedziemy: jeden komunikat na trasę ----
function ohArrive(){
  const R=route,E=endPt;if(!R||!E||!nav||window.preview||window.browse||window.planPend||R.ohSaid||(!E.oh&&!E.osm))return;
  if(R.ohChk&&Date.now()-R.ohChk<60000)return;R.ohChk=Date.now();
  ohFetch(E).then(x=>{
    if(!x||route!==R||endPt!==E||R.ohSaid||R.len-(R.along||0)<300)return;
    const now=nowT()*1000,ea=now+routeRem(R)*1000;let s0=null,sa=null;try{const P=ohP(x);s0=ohState(P,now);sa=ohState(P,ea)}catch(e){}
    if(!s0||!sa||!s0.open||sa.open||s0.at==null||s0.at>ea)return;   // tylko przejście: teraz otwarte, zamknięcie przed przyjazdem
    const on=id=>{const e=$(id);return !!e&&getComputedStyle(e).display!=='none'};
    if(on('alarm')||on('wait')||$('dlg').classList.contains('open')||/\bbad\b/.test($('banner').className)||($('evToast').style.display==='block'&&$('evB').children.length)){R.ohChk=0;return}   // ważniejsze na ekranie – przy następnym odczycie
    R.ohSaid=1;
    const t=ohTxt(s0,now);
    evToast('⏰ Cel może być zamknięty, gdy dojedziemy',t.charAt(0).toUpperCase()+t.slice(1)+', przyjazd ok. '+hmR(ea)+' (godziny z OpenStreetMap).',null,10000);
    try{say('ohArr'+R.sid,'Cel może być zamknięty, gdy dojedziemy.',[60])}catch(e){}
    try{bbEv('cel','zamknięty przy przyjeździe '+hmR(ea))}catch(e){}
  }).catch(()=>{});
}
// ---- Wersja 268: „W pobliżu” – bez trasy: stacje paliw, ładowarki i parkingi wokół auta ----
""")
rep('<span id="ver">wersja 632<','<span id="ver">wersja 633<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
