# Wersja 267: „Przed nami” – także fotoradary i odcinkowe pomiary prędkości (z ograniczeniem i długością odcinka) oraz punkty poboru opłat na trasie
# (jak lista zdarzeń na trasie w TomTom GO i Yanosiku). Fotoradar skierowany w przeciwną stronę albo leżący obok trasy – pomijany.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
css="""/* ===== Wersja 267: „Przed nami” – fotoradary, odcinkowe pomiary, bramki ===== */
#stepList .slI.cam{background:#1f5fbf}
#stepList .slI.cam .ic{width:22px;height:22px;color:#fff}
#stepList .slI.toll{background:#f5b31c}
#stepList .slI.toll .ic{width:22px;height:22px;color:#1d1d1f}
/* ===== END Wersja 267 ===== */
"""
rep("""/* ===== END Wersja 266 ===== */
""","""/* ===== END Wersja 266 ===== */
"""+css)
rep("""function slXUpd(x,xal){""","""// ---- Wersja 267: fotoradary, odcinkowe pomiary i bramki na trasie przed autem ----
function slRA(R,o,k){   // rzut na trasę zapamiętany dla tej trasy: {al, off}; k – rodzaj (fotoradar i bramka mogą mieć ten sam numer w OSM)
  const m=R.slRA||(R.slRA=new Map()),key=k+o.id;let r=m.get(key);
  if(!r){const q=projRoute(R,o.lat,o.lon,0,R.pts.length-2);r={al:q.along,off:q.off};m.set(key,r)}
  return r;
}
function slNear(R,lat,lon){   // szybkie sito przed rzutem na trasę: czy punkt leży w komórce (~1 km) przy linii trasy albo w sąsiedniej
  if(!R.slG){const G=new Set(),k=(a,o)=>Math.floor(a*100)+':'+Math.floor(o*63);
    for(let i=0;i<R.pts.length;i++){const p=R.pts[i];G.add(k(p[0],p[1]));
      if(i){const q=R.pts[i-1],n=Math.ceil(dist(q[0],q[1],p[0],p[1])/500);for(let j=1;j<n;j++){const f=j/n;G.add(k(q[0]+(p[0]-q[0])*f,q[1]+(p[1]-q[1])*f))}}}
    R.slG=G}
  const a=Math.floor(lat*100),o=Math.floor(lon*63);
  for(let x=-1;x<=1;x++)for(let y=-1;y<=1;y++)if(R.slG.has((a+x)+':'+(o+y)))return true;
  return false;
}
function slRB(R,al){const a=routeAt(R,Math.max(0,al-15)),b=routeAt(R,Math.min(R.len,al+15));return bear(a[0],a[1],b[0],b[1])}   // kierunek trasy w danym miejscu
function slCams(R){   // [{al, avg, lim, len}] – fotoradary skierowane na nas i początki odcinkowych pomiarów, sąsiednie do 60 m jako jeden
  const out=[];if(!R||!R.pts||R.pts.length<2||!$('camShow').checked||!cams.length)return out;
  const al=R.along||0;
  for(const c of cams){
    if(c.role==='to'||!slNear(R,c.lat,c.lon))continue;
    const q=slRA(R,c,'c');if(q.off>25||q.al<al+20)continue;
    if(c.dir!=null&&angDiff(c.dir,slRB(R,q.al))>70)continue;   // fotoradar dla przeciwnego kierunku
    let lim=/^\\d+$/.test(String(c.ms||''))?+c.ms:null,len=null;
    if(c.avg)for(const r of oppRels.values()){   // długość odcinka i ograniczenie z relacji odcinkowego pomiaru
      if(!r.from.some(f=>dist(f.lat,f.lon,c.lat,c.lon)<60))continue;
      if(lim==null&&r.ms)lim=r.ms;
      for(const t of r.to){const z=projRoute(R,t.lat,t.lon,0,R.pts.length-2);if(z.off<30&&z.along>q.al+200&&(len==null||z.along-q.al<len))len=z.along-q.al}
      break;
    }
    out.push({al:q.al,avg:!!c.avg,lim,len});
  }
  out.sort((a,b)=>a.al-b.al);
  return out.filter((x,i)=>!i||x.al-out[i-1].al>60||x.avg!==out[i-1].avg).slice(0,20);
}
function slTolls(R){   // [{al, name}] – punkty poboru opłat (bramki jednego placu jako jeden)
  const out=[];if(!R||!R.pts||R.pts.length<2||!featOn('mopOn'))return out;
  const al=R.along||0;
  for(const o of poi){if(o.kind!=='toll'||!slNear(R,o.lat,o.lon))continue;const q=slRA(R,o,'t');if(q.off<=150&&q.al>al+30)out.push({al:q.al,name:o.name||''})}
  out.sort((a,b)=>a.al-b.al);
  return out.filter((x,i)=>!i||x.al-out[i-1].al>300).slice(0,10);
}
function slXUpd(x,xal){""")
rep("""  for(const j of slJams(route))out.push({k:'j',al:j.al,j});   // Wersja 266""",
    """  for(const j of slJams(route))out.push({k:'j',al:j.al,j});   // Wersja 266
  for(const c of slCams(route))out.push({k:'c',al:c.al,c});for(const o of slTolls(route))out.push({k:'t',al:o.al,o});   // Wersja 267""")
rep("""    }else if(it.k==='j'){   // Wersja 266: korek / zamknięta droga na trasie""","""    }else if(it.k==='c'){   // Wersja 267: fotoradar / odcinkowy pomiar prędkości
      const c=it.c;I.className='slI cam';I.innerHTML=icoSvg('cam');
      const b=document.createElement('b');b.textContent=c.avg?'Odcinkowy pomiar prędkości':'Fotoradar';T.append(b);
      const tx=[c.lim?c.lim+' km/h':'',c.len?'na odcinku '+fmtD(c.len):''].filter(Boolean).join(' · ');
      if(tx){const sm=document.createElement('small');sm.textContent=tx;T.append(sm)}
    }else if(it.k==='t'){   // Wersja 267: punkt poboru opłat
      I.className='slI toll';I.innerHTML=icoSvg('toll');
      const b=document.createElement('b');b.textContent='Punkt poboru opłat';T.append(b);
      const sm=document.createElement('small');sm.textContent=it.o.name||'bramki';T.append(sm);
    }else if(it.k==='j'){   // Wersja 266: korek / zamknięta droga na trasie""")
rep('<span id="ver">wersja 266<','<span id="ver">wersja 267<')
open(dst,'w').write(s);print('zapisano',dst)
