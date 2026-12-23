# Wersja 434: starsze Safari (iOS 15 – np. iPhone 6s, 7) i starsze przeglądarki nie znają zaokrąglonych prostokątów na płótnie (roundRect):
# etykiety tras do wyboru na mapie, etykiety pogody na trasie i pociągi w wybranym wyglądzie nie rysowały się (błąd przy rysowaniu);
# teraz zastępcza funkcja, gdy przeglądarka jej nie ma (nowsze przeglądarki – bez zmian, własna funkcja przeglądarki)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""<script>
const $=id=>document.getElementById(id);
""","""<script>
const $=id=>document.getElementById(id);
(()=>{   /* Wersja 434: zaokrąglony prostokąt na płótnie (roundRect) dla przeglądarek bez niego (Safari przed 16, starsze Chrome) */
  const rr=function(x,y,w,h,r){let q=Array.isArray(r)?r[0]:r;q=typeof q==='object'&&q?q.x:q;if(w<0){x+=w;w=-w}if(h<0){y+=h;h=-h}
    q=Math.max(0,Math.min(+q||0,w/2,h/2));
    this.moveTo(x+q,y);this.lineTo(x+w-q,y);this.arcTo(x+w,y,x+w,y+q,q);this.lineTo(x+w,y+h-q);this.arcTo(x+w,y+h,x+w-q,y+h,q);
    this.lineTo(x+q,y+h);this.arcTo(x,y+h,x,y+h-q,q);this.lineTo(x,y+q);this.arcTo(x,y,x+q,y,q);this.closePath()};
  for(const n of ['CanvasRenderingContext2D','Path2D','OffscreenCanvasRenderingContext2D'])try{const C=window[n];if(C&&C.prototype&&typeof C.prototype.roundRect!=='function')C.prototype.roundRect=rr}catch(e){}
})();
""")
rep('<span id="ver">wersja 433<','<span id="ver">wersja 434<')
open(dst,'w').write(s);print('zapisano',dst)
