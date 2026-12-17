# Wersja 264: lista manewrów (jak w Mapach Google i Apple) – dotknięcie banera w czasie jazdy z trasą otwiera „Przed nami”: kolejne manewry z ikoną, numerami dróg
# i odległością od auta, a między nimi przejazdy kolejowe na trasie (z zaporami / bez zapór i świateł); u góry „Powtórz wskazówkę” (jak w Waze – głos jeszcze raz).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
css="""/* ===== Wersja 264: lista manewrów „Przed nami” ===== */
#stepList{position:fixed;left:0;right:0;top:0;z-index:3300;display:none;flex-direction:column;max-height:82vh;background:var(--u-surf);color:var(--u-ink);
 padding:calc(env(safe-area-inset-top,0px) + 12px) 14px 10px;border-radius:0 0 28px 28px;box-shadow:0 10px 40px rgba(0,0,0,.4);animation:cardIn .25s ease}
#stepList .slH{display:flex;align-items:center;gap:10px;margin-bottom:6px}
#stepList .slH b{flex:1;font-size:1.15rem;font-weight:700}
#stepList .slH button{flex:none;display:inline-flex;align-items:center;gap:6px;padding:9px 13px;border-radius:999px;background:var(--u-surf2);color:var(--u-ink);font-weight:600;font-size:.88rem;box-shadow:none;border:1px solid var(--u-hair)}
#stepList .slH button.x{padding:9px;border-radius:50%}
#stepList .slH .ic{width:17px;height:17px}
#stepList .slL{overflow:auto;min-height:0}
#stepList .slL>div{display:flex;align-items:center;gap:12px;padding:10px 2px;border-bottom:1px solid var(--u-hair)}
#stepList .slL>div:last-child{border-bottom:0}
#stepList .slI{flex:none;width:38px;height:38px;border-radius:11px;background:var(--z-ban2,#2b333f);display:grid;place-items:center}
#stepList .slI svg{width:28px;height:28px}
#stepList .slI.x{background:#fff;box-shadow:inset 0 0 0 2px #d93025}
#stepList .slI.x .ic{width:22px;height:22px;color:#d93025}
#stepList .slT{flex:1;min-width:0}
#stepList .slT b{display:block;font-weight:600;font-size:.98rem;line-height:1.25}
#stepList .slT small{display:block;color:var(--u-ink2);font-size:.84rem;margin-top:1px}
#stepList .slT .rsh{font-size:.78em}
#stepList .slD{flex:none;font-weight:700;font-variant-numeric:tabular-nums;color:var(--u-ink2);font-size:.92rem}
#stepList .slL>div.now .slD{color:var(--u-acc)}
#stepList .slL>div.x{cursor:pointer}
@media (orientation:landscape){#stepList{padding-left:calc(14px + env(safe-area-inset-left,0px));padding-right:calc(14px + env(safe-area-inset-right,0px))}}   /* jak wyszukiwarka (wersja 239) */
/* ===== END Wersja 264 ===== */
"""
rep("""/* ===== END Wersja 262 ===== */
</style>""","""/* ===== END Wersja 262 ===== */
"""+css+"""</style>""")
rep("""<div id="srchBox">""","""<div id="stepList" role="dialog" aria-label="Przed nami"></div>
<div id="srchBox">""")
rep("""  if(['alarm','wait','xBoard','repSheet','srchBox','pick','intro'].some(on))return true;""","""  if(['alarm','wait','xBoard','repSheet','srchBox','pick','intro','stepList'].some(on))return true;""")
rep("""function routeOverview(){""","""// ---- Wersja 264: lista manewrów „Przed nami” ----
function stepsAhead(){   // manewry od bieżącego do celu i przejazdy kolejowe na trasie przed autem, po kolei: [{k:'m'|'x', al, st|c}]
  if(!route||!route.steps||!route.steps.length)return [];
  const al=route.along||0,st=route.steps,out=[];
  let i0=nav&&nav.i>=1?Math.min(st.length-1,nav.i):1;
  if(!(nav&&nav.i>=1))while(i0<st.length-1&&st[i0].off<al-8)i0++;   // poza trasą / przeliczanie: od najbliższego manewru przed autem
  for(let i=i0;i<st.length;i++)out.push({k:'m',al:st[i].off,st:st[i],i});
  if(route.xs)for(const c of route.xs){const rc=routeCross(c);if(rc&&rc.off<20&&rc.along>al+10)out.push({k:'x',al:rc.along,c})}
  out.sort((a,b)=>a.al-b.al);return out.slice(0,60);
}
function stepListOpen(){
  const e=$('stepList');if(!e||!route||!nav||window.preview||window.browse)return;
  e.textContent='';
  const H=document.createElement('div');H.className='slH';const t=document.createElement('b');t.textContent='Przed nami';
  const rp=document.createElement('button');rp.type='button';rp.innerHTML=icoSvg('volume');rp.append('Powtórz wskazówkę');rp.onclick=()=>navRepeat();
  if(!$('voice').checked||!window.speechSynthesis)rp.style.display='none';   // głos wyłączony w ustawieniach – nie ma czego powtarzać
  const x=document.createElement('button');x.type='button';x.className='x';x.setAttribute('aria-label','Zamknij');x.innerHTML=icoSvg('x');x.onclick=stepListClose;
  H.append(t,rp,x);
  const L=document.createElement('div');L.className='slL';
  const al=route.along||0,mk=(c,t)=>{const q=document.createElement('span');q.className=c;if(t!=null)q.textContent=t;return q};
  slRows=[];slSid=route.sid;
  for(const it of stepsAhead()){
    const r=document.createElement('div'),I=mk('slI'),T=mk('slT'),D=mk('slD',fmtD(Math.max(0,it.al-al)));
    if(it.k==='m'){
      const n=navStep(it.st,true),via=it.st.type==='arrive'&&it.i<route.steps.length-1;if(nav&&it.i===nav.i)r.className='now';
      const sv=document.createElementNS('http://www.w3.org/2000/svg','svg');sv.setAttribute('viewBox','0 0 40 40');sv.setAttribute('aria-hidden','true');sv.innerHTML=navIcon(n.ic);I.append(sv);
      const b=document.createElement('b');b.textContent=via?'Przystanek po drodze':n.vb;T.append(b);
      if(!via&&((n.sh&&n.sh.length)||n.lb)){const sm=document.createElement('small');(n.sh||[]).forEach((q,j)=>{if(j)sm.append(' ');sm.append(mk('rsh '+refCls(q),q))});if(n.lb)sm.append(((n.sh||[]).length?' ':'')+n.lb);T.append(sm)}
    }else{
      const c=it.c;I.className='slI x';I.innerHTML=icoSvg('train');
      const b=document.createElement('b');b.textContent='Przejazd kolejowy';T.append(b);
      const sm=document.createElement('small');sm.textContent=c.nb?'bez zapór i świateł':c.br&&c.br!=='no'?'z zaporami':c.li==='yes'?'ze światłami':'rodzaj nieznany';T.append(sm);   // jak na tablicy przejazdu
      r.className='x';r.onclick=()=>{stepListClose();try{showBoard(c)}catch(e){}};   // dotknięcie – tablica przejazdu (najbliższe pociągi)
    }
    r.append(I,T,D);L.append(r);slRows.push({r,D,al:it.al,i:it.k==='m'?it.i:null});
  }
  e.append(H,L);e.style.display='flex';
}
function stepListClose(){const e=$('stepList');if(e)e.style.display='none'}
var slRows=[],slSid=null;
setInterval(()=>{   // otwarta lista: odległości na bieżąco; miniętych pozycji ubywa; nowa trasa – lista od nowa; bez trasy – zamknięta
  const e=$('stepList');if(!e||e.style.display!=='flex')return;
  if(!route||!nav){stepListClose();return}
  if(route.sid!==slSid){stepListOpen();return}
  const al=route.along||0;
  for(const q of slRows){if(q.al<al-15){q.r.style.display='none';continue}q.D.textContent=fmtD(Math.max(0,q.al-al));if(q.i!=null)q.r.classList.toggle('now',q.i===nav.i)}
},2000);
function sayDist(d){   // odległość słownie – dowolna (farWords kończy się na 2 km)
  if(d<950)return Math.max(50,Math.round(d/50)*50)+' metrów';
  if(d<1250)return 'kilometr';
  if(d<1750)return 'półtora kilometra';
  const n=Math.round(d/1000);return n+' '+kmhW(n);
}
function navRepeatTxt(){   // treść jak w zwykłej zapowiedzi: odległość, punkt orientacyjny, manewr, kierunek z drogowskazu, pas
  if(!route||!nav||!route.steps)return '';
  if(!(nav.i>=1))return String(nav.txt||'').replace('…','');   // „Przeliczam trasę” / „Poza trasą”
  const st=route.steps,s=st[nav.i];if(!s)return '';
  const d=Math.max(0,s.off-(route.along||0)),w=d>=60?'Za '+sayDist(d):'';
  if(s.type==='arrive')return w?w+' dojedziemy do '+(nav.i<st.length-1?'przystanku':'celu'):'Jesteśmy na miejscu';
  const t=navSay(s),dv=navDir(s),mk=d<450&&s.mk&&MK_SAY[s.mk]?MK_SAY[s.mk]:'';
  let lw=null;if(d<800&&s.lanes)try{lw=laneWords(s.lanes)}catch(e){}   // bez laneHint – ta zużywa wskazówkę pasa przed zwykłą zapowiedzią
  return (w?w+(mk?', '+mk+',':'')+' '+t.charAt(0).toLowerCase()+t.slice(1):t)+dv+(lw&&lw.full?'. '+lw.full:'');
}
function navRepeat(){   // na żądanie – także przy wyciszonym głosie i w trybie „tylko sygnał”
  const txt=navRepeatTxt();if(!txt)return;
  try{speak.force=true;speak(txt,volNav)}finally{speak.force=false}
}
$('banner').addEventListener('click',()=>{if(route&&nav&&!window.preview&&!window.browse&&bannerLv==='ok')stepListOpen()});   // przy ostrzeżeniu baner zostaje widoczny
function routeOverview(){""")
rep("function setBanner(level,big,sub,navSub){bannerLv=level;","function setBanner(level,big,sub,navSub){bannerLv=level;if(level!=='ok')stepListClose();")   # ostrzeżenie (przejazd, pociąg, GPS) – lista nie może zasłaniać banera
rep('<span id="ver">wersja 263<','<span id="ver">wersja 264<')
open(dst,'w').write(s);print('zapisano',dst)
