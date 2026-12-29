# Wersja 673: podgląd miejsca – gdy pigułka z godzinami nie mieści się obok „Prowadź tutaj” (np. poziomo przy największym interfejsie), zamiast znikać
# zostaje w wersji skróconej: sama ikonka zegara w kolorze stanu (dotknięcie – cały tydzień; dla czytnika ekranu – pełny napis)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("/* ===== END Wersja 668 ===== */\n",
    "/* ===== END Wersja 668 ===== */\n"
    "/* ===== Wersja 673: pigułka godzin – wersja skrócona (ikonka), gdy pełna się nie mieści ===== */\n"
    "#brwOh.cmp .tx{display:none}\n"
    "#brwOh.cmp{padding:8px 9px;gap:2px}\n"
    "#brwOh.cmp .ic{width:18px;height:18px}\n"
    "/* ===== END Wersja 673 ===== */\n")
rep("      e.className=c;e.innerHTML=icoSvg('clock');e.append(T);e.insertAdjacentHTML('beforeend',icoSvg('chev','ch'));e.title='Godziny otwarcia z OpenStreetMap – dotknij, aby zobaczyć cały tydzień';",
    "      e.className=c;e.innerHTML=icoSvg('clock');{const tx=document.createElement('span');tx.className='tx';tx.textContent=T;e.append(tx)}e.insertAdjacentHTML('beforeend',icoSvg('chev','ch'));e.title='Godziny otwarcia z OpenStreetMap – dotknij, aby zobaczyć cały tydzień';\n"
    "      e.setAttribute('aria-label',T+' – godziny otwarcia w całym tygodniu');   // 673: także w wersji skróconej (sama ikonka)")
rep("  for(const e of [A,B,C,D])if(e){e.style.bottom='';e.style.left='';e.style.transform='';e.style.visibility=''}   // najpierw położenie z arkusza stylów (646: także wiersz)",
    "  for(const e of [A,B,C,D])if(e){e.style.bottom='';e.style.left='';e.style.transform='';e.style.visibility=''}   // najpierw położenie z arkusza stylów (646: także wiersz)\n"
    "  if(D)D.classList.remove('cmp');   // 673: najpierw pełna pigułka")
rep("    if(vis(C)&&c.right+10+d.width<=W-M&&c.top>=lim){D.style.transform='none';D.style.left=((c.right+10)/z(D))+'px';D.style.bottom=((innerHeight-c.bottom+(c.height-d.height)/2)/z(D))+'px'}\n    else D.style.visibility='hidden';",
    "    const fit=d=>vis(C)&&c.right+10+d.width<=W-M&&c.top>=lim,place=d=>{D.style.transform='none';D.style.left=((c.right+10)/z(D))+'px';D.style.bottom=((innerHeight-c.bottom+(c.height-d.height)/2)/z(D))+'px'};\n"
    "    if(fit(d))place(d);\n"
    "    else{D.classList.add('cmp');const d2=D.getBoundingClientRect();if(fit(d2))place(d2);else{D.classList.remove('cmp');D.style.visibility='hidden'}}   // Wersja 673: sama ikonka, gdy pełna się nie mieści")
rep("      const T=t[0].toUpperCase()+t.slice(1);if(e.style.display==='flex'&&e.className===c&&e.textContent===T)return;",
    "      const T=t[0].toUpperCase()+t.slice(1);if(e.style.display==='flex'&&e.className.replace(/\\s*\\bcmp\\b/,'')===c&&e.textContent===T)return;   // 673: wersja skrócona to ten sam stan")
rep('<span id="ver">wersja 672<','<span id="ver">wersja 673<')
open(dst,'w').write(s);print('zapisano',dst)
