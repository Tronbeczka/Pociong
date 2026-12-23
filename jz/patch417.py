# Wersja 417: przycisk „Dom” / „Praca” bez zapisanego adresu – podpowiedź w okienku („Adres domu nie jest zapisany – wybierz cel i dotknij
# „Zapisz jako Dom””); dotąd zastępowała opis trasy w planerze
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    b.onclick=()=>{if(!pt){$('rinfo').textContent='Wybierz cel, a potem dotknij „Zapisz jako…”';return}pickDest(pt);""",
"""    b.onclick=()=>{if(!pt){try{note('Adres '+(ic==='home'?'domu':'pracy')+' nie jest zapisany','Wybierz cel i dotknij „Zapisz jako '+txt+'”.')}catch(e){}return}pickDest(pt);""")
rep('<span id="ver">wersja 416<','<span id="ver">wersja 417<')
open(dst,'w').write(s);print('zapisano',dst)
