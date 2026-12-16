# Wersja 251: ikony manewrów jak w nawigacjach samochodowych – rondo z drogą do właściwego zjazdu i jego numerem, rozwidlenie (wybrana odnoga),
# zjazd / wjazd na drogę szybkiego ruchu, włączanie się do ruchu, ostry skręt. Dotąd rondo miało jedną ogólną ikonę (koło ze strzałką w górę),
# a rozwidlenie, zjazd i włączanie się – ikonę skrętu „lekko w lewo / w prawo”.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function navIcon(k){
  const g=d=>'<g fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round">'+d+'</g>';""",
"""// Wersja 251: rondo (ruch przeciwnie do wskazówek zegara): szary pierścień, biała droga od wjazdu (dół) do zjazdu pod kątem z kierunku manewru, numer zjazdu w środku.
// Kąt zjazdu (od góry ikony, zgodnie z ruchem wskazówek zegara): w prawo 90°, prosto 0°, w lewo −90°, zawracanie −150°; bez kierunku – z numeru zjazdu (rondo o czterech wlotach).
const RB_TH={'sharp right':135,right:90,'slight right':45,straight:0,'slight left':-45,left:-90,'sharp left':-135,uturn:-150};
function rbTh(m,ex){const t=RB_TH[m||''];return t!=null?t:ex?[90,0,-90,-150][Math.min(3,Math.max(1,ex)-1)]:0}
function rbAng(st,m){   // kąt z TomTom (turnAngleInDecimalDegrees), o ile zgadza się z kierunkiem manewru; inaczej – z kierunku manewru
  const a=st.ang;if(a==null||!isFinite(a))return rbTh(m,st.exit||1);
  const ok=m==='uturn'?Math.abs(a)>=120:m.includes('right')?a>0:m.includes('left')?a<0:m==='straight'?Math.abs(a)<60:true;
  return ok?(Math.abs(a)>=165?-150:Math.round(a)):rbTh(m,st.exit||1);
}
function icChev(x,y,dx,dy,w){   // grot strzałki w punkcie (x,y) skierowany wzdłuż (dx,dy)
  const L=Math.hypot(dx,dy)||1,ux=dx/L,uy=dy/L,f=v=>v.toFixed(2);
  return 'M'+f(x-w*ux-w*uy)+' '+f(y-w*uy+w*ux)+'L'+f(x)+' '+f(y)+'L'+f(x-w*ux+w*uy)+' '+f(y-w*uy-w*ux);
}
function rbIcon(th,ex){
  const r=7.5,cy=21,R=18.5,a=th*Math.PI/180,sn=Math.sin(a),cs=Math.cos(a),f=v=>v.toFixed(2);
  const px=20+r*sn,py=cy-r*cs,qx=20+R*sn,qy=cy-R*cs,large=180-th>180?1:0;
  return '<circle cx="20" cy="'+cy+'" r="'+r+'" fill="none" stroke="rgba(255,255,255,.36)" stroke-width="3.2"/>'+
    '<path d="M20 39V'+(cy+r)+'A'+r+' '+r+' 0 '+large+' 0 '+f(px)+' '+f(py)+'L'+f(qx)+' '+f(qy)+icChev(qx,qy,sn,-cs,4.8)+'" fill="none" stroke="#fff" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>'+
    (ex?'<text x="20" y="'+(cy+3.6)+'" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff" font-family="Barlow Semi Condensed,system-ui,sans-serif">'+ex+'</text>':'');
}
function navIcon(k){
  const g=d=>'<g fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round">'+d+'</g>';
  if(typeof k==='string'&&k.startsWith('rb|')){const q=k.split('|');return rbIcon(+q[1]||0,q[2]?+q[2]:null)}
  const dim=d=>'<g fill="none" stroke="rgba(255,255,255,.36)" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round">'+d+'</g>';
  const mir=x=>'<g transform="matrix(-1 0 0 1 40 0)">'+x+'</g>';   // odbicie lewo–prawo
  const fork=dim('<path d="M20 25L29.5 10"/>')+g('<path d="M20 37V25L10.5 10'+icChev(10.5,10,-9.5,-15,5.6)+'"/>');   // trzymaj się lewej
  const ramp=dim('<path d="M13 37V3"/>')+g('<path d="M13 37V28Q13 21.5 19 17.5L28.5 11'+icChev(28.5,11,9.5,-6.5,5.6)+'"/>');   // zjazd w prawo
  const merge=dim('<path d="M11 37Q11 28 20 22"/>')+g('<path d="M29 37Q29 28 20 22V4'+icChev(20,4,0,-1,5.6)+'"/>');   // włącz się w lewo (z prawej strony)
  const sharp=g('<path d="M13 37V8L29 26'+icChev(29,26,16,18,5.2)+'"/>');   // ostro w prawo
  if(k==='forkL')return fork;if(k==='forkR')return mir(fork);
  if(k==='rampR')return ramp;if(k==='rampL')return mir(ramp);
  if(k==='mergeL')return merge;if(k==='mergeR')return mir(merge);
  if(k==='shright')return sharp;if(k==='shleft')return mir(sharp);""")
rep("""   case 'roundabout':case 'rotary':txt='Na rondzie zjedź '+(st.exit||1)+'. zjazdem';ic='round';break;
   case 'roundabout turn':txt='Na rondzie skręć '+adv;ic='round';break;""",
"""   case 'roundabout':case 'rotary':txt='Na rondzie zjedź '+(st.exit||1)+'. zjazdem';ic='rb|'+rbTh(m,st.exit||1)+'|'+(st.exit||1);break;   // Wersja 251: rondo z drogą do zjazdu i numerem
   case 'roundabout turn':txt='Na rondzie skręć '+adv;ic='rb|'+rbTh(m,null)+'|';break;""")
rep("""   case 'fork':txt='Na rozwidleniu trzymaj się '+(L?'lewej':'prawej');ic=L?'sleft':'sright';break;
   case 'merge':txt='Włącz się do ruchu';ic=L?'sleft':R?'sright':'straight';break;
   case 'on ramp':txt='Wjedź na zjazd '+adv;ic=L?'sleft':'sright';break;
   case 'off ramp':txt='Zjedź zjazdem '+adv;ic=L?'sleft':'sright';break;""",
"""   case 'fork':txt='Na rozwidleniu trzymaj się '+(L?'lewej':'prawej');ic=L?'forkL':'forkR';break;   // Wersja 251: rozwidlenie, zjazd, włączanie się – własne ikony
   case 'merge':txt='Włącz się do ruchu';ic=L?'mergeL':R?'mergeR':'straight';break;
   case 'on ramp':txt='Wjedź na zjazd '+adv;ic=L?'rampL':'rampR';break;
   case 'off ramp':txt='Zjedź zjazdem '+adv;ic=L?'rampL':'rampR';break;""")
rep("""   case 'end of road':txt='Na końcu drogi skręć '+adv;ic=L?'left':'right';break;""","""   case 'end of road':txt='Na końcu drogi skręć '+adv;ic=sharp?(L?'shleft':'shright'):(L?'left':'right');break;""")
rep("""    else if(L||R){txt='Skręć '+adv;ic=slight?(L?'sleft':'sright'):(L?'left':'right')}""",
"""    else if(L||R){txt='Skręć '+adv;ic=slight?(L?'sleft':'sright'):sharp?(L?'shleft':'shright'):(L?'left':'right')}   // Wersja 251: ostry skręt – własna ikona""")
# TomTom podaje kąt skrętu – na rondzie dokładny kierunek zjazdu (ikona); 180° = zawracanie
rep("""ref:(x.roadNumbers||[]).join(';'),dest:x.signpostText||'',dist:""","""ref:(x.roadNumbers||[]).join(';'),dest:x.signpostText||'',ang:typeof x.turnAngleInDecimalDegrees==='number'?x.turnAngleInDecimalDegrees:null,dist:""")
rep("""ic='rb|'+rbTh(m,st.exit||1)+'|'+(st.exit||1);break;   // Wersja 251: rondo z drogą do zjazdu i numerem""",
"""ic='rb|'+rbAng(st,m)+'|'+(st.exit||1);break;   // Wersja 251: rondo z drogą do zjazdu i numerem (kąt z TomTom albo z kierunku manewru)""")
rep('<span id="ver">wersja 250<','<span id="ver">wersja 251<')
open(dst,'w').write(s);print('zapisano',dst)
