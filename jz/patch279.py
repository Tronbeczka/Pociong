# Wersja 279: zjechanie z trasy bez internetu. Dotąd aplikacja co 8 s próbowała wyznaczyć nową trasę i co 20 s mówiła „Szukam nowej trasy” – bez skutku
# i bez wyjaśnienia (dopiero po 3 nieudanych próbach krótki komunikat). Teraz bez sieci: raz „Brak internetu. Nową trasę wyznaczę, gdy wróci połączenie.”,
# bez powtarzania „Szukam nowej trasy”, na banerze „Brak internetu – nowa trasa po odzyskaniu połączenia”; gdy internet wraca – nowa trasa od razu.
# Z siecią, ale bez odpowiedzi serwera tras: „Szukam nowej trasy” tylko przy pierwszej próbie (po trzech – komunikat jak dotąd).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  if((route.offN>=4||(route.offN>=2&&r.off>150)||wrong)&&endPt&&!rerouting&&Date.now()-route.lastRr>8000){
    route.lastRr=Date.now();rerouting=true;const old=route;""","""  if((route.offN>=4||(route.offN>=2&&r.off>150)||wrong)&&endPt&&!rerouting&&Date.now()-route.lastRr>8000&&netOff()){   // Wersja 279: bez internetu – raz, bez prób
    route.lastRr=Date.now();
    if(!route.nnSaid){route.nnSaid=1;say('nonet'+route.sid,'Brak internetu. Nową trasę wyznaczę, gdy wróci połączenie.',[60],'Brak internetu')}
  }else if((route.offN>=4||(route.offN>=2&&r.off>150)||wrong)&&endPt&&!rerouting&&Date.now()-route.lastRr>8000){
    route.lastRr=Date.now();rerouting=true;const old=route;""")
rep("""  if(route.off>150&&route.offN>=2){lnRender(null);nav={txt:'Poza trasą',icon:navIcon('round'),dist:fmtD(route.off),d:route.off,i:-1,then:'Wróć na wyznaczoną trasę albo poczekaj na nową'};return}""",
    """  if(route.off>150&&route.offN>=2){lnRender(null);nav={txt:'Poza trasą',icon:navIcon('round'),dist:fmtD(route.off),d:route.off,i:-1,then:netOff()?'Brak internetu – nowa trasa po odzyskaniu połączenia':'Wróć na wyznaczoną trasę albo poczekaj na nową'};return}   // Wersja 279: bez sieci – dlaczego nowej trasy nie ma""")
rep("""window.addEventListener('online',()=>{if(route)route.fsRetry=0});   // internet wrócił – korki od razu""",
    """window.addEventListener('online',()=>{if(route){route.fsRetry=0;route.lastRr=0;route.nnSaid=0}});   // internet wrócił – korki od razu; poza trasą – nowa trasa od razu (wersja 279)""")
rep("""    route.lastRr=Date.now();rerouting=true;const old=route;
    say('reroute','Szukam nowej trasy',[80]);navUpdate();""","""    route.lastRr=Date.now();rerouting=true;const old=route;
    if(!old.rrFail)say('reroute','Szukam nowej trasy',[80]);navUpdate();   // Wersja 279: kolejne próby po nieudanej – bez powtarzania (po 3 – komunikat)""")
rep('<span id="ver">wersja 278<','<span id="ver">wersja 279<')
open(dst,'w').write(s);print('zapisano',dst)
