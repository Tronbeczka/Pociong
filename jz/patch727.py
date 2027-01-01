# Wersja 727: lista „Przed nami” – przy „Wjedź na prom” czas rejsu („Gdynia – Karlskrona · rejs ok. 10 h 30 min”; suma czasów kolejnych kroków promowych
# z serwera tras – rejs bywa podzielony na kilka kroków)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""      if(!via&&((n.sh&&n.sh.length)||n.lb)){const sm=document.createElement('small');(n.sh||[]).forEach((q,j)=>{if(j)sm.append(' ');sm.append(mk('rsh '+refCls(q),q))});if(n.lb)sm.append(((n.sh||[]).length?' ':'')+n.lb);T.append(sm)}""",
    """      if(!via&&((n.sh&&n.sh.length)||n.lb)){const sm=document.createElement('small');(n.sh||[]).forEach((q,j)=>{if(j)sm.append(' ');sm.append(mk('rsh '+refCls(q),q))});if(n.lb)sm.append(((n.sh||[]).length?' ':'')+n.lb);T.append(sm)}
      if(it.st.type==='ferry'){let du=0;for(let j=it.i;j<route.steps.length&&(j===it.i||route.steps[j].fe);j++)du+=+route.steps[j].dur||0;   // Wersja 727: czas rejsu (kolejne kroki promowe)
        if(du>=60){const q=T.querySelector('small'),tx='rejs ok. '+fmtMin(du/60);if(q)q.append(' · '+tx);else{const sm=document.createElement('small');sm.textContent=tx;T.append(sm)}}}""")
rep('<span id="ver">wersja 726<','<span id="ver">wersja 727<')
open(dst,'w').write(s);print('zapisano',dst)
