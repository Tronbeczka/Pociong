# Wersja 584: napis o GPS rozróżnia brak sygnału od słabego sygnału – gdy telefon podaje odczyty, ale zbyt niedokładne (odrzucane, żeby auto nie
# przeskakiwało po mapie – np. ±200 m między wysokimi budynkami), napis brzmi „słaby sygnał GPS – pozycja szacowana”, a po zakończeniu szacowania
# „słaby sygnał GPS (±200 m)”, z osobnym wyjaśnieniem po dotknięciu (także w trybie HUD i w komunikacie na początku szacowania pozycji). Dotąd w obu
# przypadkach – „brak sygnału GPS”.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("var gpsAt=0,gpsVisAt=Date.now(),gpsErrCb=null;",
    "var gpsAt=0,gpsVisAt=Date.now(),gpsErrCb=null,gpsRaw=null;")
rep("  const c=g.coords, t=g.timestamp;\n  const acc=c.accuracy||0;\n",
    "  const c=g.coords, t=g.timestamp;\n  const acc=c.accuracy||0;\n"
    "  if(acc>60)gpsRaw={t:Date.now(),acc};   /* Wersja 584: ostatni niedokładny odczyt z telefonu (odrzucany niżej) – czas i dokładność */\n")
rep("  return drOn?'brak sygnału GPS – pozycja szacowana':'brak sygnału GPS od '+(s<90?Math.round(s)+' s':Math.round(s/60)+' min');\n",
    "  if(gpsRaw&&gpsRaw.t>gpsAt&&now-gpsRaw.t<5000)return 'słaby sygnał GPS'+(drOn?' – pozycja szacowana':' (±'+Math.round(gpsRaw.acc)+' m)');   /* Wersja 584: odczyty przychodzą, ale są odrzucane */\n"
    "  return drOn?'brak sygnału GPS – pozycja szacowana':'brak sygnału GPS od '+(s<90?Math.round(s)+' s':Math.round(s/60)+' min');\n")
rep("  if(/sygnału GPS/.test(tx))L.push(",
    "  if(/słaby sygnał GPS/.test(tx))L.push('Telefon podaje pozycję, ale bardzo niedokładną – na przykład między wysokimi budynkami albo pod wiaduktem. Aplikacja na razie jej nie używa, żeby auto nie przeskakiwało po mapie, i szacuje pozycję na trasie z ostatniej prędkości. W tym czasie ostrzeżenia mogą się spóźniać.');   /* Wersja 584 */\n"
    "  if(/sygnału GPS/.test(tx))L.push(")
rep("  if(document.body.classList.contains('gpslost')!==!!gl)document.body.classList.toggle('gpslost',!!gl);   /* Wersja 580: auto szare przy utracie sygnału */",
    "  if(document.body.classList.contains('gpslost')!==!!gl)document.body.classList.toggle('gpslost',!!gl);   /* Wersja 580: auto szare przy utracie sygnału */\n"
    "  window.gpsWeak=/^słaby/.test(gl);   /* Wersja 584: słaby sygnał (dla HUD) */")
rep("    $('hudTrip').textContent=(gl?'brak sygnału GPS'+(tr?' · ':''):'')+",
    "    $('hudTrip').textContent=(gl?(window.gpsWeak?'słaby sygnał GPS':'brak sygnału GPS')+(tr?' · ':''):'')+")
rep("    if(!ask){drOn=true;try{evToast('📡 Brak sygnału GPS','Szacuję pozycję – ostrzeżenia mniej dokładne.',null,5000)}catch(e){}}}",
    "    if(!ask){drOn=true;const wk=gpsRaw&&gpsRaw.t>gpsAt&&Date.now()-gpsRaw.t<5000;try{evToast(wk?'📡 Słaby sygnał GPS':'📡 Brak sygnału GPS','Szacuję pozycję – ostrzeżenia mniej dokładne.',null,5000)}catch(e){}}}   /* Wersja 584: także w komunikacie na początku szacowania */")
rep('<span id="ver">wersja 583<','<span id="ver">wersja 584<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
