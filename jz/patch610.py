# Wersja 610: w czasie jazdy po trasie – komunikat ok. 800 m przed wjazdem do strefy czystego transportu („🌿 Strefa czystego transportu za 800 m”,
# pod spodem miasto i wymaganie) i krótko głosem; raz na strefę na pół godziny (także po przeliczeniu trasy); nie przykrywa alarmu, okna ani pytania
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  const rem=Math.max(0,route.len-r.along);\n  barTrip();\n",
    "  const rem=Math.max(0,route.len-r.along);\n  barTrip();\n  try{sctAhead(r.along)}catch(e){}   // Wersja 610: strefa czystego transportu przed nami\n")
rep("setTimeout(()=>{try{if(featOn('sctOn'))sctLoad()}catch(e){}},6000);\n",
r"""setTimeout(()=>{try{if(featOn('sctOn'))sctLoad()}catch(e){}},6000);
// ---- Wersja 610: komunikat przed wjazdem do strefy (trasa prowadzenia) – raz na strefę na pół godziny, także po przeliczeniu trasy ----
const sctSaidAt={};
function sctAhead(al){
  const R=route;if(!R||!R.sct||!nav||window.preview||window.browse||!featOn('sctOn'))return;
  for(const x of R.sct){
    const d=x.al-al;
    if(d<=0||sctFut(x.z))continue;   // strefa za nami albo start w niej; strefa zapowiedziana, jeszcze nie obowiązuje
    if(d>800)return;   // najbliższa strefa jeszcze daleko
    if(Date.now()-(sctSaidAt[x.z.id]||0)<1800e3)continue;
    const on=id=>{const e=$(id);return !!e&&getComputedStyle(e).display!=='none'};
    if(on('alarm')||on('wait')||$('dlg').classList.contains('open')||/\bbad\b/.test($('banner').className)||($('evToast').style.display==='block'&&$('evB').children.length))return;   // ważniejsze na ekranie – spróbujemy przy następnym odczycie
    sctSaidAt[x.z.id]=Date.now();
    const tx='wjadą tylko auta spełniające jej wymagania (normy emisji spalin).';
    evToast('🌿 Strefa czystego transportu za '+fmtD(d),x.z.city?x.z.city+' – '+tx:tx.charAt(0).toUpperCase()+tx.slice(1),null,9000);
    try{say('sct'+x.z.id,'Za '+sayDist(d)+' strefa czystego transportu.',[60],'Strefa czystego transportu za '+sayDist(d)+'.')}catch(e){}
    try{bbEv('sct',sctNm(x.z)+' za '+Math.round(d)+' m')}catch(e){}
    return;
  }
}
""")
rep('<span id="ver">wersja 609<','<span id="ver">wersja 610<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
