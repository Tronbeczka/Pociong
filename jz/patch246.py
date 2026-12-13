# Wersja 246: wygląd „Semafor” – panele (ustawienia, wyszukiwanie, historia, osiągnięcia, planowanie trasy). Styl: /tmp/design/v246.css.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
css=open('/tmp/design/v246.css').read()
rep("""/* ===== END Wersja 245 ===== */
</style>""","""/* ===== END Wersja 245 ===== */
"""+css+"""</style>""")
# ustawienia: listy z opisem w treści („Motyw: klasyczny”) → wiersz „opis … wartość”
rep("""    if(S.classList.contains('open'))SB.scrollTop=0;   // Wersja 173: przy zamkniętych ustawieniach (start aplikacji) przewijanie wymuszało przeliczenie układu całej strony
  };
  setCat('');
}""","""    if(S.classList.contains('open'))SB.scrollTop=0;   // Wersja 173: przy zamkniętych ustawieniach (start aplikacji) przewijanie wymuszało przeliczenie układu całej strony
  };
  // Wersja 246: jednolite wiersze – lista wyboru, której opcje zaczynały się opisem („Motyw: klasyczny”, „Sygnał: gong”), dostaje wiersz z opisem po lewej
  // i samą wartością po prawej („Motyw … Klasyczny”). Opcje odbudowywane przez aplikację (np. lista głosów) – opis znowu zdejmowany (obserwator).
  {const LBL={vsel:'Głos lektora',vbose:'Długość komunikatów',sndmode:'Komunikaty'};
   const strip=x=>{for(const o of x.options){const t=o.text,n=t.replace(/^[^:]{2,40}:\\s+/,''),v=n.charAt(0).toUpperCase()+n.slice(1);if(v!==t)o.text=v}};
   for(const x of SB.querySelectorAll('.sc>select')){const o=x.options[0],m=o&&o.text.match(/^([^:]{2,40}):\\s+/);if(!m)continue;
     const lb=document.createElement('label'),sp=document.createElement('span');lb.className='selRow';sp.textContent=LBL[x.id]||m[1];x.before(lb);lb.append(sp,x);strip(x);
     try{new MutationObserver(()=>strip(x)).observe(x,{childList:true})}catch(e){}}}
  setCat('');
}""")
rep("""  $('mapmode').textContent=on?'Mapa: wektorowa':'Mapa: kafelki';""","""  $('mapmode').innerHTML='Mapa<span class="val">'+(on?'Wektorowa':'Kafelki')+'</span>';   // Wersja 246: wartość po prawej, jak w pozostałych wierszach""")
rep("""  <button id="mapmode" class="sec">Mapa: 2D</button>""","""  <button id="mapmode" class="sec">Mapa<span class="val">Wektorowa</span></button>""")
# osiągnięcia: wyzwania dnia jako lista z paskiem postępu
rep("""  let h='<b>🎯 Wyzwania dnia</b> <small>(za każde +40 pkt)</small>';
  for(const i of C.ids){const q=CH_POOL[i],ok=C.done.includes(i),v=Math.min(q.v,q.f());
    h+='<div>'+(ok?'✅':'⬜')+' '+q.t+' <small>'+(ok?'zaliczone':(Number.isInteger(q.v)&&q.v<10?Math.floor(v):pl1(v))+' / '+q.v+(q.u||''))+'</small></div>'}
  h+='<details style="margin-top:8px"><summary><b>📅 Podsumowanie tygodnia</b></summary><div>Ostatnie 7 dni:""",
"""  // Wersja 246: lista z kółkiem zaliczenia i paskiem postępu (dotąd znaki ⬜ / ✅ w tekście)
  let h='<div class="chHd"><b>Wyzwania dnia</b><small>+40 pkt za każde</small></div>';
  for(const i of C.ids){const q=CH_POOL[i],ok=C.done.includes(i),v=Math.min(q.v,q.f()),pr=ok?1:Math.max(0,Math.min(1,q.v>0?v/q.v:0));
    h+='<div class="chIt'+(ok?' ok':'')+'"><i aria-hidden="true"></i><span><b>'+q.t+'</b><em style="--p:'+pr.toFixed(3)+'"></em></span><small>'+(ok?'zaliczone':(Number.isInteger(q.v)&&q.v<10?Math.floor(v):pl1(v))+' / '+q.v+(q.u||''))+'</small></div>'}
  h+='<details class="chWk"><summary>Podsumowanie tygodnia</summary><div>Ostatnie 7 dni:""")
# planowanie trasy: wybór auta pod polami trasy i opcjami (najpierw cel)
rep("""function vpH(){const d=document.documentElement;return (d&&d.clientHeight)||window.innerHeight||0}
""","""function vpH(){const d=document.documentElement;return (d&&d.clientHeight)||window.innerHeight||0}
// Wersja 246: w planowaniu trasy najpierw cel i podsumowanie trasy – „Samochód na mapie” (wygląd auta) na końcu, nad przyciskiem „Jedź”
{const pc=$('pickcars'),lb=pc&&pc.previousElementSibling,rt=$('rt');if(pc&&lb&&lb.classList.contains('lbl')&&rt){rt.append(lb,pc);lb.classList.add('carLbl')}}
""")
rep('<span id="ver">wersja 245<','<span id="ver">wersja 246<')
open(dst,'w').write(s);print('zapisano',dst)
