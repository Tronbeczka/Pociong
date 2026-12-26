# Wersja 580: przy utracie sygnału GPS w czasie jazdy (napis „brak sygnału GPS…” u góry) auto na mapie jest szare i lekko przezroczyste – jak przed
# pierwszym odczytem po uruchomieniu – żeby od razu było widać, że jego pozycja jest szacowana albo nieaktualna. Po pierwszym odczycie wraca kolor.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  let gl='';try{gl=gpsLostTxt()}catch(e){}   /* Wersja 575 */",
    "  let gl='';try{gl=gpsLostTxt()}catch(e){}   /* Wersja 575 */\n"
    "  if(document.body.classList.contains('gpslost')!==!!gl)document.body.classList.toggle('gpslost',!!gl);   /* Wersja 580: auto szare przy utracie sygnału */")
rep("/* ===== END Wersja 576 ===== */\n",
    "/* ===== END Wersja 576 ===== */\n"
    "/* ===== Wersja 580: auto szare (lekko przezroczyste) przy utracie sygnału GPS – wyraźne także na niebieskiej linii trasy ===== */\n"
    "body.gpslost #carIcon{opacity:.8;filter:grayscale(1) drop-shadow(0 2px 2.5px rgba(0,0,0,.45))!important}\n"
    "body.gpslost #carTopW{opacity:.8;filter:grayscale(1)}\n"
    "/* ===== END Wersja 580 ===== */\n")
rep('<span id="ver">wersja 579<','<span id="ver">wersja 580<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
