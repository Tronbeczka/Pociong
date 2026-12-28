# Wersja 647: podgląd miejsca na niskim ekranie – wiersz „Zapisz to miejsce” / „Wróć do mojej pozycji” omija znak ograniczenia prędkości
# z lewej (przesuwa się w prawo, gdy jest miejsce) – przy powiększonym interfejsie w poziomie znak zasłaniał brzeg przycisku
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  if(vis(A)&&vis(B)&&rw([B,A])<=W-2*M){row([B,A],yA);above([A,B],C);if(D)above(vis(C)?[C]:[A,B],D)}   // „Zapisz” i „Wróć” obok siebie, „Prowadź tutaj” tuż nad nimi""",
    """  if(vis(A)&&vis(B)&&rw([B,A])<=W-2*M){row([B,A],yA);above([A,B],C);if(D)above(vis(C)?[C]:[A,B],D)   // „Zapisz” i „Wróć” obok siebie, „Prowadź tutaj” tuż nad nimi
    const lm=$('lim');if(vis(lm)){const q=lm.getBoundingClientRect(),a=B.getBoundingClientRect(),c=A.getBoundingClientRect(),y0=Math.min(a.top,c.top),y1=Math.max(a.bottom,c.bottom);   // Wersja 647: znak ograniczenia prędkości z lewej
      const dx=q.right+8-a.left;if(q.width&&q.bottom>y0&&q.top<y1&&dx>0&&c.right+dx<=W-M){for(const e of [B,A]){const r=e.getBoundingClientRect();e.style.left=((r.left+dx)/z(e))+'px'}}}}""")
rep('<span id="ver">wersja 646<','<span id="ver">wersja 647<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
