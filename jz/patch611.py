# Wersja 611: granica strefy czystego transportu na mapie – przerywana zielona linia z jasną obwódką (strefa zapowiedziana – szara);
# rysowana, gdy widok jest w pobliżu strefy; bez wypełnienia (nie zasłania dróg ani zdjęć lotniczych)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  drawHeat();\n  const rcut=routeCutBegin();",
    "  drawHeat();\n  try{drawSct()}catch(e){errNote('strefy czystego transportu',e)}   // Wersja 611\n  const rcut=routeCutBegin();")
rep("['drawRadar','radar opadów'],['drawHeat','przejechane ulice'],",
    "['drawRadar','radar opadów'],['drawHeat','przejechane ulice'],['drawSct','strefy czystego transportu'],")
rep("function drawHeat(){\n",
r"""// ---- Wersja 611: granica strefy czystego transportu na mapie ----
function drawSct(){
  if(!SCT||!SCT.z.length||!vec||!vf||!featOn('sctOn'))return;
  const c=vf.cam,Z=SCT.z.filter(z=>!(c.lon<z.bb[0]-.15||c.lon>z.bb[2]+.15||c.lat<z.bb[1]-.1||c.lat>z.bb[3]+.1));if(!Z.length)return;
  const W=vpW(),H=vpH(),m=40,dk=document.body.classList.contains('night');
  mx.save();mx.lineCap='round';mx.lineJoin='round';
  for(const z of Z){
    const fut=sctFut(z);mx.beginPath();
    for(const r of z.o.concat(z.i)){
      let pen=false,pv=null;
      for(let i=0;i<r.length;i+=2){
        const q=proj(r[i+1],r[i]);if(!q){pen=false;pv=null;continue}
        if(pv&&((pv.x<-m&&q.x<-m)||(pv.x>W+m&&q.x>W+m)||(pv.y<-m&&q.y<-m)||(pv.y>H+m&&q.y>H+m)))pen=false;   // odcinek poza ekranem
        if(pen)mx.lineTo(q.x,q.y);else{mx.moveTo(q.x,q.y);pen=true}
        pv=q;
      }
    }
    mx.setLineDash([]);mx.lineWidth=6;mx.strokeStyle=dk?'rgba(10,13,18,.55)':'rgba(255,255,255,.85)';mx.stroke();
    mx.setLineDash([10,7]);mx.lineWidth=3;mx.strokeStyle=fut?(dk?'#9aa7b6':'#6b7686'):(dk?'#5fd08f':'#1f8a4c');mx.stroke();
  }
  mx.setLineDash([]);mx.restore();
}
function drawHeat(){
""")
rep('<span id="ver">wersja 610<','<span id="ver">wersja 611<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
