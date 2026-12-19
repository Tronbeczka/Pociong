# Wersja 278: głos jak w Mapach Google:
# 1) sama zmiana nazwy drogi na wprost (krok „new name” z zapasowego serwera tras OSRM) nie jest już zapowiadana „Proszę jechać prosto” – na trasie testowej
#    pięć takich komunikatów; w zamian w porę zapowiadamy następny prawdziwy manewr (z wyprzedzeniem i główną zapowiedzią, jak przy zwykłym kroku).
#    Na banerze i liście „Przed nami” krok zostaje (nazwa drogi widoczna). TomTom takich kroków nie daje.
# 2) tuż po manewrze, gdy następny jest dalej niż 3 km – „Proszę jechać autostradą A4 przez 16 kilometrów.” / „…drogą krajową numer 5…” / „…prosto…”
#    (uspokaja na długim odcinku; numer drogi z minionego manewru).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  const v=gpsOk&&gpsOk.speed>0?gpsOk.speed:0,dMain=Math.min(600,Math.max(300,v*12));
  if(v>=19.4&&!navSaid[i]&&!navSaid['f'+i]&&navFarOk(st[i])){""","""  const v=gpsOk&&gpsOk.speed>0?gpsOk.speed:0,dMain=Math.min(600,Math.max(300,v*12));
  // Wersja 278: sama zmiana nazwy drogi na wprost – bez głosu, zapowiadamy następny prawdziwy manewr
  let ai=i;while(ai<st.length-1&&navSilent(st[ai]))ai++;
  const ad=Math.max(0,st[ai].off-route.along);
  navCont(st,i,ai,ad,v);
  navAnnounce(st,ai,ad,v,dMain);
}
function navSilent(s){return !!s&&s.type==='new name'&&(!s.mod||s.mod==='straight')}   // Wersja 278: tylko zmiana nazwy drogi, jazda na wprost
function navCont(st,i,ai,ad,v){   // Wersja 278: tuż po manewrze, gdy następny jest daleko – „Proszę jechać prosto przez 6 kilometrów.”
  const pi=route.navPrev;route.navPrev=i;
  if(pi==null||i<=pi||ad<3000||v<5||window.preview)return;
  const ps=st[i-1];if(!ps||ps.type==='depart'||navSilent(ps))return;   // minięta była sama zmiana nazwy drogi albo start
  const w=sayDist(ad),dr=String(ps.dest||''),rw=roadWord(ps.ref)||(ps.type==='on ramp'&&dr.includes(':')?roadWord(dr.split(':')[0]):'');   // droga za minionym manewrem („autostradą A4”); przy wjeździe łącznikiem bez numeru – numer z drogowskazu („A4, 5: Jędrzychowice”)
  say('n'+ai+'c.'+route.sid,'Proszę jechać '+(rw||'prosto')+' przez '+w+'.',[60],'Prosto, '+w);
}
function roadWord(ref){   // Wersja 278: numer drogi słownie (narzędnik): A4 – „autostradą A4”, S8 – „drogą ekspresową S8”, 5 – „drogą krajową numer 5”, 347 – „drogą wojewódzką numer 347”
  const r=String(ref||'').split(/[;,]/).map(x=>x.trim()).filter(Boolean)[0]||'';let m;
  if((m=r.match(/^A\\s?(\\d{1,2})$/i)))return 'autostradą A'+m[1];
  if((m=r.match(/^S\\s?(\\d{1,2})$/i)))return 'drogą ekspresową S'+m[1];
  if((m=r.match(/^(?:DK\\s?)?(\\d{1,2})$/i)))return 'drogą krajową numer '+m[1];
  if((m=r.match(/^(?:DW\\s?)?(\\d{3})$/i)))return 'drogą wojewódzką numer '+m[1];
  return '';
}
function navAnnounce(st,i,d,v,dMain){   // zapowiedzi manewru i: z wyprzedzeniem (wersja 261) i główna
  if(d<450&&!st[i].mk){try{const k=navMark(st[i]);if(k)st[i].mk=k}catch(e){}}   // punkt orientacyjny także dla manewru za zmianą nazwy drogi
  if(v>=19.4&&!navSaid[i]&&!navSaid['f'+i]&&navFarOk(st[i])){""")
rep('<span id="ver">wersja 277<','<span id="ver">wersja 278<')
open(dst,'w').write(s);print('zapisano',dst)
