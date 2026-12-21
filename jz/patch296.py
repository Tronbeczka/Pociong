# Wersja 296: historia przejazdów, statystyki, podsumowanie jazdy („Jesteś u celu”), zgłoszone problemy – arkusz od dołu jak karta przejazdu
# (zaokrąglone górne rogi, cień, przewijanie, „Zamknij” zawsze widoczne). Dotąd okno wisiało 70 px od góry i w czasie trasy zasłaniało baner
# ze wskazówką; w poziomie – panel po prawej, jak karta przejazdu.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 295 ===== */""","""/* ===== END Wersja 295 ===== */
/* ===== Wersja 296: historia, statystyki, podsumowanie jazdy – arkusz od dołu ===== */
#histbox#histbox{position:fixed;left:0;right:0;top:auto;bottom:0;margin:0;z-index:3250;max-height:min(80vh,calc(100% - env(safe-area-inset-top,0px) - 96px));
  border-radius:28px 28px 0 0;padding:4px 18px calc(env(safe-area-inset-bottom,0px) + 14px);box-shadow:0 -2px 8px rgba(16,24,40,.12),0 -18px 44px rgba(16,24,40,.30);
  overflow:auto;overscroll-behavior:contain;animation:sheetUp .3s cubic-bezier(.2,.8,.2,1)}
#histbox#histbox>button:last-child{box-shadow:0 -12px 10px -2px var(--u-surf,#fff),0 14px 0 0 var(--u-surf,#fff)}
@media (orientation:landscape) and (max-height:540px){#histbox#histbox{left:auto;right:0;width:min(560px,62%);border-radius:24px 0 0 0;max-height:94vh;padding-right:max(18px,env(safe-area-inset-right,0px))}}
@media (prefers-reduced-motion:reduce){#histbox#histbox{animation:none}}
/* ===== END Wersja 296 ===== */""")
rep('<span id="ver">wersja 295<','<span id="ver">wersja 296<')
open(dst,'w').write(s);print('zapisano',dst)
