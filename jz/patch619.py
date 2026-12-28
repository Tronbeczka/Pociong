# Wersja 619: przypomnienie przed wjazdem do strefy czystego transportu – raz dziennie dla strefy (pamiętane także po ponownym uruchomieniu;
# dotąd co pół godziny i od nowa po każdym uruchomieniu – przy codziennej jeździe przez strefę za często) i przełącznik „Przypominaj przed wjazdem
# do strefy” (Jazda i bateria; bez niego zostają informacja w planerze, granica na mapie i „Przed nami”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep('  <label style="font-size:.9rem"><input type="checkbox" id="sctOn" checked> Strefy czystego transportu na trasie</label>',
    '  <label style="font-size:.9rem"><input type="checkbox" id="sctOn" checked> Strefy czystego transportu na trasie</label>\n'
    '  <label style="font-size:.9rem"><input type="checkbox" id="sctWarn" checked> Przypominaj przed wjazdem do strefy</label>')
rep(" ['sctOn',()=>{try{renderAlts()}catch(e){}try{if(route)sctRouteSet(route)}catch(e){}}]].forEach(",
    " ['sctOn',()=>{try{renderAlts()}catch(e){}try{if(route)sctRouteSet(route)}catch(e){}}],['sctWarn',()=>{}]].forEach(")
rep("  mv('drive',['hudBtn','eco','cvOn','mopOn','pkOn','sctOn']);","  mv('drive',['hudBtn','eco','cvOn','mopOn','pkOn','sctOn','sctWarn']);")
rep("const sctSaidAt={};\n",
    "const sctSaidAt=(()=>{const o=LSget('sctSaid',{});return o&&typeof o==='object'?o:{}})();   // Wersja 619: strefa → dzień ostatniego przypomnienia\n")
rep("  const R=route;if(!R||!R.sct||!nav||window.preview||window.browse||!featOn('sctOn'))return;",
    "  const R=route;if(!R||!R.sct||!nav||window.preview||window.browse||!featOn('sctOn')||!featOn('sctWarn'))return;")
rep("    if(Date.now()-(sctSaidAt[x.z.id]||0)<1800e3)continue;\n",
    "    if(sctSaidAt[x.z.id]===sctDay())continue;   // dziś już było (raz dziennie dla strefy)\n")
rep("    sctSaidAt[x.z.id]=Date.now();\n",
    "    sctSaidAt[x.z.id]=sctDay();try{for(const k in sctSaidAt)if(sctSaidAt[k]!==sctDay())delete sctSaidAt[k];LSput('sctSaid',sctSaidAt)}catch(e){}\n")
rep("|seenVer|verAsk|pwaAsk|chkAsk)$/;","|seenVer|verAsk|pwaAsk|chkAsk|sctSaid)$/;")
rep('<span id="ver">wersja 618<','<span id="ver">wersja 619<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
