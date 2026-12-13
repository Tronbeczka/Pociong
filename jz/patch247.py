# Wersja 247: wygląd „Semafor” – ostrzeżenia (karta pociągu, alarm). Styl: /tmp/design/v247.css.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
css=open('/tmp/design/v247.css').read()
rep("""/* ===== END Wersja 246 ===== */
</style>""","""/* ===== END Wersja 246 ===== */
"""+css+"""</style>""")
# karta pociągu: źródło czasu przy nazwie, czas dojazdu zaraz po odległości
rep("""      {const q=best.r&&best.r.q,live=lt!=null&&!isNaN(lt),old=q==='old'||q==='stale',pill=document.createElement('i');   // skąd pochodzi czas: na żywo / tylko rozkład / dane stare
       pill.className='tq '+(old?'old':live?'live':'sch');pill.textContent=old?'dane stare':live?'na żywo':'rozkład';m2.append(pill)}
      if(sp!=null)m2.append((sp>3?sp+' km/h':'stoi')+' · ');
      const eb=document.createElement('b');eb.textContent=fmtEta(best.eta);m2.append(eb);""","""      {const q=best.r&&best.r.q,live=lt!=null&&!isNaN(lt),old=q==='old'||q==='stale',pill=document.createElement('i');   // skąd pochodzi czas: na żywo / tylko rozkład / dane stare
       pill.className='tq '+(old?'old':live?'live':'sch');pill.textContent=old?'dane stare':live?'na żywo':'rozkład';$('tname').prepend(pill)}   // Wersja 247: przy nazwie pociągu
      const eb=document.createElement('b');eb.textContent=fmtEta(best.eta).replace(/ /g,'\u00a0');m2.append(eb);   // Wersja 247: czas dojazdu do przejazdu na początku (dotąd na końcu, bywał ucięty); twarde spacje – linia łamie się tylko na „ · ”
      if(sp!=null)m2.append(' · '+(sp>3?sp+'\u00a0km/h':'stoi'));""")
rep('<span id="ver">wersja 246<','<span id="ver">wersja 247<')
open(dst,'w').write(s);print('zapisano',dst)
