# Wersja 668: „W pobliżu” i „Po drodze” z włączonym „Ukryj zamknięte” – pod listą „Ukryto 5 zamkniętych miejsc” (ile schowano w tej kategorii)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("/* ===== END Wersja 664 ===== */\n",
    "/* ===== END Wersja 664 ===== */\n"
    "/* ===== Wersja 668: liczba ukrytych zamkniętych miejsc pod listą ===== */\n"
    "#srchAlong .ls small.hid{display:block;padding:8px 2px 2px;font-size:.84rem;color:var(--u-ink2)}\n"
    "/* ===== END Wersja 668 ===== */\n")
# Po drodze
rep("  const cats=PD_CAT.map(([k,t,ic,one])=>{const A=pdList(k,40);return {k,t,ic,one,A,l:(pdHide?A.filter(it=>!shut(k,it)):A).slice(0,8),sh:A.slice(0,8).some(it=>shut(k,it))}}).filter(c=>c.A.length);",
    "  const cats=PD_CAT.map(([k,t,ic,one])=>{const A=pdList(k,40);return {k,t,ic,one,A,l:(pdHide?A.filter(it=>!shut(k,it)):A).slice(0,8),sh:A.slice(0,8).some(it=>shut(k,it)),hid:pdHide?A.filter(it=>shut(k,it)).length:0}}).filter(c=>c.A.length);   // 668: hid – ile ukryto")
rep("      else{a.innerHTML=icoSvg('plus');a.append('Przystanek');a.setAttribute('aria-label','Dodaj jako przystanek: '+nm);a.onclick=()=>{pdClose();pdAddStop(o,nm)}}\n      r.append(tx,a);ls.append(r);\n    }};",
    "      else{a.innerHTML=icoSvg('plus');a.append('Przystanek');a.setAttribute('aria-label','Dodaj jako przystanek: '+nm);a.onclick=()=>{pdClose();pdAddStop(o,nm)}}\n      r.append(tx,a);ls.append(r);\n    }\n"
    "    pdHidNote(ls,c);   // Wersja 668\n  };")
# W pobliżu
rep("    return {k,t,ic,one,A,l:(pdHide?A.filter(it=>!shut(it)):A).slice(0,8),sh:A.slice(0,8).some(shut)}}).filter(c=>c.A.length);",
    "    return {k,t,ic,one,A,l:(pdHide?A.filter(it=>!shut(it)):A).slice(0,8),sh:A.slice(0,8).some(shut),hid:pdHide?A.filter(shut).length:0}}).filter(c=>c.A.length);   // 668: hid – ile ukryto")
rep("      const a=document.createElement('button');a.type='button';a.className='add';a.textContent='Prowadź';a.setAttribute('aria-label','Prowadź do: '+nm);a.onclick=()=>nbGo(o,nm);\n      r.append(tx,a);ls.append(r);\n    }\n",
    "      const a=document.createElement('button');a.type='button';a.className='add';a.textContent='Prowadź';a.setAttribute('aria-label','Prowadź do: '+nm);a.onclick=()=>nbGo(o,nm);\n      r.append(tx,a);ls.append(r);\n    }\n"
    "    pdHidNote(ls,c);   // Wersja 668\n")
rep("function pdClose(){$('srchBox').style.display='none';",
    "function pdHidNote(ls,c){   // Wersja 668: pod listą (gdy coś na niej jest) – ile zamkniętych schowano w tej kategorii\n"
    "  if(!pdHide||!c.hid||!c.l.length)return;const w=document.createElement('small');w.className='hid';w.textContent='Ukryto '+plN(c.hid,'zamknięte miejsce','zamknięte miejsca','zamkniętych miejsc');ls.append(w)}\n"
    "function pdClose(){$('srchBox').style.display='none';")
rep('<span id="ver">wersja 667<','<span id="ver">wersja 668<')
open(dst,'w').write(s);print('zapisano',dst)
