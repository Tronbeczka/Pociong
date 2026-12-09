# Wersja 231: mapa sięga do samej góry ekranu (pod zegar i baterię). Dotąd aplikacja uruchomiona z ikony prosiła o zwykły, nieprzezroczysty pasek stanu
# (apple-mobile-web-app-status-bar-style=default): strona zaczynała się pod nim, a pasek miał jednolity beżowy kolor tła strony – na zdjęciach lotniczych
# i w widoku 3D wyglądało to jak przycięta góra ekranu. Teraz pasek jest przezroczysty (black-translucent), mapa jest pod nim, a pod zegarem lekkie
# przyciemnienie (biały napis paska czytelny także nad jasnym niebem widoku 3D i jasnymi arkuszami). W przeglądarce (Safari barwi pasek kolorem tła strony)
# tło strony ma kolor górnej krawędzi mapy (niebo w 3D, zdjęcia, rysowana mapa).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep('<meta name="apple-mobile-web-app-status-bar-style" content="default">','<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">')
css='''/* ===== Wersja 231: mapa do samej góry ekranu (pod paskiem stanu) ===== */
:root{--sat:env(safe-area-inset-top,0px)}
html body.noBanner #strip{padding-top:calc(env(safe-area-inset-top,0px) + 6px)}   /* bez banera: pasek danych i ikony pod zegarem, nie na nim */
#histbox{top:calc(env(safe-area-inset-top,0px) + 70px)}
#sbScrim{position:fixed;left:0;right:0;top:0;height:calc(env(safe-area-inset-top,0px) * 1.35);z-index:7000;pointer-events:none;display:none;background:linear-gradient(rgba(0,0,0,.5),rgba(0,0,0,.25) 55%,rgba(0,0,0,0))}
body.pwa #sbScrim{display:block}
@media (display-mode:standalone){#sbScrim{display:block}}
/* ===== END Wersja 231 ===== */
'''
rep("#sigt{min-width:0;line-height:1.22;text-wrap:balance}\n</style>","#sigt{min-width:0;line-height:1.22;text-wrap:balance}\n"+css+"</style>")
# przyciemnienie pod paskiem stanu (element na wierzchu, nie łapie dotyku) i klasa pwa (aplikacja z ikony)
a="let pwaEvt=null;"
rep(a,a+"""
{const d=document.createElement('div');d.id='sbScrim';document.body.appendChild(d);try{if(pwaStandalone())document.body.classList.add('pwa')}catch(e){}}   // Wersja 231: przyciemnienie pod zegarem (aplikacja z ikony)
var topTintC='';
function topTint(){   // Wersja 231: tło strony w kolorze górnej krawędzi mapy – Safari barwi nim pasek stanu (w aplikacji z ikony mapa jest pod paskiem)
  let c;
  if(tiltDeg>8&&!document.body.classList.contains('flat')){const t=night?SKYTOP.night:SKYTOP.day;c='rgb('+t[0]+', '+t[1]+', '+t[2]+')'}   // widok 3D: niebo
  else if(ortoShow)c=night?'#20252b':'#5d6456';   // zdjęcia lotnicze (barwa tła pod nimi)
  else{try{c=themePal(PAL[night?'night':'day']).bg}catch(e){c=night?'#10141a':'#e8e4da'}}
  if(c!==topTintC){topTintC=c;document.documentElement.style.backgroundColor=c;document.body.style.backgroundColor=c}
}
setInterval(()=>{try{topTint()}catch(e){}},700);""")
# przenoszone ikony nie mogą trafić pod pasek stanu
rep("const clamp=(e,x,y)=>{const w=e.offsetWidth||44,h=e.offsetHeight||44;return[Math.max(4,Math.min(innerWidth-w-4,x)),Math.max(4,Math.min(innerHeight-h-4,y))]};",
"const clamp=(e,x,y)=>{const w=e.offsetWidth||44,h=e.offsetHeight||44,st=parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--sat'))||0;return[Math.max(4,Math.min(innerWidth-w-4,x)),Math.max(4+st,Math.min(innerHeight-h-4,y))]};   // Wersja 231: nie pod paskiem stanu")
rep('<span id="ver">wersja 230<','<span id="ver">wersja 231<')
open(dst,'w').write(s);print('zapisano',dst)
