# Wersja 350: telefon w poziomie i jazda –
# • przegląd całej trasy: gdy pole pod banerem i paskami jest niskie, trasa mieści się w pasie na prawo od nich (od góry do dołu ekranu);
#   dotąd przy 844×390 cel i koniec trasy chowały się pod paskiem dolnym
# • lewa kolumna przycisków: gdy brakuje miejsca (np. pod paskiem „MOP 24,5 km”), w czasie jazdy z trasą najpierw chowa się wyszukiwarka,
#   a mikrofon zostaje (dotąd odwrotnie – polecenia głosowe znikały akurat w czasie jazdy)
# • panel „Zgłoś zdarzenie”: przycisk zamknięcia w rogu – w poziomie „Anuluj” było dopiero po przewinięciu; tytuł „Zgłoś zdarzenie” (krótszy,
#   w jednym wierszu obok przycisku – o innych kierowcach mówi dopisek pod nim)
# • „Przed nami”: bez podwójnego odstępu w „Powtórz wskazówkę”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 349 ===== */""","""/* ===== END Wersja 349 ===== */
/* ===== Wersja 350: panel zgłoszeń – przycisk zamknięcia ===== */
#repSheet h3{padding-right:48px}
#repX{position:absolute;top:12px;right:12px;width:40px;height:40px;padding:0;border-radius:50%;display:flex;align-items:center;justify-content:center;background:var(--u-surf2,#eef1f4);color:var(--u-ink2,#586372);box-shadow:none}
#repX svg{width:20px;height:20px}
@media (orientation:landscape) and (max-height:540px){#repX{right:calc(12px + env(safe-area-inset-right,0px))}}
/* ===== END Wersja 350 ===== */""")
rep('<div id="repSheet"><h3>Zgłoś zdarzenie dla innych kierowców</h3>','<div id="repSheet"><button id="repX" type="button" aria-label="Zamknij"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button><h3>Zgłoś zdarzenie</h3>')   # krótszy tytuł mieści się w jednym wierszu obok przycisku; o innych kierowcach mówi dopisek pod nim
rep("$('repCancel').onclick=()=>{$('repSheet').style.display='none'};","$('repCancel').onclick=()=>{$('repSheet').style.display='none'};$('repX').onclick=()=>$('repCancel').click();   // Wersja 350")
rep("rp.innerHTML=icoSvg('volume');rp.append('Powtórz');{const w=document.createElement('span');w.className='slRpX';w.textContent=' wskazówkę';rp.append(w)}",
    "rp.innerHTML=icoSvg('volume');{const tx=document.createElement('span'),w=document.createElement('span');w.className='slRpX';w.textContent=' wskazówkę';tx.append('Powtórz',w);rp.append(tx)}   /* Wersja 350: jeden element – bez podwójnego odstępu */")
rep("      fit(L,Math.max(tb,nb,jb)+8,['mic','srchfab']);","""      let drv=false;try{drv=!!(route&&!window.preview&&!window.browse)}catch(e){}   // Wersja 350: w czasie jazdy z trasą mikrofon ważniejszy od wyszukiwarki
      fit(L,Math.max(tb,nb,jb)+8,drv?['srchfab','mic']:['mic','srchfab']);""")
rep("  const top=Math.max(uiTopLim||0,100)+18+34,left=76,right=W-84;","  let top=Math.max(uiTopLim||0,100)+18+34,left=76,right=W-84;")
rep("  const availW=Math.max(140,right-left),availH=Math.max(140,bot-top);","""  // Wersja 350: w poziomie baner, paski i pasek dolny leżą po lewej – gdy pole pod nimi jest niskie, trasa mieści się w pasie na prawo od nich
  // (od góry do dołu ekranu), jeśli tam wypada większa; dotąd przy 844×390 cel i koniec trasy chowały się pod paskiem dolnym
  if(!pk&&matchMedia('(orientation:landscape) and (max-height:540px)').matches){
    let xr=0;for(const id of ['top','nextStrip','bar','stepList']){const q=shown(id);if(q&&q.right<W*.8)xr=Math.max(xr,q.right)}
    const sat=parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--sat'))||0;
    const L2=xr+12+16,T2=sat+16+34,R2=W-84,B2=H-24,fs=(w,h)=>Math.min(w/bw,h/bh);
    const f1=bot-top>=60?fs(Math.max(140,right-left),bot-top):0;   // pole pod paskami liczone w rzeczywistej wysokości (dotąd najmniej 140 px – trasa wchodziła pod pasek)
    if(xr>0&&R2-L2>=140&&B2-T2>=140&&fs(R2-L2,B2-T2)>f1){left=L2;top=T2;right=R2;bot=B2}
  }
  const availW=Math.max(140,right-left),availH=Math.max(140,bot-top);""")
rep('<span id="ver">wersja 349<','<span id="ver">wersja 350<')
open(dst,'w').write(s);print('zapisano',dst)
