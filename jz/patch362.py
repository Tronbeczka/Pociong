# Wersja 362: sama nazwa miejsca głosem („Kraków”, „Galeria Dominikańska”, „Sky Tower”) – dotąd „Nie rozumiem”; teraz aplikacja szuka miejsca i pyta
# „Jechać do: Kraków?” (okienko z „Jedź” i „Nie”; można odpowiedzieć „tak”). Bez pytań i poleceń („włącz radio”, „ile…”, „czy…”) – jak dotąd
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    else{const q='Nie rozumiem. Powiedz na przykład „gdzie jestem” albo „pomoc”.';reply(q);show('Nie rozumiem „'+raw+'”. Powiedz na przykład „gdzie jestem” albo „pomoc”.')}""",
"""    else{
      // Wersja 362: sama nazwa miejsca – wyszukanie i pytanie „Jechać do …?” (bez słów poleceń i pytań na początku)
      const w=t.split(' ');
      if(w.length<=5&&/[a-ząćęłńóśźż]{3}/.test(t)&&!/^(włącz|wlacz|wyłącz|wylacz|pokaż|pokaz|powiedz|zrób|zrob|daj|ustaw|zmień|zmien|otwórz|otworz|zamknij|puść|pusc|graj|zagraj|odtwórz|odtworz|zadzwoń|zadzwon|wyślij|wyslij|napisz|przeczytaj|sprawdź|sprawdz|dodaj|usuń|usun|zapisz|wróć|wroc|idź|idz|stop|start|wycisz|przełącz|przelacz|jaka|jaki|jakie|jakim|ile|kiedy|czy|gdzie|co|kto|dlaczego|jak|proszę|prosze|hej|ok|okej|dzięki|dzieki|dziękuję|dziekuje|tak|nie|halo|siema|cześć|czesc|znajdź|znajdz|szukaj|wyszukaj|poszukaj|dzień|dzien|dobry|dobranoc|witaj|witam|elo)$/.test(w[0])){
        let l=null;try{l=await geocode(raw)}catch(e){l=null}
        // wynik musi pasować do wypowiedzi: każde słowo (od 3 liter) zaczyna jakieś słowo nazwy – „dzień dobry” nie trafi w ulicę „Dobra”
        const fold=x=>String(x||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/ł/g,'l');
        const fit=it=>{const hw=fold((it.title||'')+' '+(it.label||'')).split(/[^a-z0-9]+/).filter(Boolean);return fold(t).split(/[^a-z0-9]+/).filter(x=>x.length>=3).every(x=>hw.some(h=>h.startsWith(x.slice(0,4))))};
        if(l)l=l.filter(fit);
        if(l&&l.length){const it=l[0],nm=it.title||it.label;
          const go=async()=>{F.to.el.value=it.label;F.to.pt={lat:it.lat,lon:it.lon,label:it.label};let ok=false;try{ok=await planRoute()}catch(e){}
            reply(ok?'Trasa do: '+nm:'Nie udało się wyznaczyć trasy.');if(ok)voiceGo()};
          evToast('🧭 Jechać do: '+nm+'?',[it.sub&&it.sub!==nm?it.sub:'',last?fmtD(dist(last.lat,last.lon,it.lat,it.lon))+' stąd':''].filter(Boolean).join(' · '),[['Jedź',go],['Nie',()=>{}]],15000);
          reply('Jechać do: '+nm+'?');return}
      }
      const q='Nie rozumiem. Powiedz na przykład „gdzie jestem” albo „pomoc”.';reply(q);show('Nie rozumiem „'+raw+'”. Powiedz na przykład „gdzie jestem” albo „pomoc”.')}""")
rep('<span id="ver">wersja 361<','<span id="ver">wersja 362<')
open(dst,'w').write(s);print('zapisano',dst)
