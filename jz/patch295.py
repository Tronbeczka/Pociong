# Wersja 295: polecenia głosowe – „pomoc” / „co mogę powiedzieć” pokazuje i krótko czyta przykłady; po niezrozumianym poleceniu podpowiedź
# („Nie rozumiem. Powiedz na przykład „gdzie jestem” albo „pomoc”.”); w ustawieniach („Głos i dźwięk”) „Polecenia głosowe – przykłady”
# (tylko gdy przeglądarka rozpoznaje mowę); „zaparkowałam” rozpoznawane tak samo jak „zaparkowałem”.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  <button id="vtest" class="sec" type="button">Sprawdź głos</button>""","""  <button id="vtest" class="sec" type="button">Sprawdź głos</button>
  <button id="vhelp" class="sec" type="button" style="display:none">Polecenia głosowe – przykłady</button>""")
rep("""// ---- Polecenia głosowe (Chrome/Android; wymaga zgody na mikrofon) ----
(function(){""","""// ---- Wersja 295: przykłady poleceń głosowych ----
const VHELP=[['Jedź do domu','Jedź do pracy','Nawiguj do Sky Tower'],['Co przed nami?','Powtórz','Ile do celu?'],['Gdzie jestem?','Kiedy najbliższy pociąg?','Najbliższy przejazd'],
  ['Zgłoś korek','Zgłoś wypadek','Zgłoś awarię przejazdu'],['Zapamiętaj parking','Znajdź auto'],['Wycisz','Wycisz nawigację','Włącz głos'],['Tryb nocny','Przybliż','Zakończ trasę']];
function voiceHelp(){
  const items=VHELP.map(g=>g.map(x=>'„'+x+'”').join(', '));
  const pr=dlg({ic:'mic',title:'Polecenia głosowe',text:items.join('\\n'),left:true,ok:'OK',no:false});
  const P=$('dlgP');if(P){P.textContent='';P.style.whiteSpace='normal';const hd=document.createElement('span');hd.className='vhh';hd.textContent='Dotknij mikrofonu i powiedz na przykład:';P.append(hd);
    for(const x of items){const sp=document.createElement('span');sp.className='nw';sp.textContent=x;P.append(sp)}}
  return pr;
}
// ---- Polecenia głosowe (Chrome/Android; wymaga zgody na mikrofon) ----
(function(){""")
rep("""  const SR=window.SpeechRecognition||window.webkitSpeechRecognition;if(!SR)return;
  const mic=$('mic'),to=$('micTo');mic.style.display='block';""","""  const SR=window.SpeechRecognition||window.webkitSpeechRecognition;if(!SR)return;
  const mic=$('mic'),to=$('micTo');mic.style.display='block';
  {const h=$('vhelp');if(h){h.style.display='';h.onclick=()=>voiceHelp()}}   // Wersja 295: przykłady w ustawieniach""")
rep("""    }else if(/(zapamiętaj parking|zapamietaj parking|zaparkowałem|zaparkowalem)/.test(t)){""","""    }else if(/(zapamiętaj parking|zapamietaj parking|zaparkowałem|zaparkowalem|zaparkowałam|zaparkowalam)/.test(t)){""")
rep("""    else reply('Nie rozumiem polecenia');""","""    else if(/(pomoc|co mogę powiedzieć|co moge powiedziec|jakie (są |sa )?polecenia|lista poleceń|lista polecen|co potrafisz|co umiesz)/.test(t)){voiceHelp();reply('Na przykład: jedź do domu, co przed nami, gdzie jestem albo zgłoś korek. Pełna lista jest na ekranie.')}   // Wersja 295
    else reply('Nie rozumiem. Powiedz na przykład „gdzie jestem” albo „pomoc”.');""")
rep("""/* ===== END Wersja 293 ===== */""","""/* ===== END Wersja 293 ===== */
/* ===== Wersja 295: przykłady poleceń głosowych ===== */
#dlg p .vhh{display:block;margin:0 0 10px;text-align:left;color:var(--u-ink2,#586372)}
/* ===== END Wersja 295 ===== */""")
rep("  mv('snd',['sndmode','vsel','vtest','vmode',","  mv('snd',['sndmode','vsel','vtest','vhelp','vmode',")   # przycisk przykładów obok „Sprawdź głos”
rep('<span id="ver">wersja 294<','<span id="ver">wersja 295<')
open(dst,'w').write(s);print('zapisano',dst)
