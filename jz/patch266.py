# Wersja 266: „Przed nami” bogatsze – przy przejeździe kolejowym godzina, o której tam będziemy, i ostrzeżenie „możliwe czekanie – pociąg ok. 14:31”
# (rozkład i opóźnienia na żywo, jak na tablicy przejazdu); na liście także korki i zamknięcia drogi z danych o ruchu (TomTom).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
css="""/* ===== Wersja 266: „Przed nami” – pociągi przy przejazdach, korki ===== */
#stepList .slW{display:block;color:#a15c00;font-weight:600}
body.night #stepList .slW{color:#f5b31c}
#stepList .slI.j .ic{width:22px;height:22px;color:#fff}
/* ===== END Wersja 266 ===== */
"""
rep("""/* ===== END Wersja 264 ===== */
""","""/* ===== END Wersja 264 ===== */
"""+css)
# --- dane: korki przed autem, godzina przy przejeździe i możliwy pociąg ---
rep("""function stepListOpen(){""","""// ---- Wersja 266: przy przejeździe – kiedy tam będziemy i czy według rozkładu może wtedy jechać pociąg; korki na trasie ----
function slJams(R){   // odcinki korków przed autem (poziom 2–4 z danych o ruchu): sąsiednie do 200 m łączone, krótsze niż 150 m pomijane
  const out=[];if(!R||!R.jam||!R.cum||!R.pts)return out;
  const al=R.along||0;let run=null;
  for(let i=0;i<R.pts.length-1;i++){
    const a=R.cum[i],b=R.cum[i+1];if(!(b>al))continue;
    const v=R.jam[i],lv=v>=2&&v<5?v:0;if(!lv)continue;
    if(run&&a-run.e<200){run.e=b;run.lv=Math.max(run.lv,lv)}else{if(run)out.push(run);run={s:Math.max(a,al),e:b,lv}}
  }
  if(run)out.push(run);
  return out.filter(r=>r.e-r.s>=150).slice(0,8).map(r=>({al:r.s,len:r.e-r.s,lv:r.lv}));
}
const slXC={};   // odjazdy przez przejazd – pamiętane 30 s (liczenie dla wielu przejazdów naraz jest kosztowne)
function slDeps(c){const n=Date.now(),e=slXC[c.id];if(e&&n-e.at<30000)return e.L;let L=null;try{L=xDepartures(c)}catch(e){}slXC[c.id]={at:n,L};return L}
function slXInfo(c,xal){   // {eta:'ok. 14:32', w:'możliwe czekanie – pociąg ok. 14:31' albo ''}
  const R=route;if(!R)return {eta:'',w:''};
  const dt=Math.max(0,routeT(R,xal)-routeT(R,R.along||0)),eta=nowT()+dt;
  const hh=t=>new Date(t*1000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});   // ta sama skala czasu co tablica przejazdu
  let w='';const L=slDeps(c);
  if(L&&L.length){   // rogatki: zamknięte ok. minuty przed pociągiem i chwilę po nim; im dalej, tym mniej pewna nasza godzina
    const u=Math.min(240,dt*.06),f=L.find(x=>x.t>=eta-60-u&&x.t<=eta+90+u);
    if(f)w='możliwe czekanie – pociąg ok. '+hh(f.t)}
  return {eta:'ok. '+hh(eta),w};
}
function slXUpd(x,xal){const f=slXInfo(x.c,xal);x.S.textContent=x.kt+(f.eta?' · '+f.eta:'');x.W.textContent=f.w;x.W.style.display=f.w?'':'none'}
function stepListOpen(){""")
rep("""  if(route.xs)for(const c of route.xs){const rc=routeCross(c);if(rc&&rc.off<20&&rc.along>al+10)out.push({k:'x',al:rc.along,c})}
  out.sort((a,b)=>a.al-b.al);return out.slice(0,60);""","""  if(route.xs)for(const c of route.xs){const rc=routeCross(c);if(rc&&rc.off<20&&rc.along>al+10)out.push({k:'x',al:rc.along,c})}
  for(const j of slJams(route))out.push({k:'j',al:j.al,j});   // Wersja 266
  out.sort((a,b)=>a.al-b.al);return out.slice(0,60);""")
rep("""    const r=document.createElement('div'),I=mk('slI'),T=mk('slT'),D=mk('slD',fmtD(Math.max(0,it.al-al)));""",
    """    const r=document.createElement('div'),I=mk('slI'),T=mk('slT'),D=mk('slD',fmtD(Math.max(0,it.al-al)));
    let xr=null,jr=null,end=it.al;   // Wersja 266""")
rep("""    }else{
      const c=it.c;I.className='slI x';I.innerHTML=icoSvg('train');""","""    }else if(it.k==='j'){   // Wersja 266: korek / zamknięta droga na trasie
      const j=it.j;I.className='slI j';I.style.background=JC[j.lv]||'#e50000';I.innerHTML=icoSvg(j.lv>=4?'cone':'car');
      const b=document.createElement('b');b.textContent=j.lv>=4?'Droga zamknięta':j.lv>=3?'Korek':'Utrudnienia w ruchu';T.append(b);
      const sm=document.createElement('small');sm.textContent='na odcinku '+fmtD(j.len);T.append(sm);
      end=j.al+j.len;jr={S:sm};if(j.al<=al+10)D.textContent='teraz';
    }else{
      const c=it.c;I.className='slI x';I.innerHTML=icoSvg('train');""")
rep("""      const sm=document.createElement('small');sm.textContent=c.nb?'bez zapór i świateł':c.br&&c.br!=='no'?'z zaporami':c.li==='yes'?'ze światłami':'rodzaj nieznany';T.append(sm);   // jak na tablicy przejazdu""",
    """      const sm=document.createElement('small');sm.textContent=c.nb?'bez zapór i świateł':c.br&&c.br!=='no'?'z zaporami':c.li==='yes'?'ze światłami':'rodzaj nieznany';T.append(sm);   // jak na tablicy przejazdu
      const W=document.createElement('small');W.className='slW';T.append(W);xr={c,S:sm,W,kt:sm.textContent};slXUpd(xr,it.al);   // Wersja 266: godzina i możliwy pociąg""")
rep("""    r.append(I,T,D);L.append(r);slRows.push({r,D,al:it.al,i:it.k==='m'?it.i:null});""",
    """    r.append(I,T,D);L.append(r);slRows.push({r,D,al:it.al,i:it.k==='m'?it.i:null,xr,jr,end});""")
rep("""  for(const q of slRows){if(q.al<al-15){q.r.style.display='none';continue}q.D.textContent=fmtD(Math.max(0,q.al-al));if(q.i!=null)q.r.classList.toggle('now',q.i===nav.i)}""",
    """  for(const q of slRows){if((q.end!=null?q.end:q.al)<al-15){q.r.style.display='none';continue}
    q.D.textContent=q.jr&&q.al<=al+10?'teraz':fmtD(Math.max(0,q.al-al));if(q.i!=null)q.r.classList.toggle('now',q.i===nav.i);
    if(q.xr)slXUpd(q.xr,q.al);if(q.jr)q.jr.S.textContent='na odcinku '+fmtD(Math.max(0,q.end-Math.max(q.al,al)))}   // Wersja 266""")
rep('<span id="ver">wersja 265<','<span id="ver">wersja 266<')
open(dst,'w').write(s);print('zapisano',dst)
