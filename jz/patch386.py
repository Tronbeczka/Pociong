# Wersja 386: ulubione miejsca w poleceniach głosowych – „jedź do działki”, „prowadź do domu babci”, sama nazwa („Działka”) trafiają w ulubione
# „Działka” / „Dom babci” bez szukania w internecie (dotąd wyszukiwarka adresów nie znała własnych nazw i odpowiadała „Nie znaleziono” albo
# prowadziła w inne miejsce). Odmiana nazw: słowa porównywane bez polskich znaków, z dowolną końcówką (do 3 liter różnicy, wspólny początek);
# każde słowo nazwy musi paść w poleceniu i każde słowo polecenia musi należeć do nazwy („dom kultury” nie trafi w ulubione „Dom”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""$('srchfab').addEventListener('click',()=>renderRec());""","""$('srchfab').addEventListener('click',()=>renderRec());
// ---- Wersja 386: nazwa z ulubionych w poleceniu głosowym („jedź do działki” → ulubione „Działka”) ----
function favMatch(q){
  const fold=x=>String(x||'').toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').replace(/ł/g,'l');
  const SW=new Set(['do','na','we','ze','pod','przy','od','ulubione','ulubionego','ulubionej','ulubionych','ulubionym','moje','mojego','mojej','moj','miejsce','miejsca']);
  const ws=x=>fold(x).split(/[^a-z0-9]+/).filter(w=>w.length>=3&&!SW.has(w));
  const eq=(a,b)=>{if(a===b)return true;const n=Math.min(a.length,b.length);if(n<3||Math.abs(a.length-b.length)>3)return false;let k=0;while(k<n&&a[k]===b[k])k++;return k>=3&&k>=n-2};
  const qa=ws(q);if(!qa.length)return null;
  let best=null,bn=0;
  for(const f of favs){if(!f||!isFinite(f.lat)||!isFinite(f.lon))continue;const fa=ws(f.title);
    if(fa.length&&fa.every(a=>qa.some(b=>eq(a,b)))&&qa.every(b=>fa.some(a=>eq(a,b)))&&fa.length>bn){best=f;bn=fa.length}}
  return best;
}""")
rep("""      const q=raw.length===t.length?raw.slice(raw.length-m[1].length):m[1];   // Wersja 323: nazwa z wielkimi literami („Sky Tower”)
""","""      const q=raw.length===t.length?raw.slice(raw.length-m[1].length):m[1];   // Wersja 323: nazwa z wielkimi literami („Sky Tower”)
      {const fv=favMatch(m[1]);if(fv){const lab=fv.label||fv.title;reply('Prowadzę do: '+fv.title);F.to.el.value=lab;F.to.pt={lat:fv.lat,lon:fv.lon,label:lab};   // Wersja 386: nazwa z ulubionych
        let ok=false;try{ok=await planRoute()}catch(e){}reply(ok?'Trasa do: '+fv.title+' gotowa':'Nie udało się wyznaczyć trasy.');if(ok)voiceGo();return}}
""")
rep("""        let l=null;try{l=await geocode(raw)}catch(e){l=null}
""","""        {const fv=favMatch(t);if(fv){const lab=fv.label||fv.title;   // Wersja 386: nazwa z ulubionych – bez szukania w internecie
          const go=async()=>{F.to.el.value=lab;F.to.pt={lat:fv.lat,lon:fv.lon,label:lab};let ok=false;try{ok=await planRoute()}catch(e){}reply(ok?'Trasa do: '+fv.title:'Nie udało się wyznaczyć trasy.');if(ok)voiceGo()};
          evToast('🧭 Jechać do: '+fv.title+'?',['Ulubione',last?fmtD(dist(last.lat,last.lon,fv.lat,fv.lon))+' stąd':''].filter(Boolean).join(' · '),[['Jedź',go],['Nie',()=>{}]],15000);
          reply('Jechać do: '+fv.title+'?');return}}
        let l=null;try{l=await geocode(raw)}catch(e){l=null}
""")
rep('<span id="ver">wersja 385<','<span id="ver">wersja 386<')
open(dst,'w').write(s);print('zapisano',dst)
