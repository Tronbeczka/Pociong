# Wersja 446: etykiety tras do wyboru na mapie (trasa na mapie z planera, podgląd z wybranego startu) – obok czasu liczba przejazdów kolejowych
# z ikoną pociągu (jak w kartach tras), gdy jest znana dla wszystkich tras; dotąd na mapie dało się porównać tylko czas
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  const W=vpW(),H=vpH(),x0=58,x1=W-62,y0=Math.max(uiTopLim||0,100)+10,y1=H-104,fastD=Math.min(...L.map(x=>x.duration)),placed=[];""",
"""  const W=vpW(),H=vpH(),x0=58,x1=W-62,y0=Math.max(uiTopLim||0,100)+10,y1=H-104,fastD=Math.min(...L.map(x=>x.duration)),placed=[];
  const known=L.every(r=>Array.isArray(r.xsN));   // Wersja 446: liczba przejazdów – tylko gdy znana dla wszystkich tras (porównanie)""")
rep("""    const dd=Math.round((r.duration-fastD)/60),t=(i+1)+' · '+fmtMin(r.duration/60)+(!sel&&dd>0?' (+'+dd+')':''),w=Math.ceil(mx.measureText(t).width)+16,h=24;""",
"""    const dd=Math.round((r.duration-fastD)/60),t=(i+1)+' · '+fmtMin(r.duration/60)+(!sel&&dd>0?' (+'+dd+')':''),tw=Math.ceil(mx.measureText(t).width),xn=known?r.xsN.length:null,
      cw=xn!=null?6+13+3+Math.ceil(mx.measureText(String(xn)).width):0,w=tw+16+cw,h=24;""")
rep("""    at.i=i;at.sel=sel;placed.push(at);""","""    at.i=i;at.sel=sel;at.xn=xn;placed.push(at);""")
rep("""mx.fillStyle='#fff';mx.textAlign='center';mx.textBaseline='middle';mx.fillText(t,0,1);mx.restore();""",
"""mx.fillStyle='#fff';mx.textBaseline='middle';
    if(xn==null){mx.textAlign='center';mx.fillText(t,0,1)}
    else{const lx=-w/2+8,ix=lx+tw+6+6.5;mx.textAlign='left';mx.fillText(t,lx,1);icoDraw(mx,'train',ix,0,13,'#fff',2.4);mx.fillText(String(xn),ix+6.5+3,1)}   // Wersja 446: ikona pociągu i liczba przejazdów
    mx.restore();""")
rep('<span id="ver">wersja 445<','<span id="ver">wersja 446<')
open(dst,'w').write(s);print('zapisano',dst)
