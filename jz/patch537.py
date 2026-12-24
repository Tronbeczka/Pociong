# Wersja 537: odporność na uszkodzone zapisane dane – historia przejazdów wczytywana z pominięciem błędnych wpisów (pusty wpis, liczba,
# historia zapisana nie jako lista) i miejsce parkowania tylko ze współrzędnymi, jak ulubione, dom, praca i ostatnie cele od wersji 396;
# dotąd jeden zły wpis (np. z kopii ustawień) psuł okno historii, zapis przejazdu po dojechaniu do celu i „gdzie jest moje auto”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const LSput=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}};",
    "const LSput=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}};\n"
    "const histGet=()=>{const a=LSget('hist',[]);return Array.isArray(a)?a.filter(x=>x&&typeof x==='object'&&!Array.isArray(x)):[]};   /* Wersja 537: historia bez błędnych wpisów */")
rep("const h=LSget('hist',[]);h.unshift(","const h=histGet();h.unshift(")
rep("  const h=LSget('hist',[]),b=$('histbox');","  const h=histGet(),b=$('histbox');   /* 537 */")
rep("(()=>{try{const H=LSget('hist',[]).filter(x=>x&&x.g!=null","(()=>{try{const H=histGet().filter(x=>x&&x.g!=null")
rep("{const h=LSget('hist',[]),k=Array.isArray(h)?h.length:0;","{const h=histGet(),k=h.length;")
rep("    const h=LSget('hist',[]),n=Array.isArray(h)?h.length:0;","    const h=histGet(),n=h.length;")
rep("const n=(LSget('hist',[])||[]).length;","const n=histGet().length;")
rep("const P=LSget('park',null);if(!P){note(","const P=parkGet();if(!P){note(")
rep("const P=LSget('park',null);if(!P)return;   // Wersja 436","const P=parkGet();if(!P)return;   // Wersja 436")
rep("const P=LSget('park',null),p=last;if(!P){reply(","const P=parkGet(),p=last;if(!P){reply(")
rep("      const P=LSget('park',null);\n","      const P=parkGet();\n")
rep("const histGet=()=>{","const parkGet=()=>{const P=LSget('park',null);return P&&window.okPt&&window.okPt(P)?P:null};   /* 537: miejsce parkowania – tylko poprawne */\nconst histGet=()=>{")
rep('<span id="ver">wersja 536<','<span id="ver">wersja 537<')
open(dst,'w').write(s);print('zapisano',dst)
