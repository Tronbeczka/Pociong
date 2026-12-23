# Wersja 427: ulubione miejsca – własna nazwa (ołówek przy miejscu na liście ulubionych w wyszukiwarce): np. „Siłownia”, „Mama”, „Działka”;
# nowa nazwa na liście, w podpowiedziach planera i w poleceniach głosowych („jedź do siłowni”); dotąd nazwą był zawsze początek adresu
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 423 ===== */""","""/* ===== END Wersja 423 ===== */
/* ===== Wersja 427 ===== */
#srchFavs>div>button.fe .ic{width:18px;height:18px;vertical-align:middle}
/* ===== END Wersja 427 ===== */""")
rep(""" x:'M6 6l12 12M18 6L6 18',
""",""" x:'M6 6l12 12M18 6L6 18',
 edit:'M4 20l1.2-4.2L15.6 5.4a2.1 2.1 0 0 1 3 3L8.2 18.8zM13.6 7.4l3 3',
""")
rep("""function renderFavs(){""","""function favEditBtn(f){   /* Wersja 427: własna nazwa ulubionego miejsca – na liście, w podpowiedziach i w poleceniach głosowych */
  const e=document.createElement('button');e.type='button';e.className='fe';e.innerHTML=icoSvg('edit');e.setAttribute('aria-label','Zmień nazwę: '+f.title);
  e.onclick=async ev=>{ev.stopPropagation();
    const v=await dlg({ic:'star',title:'Nazwa miejsca',text:f.label&&f.label!==f.title?f.label:'',input:f.title,ph:'np. Siłownia, Mama, Działka',ok:'Zapisz'});
    if(v==null||!favs.includes(f))return;const nv=String(v).replace(/\\s+/g,' ').trim().slice(0,40);if(!nv||nv===f.title)return;
    f.title=nv;LSput('favs',favs);renderFavs();
    try{const nb=[...$('srchFavs').querySelectorAll('button.fe')][favs.indexOf(f)];if(nb)nb.focus({preventScroll:true})}catch(er){}   // fokus wraca na ołówek tego miejsca
    try{note('Zmieniono nazwę miejsca',nv)}catch(er){}};
  return e}
function renderFavs(){""")
rep("""    d.appendChild(sp);d.appendChild(x);b.appendChild(d)});
}
$('srchfab').addEventListener('click',()=>renderFavs());""","""    d.appendChild(sp);d.appendChild(favEditBtn(f));d.appendChild(x);b.appendChild(d)});   // Wersja 427: ołówek – własna nazwa
}
$('srchfab').addEventListener('click',()=>renderFavs());""")
rep('<span id="ver">wersja 426<','<span id="ver">wersja 427<')
open(dst,'w').write(s);print('zapisano',dst)
