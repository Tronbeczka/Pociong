# wspólne dla testów okna „Godziny otwarcia” (wersje 652–653)
DLG="""()=>{const d=$('dlg');if(!d.classList.contains('open'))return null;return {t:$('dlgT').textContent,p:$('dlgP').textContent,pd:$('dlgP').style.display,
  L:[...document.querySelectorAll('#dlgX .ohwk li')].map(li=>({n:li.querySelector('.d b').textContent,tg:[...li.querySelectorAll('.tg')].map(x=>x.textContent),h:[...li.querySelectorAll('.h>span')].map(x=>x.textContent),nt:(li.querySelector('.nt')||{}).textContent||'',c:li.className.trim()})),
  all:(document.querySelector('#dlgX p.ohall')||{}).textContent||null,src:(document.querySelector('#dlgX p.src')||{}).textContent||null,ok:$('dlgOk').textContent,no:$('dlgNo').style.display}}"""
def fmt(r):return r['n']+(' ['+'|'.join(r['tg'])+']' if r['tg'] else '')+': '+' / '.join(r['h'])+(' {'+r['nt']+'}' if r['nt'] else '')
def rows(d):return [fmt(r) for r in (d or {}).get('L',[])]
# układ: wiersze w oknie (bez wychodzenia poza okno i bez nachodzenia kolumn), godziny przy prawej krawędzi
LAY="""()=>{const c=document.querySelector('#dlg .dlgc').getBoundingClientRect(),out=[];
  for(const li of document.querySelectorAll('#dlgX .ohwk li')){const r=li.getBoundingClientRect(),d=li.querySelector('.d').getBoundingClientRect(),h=li.querySelector('.h').getBoundingClientRect();
    if(r.left<c.left-1||r.right>c.right+1)out.push('poza oknem: '+li.textContent);
    if(d.right>h.left+1&&d.bottom>h.top+1&&h.bottom>d.top+1)out.push('nachodzi: '+li.textContent);
    const z=parseFloat(getComputedStyle($('dlg')).zoom)||1;if(Math.abs(h.right-(r.right-10*z))>2)out.push('godziny nie przy prawej: '+li.textContent)}   // 664: odstęp rośnie z powiększeniem okna
  return out}"""
# kontrast tekstu (WCAG) elementów w oknie
CON="""(sel)=>{const out=[];const P=s=>s.match(/[\\d.]+/g).map(Number),Lm=v=>{v=v/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},Y=a=>.2126*Lm(a[0])+.7152*Lm(a[1])+.0722*Lm(a[2]);
  for(const k of document.querySelectorAll(sel)){let e=k,bg='rgba(0, 0, 0, 0)';while(e&&(bg==='rgba(0, 0, 0, 0)'||bg==='transparent'||P(bg)[3]===0)){bg=getComputedStyle(e).backgroundColor;e=e.parentElement}
    const a=Y(P(getComputedStyle(k).color)),b=Y(P(bg));out.push([k.textContent,Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100])}
  return out}"""
