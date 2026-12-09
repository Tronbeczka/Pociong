// ---- Nowe modele (odblokowywane osiągnięciami) ----
// Wersja 233: auto z tyłu dopracowane – miękki cień pod autem, cieniowane nadwozie i dach (zaokrąglenie, odblask na krawędzi), szyba z odbiciem nieba, opony,
// zderzak z dyfuzorem, lampy z kloszem, trzecie światło stopu, lusterka, tablica we wnęce. Te same wymiary i ten sam kształt co dotąd (bw, by, rw, rt, sl, ww, wy).
// Lakier: tylko kolory c1 (nadwozie) i c2 (dach) – cieniowanie to półprzezroczysta biel i czerń, więc zmiana lakieru (carSvg) zmienia całe auto.
// Gradienty mają w id znacznik __ID__ – carSvg zamienia go na numer (każda ikona na stronie ma własne id).
const CAR_DEFS='<defs>'
 +'<radialGradient id="s__ID__"><stop offset="0" stop-color="#000" stop-opacity=".62"/><stop offset=".55" stop-color="#000" stop-opacity=".34"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'
 +'<linearGradient id="b__ID__" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".34"/><stop offset=".16" stop-color="#fff" stop-opacity=".12"/><stop offset=".36" stop-color="#fff" stop-opacity="0"/><stop offset=".62" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".3"/></linearGradient>'
 +'<linearGradient id="x__ID__" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity=".34"/><stop offset=".09" stop-color="#000" stop-opacity=".1"/><stop offset=".2" stop-color="#000" stop-opacity="0"/><stop offset=".8" stop-color="#000" stop-opacity="0"/><stop offset=".91" stop-color="#000" stop-opacity=".1"/><stop offset="1" stop-color="#000" stop-opacity=".34"/></linearGradient>'
 +'<linearGradient id="r__ID__" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".3"/><stop offset=".4" stop-color="#fff" stop-opacity=".06"/><stop offset="1" stop-color="#000" stop-opacity=".2"/></linearGradient>'
 +'<linearGradient id="g__ID__" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a4d62"/><stop offset=".55" stop-color="#18222d"/><stop offset="1" stop-color="#0c1218"/></linearGradient>'
 +'<linearGradient id="t__ID__" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".3" stop-color="#fff" stop-opacity=".07"/><stop offset=".5" stop-color="#fff" stop-opacity=".14"/><stop offset=".7" stop-color="#fff" stop-opacity=".07"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
 +'</defs>';
function genCar(o){
  const bw=o.bw||36,by=o.by||32,rw=o.rw||24,rt=o.rt||14,sl=o.sl||6,ww=o.ww||15,wy=o.wy||52,c1=o.c1,c2=o.c2||o.c1,x=o.x||'',L=50-bw,R=50+bw;
  const f=v=>String(Math.round(v*100)/100),M=v=>100-v,u=id=>'url(#'+id+'__ID__)';
  const bot='L'+f(R-1)+' 58.5Q'+f(R-.6)+' 62 '+f(R-4.5)+' 62.4Q50 66.6 '+f(L+4.5)+' 62.4Q'+f(L+.6)+' 62 '+f(L+1)+' 58.5';
  const body='M'+f(L+1)+' 58.5L'+f(L+3)+' '+f(by+1.5)+'Q'+f(L+3.3)+' '+f(by-1.4)+' '+f(L+6.5)+' '+f(by-2.2)+'Q50 '+f(by-8.4)+' '+f(R-6.5)+' '+f(by-2.2)+'Q'+f(R-3.3)+' '+f(by-1.4)+' '+f(R-3)+' '+f(by+1.5)+bot+'Z';
  let s='<svg viewBox="0 0 100 80">'+CAR_DEFS+'<ellipse cx="50" cy="73.5" rx="'+f(bw+7)+'" ry="6.8" fill="'+u('s')+'"/>';
  for(const X of [L-3,R+3-ww])s+='<rect x="'+f(X)+'" y="'+f(wy)+'" width="'+f(ww)+'" height="19" rx="5" fill="#141518"/><rect x="'+f(X)+'" y="'+f(wy)+'" width="'+f(ww)+'" height="19" rx="5" fill="'+u('t')+'"/>';   // opony
  s+='<path d="'+body+'" fill="'+c1+'"/><path d="'+body+'" fill="'+u('b')+'"/><path d="'+body+'" fill="'+u('x')+'"/>';   // nadwozie i jego cieniowanie
  s+='<path d="M'+f(L+1.5)+' 54.2L'+f(R-1.5)+' 54.2'+bot+'Z" fill="#000" opacity=".2"/><path d="M'+f(L+2)+' 54.2H'+f(R-2)+'" stroke="#fff" stroke-opacity=".22" stroke-width=".7"/>';   // zderzak
  s+='<path d="M'+f(L+12)+' 62.9Q50 66.3 '+f(R-12)+' 62.9L'+f(R-14)+' 64.4Q50 67.6 '+f(L+14)+' 64.4Z" fill="#121417" opacity=".55"/>';   // dyfuzor
  for(const X of [L+4.5,R-9.5])s+='<rect x="'+f(X)+'" y="56.3" width="5" height="1.3" rx=".6" fill="#8e1218"/>';   // odblaski
  if(o.ex)for(const X of (o.ex>1?[L+16,R-16]:[L+16]))s+='<ellipse cx="'+f(X)+'" cy="64.3" rx="2.4" ry="1.25" fill="#23262b" stroke="#8b939c" stroke-width=".6"/>';   // wydech
  s+='<path d="M'+f(L+6.5)+' '+f(by-1.7)+'Q50 '+f(by-7.8)+' '+f(R-6.5)+' '+f(by-1.7)+'" fill="none" stroke="#fff" stroke-opacity=".42" stroke-width=".9"/>';   // odblask na krawędzi bagażnika
  s+='<path d="M'+f(L+8)+' '+f(by+10)+'Q50 '+f(by+7)+' '+f(R-8)+' '+f(by+10)+'" fill="none" stroke="#000" stroke-opacity=".14" stroke-width=".7"/>';   // krawędź klapy
  for(const sg of [1,-1]){const X=v=>sg>0?v:M(v),cx=f(X(L+1.2)),cy=f(by-2.6),rot=' transform="rotate('+(sg>0?-10:10)+' '+cx+' '+cy+')"';   // lusterka (obudowa w kolorze nadwozia, z cieniem od dołu)
    s+='<rect x="'+f(sg>0?L+3:M(L+6.5))+'" y="'+f(by-3.1)+'" width="3.5" height="1.1" fill="'+c1+'"/>'
      +'<ellipse cx="'+cx+'" cy="'+cy+'" rx="2.9" ry="1.5" fill="'+c1+'"'+rot+'/><ellipse cx="'+cx+'" cy="'+cy+'" rx="2.9" ry="1.5" fill="'+u('b')+'"'+rot+'/>'
      +'<ellipse cx="'+cx+'" cy="'+f(by-2.1)+'" rx="2.5" ry=".9" fill="#000" opacity=".25"'+rot+'/>'}
  if(!o.open){
    const cab='M'+f(50-rw)+' '+f(by)+'L'+f(50-rw+sl)+' '+f(rt)+'Q50 '+f(rt-6)+' '+f(50+rw-sl)+' '+f(rt)+'L'+f(50+rw)+' '+f(by)+'Q50 '+f(by-5)+' '+f(50-rw)+' '+f(by)+'Z';
    s+='<path d="'+cab+'" fill="'+c2+'"/><path d="'+cab+'" fill="'+u('r')+'"/><path d="'+cab+'" fill="'+u('x')+'"/>';   // dach i słupki
    const tlx=50-rw+sl+3,trx=50+rw-sl-3,blx=50-rw+5,brx=50+rw-5,ty=rt+4,yb=by-3;
    s+='<path d="M'+f(blx)+' '+f(yb)+'L'+f(tlx)+' '+f(ty)+'Q50 '+f(rt-1)+' '+f(trx)+' '+f(ty)+'L'+f(brx)+' '+f(yb)+'Z" fill="'+u('g')+'"/>';   // szyba
    s+='<path d="M'+f(tlx+(trx-tlx)*.14)+' '+f(ty+.6)+'L'+f(tlx+(trx-tlx)*.27)+' '+f(ty+.6)+'L'+f(blx+(brx-blx)*.16)+' '+f(yb-.4)+'L'+f(blx+(brx-blx)*.04)+' '+f(yb-.4)+'Z" fill="#fff" opacity=".13"/>';   // odbicie na szybie
    s+='<path d="M'+f(50-rw+sl+1)+' '+f(rt+.8)+'Q50 '+f(rt-5)+' '+f(50+rw-sl-1)+' '+f(rt+.8)+'" fill="none" stroke="#fff" stroke-opacity=".38" stroke-width=".8"/>';   // odblask na dachu
    s+='<rect x="45.5" y="'+f(rt-1.3)+'" width="9" height="1.3" rx=".6" class="tl" fill="#8e1218"/>';   // trzecie światło stopu
  }
  s+=x;
  for(const sg of [1,-1]){const X=v=>sg>0?v:M(v);   // lampy: obudowa, klosz (światło stopu – klasa tl), odblask
    if(o.lt==='tall'){const y0=by+1.6,y1=Math.min(by+15,50);
      s+='<path d="M'+f(X(L+3.1))+' '+f(y0)+'L'+f(X(L+9.6))+' '+f(y0)+'L'+f(X(L+9.2))+' '+f(y1)+'L'+f(X(L+2.4))+' '+f(y1)+'Z" fill="#5e0a0e"/>'
        +'<path d="M'+f(X(L+3.8))+' '+f(y0+.8)+'L'+f(X(L+8.9))+' '+f(y0+.8)+'L'+f(X(L+8.5))+' '+f(y1-.8)+'L'+f(X(L+3.2))+' '+f(y1-.8)+'Z" class="tl" fill="#b8121a"/>'
        +'<path d="M'+f(X(L+4.4))+' '+f(y0+1.5)+'L'+f(X(L+4))+' '+f(y1-1.5)+'" stroke="#fff" stroke-opacity=".38" stroke-width=".6"/>';
    }else{const yt=Math.min(by+2.2,44),yb=Math.min(by+8,50);
      s+='<path d="M'+f(X(L+3.3))+' '+f(yt)+'L'+f(X(L+16))+' '+f(yt-.8)+'Q'+f(X(L+17.4))+' '+f(yt-.6)+' '+f(X(L+17))+' '+f(yt+1.4)+'L'+f(X(L+15.6))+' '+f(yb)+'L'+f(X(L+4.2))+' '+f(yb+.4)+'Z" fill="#5e0a0e"/>'
        +'<path d="M'+f(X(L+4.1))+' '+f(yt+.75)+'L'+f(X(L+15.6))+' '+f(yt)+'Q'+f(X(L+16.4))+' '+f(yt+.1)+' '+f(X(L+16.2))+' '+f(yt+1.4)+'L'+f(X(L+15))+' '+f(yb-.7)+'L'+f(X(L+4.8))+' '+f(yb-.35)+'Z" class="tl" fill="#b8121a"/>'
        +'<path d="M'+f(X(L+4.8))+' '+f(yt+1.5)+'L'+f(X(L+15))+' '+f(yt+.9)+'" stroke="#fff" stroke-opacity=".38" stroke-width=".6"/>';
    }}
  s+='<rect x="40.2" y="51.4" width="19.6" height="7.6" rx="1.4" fill="#000" opacity=".28"/><rect x="41" y="52" width="18" height="6.4" rx="1" fill="#eee"/>';   // tablica (miejsce na numer – fitPlate)
  return s+'</svg>';
}
function carPolish(svg,body){   // Wersja 233: dla aut rysowanych osobno (motocykl, ciężarówka, autobus, kamper, strzałka) – miękki cień i cieniowanie nadwozia
  svg=svg.replace(/<ellipse cx="([\d.]+)" cy="([\d.]+)" rx="([\d.]+)" ry="([\d.]+)" fill="#000[0-9a-f]"\/>/,(m,cx,cy,rx,ry)=>'<ellipse cx="'+cx+'" cy="'+cy+'" rx="'+(+rx+5)+'" ry="'+(+ry+1.2)+'" fill="url(#s__ID__)"/>');
  if(body){const re=new RegExp('<(path|rect|polygon)([^>]*?) fill="'+body+'"([^>]*?)/>');
    svg=svg.replace(re,(m,t,a,b)=>m+'<'+t+a+' fill="url(#b__ID__)"'+b.replace(/ stroke(-width)?="[^"]*"/g,'').replace(/ class="[^"]*"/g,'')+'/>'+'<'+t+a+' fill="url(#x__ID__)"'+b.replace(/ stroke(-width)?="[^"]*"/g,'').replace(/ class="[^"]*"/g,'')+'/>')}
  svg=svg.replace(/<rect([^>]*?) fill="#111"\/>/g,(m,a)=>m+'<rect'+a+' fill="url(#t__ID__)"/>');   // opony
  return svg.replace(/^(<svg[^>]*>)/,'$1'+CAR_DEFS);
}
