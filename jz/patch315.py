# Wersja 315: mikrofon – komunikaty po polsku zamiast kodów przeglądarki („Błąd mikrofonu: no-speech”, „network”, „audio-capture”):
# „Nie słychać polecenia…”, „Rozpoznawanie mowy wymaga internetu.”, „Mikrofon jest niedostępny…”, „Brak zgody na mikrofon…”;
# przerwane słuchanie (drugie dotknięcie) – bez komunikatu; niezrozumiane polecenie – na ekranie także to, co usłyszała aplikacja;
# dłuższa odpowiedź zostaje na ekranie dłużej (dotąd zawsze 4,5 s)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    else reply('Nie rozumiem. Powiedz na przykład „gdzie jestem” albo „pomoc”.');""",
    """    else{const q='Nie rozumiem. Powiedz na przykład „gdzie jestem” albo „pomoc”.';reply(q);show('Nie rozumiem „'+t+'”. Powiedz na przykład „gdzie jestem” albo „pomoc”.')}   // Wersja 315: na ekranie także to, co usłyszała aplikacja""")
rep("""    rec.onerror=e=>{show(e.error==='not-allowed'?'Brak zgody na mikrofon':'Błąd mikrofonu: '+e.error)};""",
    """    rec.onerror=e=>{const c=e&&e.error;if(c==='aborted'){to.style.display='none';return}   // Wersja 315: po polsku zamiast kodów przeglądarki
      show(MIC_ERR[c]||'Nie udało się rozpoznać mowy ('+c+'). Spróbuj jeszcze raz.')};""")
rep("""  let rec=null;
  window.voiceCmd=t=>cmd(t);""","""  let rec=null;
  const MIC_ERR={'no-speech':'Nie słychać polecenia. Dotknij mikrofonu i powiedz je jeszcze raz.','audio-capture':'Mikrofon jest niedostępny – może używa go inna aplikacja.',
    'not-allowed':'Brak zgody na mikrofon. Zezwól na mikrofon w ustawieniach przeglądarki.','service-not-allowed':'Brak zgody na mikrofon. Zezwól na mikrofon w ustawieniach przeglądarki.',
    network:'Rozpoznawanie mowy wymaga internetu.','language-not-supported':'Ta przeglądarka nie rozpoznaje mowy po polsku.'};
  window.voiceCmd=t=>cmd(t);""")
rep("""  const show=t=>{to.textContent=t;to.style.display='block';clearTimeout(show.t);show.t=setTimeout(()=>to.style.display='none',4500)};""",
    """  const show=t=>{to.textContent=t;to.style.display='block';clearTimeout(show.t);show.t=setTimeout(()=>to.style.display='none',Math.min(12000,Math.max(4500,String(t).length*75)))};   // Wersja 315: dłuższa odpowiedź zostaje dłużej (na czas wypowiedzi)""")
rep('<span id="ver">wersja 314<','<span id="ver">wersja 315<')
open(dst,'w').write(s);print('zapisano',dst)
