# Wersja 213: ostrzeżenie o kończącym się pasie (głos i okienko) – z danych OpenStreetMap o pasach wzdłuż trasy
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90]);s=s.replace(a,b)
# ikony znaków A-12a/b/c (zwężenie jezdni dwustronne / prawostronne / lewostronne)
rep(""" crossing:'<svg viewBox="0 0 32 32"><rect x="2" y="2" width="28" height="28" rx="5" fill="#1a73e8"/>""",""" lane_end:'<svg viewBox="0 0 32 32"><polygon points="16,3 30,28 2,28" fill="#ffd600" stroke="#d93025" stroke-width="3" stroke-linejoin="round"/><path d="M12 25v-5l2.4-4v-4M20 25v-5l-2.4-4v-4" fill="none" stroke="#222" stroke-width="2.2" stroke-linejoin="round"/></svg>',
 lane_end_R:'<svg viewBox="0 0 32 32"><polygon points="16,3 30,28 2,28" fill="#ffd600" stroke="#d93025" stroke-width="3" stroke-linejoin="round"/><path d="M12 25v-13M20 25v-5l-3.6-4v-4" fill="none" stroke="#222" stroke-width="2.2" stroke-linejoin="round"/></svg>',
 lane_end_L:'<svg viewBox="0 0 32 32"><polygon points="16,3 30,28 2,28" fill="#ffd600" stroke="#d93025" stroke-width="3" stroke-linejoin="round"/><path d="M12 25v-5l3.6-4v-4M20 25v-13" fill="none" stroke="#222" stroke-width="2.2" stroke-linejoin="round"/></svg>',
 crossing:'<svg viewBox="0 0 32 32"><rect x="2" y="2" width="28" height="28" rx="5" fill="#1a73e8"/>""")
# okienko: gdy nie ma znaku, a przed nami kończy się pas – komunikat o pasie
rep("""  if(!best){el.classList.remove('on');return}
  const K=best.sg.kind,dd=Math.max(10,Math.round(best.d/10)*10);""","""  let lz=null;try{lz=laneEndCheck(p)}catch(e){errNote('koniec pasa',e)}   // Wersja 213: kończący się pas (głos raz; okienko, gdy nie ma znaku)
  if(!best){if(lz){$('sigi').innerHTML=SIG_ICON[lz.ic];$('sigt').textContent=lz.txt;el.classList.add('on')}else el.classList.remove('on');return}
  const K=best.sg.kind,dd=Math.max(10,Math.round(best.d/10)*10);""")
NEW=r"""// ================= Wersja 213: ostrzeżenie o kończącym się pasie =================
// Na trasie przed autem (do ok. 1,6 km) szukamy miejsc, gdzie w kierunku jazdy ubywa pasów – z danych OpenStreetMap o pasach, które aplikacja pobiera w tle
// wzdłuż trasy (te same co dla panelu pasów):
// 1) pewne: ostatni pas oznaczony w strzałkach pasów (turn:lanes) „merge_to_left” (kończy się prawy pas) albo pierwszy „merge_to_right” (kończy się lewy) –
//    np. koniec pasa rozbiegowego przy wjeździe na drogę ekspresową;
// 2) liczba pasów dla zwykłych aut (bez buspasów) maleje między kolejnymi odcinkami drogi, ale nie na skrzyżowaniu: nie przy manewrze trasy, bez bocznej drogi
//    w tym miejscu (skrzyżowania z danych mapy; bez danych mapy – bez ostrzeżenia), a pasy przed zmianą prowadzą prosto (nie są to pasy do skrętu) –
//    wtedy mówimy o zwężeniu, bez wskazywania strony.
// Ostrzeżenie raz na miejsce, ok. 15 s jazdy przed nim (od 150 do 500 m): głos (wskazówki nawigacji) i okienko jak przy znakach.
const LEX={key:'',at:-1e9,list:[],said:[],sid:-1};
const LE_MAN=new Set(['turn','end of road','fork','off ramp','on ramp','merge','roundabout','rotary','roundabout turn','exit roundabout','exit rotary']);
const LE_NUM=['zera','jednego','dwóch','trzech','czterech','pięciu','sześciu','siedmiu'];
function leTok(tl,nAll){   // strzałki pasów w kierunku jazdy (od lewej): tablica zbiorów słów albo null, gdy nie pasują do liczby pasów
  if(!tl)return null;const a=String(tl).split('|');if(a.length!==nAll)return null;
  return a.map(x=>new Set(x.split(';').map(t=>t.trim()).filter(Boolean)));
}
function leJunction(A){   // czy w punkcie [lat,lon] jest skrzyżowanie (z danych mapy); brak danych mapy w tym miejscu – traktujemy jak skrzyżowanie
  const D=vecData;if(!D||!D.RS||!D.RS.length)return true;
  const kx=111195*Math.cos(rad(D.lat)),x=(A[1]-D.lon)*kx,y=(A[0]-D.lat)*111195;
  if(D.bb&&!(x>D.bb[0]+40&&x<D.bb[2]-40&&y>D.bb[1]+40&&y<D.bb[3]-40))return true;
  for(const j of clJn(D))if((j.x-x)*(j.x-x)+(j.y-y)*(j.y-y)<28*28)return true;
  return false;
}
function leScan(R){   // miejsca, gdzie kończy się pas (along – metr trasy), dla trasy przed autem
  const al=R.along||0,key=R.sid+'|'+laneVer+'|'+(vecData?vecData.lat.toFixed(4)+','+vecData.lon.toFixed(4)+','+(vecData.RS?vecData.RS.length:0):'-');
  if(LEX.key===key&&al>=LEX.at&&al-LEX.at<250)return LEX.list;
  LEX.key=key;LEX.at=al;LEX.list=[];
  if(!LANEW.size||!(R.len>0)||!R.pts||R.pts.length<2)return LEX.list;
  const st=10,a1=Math.min(R.len,al+1600),runs=[];let cur=null;
  for(let a=Math.ceil(al/st)*st;a<=a1;a+=st){   // punkty co 10 m od początku trasy (stałe – to samo miejsce przy każdym przeliczeniu)
    const p=routeAt(R,a),q1=routeAt(R,Math.max(0,a-6)),q2=routeAt(R,Math.min(R.len,a+6));
    const m=dist(q1[0],q1[1],q2[0],q2[1])>4?lnMatch(p[0],p[1],bear(q1[0],q1[1],q2[0],q2[1]),9,false):null;
    if(!m){cur=null;continue}
    const w=m.w,nAll=m.fwd?w.nf:w.nb,xm=(m.fwd?w.xf:w.xb)|0;
    if(cur&&cur.id===w.id&&cur.fwd===m.fwd&&a-cur.b<=st+1){cur.b=a;continue}
    let car=0;for(let k=0;k<nAll;k++)if(!(xm>>k&1))car++;
    cur={id:w.id,fwd:m.fwd,a,b:a,nAll,n:car,xm,tl:(m.fwd?w.tf:w.tb)||'',rb:w.rb};runs.push(cur);
  }
  // kolejne odcinki drogi z tą samą liczbą pasów łączymy (OSM dzieli drogi na krótkie kawałki); strzałki i buspasy – z ostatniego kawałka przed zmianą
  for(let i=runs.length-1;i>0;i--){const p=runs[i-1],q=runs[i];if(q.a-p.b<=st+1&&q.n===p.n&&q.nAll===p.nAll&&!q.rb&&!p.rb){p.b=q.b;p.id=q.id;p.tl=q.tl;p.xm=q.xm;p.fwd=q.fwd;runs.splice(i,1)}}
  const man=(R.steps||[]).filter(s=>LE_MAN.has(s.type)).map(s=>s.off);
  const nearMan=A=>man.some(o=>Math.abs(o-A)<45);
  for(let i=0;i<runs.length;i++){
    const r1=runs[i],r2=runs[i+1]||null;
    if(r1.rb||r1.n<1)continue;
    const T=leTok(r1.tl,r1.nAll);let side=null;
    if(T){const last=T[T.length-1],first=T[0];
      if(last.has('merge_to_left')&&!(r1.xm>>(r1.nAll-1)&1))side='R';
      else if(first.has('merge_to_right')&&!(r1.xm&1))side='L'}
    if(side){   // pas oznaczony jako kończący się: koniec tego odcinka drogi
      const A=r1.b+st/2;
      if(r1.b-r1.a<10||A>a1-5||nearMan(A))continue;
      if(r2&&r2.a-r1.b<=st+1&&r2.n>=r1.n)continue;   // dalej tyle samo pasów – oznaczenie niepewne
      LEX.list.push({A,side,n1:r1.n,n2:r2&&r2.a-r1.b<=st+1?r2.n:null});continue;
    }
    if(!r2||r2.rb||r2.a-r1.b>st+1)continue;   // przerwa w danych – nie wiemy, co dalej
    if(!(r2.n<r1.n)||r2.n<1)continue;
    if(r1.b-r1.a<20||(r2.b-r2.a<40&&r2.b<a1-st))continue;   // krótkie odcinki (np. wysepka) – niepewne
    const A=(r1.b+r2.a)/2;if(nearMan(A))continue;
    if(T){let thr=0;for(let k=0;k<T.length;k++){if(r1.xm>>k&1)continue;const z=T[k];if(!z.size||z.has('through')||z.has('none')||z.has('merge_to_left')||z.has('merge_to_right'))thr++}
      if(thr<=r2.n)continue}   // dodatkowe pasy były do skrętu
    const P=routeAt(R,A);if(leJunction(P))continue;
    LEX.list.push({A,side:null,n1:r1.n,n2:r2.n});
  }
  return LEX.list;
}
function laneEndCheck(p){   // ostrzeżenie (głos raz) i tekst do okienka, gdy kończący się pas jest blisko przed autem
  if(!route||window.preview||route.off>40||!(route.len>0))return null;
  const L=leScan(route),v=Math.max(p.speed||0,8),Wd=Math.min(500,Math.max(150,v*15));let best=null;
  for(const e of L){const d=e.A-(route.along||0);if(d<20||d>Wd)continue;if(!best||d<best.d)best={e,d}}
  if(!best)return null;
  const e=best.e,dd=Math.max(10,Math.round(best.d/10)*10),dm=Math.max(50,Math.round(best.d/50)*50);
  const txt=e.side==='R'?'kończy się prawy pas':e.side==='L'?'kończy się lewy pas':'zwężenie z '+LE_NUM[e.n1]+' do '+LE_NUM[e.n2]+(e.n2===1?' pasa':' pasów');
  if(LEX.sid!==route.sid){LEX.sid=route.sid;LEX.said=[]}
  if(best.d>=80&&!LEX.said.some(a=>Math.abs(a-e.A)<60)){LEX.said.push(e.A);const k='lane_end'+route.sid+'_'+Math.round(e.A/20);   // raz na miejsce (także gdy po przeliczeniu przesunie się o kilka metrów)
    say(k,'Za '+dm+' metrów '+txt+'.',[60,40,60],e.side?(e.side==='R'?'Kończy się prawy pas':'Kończy się lewy pas'):'Zwężenie do '+LE_NUM[e.n2]+(e.n2===1?' pasa':' pasów'))}
  return {ic:e.side==='R'?'lane_end_R':e.side==='L'?'lane_end_L':'lane_end',txt:'Za '+dd+' m '+txt};
}
"""
rep("const HZ={camera:{k:14,minD:150,max:500,min:1.5},",NEW+"const HZ={camera:{k:14,minD:150,max:500,min:1.5},")
rep('<span id="ver">wersja 212<','<span id="ver">wersja 213<')
open(dst,'w').write(s);print('zapisano',dst)
