# Wersja 333: polecenia „unikaj autostrad”, „bez dróg płatnych” (i „autostrady dozwolone”, „płatne dozwolone”) – zmieniają opcje „Unikaj”
# w planerze (zapamiętane jak dotąd) i w czasie jazdy od razu wyznaczają nową trasę od bieżącej pozycji; bez trasy – dotyczy następnych tras
# (dotąd „Nie rozumiem”; opcje tylko w planerze, w „Więcej opcji”); „jedź do Krakowa bez autostrad” – opcja przed wyznaczeniem trasy
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""async function fasterAsk(){""","""async function optVoice(k,on){   // Wersja 333: unikanie autostrad / dróg płatnych głosem; w czasie jazdy – nowa trasa od razu
  const el=$(k==='mw'?'avMw':'avToll'),nm=k==='mw'?'autostrad':'dróg płatnych';
  const lead=on?'Unikam '+nm+'.':k==='mw'?'Autostrady dozwolone.':'Drogi płatne dozwolone.';
  const same=!!opts[k]===on;opts[k]=on;if(el)el.checked=on;try{localStorage.setItem('opts',JSON.stringify(opts))}catch(e){}
  if(!route||!endPt||window.preview||window.browse||demo||sim)return lead+(same?'':' Dotyczy następnych tras.');
  if(same)return lead;
  const p=(typeof gpsOk!=='undefined'&&gpsOk)||last;if(!p||rerouting)return lead+' Nowa trasa – przy najbliższym przeliczeniu.';
  const old=route;old.lastRr=Date.now();rerouting=true;try{navUpdate()}catch(e){}
  try{
    const x=await fetchRoute({lat:p.lat,lon:p.lon},endPt,(p.speed||0)>2?lastH:null);
    if(route===old){setRoute(x.geometry.coordinates,x.duration,x.steps,x.jam,x.delay,x.inc);route.lastRr=Date.now()}
    return lead+' Nowa trasa jest gotowa.';
  }catch(e){return lead+' Nie udało się wyznaczyć nowej trasy – prowadzę dalej jak dotąd.'}
  finally{rerouting=false;if(route)try{navUpdate()}catch(e){}}
}
async function fasterAsk(){""")
rep("""    }else if(/(szybsz\\S* (trasa""","""    }else if(/((unikaj|omijaj|omiń|omin|bez|nie chcę|nie chce)\\s+(\\S+\\s+)?autostrad)/.test(t)){reply(await optVoice('mw',true))   // Wersja 333
    }else if(/((jedź|jedz|możesz|mozesz|wolno|pozwól|pozwol|zezwól|zezwol)\\s+(\\S+\\s+)?autostrad|autostrady (dozwolone|są dozwolone|mogą być|moga byc)|włącz autostrady|wlacz autostrady)/.test(t)){reply(await optVoice('mw',false))
    }else if(/((unikaj|omijaj|omiń|omin|bez|nie chcę|nie chce)\\s+(\\S+\\s+)?(płatn|platn|opłat|oplat|bramek))/.test(t)){reply(await optVoice('toll',true))
    }else if(/((możesz|mozesz|wolno|pozwól|pozwol|zezwól|zezwol)\\s+(\\S+\\s+)?(płatn|platn)|(płatne|platne) (dozwolone|są dozwolone|mogą być|moga byc))/.test(t)){reply(await optVoice('toll',false))
    }else if(/(szybsz\\S* (trasa""")
rep("""['Jakie ograniczenie?','Ile mogę jechać?']""","""['Jakie ograniczenie?','Ile mogę jechać?'],['Unikaj autostrad','Bez dróg płatnych']""")
# „jedź do Krakowa bez autostrad”, „jedź do domu bez dróg płatnych” – opcja ustawiona przed wyznaczeniem trasy, reszta polecenia jak dotąd
rep("""    const raw=String(txt).trim(),t=raw.toLowerCase();show('„'+raw+'”');   // Wersja 323: na ekranie pisownia z rozpoznawania mowy""",
    """    let raw=String(txt).trim(),t=raw.toLowerCase();show('„'+raw+'”');   // Wersja 323: na ekranie pisownia z rozpoznawania mowy
    {const a=t.match(/\\s+(?:bez|omijając|omijajac|unikając|unikajac)\\s+(autostrad\\S*|dróg płatnych|drog platnych|płatnych|platnych|opłat|oplat|bramek)$/);   // Wersja 333: „jedź do Krakowa bez autostrad”
     if(a&&/\\s(do|na)\\s/.test(t.slice(0,a.index))){const k=/autostrad/.test(a[1])?'mw':'toll',el=$(k==='mw'?'avMw':'avToll');opts[k]=true;if(el)el.checked=true;try{localStorage.setItem('opts',JSON.stringify(opts))}catch(e){}
       t=t.slice(0,a.index);raw=raw.slice(0,a.index);reply('Unikam '+(k==='mw'?'autostrad':'dróg płatnych')+'.')}}""")
rep('<span id="ver">wersja 332<','<span id="ver">wersja 333<')
open(dst,'w').write(s);print('zapisano',dst)
