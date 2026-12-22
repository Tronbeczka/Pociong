# Wersja 356: odpowiedź głosem na pytanie w okienku z przyciskami – jak w Waze: „Czy nadal tu jest?” → „tak” / „nadal jest” albo „nie” /
# „już nie ma”; „Zapisać miejsce parkowania?” → „zapisz” / „tak” / „nie”; „Parking przy celu” → „tak” / „prowadź do parkingu”; propozycja po
# drodze → „dodaj przystanek” / „więcej” / „nie”. Wystarczy powiedzieć napis z przycisku albo „tak” (pierwszy przycisk) i „nie” (przycisk „Nie”
# lub „Już nie ma”, a gdy go nie ma – okienko znika). Dotąd w czasie jazdy trzeba było dotknąć przycisku
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    let m;
    if((m=t.match(/^(?:(?:jedź|jedz|prowadź""","""    let m;
    {const tb=$('evB'),tv=tb&&tb.children.length&&getComputedStyle($('evToast')).display!=='none'?[...tb.children]:null;   // Wersja 356: odpowiedź na pytanie w okienku
     if(tv){const lab=x=>x.textContent.toLowerCase().replace(/[.,!?…]/g,'').replace(/\\s+/g,' ').trim(),no=tv.find(x=>/^(nie|już nie ma)$/.test(lab(x)));
       let b=tv.find(x=>lab(x)===t)||null;
       if(!b&&/^(tak|tak tak|tak proszę|tak prosze|dobrze|ok|okej|zgoda|jasne|potwierdzam|nadal|nadal jest|wciąż jest|wciaz jest|dalej jest|jest|stoi)$/.test(t))b=tv.find(x=>x!==no)||null;
       if(!b&&/^(nie|nie nie|nie dziękuję|nie dziekuje|nie trzeba|nie ma|już nie ma|juz nie ma|nie ma już|nie ma juz|zniknął|zniknal|zniknęło|zniknelo|zniknęła|zniknela)$/.test(t)){
         if(no)b=no;else{$('evToast').style.display='none';reply('Dobrze.');return}}
       if(b){const l=lab(b);b.click();reply(/^(nadal jest|już nie ma)$/.test(l)?'Dziękuję.':'Dobrze.');return}}}
    if((m=t.match(/^(?:(?:jedź|jedz|prowadź""")
rep('''  mic.onclick=()=>{
    if(rec){try{rec.stop()}catch(e){}return}''','''  mic.onclick=()=>{
    if(rec){try{rec.stop()}catch(e){}return}
    {const et=$('evToast');if(et&&getComputedStyle(et).display!=='none'&&$('evB').children.length){clearTimeout(evToast.t);evToast.t=setTimeout(()=>{et.style.display='none'},12000);   // Wersja 356: pytanie w okienku czeka na odpowiedź głosem
      const tm=$('evTm');if(tm){tm.style.animation='none';void tm.offsetWidth;tm.style.animation='';tm.style.setProperty('--evms','12000ms')}}}''')
rep('<span id="ver">wersja 355<','<span id="ver">wersja 356<')
open(dst,'w').write(s);print('zapisano',dst)
