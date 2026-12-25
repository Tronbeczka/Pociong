# Wersja 543: „Co nowego” – gdy nowości jest więcej niż 7, wiersz „…i więcej drobniejszych poprawek” da się dotknąć (albo wybrać klawiszem)
# i pokazuje pozostałe wpisy w tym samym oknie (dotąd zostawały ukryte – np. po aktualizacji o kilkanaście wersji)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  const P=$('dlgP');if(P){P.textContent='';P.style.whiteSpace='normal';for(const x of items){const sp=document.createElement('span');sp.className='nw';sp.textContent=x;P.append(sp)}}   // punkty z odstępem i kropką w kolorze akcentu\n  return pr;",
    "  const P=$('dlgP');if(P){P.textContent='';P.style.whiteSpace='normal';for(const x of items){const sp=document.createElement('span');sp.className='nw';sp.textContent=x;P.append(sp)}   // punkty z odstępem i kropką w kolorze akcentu\n"
    "    if(L.length>top.length){const m=P.lastChild;m.classList.add('more');m.setAttribute('role','button');m.tabIndex=0;   /* Wersja 543: pozostałe wpisy po dotknięciu (nazwa dla czytnika = widoczny napis) */\n"
    "      const go=()=>{const nx=m.nextSibling;m.remove();for(const x of L.slice(top.length)){const sp=document.createElement('span');sp.className='nw';sp.textContent=x[1];P.insertBefore(sp,nx)}};\n"
    "      m.onclick=go;m.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();go()}}}}\n"
    "  return pr;")
rep("#dlg p .nw::before{content:'';position:absolute;left:3px;top:.6em;width:6px;height:6px;border-radius:50%;background:var(--u-acc,#1a73e8)}",
    "#dlg p .nw::before{content:'';position:absolute;left:3px;top:.6em;width:6px;height:6px;border-radius:50%;background:var(--u-acc,#1a73e8)}\n"
    "#dlg p .nw.more{cursor:pointer;color:var(--u-acc,#1a73e8);font-weight:600;text-decoration:underline;text-underline-offset:3px;border-radius:6px}   /* Wersja 543 */\n"
    "#dlg p .nw.more::before{display:none}\n"
    "body.night #dlg p .nw.more{color:#8ab4f8}")
rep("    const kd=e=>{if(e.key==='Escape'){e.preventDefault();done(o.input!=null?null:false)}else if(e.key==='Enter'&&e.target!==no){e.preventDefault();done(o.input!=null?inp.value:true)}};",
    "    const kd=e=>{if(e.key==='Escape'){e.preventDefault();done(o.input!=null?null:false)}else if(e.key==='Enter'&&e.target!==no&&!(e.target&&e.target.classList&&e.target.classList.contains('more'))){e.preventDefault();done(o.input!=null?inp.value:true)}};   /* 543: Enter na „…i więcej” rozwija listę, nie zamyka okna */")
rep('<span id="ver">wersja 542<','<span id="ver">wersja 543<')
open(dst,'w').write(s);print('zapisano',dst)
