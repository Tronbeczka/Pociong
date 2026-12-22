# Wersja 378: ulubione miejsca w wyszukiwarce – po ✕ okienko „Usunięto z ulubionych” z przyciskiem „Cofnij” (miejsce wraca na to samo miejsce
# listy); dotąd jedno przypadkowe dotknięcie (np. w jadącym aucie) usuwało miejsce bez śladu. Przycisk ✕ dla czytnika: „Usuń z ulubionych: <nazwa>”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    sp.textContent=f.title;sp.style.padding='11px 6px';x.textContent='✕';x.setAttribute('aria-label','Usuń');
    sp.onclick=()=>{$('srchBox').style.display='none';placePick(f)};
    x.onclick=e=>{e.stopPropagation();favs.splice(i,1);LSput('favs',favs);renderFavs()};""",
"""    sp.textContent=f.title;sp.style.padding='11px 6px';x.textContent='✕';x.setAttribute('aria-label','Usuń z ulubionych: '+f.title);
    sp.onclick=()=>{$('srchBox').style.display='none';placePick(f)};
    x.onclick=e=>{e.stopPropagation();const it=favs[i];favs.splice(i,1);LSput('favs',favs);renderFavs();   // Wersja 378: z możliwością cofnięcia
      try{evToast('📍 Usunięto z ulubionych',it.title,[['Cofnij',()=>{if(!favs.includes(it)){favs.splice(Math.min(i,favs.length),0,it);LSput('favs',favs)}renderFavs()}]],7000)}catch(er){}};""")
rep('<span id="ver">wersja 377<','<span id="ver">wersja 378<')
open(dst,'w').write(s);print('zapisano',dst)
