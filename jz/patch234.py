# Wersja 234: napisy i ikonki na mapie dopasowane do zdjęć lotniczych.
# Na zdjęciach (i dotąd częściowo nocą) napisy miały białą obwódkę i ciemne litery jak na jasnej rysowanej mapie – wyglądały jak naklejki. Teraz na zdjęciach
# (w dzień) i nocą: jasne litery z ciemną obwódką – etykiety przejazdów, podpisy odcinkowego pomiaru, nazwa najbliższego pociągu, nazwy ulic i miejscowości,
# podpisy znajomych. Ikonki (fotoradary, światła, znaki, zdarzenia, parkingi i stacje) mają na zdjęciach miękki cień (odcinają się od tła), a pociągi – cień
# zamiast białej poświaty. Kształty i kolory ikonek bez zmian; rysowana mapa w dzień bez zmian.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
# 1) pomocnicze: ciemna mapa (noc albo zdjęcia) i barwy napisów na zdjęciach
a="if(ortoOn)ortoUI(true);   // od pierwszej klatki (zdjęcia są domyślne) – bez przeskoku z białych kart\n"
rep(a,a+"""var OLB={halo:'rgba(12,16,22,.8)',lbl:'#f3f5f8',lblMw:'#ffe1b3',plbl:'#ffffff',wnl:'#b3dcff'};   // Wersja 234: napisy na zdjęciach – jasne litery, ciemna obwódka
function mapDark(){return night||ortoUIon}   // Wersja 234: mapa ciemna (noc albo zdjęcia lotnicze) – napisy jasne z ciemną obwódką
""")
# 2) nazwy ulic (na płótnie mapy): na zdjęciach w dzień barwy OLB
rep("""    if(D.LB&&s>=.3){   // nazwy ulic: ważniejsze drogi pierwsze, bez nakładania się i bez powtórzeń tej samej nazwy tuż obok siebie
      c.font='600 13px '+FONT_UI;""","""    if(D.LB&&s>=.3){   // nazwy ulic: ważniejsze drogi pierwsze, bez nakładania się i bez powtórzeń tej samej nazwy tuż obok siebie
      const LP=OF&&!night?OLB:pal;   // Wersja 234: na zdjęciach jasne litery z ciemną obwódką
      c.font='600 13px '+FONT_UI;""")
rep("""        c.strokeStyle=pal.halo;c.strokeText(l.n,0,0);c.fillStyle=(l.c==='mw'||l.c==='pr')?pal.lblMw:pal.lbl;c.fillText(l.n,0,0);c.restore();""",
"""        c.strokeStyle=LP.halo;c.strokeText(l.n,0,0);c.fillStyle=(l.c==='mw'||l.c==='pr')?LP.lblMw:LP.lbl;c.fillText(l.n,0,0);c.restore();""")
# 3) nazwy miejscowości
rep("""function drawPlaces(){
  const D=vecData,Wd=(vf&&vf.s<.45)?wideD:null;
  if(!(vec&&vf&&(D||Wd)))return;
  const s=vf.s;if(s>.95)return;
  const W=window.innerWidth,H=window.innerHeight,pal=themePal(PAL[night?'night':'day']);""","""function drawPlaces(){
  const D=vecData,Wd=(vf&&vf.s<.45)?wideD:null;
  if(!(vec&&vf&&(D||Wd)))return;
  const s=vf.s;if(s>.95)return;
  const W=window.innerWidth,H=window.innerHeight,pal=(p=>!night&&ortoUIon?Object.assign({},p,OLB):p)(themePal(PAL[night?'night':'day']));   // Wersja 234: na zdjęciach barwy OLB""")
# 4) etykiety przejazdów
rep("""  for(const {L,cx,lh,IW} of XLABP){
    mx.font='700 '+L.fs+'px '+FONT_UI;
    L.lines.forEach(([t,col,ic],i)=>{const yy=L.y+i*lh,halo=night?'rgba(10,13,18,.92)':'rgba(255,255,255,.96)',fc=night?(XNC[col]||col):col;""","""  const dk=mapDark();   // Wersja 234: na zdjęciach jak nocą – jasne litery z ciemną obwódką
  for(const {L,cx,lh,IW} of XLABP){
    mx.font='700 '+L.fs+'px '+FONT_UI;
    L.lines.forEach(([t,col,ic],i)=>{const yy=L.y+i*lh,halo=dk?'rgba(10,13,18,.92)':'rgba(255,255,255,.96)',fc=dk?(XNC[col]||col):col;""")
# 5) podpis odcinkowego pomiaru
rep("""  mx.strokeStyle='rgba(255,255,255,.95)';mx.strokeText(it.lab,0,it.u+3);mx.fillStyle='#bf360c';mx.fillText(it.lab,0,it.u+3);mx.restore();""",
"""  const dk=mapDark();mx.strokeStyle=dk?'rgba(10,13,18,.9)':'rgba(255,255,255,.95)';mx.strokeText(it.lab,0,it.u+3);mx.fillStyle=dk?'#ffb199':'#bf360c';mx.fillText(it.lab,0,it.u+3);mx.restore();   // Wersja 234: na zdjęciach i nocą jasne litery""")
# 6) nazwa najbliższego pociągu
rep("""      mx.strokeStyle='rgba(255,255,255,.95)';mx.strokeText(nm,x,y-r-9);mx.fillStyle='#1a56b8';mx.fillText(nm,x,y-r-9);""",
"""      const dk=mapDark();mx.strokeStyle=dk?'rgba(10,13,18,.9)':'rgba(255,255,255,.95)';mx.strokeText(nm,x,y-r-9);mx.fillStyle=dk?'#a8c8ff':'#1a56b8';mx.fillText(nm,x,y-r-9);   // Wersja 234""")
# 7) podpisy znajomych
rep("""    mx.strokeStyle='rgba(255,255,255,.95)';mx.strokeText(t,0,u+3);mx.fillStyle='#1f2933';mx.fillText(t,0,u+3);""",
"""    const dk=mapDark();mx.strokeStyle=dk?'rgba(10,13,18,.9)':'rgba(255,255,255,.95)';mx.strokeText(t,0,u+3);mx.fillStyle=dk?'#eef1f5':'#1f2933';mx.fillText(t,0,u+3);   // Wersja 234""")
# 8) ikonki: na zdjęciach z miękkim cieniem (cień całej ikonki – rysunek na osobnym płótnie, potem z cieniem)
rep("""function icSprite(key,u,draw,arg){   // gotowy obrazek ikonki: draw(c,u,arg) rysuje ją na płótnie c wokół punktu (0,0)
  const uq=Math.round(u*4)/4,r=Math.min(2,window.devicePixelRatio||1),k=key+'|'+uq+'|'+r;let sp=SG_SPR.get(k);if(sp)return sp;
  if(SG_SPR.size>400)SG_SPR.clear();
  const half=Math.ceil(uq*1.45+3),cv=document.createElement('canvas');cv.width=cv.height=Math.ceil(2*half*r);
  const c=cv.getContext('2d');c.setTransform(r,0,0,r,0,0);c.translate(half,half);draw(c,uq,arg);
  sp={cv,half,r};SG_SPR.set(k,sp);return sp;
}""","""function icSprite(key,u,draw,arg){   // gotowy obrazek ikonki: draw(c,u,arg) rysuje ją na płótnie c wokół punktu (0,0)
  const sh=ortoUIon,uq=Math.round(u*4)/4,r=Math.min(2,window.devicePixelRatio||1),k=key+'|'+uq+'|'+r+(sh?'|o':'');let sp=SG_SPR.get(k);if(sp)return sp;
  if(SG_SPR.size>400)SG_SPR.clear();
  const half=Math.ceil(uq*1.45+3)+(sh?3:0),cv=document.createElement('canvas');cv.width=cv.height=Math.ceil(2*half*r);
  const c=cv.getContext('2d');
  if(sh){const t=document.createElement('canvas');t.width=t.height=cv.width;const tc=t.getContext('2d');tc.setTransform(r,0,0,r,0,0);tc.translate(half,half);draw(tc,uq,arg);
    c.shadowColor='rgba(0,0,0,.55)';c.shadowBlur=3*r;c.shadowOffsetY=r;c.drawImage(t,0,0)}   // Wersja 234: na zdjęciach miękki cień pod ikonką (odcina się od tła)
  else{c.setTransform(r,0,0,r,0,0);c.translate(half,half);draw(c,uq,arg)}
  sp={cv,half,r};SG_SPR.set(k,sp);return sp;
}""")
# 9) pociągi: na zdjęciach cień zamiast białej poświaty; kropka z cieniem
rep("""  mx.save();mx.translate(x,y);mx.rotate(rad(o.hd+curRot));mx.lineJoin='round';mx.shadowColor='rgba(255,255,255,.85)';mx.shadowBlur=7;""",
"""  mx.save();mx.translate(x,y);mx.rotate(rad(o.hd+curRot));mx.lineJoin='round';if(ortoUIon){mx.shadowColor='rgba(0,0,0,.7)';mx.shadowBlur=5}else{mx.shadowColor='rgba(255,255,255,.85)';mx.shadowBlur=7}   // Wersja 234: na zdjęciach cień zamiast białej poświaty""")
rep("""    else{mx.beginPath();mx.arc(x,y,r,0,6.2832);
    mx.fillStyle=o.rt===false?'#fff':'#f6e05e';mx.fill();mx.lineWidth=Math.max(2,r*.28);mx.strokeStyle='#000';mx.stroke()}""",
"""    else{mx.beginPath();mx.arc(x,y,r,0,6.2832);
    if(ortoUIon){mx.save();mx.shadowColor='rgba(0,0,0,.55)';mx.shadowBlur=4;mx.shadowOffsetY=1}   // Wersja 234: na zdjęciach kropka z cieniem
    mx.fillStyle=o.rt===false?'#fff':'#f6e05e';mx.fill();if(ortoUIon)mx.restore();mx.lineWidth=Math.max(2,r*.28);mx.strokeStyle='#000';mx.stroke()}""")
rep('<span id="ver">wersja 233<','<span id="ver">wersja 234<')
open(dst,'w').write(s);print('zapisano',dst)
