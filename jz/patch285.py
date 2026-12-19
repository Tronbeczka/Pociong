# Wersja 285: wjazd łącznikiem na drogę – zamiast „Wjedź na zjazd” (zjazd to wyjazd z drogi):
#  baner i lista: „Skręć lekko w prawo na wjazd · A4 5 Jędrzychowice, Lubawka”;
#  głos: „Za 300 metrów proszę wjechać lekko w prawo na autostradę A4, kierunek Jędrzychowice” (numer drogi z drogowskazu, w bierniku),
#  bez numeru – „proszę skręcić lekko w prawo na wjazd”. Kierunek nie powtarza numeru użytego już w zdaniu („…na autostradę A4, kierunek A4”).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""   case 'on ramp':return 'Proszę wjechać na zjazd '+slight+side;""",
    """   case 'on ramp':{const ra=rampAcc(st),av=(slight+side).trim();return ra?'Proszę wjechać '+(av?av+' ':'')+'na '+ra:'Proszę skręcić '+(av?av+' ':'')+'na wjazd'}   // Wersja 285""")
rep("""   case 'on ramp':txt='Wjedź na zjazd '+adv;ic=L?'rampL':'rampR';break;""",
    """   case 'on ramp':txt='Skręć '+(adv?adv+' ':'')+'na wjazd';ic=L?'rampL':'rampR';break;   // Wersja 285: dotąd „Wjedź na zjazd”""")
rep("""  const g=stepSign(st);if(!g.ramp)return '';
  if(g.to.length)return ', kierunek '+g.to[0];""","""  const g=stepSign(st);if(!g.ramp)return '';
  if(g.to.length)return ', kierunek '+g.to[0];
  if(st.type==='on ramp'&&rampAcc(st))return '';   // Wersja 285: numer drogi jest już w zdaniu („…na autostradę A4”)""")
rep("""function navAnnounce(st,i,d,v,dMain){   // zapowiedzi manewru i""","""function roadAcc(ref){   // Wersja 285: numer drogi w bierniku – „autostradę A4”, „drogę ekspresową S8”, „drogę krajową numer 5”, „drogę wojewódzką numer 347”
  return roadWord(ref).replace(/^autostradą/,'autostradę').replace(/^drogą/,'drogę');   // przymiotnik („ekspresową”, „krajową”) ma w obu przypadkach tę samą formę
}
function rampAcc(st){   // droga, na którą prowadzi wjazd (pierwszy numer z drogowskazu albo numer łącznika)
  try{const g=stepSign(st);for(const r of g.sh||[]){const w=roadAcc(r);if(w)return w}}catch(e){}
  return '';
}
function navAnnounce(st,i,d,v,dMain){   // zapowiedzi manewru i""")
rep('<span id="ver">wersja 284<','<span id="ver">wersja 285<')
open(dst,'w').write(s);print('zapisano',dst)
