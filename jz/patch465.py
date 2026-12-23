# Wersja 465: „Przed nami” – przy przejeździe, który według statystyk z tego telefonu bywa zamknięty o tej porze (jak na liście przejazdów
# w planerze), dopisek „bywa zamknięty o tej porze” po rodzaju zabezpieczenia i godzinie
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""      const W=document.createElement('small');W.className='slW';T.append(W);xr={c,S:sm,W,kt:sm.textContent};slXUpd(xr,it.al);   // Wersja 266: godzina i możliwy pociąg""",
"""      const W=document.createElement('small');W.className='slW';T.append(W);xr={c,S:sm,W,kt:sm.textContent,of:((cstat[c.id]||{})[hourKey()]||0)>=2};slXUpd(xr,it.al);   // Wersja 266: godzina i możliwy pociąg; 465: bywa zamknięty o tej porze""")
rep("""function slXUpd(x,xal){const f=slXInfo(x.c,xal);x.S.textContent=x.kt+(f.eta?' · '+f.eta:'');""","""function slXUpd(x,xal){const f=slXInfo(x.c,xal);x.S.textContent=x.kt+(f.eta?' · '+f.eta:'')+(x.of?' · bywa zamknięty o tej porze':'');""")
rep('<span id="ver">wersja 464<','<span id="ver">wersja 465<')
open(dst,'w').write(s);print('zapisano',dst)
