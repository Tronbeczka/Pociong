# Wersja 271: skróty ikony aplikacji – przytrzymanie ikony „Przejazd” na ekranie głównym Androida: Do domu, Do pracy, Szukaj, Zaparkowane auto
# (jak w Mapach Google i Waze). Adresy ./?go=dom|praca|szukaj|auto – wpisy „shortcuts” w manifest.webmanifest (patch271m.py), ikony: icons271.py.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const celLink=/^#cel=/.test(location.hash)||/[?&](text|url|title)=/.test(location.search);   // aplikacja otwarta z linku „wyślij cel” albo z „Udostępnij” (wersja 270)""",
    """const celLink=/^#cel=/.test(location.hash)||/[?&](text|url|title|go)=/.test(location.search);   // aplikacja otwarta z linku „wyślij cel”, z „Udostępnij” (wersja 270) albo ze skrótu ikony (wersja 271)""")
rep("""// --- wznowienie trasy po odświeżeniu strony ---""","""// --- Wersja 271: skróty ikony aplikacji (przytrzymaj ikonę na ekranie głównym) ---
(function(){
  const g=new URLSearchParams(location.search).get('go');if(!g)return;
  try{history.replaceState(null,'',location.pathname+location.hash)}catch(e){}
  setTimeout(()=>{
    if(g==='dom'||g==='praca'){
      const home=g==='dom',pl=home?places.home:places.work,nm=home?'domu':'pracy';
      if(!pl){showPlanner();$('rinfo').textContent='Adres '+nm+' nie jest zapisany: wybierz cel, a potem dotknij „Zapisz jako '+(home?'Dom':'Praca')+'”.';return}
      pickDest({label:pl.label,lat:pl.lat,lon:pl.lon});F.from.el.value='';F.from.pt=null;startGps(true);showPlanner();planRoute();return;
    }
    if(g==='szukaj'){$('srchfab').onclick();return}
    if(g==='auto'){
      const P=LSget('park',null);
      if(!P){evToast('🅿️ Brak zapisanego parkowania','Po dojechaniu do celu aplikacja pyta, czy zapisać miejsce parkowania. Można też powiedzieć „zapamiętaj parking”.',null,10000);return}
      enterBrowse({title:'Zaparkowane auto',sub:'',label:'Zaparkowane auto',lat:P.lat,lon:P.lon});
    }
  },1200);
})();

// --- wznowienie trasy po odświeżeniu strony ---""")
rep('<span id="ver">wersja 270<','<span id="ver">wersja 271<')
open(dst,'w').write(s);print('zapisano',dst)
