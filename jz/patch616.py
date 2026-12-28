# Wersja 616: podgląd wyszukanego miejsca w strefie czystego transportu – krótki komunikat „🌿 W strefie czystego transportu”
# (pod spodem miasto i wymaganie; strefa zapowiedziana – „Strefa czystego transportu od …”), zanim powstanie trasa
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  $('brwBack').style.display='block';$('brwFav').style.display='block';$('brwGo').style.display='block';window.browseIt=it;\n",
    "  $('brwBack').style.display='block';$('brwFav').style.display='block';$('brwGo').style.display='block';window.browseIt=it;\n"
    "  try{sctPlace(it)}catch(e){}   // Wersja 616: miejsce w strefie czystego transportu\n")
rep("// ---- Wersja 610: komunikat przed wjazdem do strefy (trasa prowadzenia)",
r"""// ---- Wersja 616: podgląd miejsca w strefie – komunikat po otwarciu podglądu (dane wczytywane w razie potrzeby) ----
function sctPlace(it){
  if(!it||!featOn('sctOn'))return;
  const go=()=>{if(!window.browse||window.browseIt!==it||!SCT)return;const z=SCT.z.find(q=>sctIn(q,it.lat,it.lon));if(!z)return;
    const tx='wjadą tylko auta spełniające jej wymagania (normy emisji spalin).';
    evToast('🌿 '+(sctFut(z)?'Strefa czystego transportu od '+sctDate(z.sd):'W strefie czystego transportu'),z.city?z.city+' – '+tx:tx.charAt(0).toUpperCase()+tx.slice(1),null,8000)};
  if(SCT)setTimeout(go,700);else sctLoad().then(()=>setTimeout(go,300));
}
// ---- Wersja 610: komunikat przed wjazdem do strefy (trasa prowadzenia)""")
rep('<span id="ver">wersja 615<','<span id="ver">wersja 616<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
