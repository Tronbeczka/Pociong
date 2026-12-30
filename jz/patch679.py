# Wersja 679: wyniki wyszukiwania (wyszukiwarka na mapie i pole celu w planerze) – pod nazwą miejsca stan godzin otwarcia teraz („otwarte do 20:00”,
# „zamknięte – otwarcie jutro o 08:00”), jak w ostatnich celach; jedno wspólne zapytanie dla wszystkich wyników, dopiero gdy wyniki chwilę stoją (bez zapytań przy każdej literze)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("/* ===== END Wersja 678 ===== */\n",
    "/* ===== END Wersja 678 ===== */\n"
    "/* ===== Wersja 679: wyniki wyszukiwania – godziny otwarcia ===== */\n"
    "#srchSug>div small.oh,:is(body,body.night) #pick #sug>div small.oh{font-weight:600;font-size:.82rem;line-height:1.3}\n"
    "#srchSug>div small.oh.on,:is(body,body.night) #pick #sug>div small.oh.on{color:#14803c}\n"
    "#srchSug>div small.oh.off,:is(body,body.night) #pick #sug>div small.oh.off{color:#b3261e}\n"
    "body.night #srchSug>div small.oh.on,body.night #pick #sug>div small.oh.on{color:#6fe3a0}\n"
    "body.night #srchSug>div small.oh.off,body.night #pick #sug>div small.oh.off{color:#ff8f80}\n"
    "/* ===== END Wersja 679 ===== */\n")
# planer – podpowiedzi pola
rep("""    box.appendChild(d);
  });
  if(!list.length){const d=document.createElement('div');d.textContent='Brak wyników';box.appendChild(d)}
}""","""    d._oi=osmOk(it.osm);d._oh=typeof it.oh==='string'?it.oh:'';   // Wersja 679: godziny otwarcia
    box.appendChild(d);
  });
  if(!list.length){const d=document.createElement('div');d.textContent='Brak wyników';box.appendChild(d)}
  try{sugOh(box)}catch(e){}   // Wersja 679
}
// ---- Wersja 679: wyniki wyszukiwania – stan godzin otwarcia teraz pod nazwą miejsca (jak w ostatnich celach) ----
function sugOh(box){   // wiersze z numerem obiektu OSM (d._oi) albo godzinami (d._oh); gdy wyniki stoją 0,7 s – jedno wspólne zapytanie (kolejne – z pamięci)
  clearTimeout(box._ohT);
  box._ohT=setTimeout(()=>{
    const R=[...box.children].filter(d=>(d._oi||d._oh)&&!d.querySelector('small.oh'));if(!R.length)return;
    const ids=R.filter(d=>!d._oh).map(d=>d._oi);if(ids.length)ohFetchMany(ids).catch(()=>{});
    R.forEach(d=>(d._oh?Promise.resolve(d._oh):ohFetch({osm:d._oi})).then(z=>{
      if(!z||!d.isConnected||d.querySelector('small.oh'))return;const L=ohLine(z,nowT()*1000),b=d.querySelector('b');if(!L||!b)return;
      const m=document.createElement('small');m.className='oh '+L.c;m.textContent=L.t;b.after(m)}).catch(()=>{}));
  },700);
}""")
# wyszukiwarka na mapie
rep("""sugDk(d,it);d.onclick=()=>{close();placePick(it)};sg.appendChild(d)};   /* 643: odległość */""",
    """sugDk(d,it);d.onclick=()=>{close();placePick(it)};d._oi=osmOk(it.osm);d._oh=typeof it.oh==='string'?it.oh:'';sg.appendChild(d);try{sugOh(sg)}catch(e){}};   /* 643: odległość; 679: godziny otwarcia */""")
rep('<span id="ver">wersja 678<','<span id="ver">wersja 679<')
open(dst,'w').write(s);print('zapisano',dst)
