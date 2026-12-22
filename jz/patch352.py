# Wersja 352: wyszukiwarka – „W pobliżu” i „Po drodze”: liczba miejsc w kategorii jako znaczek obok nazwy („Parkingi ②”), a nie zlepiona z nią
# („Parkingi 2” czytało się jak nazwa); w wybranej kategorii znaczek w kolorze akcentu
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 350 ===== */""","""/* ===== END Wersja 350 ===== */
/* ===== Wersja 352: liczba miejsc w kategorii jako znaczek ===== */
#srchAlong .ch button .n{min-width:21px;height:21px;padding:0 6px;box-sizing:border-box;border-radius:999px;display:inline-flex;align-items:center;justify-content:center;
  background:var(--u-surf,#fff);color:var(--u-ink2,#586372);font-size:.76rem;font-weight:700;font-variant-numeric:tabular-nums;line-height:1;box-shadow:inset 0 0 0 1px var(--u-hair,#e3e5e8)}
#srchAlong .ch button.on .n{background:var(--u-acc,#1a73e8);color:#fff;box-shadow:none}
/* ===== END Wersja 352 ===== */""")
rep("cats.forEach(c=>{const x=document.createElement('button');x.type='button';x.dataset.k=c.k;x.innerHTML=icoSvg(c.ic);x.append(c.t+' '+c.l.length);x.onclick=()=>show(c);ch.append(x)});",
    "cats.forEach(c=>{const x=document.createElement('button');x.type='button';x.dataset.k=c.k;x.innerHTML=icoSvg(c.ic);const n=document.createElement('span');n.className='n';n.textContent=c.l.length;x.append(c.t+' ',n);x.onclick=()=>show(c);ch.append(x)});   // Wersja 352: liczba jako znaczek",2)
rep('<span id="ver">wersja 351<','<span id="ver">wersja 352<')
open(dst,'w').write(s);print('zapisano',dst)
