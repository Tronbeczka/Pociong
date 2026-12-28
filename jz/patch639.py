# Wersja 639: podgląd miejsca – napis z godzinami otwarcia odświeża się co 30 s (np. o 20:00 „Otwarte do 20:00” → „Zamknięte – otwarcie jutro o 08:00”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  const e=$('brwOh');if(!e)return;e.style.display='none';e.textContent='';
  ohFetch(it).then(s=>{
    if(!s||!window.browse||window.browseIt!==it||window.brwLive)return;
    const ms=nowT()*1000;let st=null;try{st=ohState(ohP(s),ms)}catch(x){}
    const t=ohTxt(st,ms);if(!t)return;
    e.className=st.open?'on':'off';e.innerHTML=icoSvg('clock');e.append(t[0].toUpperCase()+t.slice(1));e.title='Godziny otwarcia z OpenStreetMap';
    e.style.display='flex';try{brwStack()}catch(x){}
  }).catch(()=>{});""","""  const e=$('brwOh');if(!e)return;e.style.display='none';e.textContent='';clearInterval(ohPlace.tm);ohPlace.upd=null;
  ohFetch(it).then(s=>{
    if(!s||!window.browse||window.browseIt!==it||window.brwLive)return;
    const upd=()=>{if(!window.browse||window.browseIt!==it){clearInterval(ohPlace.tm);return}   // Wersja 639: odświeżanie co 30 s
      const ms=nowT()*1000;let st=null;try{st=ohState(ohP(s),ms)}catch(x){}
      const t=ohTxt(st,ms);if(!t){e.style.display='none';return}
      const T=t[0].toUpperCase()+t.slice(1),c=st.open?'on':'off';if(e.style.display==='flex'&&e.className===c&&e.textContent===T)return;
      e.className=c;e.innerHTML=icoSvg('clock');e.append(T);e.title='Godziny otwarcia z OpenStreetMap';
      if(e.style.display!=='flex'){e.style.display='flex';try{brwStack()}catch(x){}}};
    upd();ohPlace.upd=upd;ohPlace.tm=setInterval(upd,30000);
  }).catch(()=>{});""")
rep('<span id="ver">wersja 638<','<span id="ver">wersja 639<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
