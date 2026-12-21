# Wersja 301: polecenia głosowe „stacja paliw po drodze”, „gdzie zatankować”, „ładowarka”, „MOP”: najbliższe miejsce na trasie przed autem
# (albo bez trasy – w pobliżu) na ekranie z przyciskiem „Dodaj przystanek” / „Prowadź” i krótko głosem; „Więcej” otwiera listę „Po drodze”.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""['📅','cal','info'],['🪫','bat','warn']];""","""['📅','cal','info'],['🪫','bat','warn'],['⛽','fuel','info'],['🔌','bolt','info'],['🛣','mop','info']];""")
rep("""$('srchfab').addEventListener('click',()=>{try{pdRender()}catch(e){}});""","""// ---- Wersja 301: „stacja paliw po drodze” głosem – najbliższe miejsce na trasie (bez trasy: w pobliżu) z przyciskiem ----
const PD_VO={fuel:['⛽ Stacja paliw','Najbliższa stacja paliw','stacji paliw'],charge:['🔌 Ładowarka','Najbliższa ładowarka','ładowarek'],mop:['🛣 MOP','Najbliższy MOP','MOP-ów']};
function pdMore(k){$('srchfab').click();setTimeout(()=>{const b=[...$('srchAlong').querySelectorAll('.ch button')].find(x=>x.dataset.k===k);if(b)b.click()},60)}
async function pdVoice(k){   // tekst odpowiedzi głosowej; na ekranie – podpowiedź z przyciskiem
  const V=PD_VO[k],one=PD_CAT.find(c=>c[0]===k)[3];
  if(route&&!window.preview&&!window.browse){
    const L=pdList(k);if(!L.length)return 'Na trasie przed nami nie ma '+V[2]+'.';
    const it=L[0],nm=it.o.name||one;
    evToast(V[0]+' po drodze',nm+' · za '+fmtD(it.d)+(it.off>=60?' · '+Math.round(it.off/10)*10+' m od trasy':''),[['Dodaj przystanek',()=>pdAddStop(it.o,nm)],['Więcej',()=>pdMore(k)]],15000);
    return V[1]+' na trasie: '+nm+', za '+sayDist(it.d)+'.';
  }
  const p=last;if(!p)return 'Nie mam jeszcze pozycji GPS.';
  if(k==='mop')return 'Najbliższy MOP podpowiem po wyznaczeniu trasy.';
  if(!(nbC&&Date.now()-nbC.at<600000&&dist(nbC.lat,nbC.lon,p.lat,p.lon)<700)){try{await nbLoad(p)}catch(e){return 'Nie udało się pobrać miejsc w pobliżu. Sprawdź połączenie z internetem.'}}
  const L=(nbC?nbC.L:[]).filter(o=>o.kind===k).map(o=>({o,d:dist(p.lat,p.lon,o.lat,o.lon)})).sort((a,b)=>a.d-b.d);
  if(!L.length)return 'W pobliżu nie ma '+V[2]+' na mapie.';
  const it=L[0],nm=it.o.name||one;
  evToast(V[0]+' w pobliżu',nm+' · '+fmtD(it.d)+' stąd',[['Prowadź',()=>nbGo(it.o,nm)],['Więcej',()=>pdMore(k)]],15000);
  return V[1]+': '+nm+', '+sayDist(it.d)+' stąd.';
}
$('srchfab').addEventListener('click',()=>{try{pdRender()}catch(e){}});""")
rep("""    }else if(/(powtórz|powtorz|jeszcze raz)/.test(t)){reply(navRepeatTxt()||'Nie ma wyznaczonej trasy')   // Wersja 269""",
    """    }else if(/(stacj\\w* (paliw|benzyn)|zatankowa|tankowa|benzyn|paliw|ładowar|ladowar|naładowa|naladowa|\\bmop\\b|mopy|mopie|miejsc\\w* obsługi|miejsc\\w* obslugi)/.test(t)&&!/(^|\\s)(ile|zostało|zostalo|zasięg|zasieg)(\\s|$)/.test(t)){   // Wersja 301 („ile paliwa zostało” – to nie szukanie stacji)
      reply(await pdVoice(/(ładowar|ladowar|naładowa|naladowa)/.test(t)?'charge':/(\\bmop\\b|mopy|mopie|obsługi|obslugi)/.test(t)?'mop':'fuel'))
    }else if(/(powtórz|powtorz|jeszcze raz)/.test(t)){reply(navRepeatTxt()||'Nie ma wyznaczonej trasy')   // Wersja 269""")
rep("""['Zgłoś korek','Zgłoś wypadek','Zgłoś awarię przejazdu'],""","""['Zgłoś korek','Zgłoś wypadek','Zgłoś awarię przejazdu'],['Stacja paliw po drodze','Ładowarka','Najbliższy MOP'],""")
rep('<span id="ver">wersja 300<','<span id="ver">wersja 301<')
open(dst,'w').write(s);print('zapisano',dst)
