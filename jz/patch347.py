# Wersja 347: ekran „Zanim ruszysz” – gdy wszystkie punkty się nie mieszczą (telefon w poziomie, mały ekran), pod listą „Przewiń, aby przeczytać
# wszystkie punkty” i zanikanie u dołu listy, aż do jej końca; w poziomie punkty w dwóch kolumnach (więcej widać od razu). Dotąd przy 640×360 widać
# było tylko 2 z 6 punktów, bez znaku, że jest ich więcej (m.in. „Trzymaj ekran włączony”, „Nie obsługuj telefonu w czasie jazdy”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 346 ===== */""","""/* ===== END Wersja 346 ===== */
/* ===== Wersja 347: „Zanim ruszysz” – podpowiedź przewijania, dwie kolumny w poziomie ===== */
#intro .imore{display:none;flex:none;margin:6px 0 0;font-size:.85rem;font-weight:600;color:var(--u-ink2,#586372);text-align:center}
#intro .card.more .imore{display:block}
#intro .card.more>ul{-webkit-mask-image:linear-gradient(to bottom,#000 calc(100% - 34px),transparent);mask-image:linear-gradient(to bottom,#000 calc(100% - 34px),transparent)}
@media (orientation:landscape) and (max-height:500px){
  #intro .card{max-width:min(94vw,820px)}
  #intro .card>ul{display:grid;grid-template-columns:1fr 1fr;column-gap:22px;align-content:start}
  #intro li{border-top:0;padding:8px 0}
}
/* ===== END Wersja 347 ===== */""")
rep("""</ul><button id="introOk\"""","""</ul><div class="imore" aria-hidden="true">Przewiń, aby przeczytać wszystkie punkty ↓</div><button id="introOk\"""")
rep("""  if(!seen)el.style.display='flex';""","""  {const C=el.querySelector('.card'),U=C&&C.querySelector('ul');   // Wersja 347: podpowiedź przewijania, gdy lista się nie mieści
    const f=()=>{if(!C||!U||getComputedStyle(el).display==='none')return;C.classList.toggle('more',U.scrollTop+U.clientHeight<U.scrollHeight-6)};
    if(U){U.addEventListener('scroll',f,{passive:true});addEventListener('resize',()=>setTimeout(f,80))}
    window.introMore=()=>{setTimeout(f,60);setTimeout(f,500)}}
  $('about').addEventListener('click',()=>window.introMore());
  if(!seen){el.style.display='flex';window.introMore()}""")
rep('<span id="ver">wersja 346<','<span id="ver">wersja 347<')
open(dst,'w').write(s);print('zapisano',dst)
