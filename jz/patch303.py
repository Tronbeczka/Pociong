# Wersja 303: przystanki głosem – „dodaj przystanek Sobótka” (miejsce z wyszukiwarki dopisane do trasy we właściwej kolejności)
# i „pomiń przystanek” (najbliższy przystanek pominięty, nowa trasa do kolejnego albo do celu; „Wróć do przystanku” w podpowiedzi).
# Bez trasy – podpowiedź, że najpierw trzeba ją wyznaczyć; bez internetu przystanek wraca na listę.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""$('srchfab').addEventListener('click',()=>{try{pdRender()}catch(e){}});""","""function viaDrop(){   // Wersja 303: pominięcie najbliższego przystanku na prośbę kierowcy – nowa trasa do kolejnego albo do celu (Promise<true|false>)
  const p=last;if(!route||!endPt||!p||rerouting||!viaList.length)return Promise.resolve(false);
  const v=viaList.shift();viaPt=viaList[0]||null;
  const old=route;old.lastRr=Date.now();rerouting=true;navUpdate();
  return fetchRoute({lat:p.lat,lon:p.lon},endPt,(p.speed||0)>2?lastH:null).then(x=>{
    if(route===old){setRoute(x.geometry.coordinates,x.duration,x.steps,x.jam,x.delay,x.inc);route.lastRr=Date.now()}
    evToast('📍 Pominięto przystanek',String(v.label||'Przystanek po drodze').slice(0,60),[['Wróć do przystanku',()=>pdAddStop({lat:v.lat,lon:v.lon},v.label||'przystanek')],['OK',()=>{}]],20000);
    return true;
  }).catch(()=>{viaList.unshift(v);viaPt=viaList[0];try{note('Nie mogę pominąć przystanku','Brak połączenia z serwerem tras – prowadzę dalej jak dotąd')}catch{}return false}).finally(()=>{rerouting=false;navUpdate()});
}
$('srchfab').addEventListener('click',()=>{try{pdRender()}catch(e){}});""")
rep("""    }else if(/(powtórz|powtorz|jeszcze raz)/.test(t)){reply(navRepeatTxt()||'Nie ma wyznaczonej trasy')   // Wersja 269""",
    """    }else if(/(pomiń|pomin|omiń|omin|usuń|usun|opuść|opusc)\\s+(najbliższy |następny |nastepny |najblizszy |ten )?(przystanek|postój|postoj)/.test(t)){   // Wersja 303
      if(!route||window.preview){reply('Nie ma wyznaczonej trasy.');return}
      if(!viaList.length){reply('Na trasie nie ma przystanku do pominięcia.');return}
      if(rerouting){reply('Chwileczkę, wyznaczam trasę.');return}
      const v=viaList[0],nm=v&&v.label?': '+String(v.label).split(',')[0]:'';
      reply(await viaDrop()?'Pomijam przystanek'+nm+'. Prowadzę dalej do '+(viaList.length?'kolejnego przystanku':'celu')+'.':'Nie mogę pominąć przystanku. Prowadzę dalej jak dotąd.')
    }else if((m=t.match(/^(?:dodaj|dołóż|doloz)\\s+(?:przystanek|postój|postoj)(?:\\s+(?:w|we|na|do|przy|pod))?\\s+(.+)/))){   // Wersja 303
      if(!route||window.preview||!endPt){reply('Najpierw wyznacz trasę – przystanek dopiszę do niej.');return}
      try{const l=await geocode(m[1]);if(!l.length){reply('Nie znalazłem takiego miejsca');return}
        const nm=l[0].title||l[0].label;reply('Dodaję przystanek: '+nm);pdAddStop({lat:l[0].lat,lon:l[0].lon},nm);
      }catch(e){reply('Nie udało się znaleźć miejsca')}
    }else if(/(powtórz|powtorz|jeszcze raz)/.test(t)){reply(navRepeatTxt()||'Nie ma wyznaczonej trasy')   // Wersja 269""")
rep("""['Stacja paliw po drodze','Ładowarka','Najbliższy MOP'],""","""['Stacja paliw po drodze','Ładowarka','Najbliższy MOP'],['Dodaj przystanek Sobótka','Pomiń przystanek'],""")
rep('<span id="ver">wersja 302<','<span id="ver">wersja 303<')
open(dst,'w').write(s);print('zapisano',dst)
