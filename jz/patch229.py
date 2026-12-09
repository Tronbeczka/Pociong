# Wersja 229: bez przebijania rysowanej mapy przez zdjęcia lotnicze (przy przesuwaniu, w trakcie wczytywania) – zapasowa warstwa ostrych zdjęć i gładkie tło
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
a=s.index("function hrPlan(cam,s,S,kx,sh,kN){")
b=s.index("// ================= Wersja 219: zdjęcia lotnicze (ortofotomapa GUGiK z Geoportalu) jako tło mapy")
s=s[:a]+open('/tmp/v229/hrplan.js').read()+s[b:]
# ortoPlan: zdjęcia oczekiwane (wczytują się) – nie rysowana mapa, tylko tło; mapa tylko gdy zdjęć brak (poza Polską, błąd, bardzo długie wczytywanie)
rep("""  const L=[],want=[];let full=true,inN=0,okN=0;   // Wersja 222: inN/okN – kafelki płótna w zasięgu zdjęć / pokryte zdjęciem""",
"""  const L=[],want=[];let full=true,pend=false,inN=0,okN=0;   // Wersja 222: inN/okN – kafelki płótna w zasięgu zdjęć / pokryte zdjęciem
  // Wersja 229: pend – zdjęcia gdzieś jeszcze się wczytują: tam gładkie tło, NIE rysowana mapa (przebijała przez zdjęcia przy przesuwaniu); full=false (rysowana mapa
  // pod spodem) tylko tam, gdzie zdjęć nie będzie: poza Polską, po błędzie, gdy zwykłe zdjęcia w ogóle nie działają albo wczytują się ponad 6 s""")
rep("""        if(s1&&s2&&s3&&s4){if(!fine)full=false;continue}}   // ostre się wczytują – zwykłego nie zamawiamy i nie rysujemy (pod spodem mapa)""",
"""        if(s1&&s2&&s3&&s4){if(!fine){pend=true;okN++}continue}}   // ostre się wczytują – zwykłego nie zamawiamy i nie rysujemy (pod spodem tło, nie mapa)""")
rep("""      if(!got)full=false;
    }
  };""","""      if(!got){const bad=ortoWarned||(o&&(o.st===2||(o.st===0&&Date.now()-o.t>6000)));
        if(bad)full=false;else{pend=true;okN++}}   // wczytuje się (albo zaraz będzie zamówiony) – tło; błąd / nie działają – rysowana mapa
    }
  };""")
rep("""  return {L,full,z,zt,H:HP.H,hz:HP.z,cov:inN?okN/inN:0};""","""  return {L,full,pend,z,zt,H:HP.H,hz:HP.z,cov:inN?okN/inN:0};""")
# paintVec: pod zdjęciami gładkie tło w kolorze zdjęć zamiast tła rysowanej mapy
rep("""  c.setTransform(vq,0,0,vq,0,0);
  c.fillStyle=pal.bg;c.fillRect(0,0,S,S);
  const OT=ortoOn?ortoPlan(cam,s,S,kx,sh):null,OF=!!(OT&&OT.full);""","""  c.setTransform(vq,0,0,vq,0,0);
  const OT=ortoOn?ortoPlan(cam,s,S,kx,sh):null,OF=!!(OT&&OT.full);
  c.fillStyle=OF?(night?'#20252b':'#5d6456'):pal.bg;c.fillRect(0,0,S,S);   // Wersja 229: pod zdjęciami tło w barwie zdjęć (gdzie jeszcze się wczytują), nie jasne tło rysowanej mapy
  """)
# pamięć: kafelki warstwy zapasowej (duże – pokrywają najwięcej) wyrzucamy później niż pozostałe (o minutę „młodsze”)
rep("  const a=[...ORTO.entries()].sort((p,q)=>p[1].u-q[1].u),drop=i=>{","  const ag=o=>o.u+(o.hr&&HR.zf&&o.z<=HR.zf?60000:0),a=[...ORTO.entries()].sort((p,q)=>ag(p[1])-ag(q[1])),drop=i=>{   // Wersja 229: zapasowe (grube) dłużej\n  ")
rep("var HR={mode:0,prb:0,cv:null,g:null,n:0,bg:null,lz:0,on:false,errN:0,t0:0};","var HR={mode:0,prb:0,cv:null,g:null,n:0,bg:null,lz:0,on:false,errN:0,t0:0,zf:0};")
# zapasowe zdjęcia tylko w miejscach niewczytanych bazowych (przycięcie), także w przyciemnieniu nocnym
rep("""  for(const t of H){   // Wersja 221: zdjęcia wysokiej rozdzielczości (kafelki układu PL-1992 – lekko obrócone względem mapy); puste miejsca kafelka wycięte maską
    c.save();c.setTransform(vq*t.T[0],vq*t.T[1],vq*t.T[2],vq*t.T[3],vq*t.T[4],vq*t.T[5]);""",
"""  const fq=a=>{for(const q of a){c.moveTo(q[0],q[1]);c.lineTo(q[2],q[3]);c.lineTo(q[4],q[5]);c.lineTo(q[6],q[7]);c.closePath()}};
  for(const t of H){   // Wersja 221: zdjęcia wysokiej rozdzielczości (kafelki układu PL-1992 – lekko obrócone względem mapy); puste miejsca kafelka wycięte maską
    c.save();if(t.fc){c.beginPath();fq(t.fc);c.clip()}   // Wersja 229: zapasowy (grubszy) kafelek tylko tam, gdzie bazowe jeszcze się wczytują
    c.setTransform(vq*t.T[0],vq*t.T[1],vq*t.T[2],vq*t.T[3],vq*t.T[4],vq*t.T[5]);""")
rep("""    for(const t of H){const q=t.Q;c.moveTo(q[0],q[1]);c.lineTo(q[2],q[3]);c.lineTo(q[4],q[5]);c.lineTo(q[6],q[7]);c.closePath()}c.fill('nonzero')}   // nocą przyciemnione""",
"""    for(const t of H){if(t.fc){fq(t.fc);continue}const q=t.Q;c.moveTo(q[0],q[1]);c.lineTo(q[2],q[3]);c.lineTo(q[4],q[5]);c.lineTo(q[6],q[7]);c.closePath()}c.fill('nonzero')}   // nocą przyciemnione""")
rep('<span id="ver">wersja 228<','<span id="ver">wersja 229<')
open(dst,'w').write(s);print('zapisano',dst)
