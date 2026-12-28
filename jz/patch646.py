# Wersja 646: podgląd miejsca na niskim ekranie (poziomo, zwłaszcza z powiększonym interfejsem) – przyciski nie wchodzą pod górny pasek:
# gdy kolumna „Wróć do mojej pozycji” / „Zapisz to miejsce” / „Prowadź tutaj” (i godziny otwarcia) sięga paska, „Zapisz” i „Wróć” stają obok
# siebie w jednym wierszu; godziny otwarcia – obok „Prowadź tutaj”, a gdy i tak brak miejsca – chowane (dotąd „Prowadź tutaj” bywał zasłonięty);
# układ liczony dopiero po animacji wejścia przycisków (na wolnym telefonie pomiar w jej trakcie dawał przesunięte położenia)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  const A=$('brwBack'),B=$('brwFav'),C=$('brwGo'),D=$('brwOh');if(!A||!B||!C)return;
  B.style.bottom='';C.style.bottom='';if(D)D.style.bottom='';   // najpierw położenie z arkusza stylów
  const z=e=>{const v=parseFloat(getComputedStyle(e).zoom);return isFinite(v)&&v>0?v:1};
  const put=(lo,up)=>{if(getComputedStyle(lo).display==='none'||getComputedStyle(up).display==='none')return;
    const a=lo.getBoundingClientRect(),b=up.getBoundingClientRect();if(b.bottom>a.top-8)up.style.bottom=((innerHeight-a.top+10)/z(up))+'px'};
  put(A,B);put(B,C);if(D)put(C,D);   // 627: godziny otwarcia nad „Prowadź tutaj”
}""","""  const A=$('brwBack'),B=$('brwFav'),C=$('brwGo'),D=$('brwOh');if(!A||!B||!C)return;
  {const an=[A,B,C,D].filter(e=>e&&e.getAnimations).flatMap(e=>e.getAnimations()).filter(a=>{try{return a.playState!=='finished'&&a.playState!=='idle'&&isFinite(a.effect.getComputedTiming().endTime)}catch(x){return false}});
   if(an.length){if(!brwStack.w){brwStack.w=1;const go=()=>{if(!brwStack.w)return;brwStack.w=0;try{brwStack()}catch(e){}};Promise.all(an.map(a=>a.finished.catch(()=>{}))).then(go);setTimeout(go,1200)}return}}   // 646: w trakcie animacji wejścia położenia są przesunięte – po niej (wolny telefon)
  for(const e of [A,B,C,D])if(e){e.style.bottom='';e.style.left='';e.style.transform='';e.style.visibility=''}   // najpierw położenie z arkusza stylów (646: także wiersz)
  const z=e=>{const v=parseFloat(getComputedStyle(e).zoom);return isFinite(v)&&v>0?v:1};
  const vis=e=>!!e&&getComputedStyle(e).display!=='none';
  const put=(lo,up)=>{if(!vis(lo)||!vis(up))return;
    const a=lo.getBoundingClientRect(),b=up.getBoundingClientRect();if(b.bottom>a.top-8)up.style.bottom=((innerHeight-a.top+10)/z(up))+'px'};
  put(A,B);put(B,C);if(D)put(C,D);   // 627: godziny otwarcia nad „Prowadź tutaj”
  // Wersja 646: niski ekran – kolumna nie może wejść pod górny pasek (ani poza ekran)
  const ban=$('banner'),bb=ban&&vis(ban)?ban.getBoundingClientRect():null,lim=Math.max(4,bb&&bb.height?bb.bottom+8:0);
  const topOf=L=>Math.min(...L.filter(vis).map(e=>e.getBoundingClientRect().top));
  if(topOf([A,B,C,D])>=lim)return;
  const W=innerWidth,M=74,rw=L=>L.reduce((t,e)=>t+e.getBoundingClientRect().width,0)+10*(L.length-1);
  const row=(L,yb)=>{let x=(W-rw(L))/2;const H=Math.max(...L.map(e=>e.getBoundingClientRect().height));   // wiersz: środki na jednej wysokości
    for(const e of L){const r=e.getBoundingClientRect();e.style.transform='none';e.style.left=(x/z(e))+'px';e.style.bottom=((yb+(H-r.height)/2)/z(e))+'px';x+=r.width+10}};
  const yA=innerHeight-A.getBoundingClientRect().bottom;
  const above=(lo,up)=>{const L=lo.filter(vis);if(!L.length||!vis(up))return;const t=Math.min(...L.map(e=>e.getBoundingClientRect().top));up.style.bottom=((innerHeight-t+10)/z(up))+'px'};
  if(vis(A)&&vis(B)&&rw([B,A])<=W-2*M){row([B,A],yA);above([A,B],C);if(D)above(vis(C)?[C]:[A,B],D)}   // „Zapisz” i „Wróć” obok siebie, „Prowadź tutaj” tuż nad nimi
  if(D&&vis(D)&&topOf([D])<lim){   // godziny obok „Prowadź tutaj” albo wcale
    const c=C.getBoundingClientRect(),d=D.getBoundingClientRect();
    if(vis(C)&&c.right+10+d.width<=W-M&&c.top>=lim){D.style.transform='none';D.style.left=((c.right+10)/z(D))+'px';D.style.bottom=((innerHeight-c.bottom+(c.height-d.height)/2)/z(D))+'px'}
    else D.style.visibility='hidden';
  }
}""")
rep("""      e.className=c;e.innerHTML=icoSvg('clock');e.append(T);e.title='Godziny otwarcia z OpenStreetMap';
      if(e.style.display!=='flex'){e.style.display='flex';try{brwStack()}catch(x){}}};""","""      e.className=c;e.innerHTML=icoSvg('clock');e.append(T);e.title='Godziny otwarcia z OpenStreetMap';
      e.style.display='flex';try{brwStack()}catch(x){}};   // 646: po każdej zmianie napisu – na nowo (inna szerokość)""")
rep('<span id="ver">wersja 645<','<span id="ver">wersja 646<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
