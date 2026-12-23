# Wersja 455: głosem – „ile do przejazdu”, „jak daleko do przejazdu”, „kiedy (o której) będę na przejeździe”: najbliższy przejazd na trasie –
# za ile i o której, a gdy wg rozkładu może być wtedy pociąg – „możliwe czekanie”; „czy będę czekać na przejeździe”, „czy zdążę przed pociągiem”,
# „czy przejazd będzie zamknięty”: to samo i zawsze odpowiedź o pociągu. Dotąd „ile do przejazdu” podawało liczbę przejazdów, a „jak daleko
# do przejazdu” – odległość do celu
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  let w='';const L=slDeps(c);
  if(L&&L.length){   // rogatki: zamknięte ok. minuty przed pociągiem i chwilę po nim; im dalej, tym mniej pewna nasza godzina
    const u=Math.min(240,dt*.06),f=L.find(x=>x.t>=eta-60-u&&x.t<=eta+90+u);
    if(f)w='możliwe czekanie – pociąg ok. '+hh(f.t)}
  return {eta:'ok. '+hh(eta),w};""","""  let w='',ft=null;const L=slDeps(c);
  if(L&&L.length){   // rogatki: zamknięte ok. minuty przed pociągiem i chwilę po nim; im dalej, tym mniej pewna nasza godzina
    const u=Math.min(240,dt*.06),f=L.find(x=>x.t>=eta-60-u&&x.t<=eta+90+u);
    if(f){w='możliwe czekanie – pociąg ok. '+hh(f.t);ft=f.t}}
  return {eta:'ok. '+hh(eta),w,et:eta,ft,tt:L!==null};   // Wersja 455: także same chwile (s) – dla odpowiedzi głosem""")
rep("""    return 'Na trasie '+plF(n,'','zostały','zostało')+' '+plN(n,'','przejazdy kolejowe','przejazdów kolejowych')+'. Najbliższe: '+L.slice(0,3).map(one).join('; ')+'.'}""",
"""    return 'Na trasie '+plF(n,'','zostały','zostało')+' '+plN(n,'','przejazdy kolejowe','przejazdów kolejowych')+'. Najbliższe: '+L.slice(0,3).map(one).join('; ')+'.'}
  function xWaitV(full){   /* Wersja 455: najbliższy przejazd na trasie przed nami – za ile i o której tam będziemy; według rozkładu (jak na liście „Przed nami”)
     możliwe czekanie na pociąg; full – pytanie „czy będę czekać”: zawsze odpowiedź o pociągu */
    const hh=x=>new Date(x*1000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});
    if(!route||!route.xs){const c=nearestX(3000);if(!c)return 'Nie widzę przejazdów kolejowych w pobliżu';
      return 'Najbliższy przejazd kolejowy za '+kmSay(c.d)+(c.nb?', bez zapór':'')+(full?'. Bez wyznaczonej trasy nie wiem, kiedy tam będziesz – patrz na sygnalizację i rogatki.':'')}
    const al=route.along||0;let c=null,ca=0;
    for(const x of route.xs){let rc=null;try{rc=routeCross(x)}catch(e){}if(rc&&rc.off<20&&rc.along>al-15&&(!c||rc.along<ca)){c=x;ca=rc.along}}
    if(!c)return 'Na trasie nie zostały już przejazdy kolejowe';
    const f=slXInfo(c,ca);
    let s='Najbliższy przejazd kolejowy za '+kmSay(Math.max(0,ca-al),50)+(f.et?', około '+hh(f.et):'')+(c.nb?', bez zapór':'')+'.';
    if(f.ft)s+=' Według rozkładu możliwe czekanie – pociąg około '+hh(f.ft)+'.';
    else if(full)s+=f.tt?' Według rozkładu w tym czasie nie ma tam pociągu pasażerskiego – towarowych nie widać, więc patrz na sygnalizację.':' Rozkład jazdy '+(ttBusy?'jeszcze się wczytuje':'jest niedostępny')+' – patrz na sygnalizację i rogatki.';
    return s}""")
rep("""    }else if(/ile.*przejazd/.test(t)){""","""    }else if((/^(?:ile|jak daleko|jak długo|jak dlugo|daleko)(?:\\s|$)/.test(t)&&/przejazd/.test(t)&&!/przejazd(?:ów|ow|y)(?:\\s|$)/.test(t))||(/^(?:kiedy|o której|o ktorej)\\s+(?:będę|bede|będziemy|bedziemy|dojadę|dojade|dojedziemy|dotrę|dotre|dotrzemy|jestem|będzie|bedzie|miniemy|minę|mine|przejadę|przejade|przejedziemy)(?:\\s|$)/.test(t)&&/(?:przejazd|przejeźd|przejezd)/.test(t))){
      reply(xWaitV(false))   // Wersja 455: „ile do przejazdu”, „kiedy będę na przejeździe”
    }else if(/(?:^|\\s)czy\\s/.test(t)&&/(?:przejazd|przejeźd|przejezd|rogat|szlaban|pociąg|pociag)/.test(t)&&/(?:czeka|zdąż|zdąz|zdaz|zamkn|opuszcz|postoj|stać|stanę|stane)/.test(t)&&!/na\\s+(?:pociąg|pociag)/.test(t)){
      reply(xWaitV(true))   // Wersja 455: „czy będę czekać na przejeździe”, „czy zdążę przed pociągiem”
    }else if(/ile.*przejazd/.test(t)){""")
rep("""'Jakie przejazdy na trasie?']""","""'Jakie przejazdy na trasie?','Ile do przejazdu?','Czy będę czekać na przejeździe?']""")
rep('<span id="ver">wersja 454<','<span id="ver">wersja 455<')
open(dst,'w').write(s);print('zapisano',dst)
