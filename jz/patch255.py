# Wersja 255: ostry zakręt przed nami (jak w Waze): na trasie – gdy łuk 40–520 m przed autem jest za ciasny na obecną prędkość, okienko ze znakiem
# „niebezpieczny zakręt” (A-1 / A-2) i jedna zapowiedź głosowa. Bez ostrzeżeń przy manewrach trasy (o nich mówi wskazówka) i w mieście przy małej prędkości.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep(""" crossing:'<svg viewBox="0 0 32 32"><rect x="2" y="2" width="28" height="28" rx="5" fill="#1a73e8"/>""",
""" curve_R:'<svg viewBox="0 0 32 32"><polygon points="16,3 30,28 2,28" fill="#ffd600" stroke="#d93025" stroke-width="3" stroke-linejoin="round"/><path d="M13 25.2v-4.6q0-4.4 4.4-6.1l1.9-.7" fill="none" stroke="#222" stroke-width="2.5" stroke-linecap="round"/><path d="M17.6 11.6l3.4 2.4-2.6 3.3" fill="none" stroke="#222" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 curve_L:'<svg viewBox="0 0 32 32"><polygon points="16,3 30,28 2,28" fill="#ffd600" stroke="#d93025" stroke-width="3" stroke-linejoin="round"/><path d="M19 25.2v-4.6q0-4.4-4.4-6.1l-1.9-.7" fill="none" stroke="#222" stroke-width="2.5" stroke-linecap="round"/><path d="M14.4 11.6l-3.4 2.4 2.6 3.3" fill="none" stroke="#222" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 crossing:'<svg viewBox="0 0 32 32"><rect x="2" y="2" width="28" height="28" rx="5" fill="#1a73e8"/>""")
rep("""function signCheck(p){""","""// ---- Wersja 255: ostry zakręt na trasie przed autem ----
// Geometria trasy co 10 m, 40–520 m przed autem: pierwsze okno do 100 m, na którym kierunek zmienia się w sumie o ≥ 55° (promień ≈ długość / kąt).
// Pomijamy łuki przy manewrach trasy (skręt, rondo, zjazd – mówi o nich wskazówka). Ostrzegamy, gdy jedziemy co najmniej 45 km/h i o ≥ 12 km/h szybciej,
// niż pozwala łuk przy spokojnej jeździe (przyspieszenie boczne 2,6 m/s²: prędkość = √(2,6·R)); jeden łuk – jedna zapowiedź.
var cvLast=null;
function curveAhead(){
  const R0=route;if(!R0||!R0.pts||R0.pts.length<3||!(R0.len>0)||R0.off>40)return null;
  const S=10,a0=R0.along+40,a1=Math.min(R0.len-20,R0.along+520);if(a1-a0<4*S)return null;
  const P=[];for(let a=a0;a<=a1;a+=S)P.push(routeAt(R0,a));
  const H=[];for(let k=0;k<P.length-1;k++)H.push(bear(P[k][0],P[k][1],P[k+1][0],P[k+1][1]));
  const D=[];for(let k=0;k<H.length-1;k++){let x=H[k+1]-H[k];x=((x+540)%360)-180;D.push(x)}
  for(let i=0;i<D.length;i++){
    let s=0;
    for(let j=i;j<Math.min(D.length,i+10);j++){
      s+=D[j];if(Math.abs(s)<55)continue;
      let b=i;while(b<j&&Math.abs(s-D[b])>=55&&(s-D[b])*s>0){s-=D[b];b++}   // bez prostego odcinka przed łukiem: najkrótsze okno (promień i początek łuku dokładniej)
      const L=(j-b+1)*S,st=a0+(b+1)*S-S/2,en=a0+(j+1)*S;
      if(R0.steps&&R0.steps.some(q=>q.off>st-70&&q.off<en+40&&q.type!=='depart'&&q.type!=='new name'&&!(q.type==='continue'&&(!q.mod||q.mod==='straight'))))return null;   // łuk przy manewrze
      return {st,en,d:st-R0.along,ang:s,R:L/(Math.abs(s)*Math.PI/180)};
    }
  }
  return null;
}
function curveCheck(p){   // {d, txt, ic} – okienko o zakręcie, gdy trzeba zwolnić
  const v=p.speed||0;if(!route||window.preview||v*3.6<45)return null;
  const c=curveAhead();if(!c)return null;
  const vs=Math.sqrt(2.6*c.R);if(v<vs+12/3.6)return null;
  if(c.d<25||c.d>Math.max(150,v*10))return null;
  const R=c.ang>0,dd=Math.max(10,Math.round(c.d/10)*10),sid=route.sid;
  if(!(cvLast&&cvLast.sid===sid&&c.st<=cvLast.en+30)){   // nowy łuk (ten sam łuk widziany dalej – bez drugiej zapowiedzi)
    cvLast={st:c.st,en:c.en,sid};
    say('cv'+Math.round(c.st/50)+'.'+sid,'Uwaga, za '+Math.max(50,Math.round(c.d/50)*50)+' metrów ostry zakręt w '+(R?'prawo':'lewo')+'. Proszę zwolnić.',[120,60,120],'Ostry zakręt w '+(R?'prawo':'lewo'));
  }else cvLast.en=Math.max(cvLast.en,c.en);
  return {d:c.d,txt:'Za '+dd+' m ostry zakręt w '+(R?'prawo':'lewo'),ic:R?'curve_R':'curve_L'};
}
function signCheck(p){""")
rep("""  let lz=null;try{lz=laneEndCheck(p)}catch(e){errNote('koniec pasa',e)}   // Wersja 213""",
"""  {let cv=null;try{cv=curveCheck(p)}catch(e){errNote('zakręt',e)}   // Wersja 255: ostry zakręt – ważniejszy od przejścia dla pieszych i progu, a od innych znaków, gdy bliżej
   if(cv&&(!best||best.sg.kind==='crossing'||best.sg.kind==='bump'||cv.d<best.d)){$('sigi').innerHTML=SIG_ICON[cv.ic];$('sigt').textContent=cv.txt;el.classList.add('on');return}}
  let lz=null;try{lz=laneEndCheck(p)}catch(e){errNote('koniec pasa',e)}   // Wersja 213""")
rep('<span id="ver">wersja 254<','<span id="ver">wersja 255<')
open(dst,'w').write(s);print('zapisano',dst)
