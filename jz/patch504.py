# Wersja 504: „Więcej opcji” – przyciski ✕ przy „Godzina wyjazdu” i „Przyjazd na godzinę” (widoczne, gdy pole ma godzinę): jednym dotknięciem
# wyjazd znów „teraz” albo przyjazd bez godziny, trasa od nowa (dotąd tylko przez okno wyboru daty – nie w każdym telefonie da się je wyczyścić)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep('<input id="dep" type="datetime-local" title="Wyjazd o (puste = teraz)" aria-label="Godzina wyjazdu (puste – teraz)"></div>',
    '<input id="dep" type="datetime-local" title="Wyjazd o (puste = teraz)" aria-label="Godzina wyjazdu (puste – teraz)"><button id="depX" class="sec tx" type="button" aria-label="Usuń godzinę wyjazdu" data-ic="x" style="display:none"></button></div>')
rep('<input id="arrBy" type="datetime-local" title="Przyjazd o – godzina wyjazdu policzy się sama" aria-label="Przyjazd na godzinę"></div>',
    '<input id="arrBy" type="datetime-local" title="Przyjazd o – godzina wyjazdu policzy się sama" aria-label="Przyjazd na godzinę"><button id="arrX" class="sec tx" type="button" aria-label="Usuń godzinę przyjazdu" data-ic="x" style="display:none"></button></div>')
rep("function moreSum(){   /* Wersja 431: „Więcej opcji” – włączone opcje widać bez rozwijania (godzina wyjazdu, unikanie dróg); bez opcji – opis */\n",
    "function moreSum(){   /* Wersja 431: „Więcej opcji” – włączone opcje widać bez rozwijania (godzina wyjazdu, unikanie dróg); bez opcji – opis */\n  try{$('depX').style.display=$('dep').value?'':'none';$('arrX').style.display=$('arrBy').value?'':'none'}catch(e){}   // Wersja 504: ✕ tylko przy wpisanej godzinie\n")
rep("$('dep').addEventListener('input',()=>{try{moreSum()}catch(e){}});$('dep').addEventListener('change',()=>{try{moreSum()}catch(e){}});   // Wersja 431\n",
    """$('dep').addEventListener('input',()=>{try{moreSum()}catch(e){}});$('dep').addEventListener('change',()=>{try{moreSum()}catch(e){}});   // Wersja 431
[['depX','dep'],['arrX','arrBy']].forEach(([b,f])=>{$(b).onclick=()=>{const e=$(f);e.value='';e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));   /* Wersja 504: ✕ – bez godziny, trasa od nowa */
  try{$('more').querySelector('summary').focus({preventScroll:true})}catch(x){}}});   // przycisk znika – fokus na „Więcej opcji” (nie na polu: w niektórych telefonach otwierałoby wybór daty)
""")
rep("/* ===== END Wersja 472 ===== */\n","""/* ===== END Wersja 472 ===== */
/* ===== Wersja 504 ===== */
:is(body,body.night) #pick #more .fld button.tx{flex:none;width:40px;height:40px;min-width:40px;padding:0;margin:0 0 0 6px;display:grid;place-items:center;border-radius:50%;background:transparent;color:var(--u-ink2);box-shadow:none}
:is(body,body.night) #pick #more .fld button.tx:active{background:var(--u-hair)}
#pick #more .fld .tx svg,#pick #more .fld .tx .ic{width:18px;height:18px}
/* ===== END Wersja 504 ===== */
""")
rep('<span id="ver">wersja 503<','<span id="ver">wersja 504<')
open(dst,'w').write(s);print('zapisano',dst)
