# Wersja 612: lista „Przed nami” – wjazd do strefy czystego transportu (zielona ikona liścia, miasto i wymaganie; dotknięcie – podgląd miejsca);
# „co przed nami” głosem: „… strefa czystego transportu”; strefa zapowiedziana i strefa, w której auto już jest – bez wiersza
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  for(const c of slCams(route))out.push({k:'c',al:c.al,c});for(const o of slTolls(route))out.push({k:'t',al:o.al,o});   // Wersja 267\n",
    "  for(const c of slCams(route))out.push({k:'c',al:c.al,c});for(const o of slTolls(route))out.push({k:'t',al:o.al,o});   // Wersja 267\n"
    "  if(route.sct&&featOn('sctOn'))for(const x of route.sct)if(x.al>al+10&&!sctFut(x.z))out.push({k:'z',al:x.al,z:x.z});   // Wersja 612: wjazd do strefy czystego transportu\n")
rep("""    }else if(it.k==='j'){   // Wersja 266: korek / zamknięta droga na trasie\n""",
    """    }else if(it.k==='z'){   // Wersja 612: wjazd do strefy czystego transportu
      I.className='slI z';I.innerHTML=icoSvg('leaf');
      const b=document.createElement('b');b.textContent='Strefa czystego transportu';T.append(b);
      const sm=document.createElement('small');sm.textContent=(it.z.city?it.z.city+' – ':'')+'wjadą tylko auta spełniające jej wymagania';T.append(sm);
    }else if(it.k==='j'){   // Wersja 266: korek / zamknięta droga na trasie\n""")
rep("    else if(it.k==='t')x='punkt poboru opłat';\n",
    "    else if(it.k==='t')x='punkt poboru opłat';\n    else if(it.k==='z')x='strefa czystego transportu';   // Wersja 612\n")
rep("/* ===== END Wersja 609 ===== */",
    "/* ===== END Wersja 609 ===== */\n/* ===== Wersja 612: „Przed nami” – strefa czystego transportu ===== */\n"
    "#stepList .slI.z{background:#1f8a4c}\n#stepList .slI.z .ic{width:22px;height:22px;color:#fff}\n/* ===== END Wersja 612 ===== */")
rep('<span id="ver">wersja 611<','<span id="ver">wersja 612<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
