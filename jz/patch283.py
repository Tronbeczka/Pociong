# Wersja 283: szukanie w ustawieniach (pole nad listą kategorii): wyniki ze wszystkich dostępnych działów, odporne na polskie znaki i końcówki
# („bateria” znajduje „Tryb oszczędny baterii”, „wyciszone” – „Komunikaty”), dotknięcie wyniku otwiera dział, przewija do ustawienia i na chwilę je podświetla;
# „Wróć” z działu wraca do wyników, Escape czyści pole, Enter otwiera pierwszy wynik. Przy okazji: „Co nowego w aplikacji” bez emoji (jak sąsiednie wiersze).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep(""" bat:'M4.5 7.5h13A1.5 1.5 0 0 1 19 9v6a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 3 15V9a1.5 1.5 0 0 1 1.5-1.5zM21.5 10.5v3M6.5 10.5v3'
};""",""" bat:'M4.5 7.5h13A1.5 1.5 0 0 1 19 9v6a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 3 15V9a1.5 1.5 0 0 1 1.5-1.5zM21.5 10.5v3M6.5 10.5v3',
 search:'M10.5 17.5a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM15.6 15.6l4.9 4.9'
};""")
rep("""<button id="newsOpen" class="sec" type="button">✨ Co nowego w aplikacji</button>""","""<button id="newsOpen" class="sec" type="button">Co nowego w aplikacji</button>""")
rep("""/* ===== END Wersja 280 ===== */
</style>""","""/* ===== END Wersja 280 ===== */
/* ===== Wersja 283: szukanie w ustawieniach ===== */
#sFindW{max-width:620px;margin:0 auto 14px;display:flex;align-items:center;gap:10px;min-height:48px;padding:0 4px 0 14px;border-radius:16px;background:var(--card);color:var(--mut);box-shadow:0 0 0 1px var(--line),0 1px 3px rgba(16,24,40,.05);box-sizing:border-box}
#sFindW:focus-within{box-shadow:0 0 0 2px var(--acc)}
#sFindW>.ic{width:20px;height:20px;flex:none}
#sFind{flex:1;min-width:0;height:46px;margin:0;padding:0;border:0;outline:0;background:transparent;color:var(--tx);font:inherit;font-size:1rem;font-weight:500;-webkit-appearance:none;appearance:none}
#sFind::placeholder{color:var(--mut);opacity:1}
#sFind::-webkit-search-cancel-button,#sFind::-webkit-search-decoration{-webkit-appearance:none;display:none}
#sFindX{flex:none;display:flex;align-items:center;justify-content:center;width:40px;height:40px;margin:0;padding:0;border:0;border-radius:50%;background:transparent;color:var(--mut)}
#sFindX .ic{width:18px;height:18px}
#settings.sFinding #achOpen,#settings.sFinding #setHome,#settings.sFinding #setHomeOwn,#settings.sFinding .setGrp{display:none!important}
#sFindRes .setRow>i{width:34px;height:34px;border-radius:10px}
#sFindRes .setRow>i svg.ic{width:19px;height:19px}
#sFindRes .setRow b{font-size:.98rem;font-weight:600;line-height:1.3}
#sFindRes .sFindNo{padding:20px 16px;color:var(--mut);font-size:.95rem;text-align:center}
#settings .sHit{position:relative;z-index:0}
#settings .sHit::before{content:"";position:absolute;inset:3px -10px;z-index:-1;border-radius:12px;background:var(--acc);opacity:0;pointer-events:none;animation:sHit 2.4s ease-out}
@keyframes sHit{0%{opacity:0}12%,62%{opacity:.16}100%{opacity:0}}
@media (prefers-reduced-motion:reduce){#settings .sHit::before{animation:none;opacity:.16}}
/* ===== END Wersja 283 ===== */
</style>""")
rep("""     try{new MutationObserver(()=>strip(x)).observe(x,{childList:true})}catch(e){}}}
  setCat('');
}""","""     try{new MutationObserver(()=>strip(x)).observe(x,{childList:true})}catch(e){}}}
  setCat('');
  // ---- Wersja 283: szukanie w ustawieniach ----
  {
    const W=document.createElement('div');W.id='sFindW';W.setAttribute('role','search');
    W.innerHTML=icoSvg('search')+'<input id="sFind" type="search" enterkeyhint="search" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="Szukaj w ustawieniach" aria-label="Szukaj w ustawieniach" aria-controls="sFindRes"><button type="button" id="sFindX" aria-label="Wyczyść pole szukania">'+icoSvg('x')+'</button>';
    const R=document.createElement('div');R.id='sFindRes';R.className='setList';R.setAttribute('aria-live','polite');R.style.display='none';
    SB.insertBefore(W,SB.firstChild);W.after(R);
    const I=W.querySelector('input'),X=W.querySelector('#sFindX');X.style.display='none';
    const norm=t=>String(t||'').toLowerCase().replace(/ł/g,'l').normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim();
    const txt=el=>{const c=el.cloneNode(true);c.querySelectorAll('select,option,small,svg,input,.val,.lkR').forEach(x=>x.remove());return c.textContent.replace(/\\s+/g,' ').trim()};
    const shown=(el,sec)=>{for(let x=el;x&&x!==sec;x=x.parentElement)if(getComputedStyle(x).display==='none')return false;return true};
    const SYN={ciemn:'noc',kamer:'fotoradar',cisz:'wycisz',glosno:'glosnosc',jasnos:'przyciemnij',lotnic:'zdjecia lotnicze',satel:'zdjecia lotnicze'};
    let IX=null,IXt=0;
    const okCat=c=>{if(!c||(c[5]==='own'&&!OWNER))return false;const row=S.querySelector('.setRow[data-cat="'+c[0]+'"]');return !(row&&getComputedStyle(row).display==='none')};   // dział niedostępny (np. bez wspólnej bazy)
    const index=()=>{
      if(IX&&Date.now()-IXt<3000)return IX;
      const out=[];
      for(const c of CATS)if(okCat(c))out.push({cat:1,k:c[0],c,t:c[2],n:norm(c[2]),x:norm(c[3])});   // same działy – jeden wynik zamiast wszystkich ich ustawień
      for(const sec of secs){
        const k=sec.dataset.cat,c=CATS.find(x=>x[0]===k);if(!okCat(c))continue;
        for(const el of sec.querySelectorAll('label,button.sec')){
          if(el.closest('#cars,#carCols')||!shown(el,sec))continue;   // siatka modeli i lakierów – w dziale „Samochód”
          const sp=el.classList.contains('selRow')?el.querySelector(':scope>span'):null,t=sp?sp.textContent.trim():txt(el);
          if(!t||t.length<3)continue;
          const ex=[...el.querySelectorAll('option,small,.val')].map(o=>o.textContent).join(' ');   // wartości do wyboru i opisy („wyciszone”, „wysoki kontrast”)
          out.push({el,k,c,t,n:norm(t),x:norm(ex)});
        }
      }
      IX=out;IXt=Date.now();return out;
    };
    const stems=w=>{const a=[w];if(w.length>=4)a.push(w.slice(0,-1));if(w.length>=6)a.push(w.slice(0,-2));for(const k in SYN)if(w.startsWith(k))a.push(SYN[k]);return a};
    const run=()=>{
      const raw=I.value.trim(),q=norm(raw);X.style.display=raw?'':'none';
      S.classList.toggle('sFinding',!!q);R.textContent='';R.style.display=q?'':'none';if(!q)return;
      const ws=q.split(' ').map(stems),L=[],ws0=(t,x)=>(' '+t).includes(' '+x);   // ws0: początek słowa
      for(const it of index()){
        let sc=0,inf=false,ok=true;
        for(const a of ws){let v=0;
          if(ws0(it.n,a[0]))v=it.n.startsWith(a[0])?5:4;
          else if(a.some(x=>ws0(it.n,x)))v=3;else if(a.some(x=>ws0(it.x,x)))v=2;
          else if(a.some(x=>it.n.includes(x)||it.x.includes(x))){v=1;inf=true}   // w środku słowa („zgłoś” przy „głos”) – tylko gdy nic lepszego
          if(!v){ok=false;break}sc+=v}
        if(ok)L.push([sc+(it.cat?.5:0),it,inf]);
      }
      if(L.some(x=>!x[2]))for(let i=L.length-1;i>=0;i--)if(L[i][2])L.splice(i,1);
      L.sort((a,b)=>b[0]-a[0]);
      if(!L.length){const e=document.createElement('div');e.className='sFindNo';e.textContent='Brak ustawień pasujących do „'+raw+'”';R.append(e);return}
      const chev='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>';
      for(const [,it] of L.slice(0,30)){
        const b=document.createElement('button');b.type='button';b.className='setRow';const cc=CATC[it.k]||CATC.about;
        b.innerHTML='<i aria-hidden="true" style="--c1:'+cc[0]+';--c2:'+cc[1]+'">'+icoSvg(it.c[1])+'</i><span><b></b><small></small></span>'+chev;
        b.querySelector('b').textContent=it.t;b.querySelector('small').textContent=it.cat?it.c[3]:it.c[2];
        b.onclick=e=>{const el=it.el,kb=!e||e.detail===0;try{I.blur()}catch(er){}setCat(it.k);if(it.cat)return;   // kb: wybór klawiaturą (Enter) – fokus na ustawieniu
          requestAnimationFrame(()=>{
            try{el.scrollIntoView({block:'center',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})}catch(e){}
            el.classList.remove('sHit');void el.offsetWidth;el.classList.add('sHit');clearTimeout(el.__sh);el.__sh=setTimeout(()=>el.classList.remove('sHit'),2600);
            const f=el.matches('button,select')?el:el.querySelector('input[type=checkbox],input[type=range],select,button');   // pole tekstowe – bez fokusu (klawiatura ekranowa)
            if(f&&kb)try{f.focus({preventScroll:true})}catch(e){}
          })};
        R.append(b);
      }
    };
    I.addEventListener('input',run);
    I.addEventListener('keydown',e=>{
      if(e.key==='Escape'&&I.value){e.preventDefault();e.stopPropagation();I.value='';run()}
      else if(e.key==='Enter'){const f=R.querySelector('button');if(f){e.preventDefault();I.blur();f.click()}}
    });
    X.onclick=()=>{I.value='';run();try{I.focus()}catch(e){}};
    const sc0=setCat;setCat=k=>{sc0(k);W.style.display=k?'none':'';R.style.display=k||!I.value.trim()?'none':'';S.classList.toggle('sFinding',!k&&!!I.value.trim())};   // „Wróć” z działu – z powrotem do wyników
    window.setFind=v=>{I.value=v||'';IX=null;run()};
  }
}""")
rep("""  try{setCat('')}catch(e){}$('settings').classList.add('open');""","""  try{window.setFind&&window.setFind('')}catch(e){}try{setCat('')}catch(e){}$('settings').classList.add('open');   // Wersja 283: świeże otwarcie – bez starego szukania""")
rep('<span id="ver">wersja 282<','<span id="ver">wersja 283<')
open(dst,'w').write(s);print('zapisano',dst)
