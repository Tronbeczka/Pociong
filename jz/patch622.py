# Wersja 622: granica strefy czystego transportu także w widoku z daleka (przegląd całej trasy, trasa na mapie z planera, oddalona mapa) –
# dotąd rysowana tylko, gdy środek widoku był najwyżej ok. 10 km od strefy; teraz także, gdy prostokąt strefy jest na ekranie;
# napis tylko przy strefie dość dużej na ekranie (z daleka mała strefa – sama granica, bez napisu zasłaniającego cel i trasę)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  const c=vf.cam,Z=SCT.z.filter(z=>!(c.lon<z.bb[0]-.15||c.lon>z.bb[2]+.15||c.lat<z.bb[1]-.1||c.lat>z.bb[3]+.1));if(!Z.length)return;
  const W=vpW(),H=vpH(),m=40,""","""  const c=vf.cam,W=vpW(),H=vpH();
  const big=new Set();   // strefy dość duże na ekranie, by dostać napis (z daleka mała strefa – sama granica, bez napisu zasłaniającego trasę i cel)
  const seen=z=>{const near=!(c.lon<z.bb[0]-.15||c.lon>z.bb[2]+.15||c.lat<z.bb[1]-.1||c.lat>z.bb[3]+.1);   // widok przy strefie
    const P=[[z.bb[1],z.bb[0]],[z.bb[1],z.bb[2]],[z.bb[3],z.bb[0]],[z.bb[3],z.bb[2]]].map(q=>proj(q[0],q[1]));
    if(P.some(q=>!q)){if(near)big.add(z);return near}   // część strefy za kamerą (widok jazdy przy strefie)
    const xs=P.map(q=>q.x),ys=P.map(q=>q.y),x0=Math.min(...xs),x1=Math.max(...xs),y0=Math.min(...ys),y1=Math.max(...ys),sp=Math.max(x1-x0,y1-y0);
    if(sp>=160)big.add(z);
    return near||(x1>0&&x0<W&&y1>0&&y0<H&&sp>4)};   // z daleka: prostokąt strefy na ekranie (Wersja 622)
  const Z=SCT.z.filter(seen);drawSct.n=Z.length;if(!Z.length)return;
  const m=40,""")
rep("function drawSct(){\n  drawSct.lab=null;","function drawSct(){\n  drawSct.lab=null;drawSct.n=0;")
rep("  if(lab&&lab.x>60&&lab.x<W-60&&lab.y>90&&lab.y<H-130){","  if(lab&&big.has(lab.z)&&lab.x>60&&lab.x<W-60&&lab.y>90&&lab.y<H-130){")
rep('<span id="ver">wersja 621<','<span id="ver">wersja 622<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
