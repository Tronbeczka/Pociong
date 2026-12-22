# Wersja 399: po wyborze podpowiedzi (dotknięciem, Enterem, także własnego miejsca, które pojawia się od razu) lista nie wraca po chwili –
# czekające jeszcze wyszukiwanie z internetu jest anulowane (dotąd szybki wybór, przed nadejściem wyników, kończył się ponownym pokazaniem
# listy pod wybranym już adresem); w wyszukiwarce miejsc zamknięcie okna też anuluje czekające wyszukiwanie
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    d.onclick=()=>{F[k].el.value=it.label;F[k].pt={lat:it.lat,lon:it.lon,label:it.label};box.innerHTML='';""",
"""    d.onclick=()=>{clearTimeout(sugTimer);sugTok++;F[k].el.value=it.label;F[k].pt={lat:it.lat,lon:it.lon,label:it.label};box.innerHTML='';""")
rep("""  const close=()=>{box.style.display='none';sg.innerHTML='';inp.blur()};""","""  const close=()=>{clearTimeout(tm);tok++;box.style.display='none';sg.innerHTML='';inp.blur()};   // Wersja 399: bez spóźnionych wyników""")
rep('<span id="ver">wersja 398<','<span id="ver">wersja 399<')
open(dst,'w').write(s);print('zapisano',dst)
