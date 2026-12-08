# Wersja 227: rozmiar auta jak przed wersją 225 (pierwotny) – także na zdjęciach; auto z góry zamiast strzałki i bliższe przybliżenie zostają
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""// ================= Wersja 225: auto dopasowane do drogi; auto widziane z góry zamiast strzałki =================
// Na zdjęciach lotniczych auto ma prawdziwy rozmiar (osobowe ok. 1,8 m szerokości – mieści się w pasie; najmniej CARMIN px, żeby było je dobrze widać).
""","""// ================= Wersja 225: auto widziane z góry zamiast strzałki =================
// (Wersja 225 dawała autu na zdjęciach prawdziwy rozmiar, 226 – najmniej 20 px; od wersji 227 rozmiar znów pierwotny, jak ikona auta na mapie.)
""")
rep("var carTopOn=false,carAng=null,carHdG=0,carTopD=null,carFitW=0,CARMIN=20;   // Wersja 226: najmniejsza szerokość auta na zdjęciach 20 px (w wersji 225 – 12 px, za mało)",
    "var carTopOn=false,carAng=null,carHdG=0,carTopD=null,carFitW=0;")
rep("""function carAccFit(el,ph){   // na zdjęciach ikona bywa mała: dodatek (choinka itp.) proporcjonalnie mniejszy, tablica rejestracyjna dopiero od 40 px
  const ac=$('carAcc'),w=parseFloat(el.style.width)||96;
  if(ac){if(ph){const fs=Math.max(7,Math.min(19,w*.2));ac.style.fontSize=fs.toFixed(1)+'px';ac.style.top=(-10*fs/19).toFixed(1)+'px'}else if(ac.style.fontSize){ac.style.fontSize='';ac.style.top=''}}
  const sm=ph&&w<40;if(el.classList.contains('sm')!==sm)el.classList.toggle('sm',sm);
  if(!sm&&plate&&Math.abs(w-carFitW)>carFitW*.15){carFitW=w;try{fitPlate()}catch(e){}}
}""","""function carAccFit(el){   // tablica rejestracyjna dopasowana na nowo, gdy ikona zmieni rozmiar o ponad 15%
  const w=parseFloat(el.style.width)||96;
  if(plate&&Math.abs(w-carFitW)>carFitW*.15){carFitW=w;try{fitPlate()}catch(e){}}
}""")
rep("""function carFit(){   // po ustawieniu ikony auta (updCarSnap0): rozmiar na zdjęciach i auto z góry""","""function carFit(){   // po ustawieniu ikony auta (updCarSnap0): auto z góry""")
rep("""  const ph=!!(vec&&ortoShow),q0=(vec&&vf&&carGeo&&!window.preview&&el.style.display!=='none')?proj(carGeo.lat,carGeo.lon):null,D=carTopD||carTopBuild();""",
    """  const q0=(vec&&vf&&carGeo&&!window.preview&&el.style.display!=='none')?proj(carGeo.lat,carGeo.lon):null,D=carTopD||carTopBuild();""")
rep("""  if(q0&&ph&&D){const w=Math.max(CARMIN,D.W*vf.s*q0.k)/.76;el.style.width=w.toFixed(1)+'px';el.style.height=(w*.8).toFixed(1)+'px'}   // prawdziwa szerokość auta w jego miejscu (w 3D z perspektywą); koła ikony – ok. 76% jej szerokości
  carAccFit(el,ph);""","""  carAccFit(el);""")
rep("""  let Lm=D.L,Wm=D.W;
  if(!ph){Lm=(parseFloat(el.style.width)||el.offsetWidth||96)/(vf.s*q0.k);Wm=Lm*D.W/D.L}   // na rysowanej mapie: auto tak długie, jak szeroka byłaby ikona (na skalę rysowanych dróg)""",
"""  const Lm=(parseFloat(el.style.width)||el.offsetWidth||96)/(vf.s*q0.k),Wm=Lm*D.W/D.L;   // auto tak długie, jak szeroka byłaby ikona (rozmiar jak ikona auta, także na zdjęciach)""")
rep("""  let ax=a.x,ay=a.y,ux=b.x-a.x,uy=b.y-a.y,vx=c.x-a.x,vy=c.y-a.y;
  const wp=Math.hypot(ux,uy);if(ph&&wp>0&&wp<CARMIN){const k=CARMIN/wp;ax=q0.x+(a.x-q0.x)*k;ay=q0.y+(a.y-q0.y)*k;ux*=k;uy*=k;vx*=k;vy*=k}   // najmniej CARMIN px szerokości
""","""  const ax=a.x,ay=a.y,ux=b.x-a.x,uy=b.y-a.y,vx=c.x-a.x,vy=c.y-a.y;
""")
rep("#carIcon.sm #carPlate{display:none!important}\n","")
rep('<span id="ver">wersja 226<','<span id="ver">wersja 227<')
assert 'CARMIN' not in s and "carAccFit(el,ph)" not in s
open(dst,'w').write(s);print('zapisano',dst)
