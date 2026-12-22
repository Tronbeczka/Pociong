# Wersja 380: wyszukiwanie z klawiatury. W planerze (start, przystanki, cel) Enter – na telefonie klawisz „Szukaj” – wybiera pierwszą podpowiedź,
# a gdy podpowiedzi jeszcze nie ma, szuka od razu i bierze pierwszy wynik (dotąd Enter w planerze nic nie robił; w wyszukiwarce miejsc działał
# tylko przy widocznych już podpowiedziach). Klawiatura telefonu pokazuje klawisz „Szukaj” (enterkeyhint). Strzałka w dół przechodzi do
# podpowiedzi, strzałki – między nimi, w górę z pierwszej – z powrotem do pola. Wiersze list dotykane palcem (podpowiedzi adresów, wyniki
# wyszukiwarki, ulubione, „Po drodze”) mają rolę przycisku i są osiągalne klawiszem Tab (Enter/spacja) – dotąd czytnik ekranu i klawiatura ich nie widziały.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
for i in ['from','via','via2','via3','to','srchIn']:
    rep('<input id="'+i+'" ','<input id="'+i+'" enterkeyhint="search" ')
rep("""/* ===== END Wersja 379 ===== */""","""/* ===== END Wersja 379 ===== */
/* ===== Wersja 380 ===== */
#sug>div:focus-visible,#srchSug>div:focus-visible,#srchFavs span:focus-visible,#srchAlong .ls .t:focus-visible{outline-offset:-3px}
/* ===== END Wersja 380 ===== */""")
rep("""  const box=$('sug');box.innerHTML='';""","""  const box=$('sug');box.innerHTML='';box.dataset.k=k;   // Wersja 380: do którego pola należą podpowiedzi (Enter, strzałki)""")
rep("""$('fromGps').onclick=()=>{""","""// Wersja 380: Enter (klawisz „Szukaj”) wybiera pierwszą podpowiedź tego pola, a gdy jeszcze jej nie ma – szuka od razu i bierze pierwszy wynik;
// strzałka w dół – do podpowiedzi. Na ekranie dotykowym po wyborze klawiatura się chowa (widać trasę), przy klawiaturze fizycznej kursor zostaje w polu
['from','via','via2','via3','to'].forEach(k=>F[k].el.addEventListener('keydown',e=>{
  const first=()=>$('sug').dataset.k===k?[...$('sug').children].find(d=>typeof d.onclick==='function'):null;
  const pick=d=>{d.click();try{if(matchMedia('(pointer:coarse)').matches)F[k].el.blur()}catch(er){}};
  if(e.key==='ArrowDown'){const d=first();if(d){e.preventDefault();d.focus()}return}
  if(e.key!=='Enter'||e.isComposing)return;
  e.preventDefault();
  const d=first();if(d){pick(d);return}
  const q=F[k].el.value.trim();if(q.length<3||F[k].pt)return;
  clearTimeout(sugTimer);const tok=++sugTok;
  geocode(q).then(r=>{if(tok!==sugTok)return;showSug(r,k);const d=first();if(d)pick(d)}).catch(er=>{if(tok===sugTok)$('rinfo').textContent='Podpowiedzi niedostępne: '+netErr(er)});
}));
$('fromGps').onclick=()=>{""")
rep("""  inp.addEventListener('keydown',e=>{if(e.key==='Enter'){const d=sg.querySelector('div');if(d&&d.onclick)d.onclick()}});""",
"""  inp.addEventListener('keydown',e=>{   // Wersja 380: Enter zanim przyszły podpowiedzi – szuka od razu i bierze pierwszy wynik; strzałka w dół – do podpowiedzi
    const first=()=>[...sg.children].find(d=>typeof d.onclick==='function');
    if(e.key==='ArrowDown'){const d=first();if(d){e.preventDefault();d.focus()}return}
    if(e.key!=='Enter'||e.isComposing)return;
    const d=first();if(d){d.click();return}
    const q=inp.value.trim();if(q.length<3)return;
    clearTimeout(tm);const t=++tok;
    geocode(q).then(l=>{if(t!==tok)return;if(l.length){close();placePick(l[0])}else{sg.innerHTML='';const x=document.createElement('div');x.textContent='Brak wyników';sg.appendChild(x)}})
      .catch(er=>{if(t!==tok)return;sg.innerHTML='';const x=document.createElement('div');x.textContent='Wyszukiwanie niedostępne: '+netErr(er);sg.appendChild(x)});
  });""")
rep("""// ---- Wersja 274: miejsce wybrane w wyszukiwarce przy trasie""","""// Wersja 380: wiersze list dotykane palcem (podpowiedzi adresów, wyniki wyszukiwarki, ulubione, „Po drodze”) – też z klawiatury i dla czytnika
// ekranu: rola przycisku, Tab, Enter/spacja; w podpowiedziach strzałki przechodzą między wierszami, a w górę z pierwszego – z powrotem do pola
{const isRow=e=>e instanceof HTMLElement&&typeof e.onclick==='function'&&!/^(BUTTON|A|INPUT|SELECT|SUMMARY|LABEL)$/.test(e.tagName);
 const mark=n=>{if(!(n instanceof HTMLElement))return;[n,...n.querySelectorAll('div,span')].forEach(e=>{if(isRow(e)&&!e.hasAttribute('role')){e.setAttribute('role','button');e.tabIndex=0}})};
 const mo=new MutationObserver(ms=>ms.forEach(m=>m.addedNodes.forEach(mark)));
 const back={sug:()=>{const f=F[$('sug').dataset.k];return f&&f.el},srchSug:()=>$('srchIn')};
 ['sug','srchSug','srchFavs','srchAlong'].forEach(id=>{const B=$(id);if(!B)return;mark(B);mo.observe(B,{childList:true,subtree:true});
   B.addEventListener('keydown',e=>{const t=e.target;if(!isRow(t))return;
     if(e.key==='Enter'||e.key===' '){e.preventDefault();t.click();return}
     if((e.key==='ArrowDown'||e.key==='ArrowUp')&&back[id]){const L=[...B.children].filter(isRow),i=L.indexOf(t);if(i<0)return;e.preventDefault();
       const j=i+(e.key==='ArrowDown'?1:-1);if(j>=0&&j<L.length)L[j].focus();else if(j<0){const x=back[id]();if(x)x.focus()}}
   })});
}
// ---- Wersja 274: miejsce wybrane w wyszukiwarce przy trasie""")
rep('<span id="ver">wersja 379<','<span id="ver">wersja 380<')
open(dst,'w').write(s);print('zapisano',dst)
