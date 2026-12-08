# Wersja 226: auto na zdjęciach większe – najmniej 20 px szerokości (dotąd 12); powyżej prawdziwy rozmiar jak w wersji 225
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("// Na zdjęciach lotniczych auto ma prawdziwy rozmiar (osobowe ok. 1,8 m szerokości – mieści się w pasie; najmniej 12 px, żeby było je widać).",
    "// Na zdjęciach lotniczych auto ma prawdziwy rozmiar (osobowe ok. 1,8 m szerokości – mieści się w pasie; najmniej CARMIN px, żeby było je dobrze widać).")
rep("var carTopOn=false,carAng=null,carHdG=0,carTopD=null,carFitW=0;",
    "var carTopOn=false,carAng=null,carHdG=0,carTopD=null,carFitW=0,CARMIN=20;   // Wersja 226: najmniejsza szerokość auta na zdjęciach 20 px (w wersji 225 – 12 px, za mało)")
rep("  if(q0&&ph&&D){const w=Math.max(12,D.W*vf.s*q0.k)/.76;","  if(q0&&ph&&D){const w=Math.max(CARMIN,D.W*vf.s*q0.k)/.76;")
rep("  const wp=Math.hypot(ux,uy);if(ph&&wp>0&&wp<12){const k=12/wp;","  const wp=Math.hypot(ux,uy);if(ph&&wp>0&&wp<CARMIN){const k=CARMIN/wp;")
rep("ux*=k;uy*=k;vx*=k;vy*=k}   // najmniej 12 px szerokości","ux*=k;uy*=k;vx*=k;vy*=k}   // najmniej CARMIN px szerokości")
rep('<span id="ver">wersja 225<','<span id="ver">wersja 226<')
open(dst,'w').write(s);print('zapisano',dst)
