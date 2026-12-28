# Wersja 615: napis „Strefa czystego transportu” przy jej granicy na mapie – w punkcie granicy najbliższym środka ekranu (zielona plakietka
# z liściem; strefa zapowiedziana – szara „… od 1 marca 2099”); bez napisu, gdy granica jest przy krawędzi ekranu
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  const W=vpW(),H=vpH(),m=40,dk=document.body.classList.contains('night');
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
    }""","""  const W=vpW(),H=vpH(),m=40,dk=document.body.classList.contains('night'),cx=W/2,cy=H*.45;let lab=null;   // lab – punkt granicy najbliższy środka ekranu (Wersja 615)
  mx.save();mx.lineCap='round';mx.lineJoin='round';
  for(const z of Z){
    const fut=sctFut(z);mx.beginPath();
    for(const r of z.o.concat(z.i)){
      let pen=false,pv=null;
      for(let i=0;i<r.length;i+=2){
        const q=proj(r[i+1],r[i]);if(!q){pen=false;pv=null;continue}
        if(pv&&((pv.x<-m&&q.x<-m)||(pv.x>W+m&&q.x>W+m)||(pv.y<-m&&q.y<-m)||(pv.y>H+m&&q.y>H+m)))pen=false;   // odcinek poza ekranem
        if(pen){mx.lineTo(q.x,q.y);
          const dx=q.x-pv.x,dy=q.y-pv.y,L=dx*dx+dy*dy;let t=L>0?((cx-pv.x)*dx+(cy-pv.y)*dy)/L:0;t=t<0?0:t>1?1:t;
          const x=pv.x+t*dx,y=pv.y+t*dy,d=(x-cx)*(x-cx)+(y-cy)*(y-cy);if(!lab||d<lab.d)lab={d,x,y,z}}
        else{mx.moveTo(q.x,q.y);pen=true}
        pv=q;
      }
    }""")
rep("""    mx.setLineDash([10,7]);mx.lineWidth=3;mx.strokeStyle=fut?(dk?'#9aa7b6':'#6b7686'):(dk?'#5fd08f':'#1f8a4c');mx.stroke();
  }
  mx.setLineDash([]);mx.restore();
}""","""    mx.setLineDash([10,7]);mx.lineWidth=3;mx.strokeStyle=fut?(dk?'#9aa7b6':'#6b7686'):(dk?'#5fd08f':'#1f8a4c');mx.stroke();
  }
  mx.setLineDash([]);
  if(lab&&lab.x>60&&lab.x<W-60&&lab.y>90&&lab.y<H-130){   // napis przy granicy (nie przy samej krawędzi ekranu – tam są przyciski)
    const fut=sctFut(lab.z),t=fut?'Strefa czystego transportu od '+sctDate(lab.z.sd):'Strefa czystego transportu';
    mx.font='700 12px '+FONT_UI;const tw=mx.measureText(t).width,h=22,w=Math.ceil(tw)+31,x=Math.round(Math.min(W-8-w,Math.max(8,lab.x-w/2))),y=Math.round(lab.y-h/2);
    mx.beginPath();if(mx.roundRect)mx.roundRect(x,y,w,h,11);else mx.rect(x,y,w,h);
    mx.lineWidth=2;mx.strokeStyle=dk?'rgba(10,13,18,.6)':'rgba(255,255,255,.9)';mx.stroke();
    mx.fillStyle=fut?(dk?'#4b5563':'#6b7686'):(dk?'#17723f':'#1f8a4c');mx.fill();
    icoDraw(mx,'leaf',x+14,y+h/2,13,'#fff',2.2);
    mx.fillStyle='#fff';mx.textAlign='left';mx.textBaseline='middle';mx.fillText(t,x+24,y+h/2+.5);
    drawSct.lab={x:x+w/2,y:y+h/2,w,t};
  }
  mx.restore();
}""")
rep("function drawSct(){\n  if(!SCT||!SCT.z.length||!vec||!vf||!featOn('sctOn'))return;","function drawSct(){\n  drawSct.lab=null;if(!SCT||!SCT.z.length||!vec||!vf||!featOn('sctOn'))return;")
rep('<span id="ver">wersja 614<','<span id="ver">wersja 615<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
