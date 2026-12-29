# Wersja 672: „W pobliżu” – kategoria bez żadnego miejsca w zasięgu (np. apteki na wsi): kafelek z liczbą 0, „Brak aptek w promieniu 3 km.” i „Szukaj dalej”
# (stacje paliw i apteki zawsze; ładowarki – przy aucie elektrycznym)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("    return {k,t,ic,one,A,l:(pdHide?A.filter(it=>!shut(it)):A).slice(0,8),sh:A.slice(0,8).some(shut),hid:pdHide?A.filter(shut).length:0}}).filter(c=>c.A.length);   // 668: hid – ile ukryto",
    "    return {k,t,ic,one,A,l:(pdHide?A.filter(it=>!shut(it)):A).slice(0,8),sh:A.slice(0,8).some(shut),hid:pdHide?A.filter(shut).length:0}}).filter(c=>c.A.length||nbKeep(c.k));   // 668: hid – ile ukryto; 672: puste kategorie stacji i aptek zostają")
rep("    if(!c.l.length){const w=document.createElement('small');w.className='wait';w.textContent='Brak czynnych teraz – wszystkie '+(far?'do '+far/1000+' km':'w pobliżu')+' są zamknięte (godziny z OpenStreetMap).';ls.append(w)}   // 654",
    "    if(!c.A.length){const w=document.createElement('small');w.className='wait';w.textContent='Brak '+NB_GEN[c.k]+' w promieniu '+((far||NB_R[c.k]*1000)/1000)+' km.';ls.append(w)}   // Wersja 672: nic w zasięgu\n"
    "    else if(!c.l.length){const w=document.createElement('small');w.className='wait';w.textContent='Brak czynnych teraz – wszystkie '+(far?'do '+far/1000+' km':'w pobliżu')+' są zamknięte (godziny z OpenStreetMap).';ls.append(w)}   // 654")
rep("    if(pdHide&&c.l.length<3&&NB_FAR[c.k]&&!far){   // Wersja 656: mało czynnych – szukanie w większym promieniu",
    "    if(((pdHide&&c.l.length<3)||!c.A.length)&&NB_FAR[c.k]&&!far){   // Wersja 656: mało czynnych – szukanie w większym promieniu; 672: także nic w zasięgu")
rep("const NB_FAR={fuel:20000,charge:20000,pharm:15000};",
    "const NB_FAR={fuel:20000,charge:20000,pharm:15000};\n"
    "const NB_R={fuel:6,charge:6,parking:1,pharm:3},NB_GEN={fuel:'stacji paliw',charge:'ładowarek',parking:'parkingów',pharm:'aptek'};   // Wersja 672: promień zapytania (km) i dopełniacz\n"
    "function nbKeep(k){return k==='fuel'||k==='pharm'||(k==='charge'&&!!fuel.ev)}   // kategoria widoczna także bez miejsc w zasięgu (z „Szukaj dalej”)")
rep("  if(rt?!pdList(k).length:(nbC&&Date.now()-nbC.at<600000&&last&&dist(nbC.lat,nbC.lon,last.lat,last.lon)<700&&!nbC.L.some(o=>o.kind===k)))return;   // wiadomo, że pusto",
    "  if(rt?!pdList(k).length:(nbC&&Date.now()-nbC.at<600000&&last&&dist(nbC.lat,nbC.lon,last.lat,last.lon)<700&&!nbC.L.some(o=>o.kind===k)&&!nbKeep(k)))return;   // wiadomo, że pusto (672: stacje i apteki – z „Szukaj dalej”)")
rep("  if(!cats.length){const w=document.createElement('small');w.className='wait';w.textContent='W pobliżu nie ma stacji, ładowarek, parkingów ani aptek na mapie.';ls.append(w);return}",
    "  const nbNone=()=>{const w=document.createElement('small');w.className='wait';w.textContent='W pobliżu nie ma stacji, ładowarek, parkingów ani aptek na mapie.';return w};\n"
    "  if(!cats.length){ls.append(nbNone());return}\n"
    "  if(!cats.some(c=>c.A.length))ls.append(nbNone());   // 672: nic w pobliżu – napis jak dotąd, a pod kafelkami stacji i aptek – „Szukaj dalej”")
rep('<span id="ver">wersja 671<','<span id="ver">wersja 672<')
open(dst,'w').write(s);print('zapisano',dst)
