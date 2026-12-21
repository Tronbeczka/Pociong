# Wersja 344: alarm „Nadjeżdża pociąg” zawsze widoczny
# - w poziomie (telefon obrócony, wysokość do 500 px) cały mieści się na ekranie: mniejsze sekundy, lampy i odstępy, krzyż przejazdu z boku;
#   dotąd przy 640×360 przycisk „Widzę” był ucięty u dołu, a krzyż u góry
# - nad otwartym okienkiem (np. „Co nowego” po aktualizacji albo „Polecenia głosowe”) – dotąd okienko go przykrywało
# - ekran ładowania znika od razu, gdy pojawi się alarm (dotąd mógł go zasłaniać do 7 s po uruchomieniu aplikacji)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 340 ===== */""","""/* ===== END Wersja 340 ===== */
/* ===== Wersja 344: alarm na niskim ekranie (telefon w poziomie) ===== */
@media (max-height:500px){
  #alarm{padding:calc(env(safe-area-inset-top,0px) + 22px) 22px calc(env(safe-area-inset-bottom,0px) + 22px)}
  #alarm .alx{position:absolute;left:max(4vw,calc(env(safe-area-inset-left,0px) + 12px));top:50%;transform:translateY(-50%);width:min(20vw,130px);margin:0}
  #alarm .lamps{margin:0 0 6px;padding:7px 14px;gap:14px}
  #alarm .lamps i{width:24px;height:24px}
  #alarm .al1{font-size:1.2rem}
  #alarm .al2{font-size:min(5.2rem,24vh);margin:2px 0}
  #alarm .al3{font-size:1.05rem}
  #alarm button{margin-top:10px;padding:11px 24px;min-width:170px;font-size:1.1rem}
}
#alarm{z-index:4700}   /* nad okienkami (#dlg 4600) */
/* ===== END Wersja 344 ===== */""")
rep("""  const el=$('alarm');if(el.style.display!=='flex'){el.style.display='flex';$('evToast').style.display='none';""",
    """  const el=$('alarm');if(el.style.display!=='flex'){el.style.display='flex';$('evToast').style.display='none';/* Wersja 344: ekran ładowania nie zasłania alarmu */try{const sp=$('splash');if(sp)sp.classList.add('out')}catch(e){}""")
rep('<span id="ver">wersja 343<','<span id="ver">wersja 344<')
open(dst,'w').write(s);print('zapisano',dst)
