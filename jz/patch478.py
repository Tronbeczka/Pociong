# Wersja 478: głosem – „chcę być na 8:00”, „muszę dojechać na 7:30”, „przyjazd na 9:15” (z celem w planerze): ustawia „Przyjazd na godzinę” i mówi,
# o której wyjechać („Wyjedź o 7:34, żeby być na 8:00 – z pięciominutowym zapasem.”); godzina, która już minęła – jutro; w jeździe – „Jesteśmy już w drodze.”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  function xDepV(){""","""  async function arrV(h,mi){   /* Wersja 478: przyjazd na godzinę głosem */
    if(h>23||mi>59)return 'Nie rozumiem tej godziny. Powiedz na przykład: chcę być na 8:00.';
    if(route&&!window.planPend&&!window.planMap&&!window.preview)return 'Jesteśmy już w drodze.';
    if(!F.to.pt&&!F.to.el.value.trim())return 'Najpierw powiedz, dokąd jedziemy – wtedy policzę, o której wyjechać.';
    const n=new Date(),at=new Date(n.getFullYear(),n.getMonth(),n.getDate(),h,mi);if(at.getTime()<=n.getTime()+60000)at.setDate(at.getDate()+1);   // ta godzina już była – jutro
    const p=x=>String(x).padStart(2,'0'),hm=d=>d.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}),e=$('arrBy');
    if(window.planMap)try{pkMapClose(true)}catch(x){}
    if($('pick').style.display==='none')showPlanner();
    const had=!!route&&!!window.planPend;
    e.value=at.getFullYear()+'-'+p(at.getMonth()+1)+'-'+p(at.getDate())+'T'+p(h)+':'+p(mi);e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));   // przelicza trasę
    if(!had){try{await planKeep()}catch(x){}}else{await new Promise(ok=>setTimeout(ok,0));try{await planRoute.cur}catch(x){}}
    const ri=$('rinfo').textContent;
    if(planRoute.dt instanceof Date&&ri.startsWith('Wyjedź o '))return 'Wyjedź o '+hm(planRoute.dt)+', żeby być na '+hm(at)+' – z pięciominutowym zapasem.';
    if(ri.startsWith('Wyjedź teraz'))return 'Wyjedź teraz, żeby być na '+hm(at)+'.';
    if(ri.startsWith('Nie zdążysz'))return ri.split(' · ')[0].replace(' ok. ',' około ')+'.';
    return 'Nie udało się wyznaczyć trasy.'}
  function xDepV(){""")
rep("""    }else if(/(?:kiedy|o której|o ktorej)\\s+(?:najlepiej""","""    }else if((m=t.match(/(?:chcę|chce|muszę|musze|mam|trzeba)\\s+(?:być|byc|dojechać|dojechac|dotrzeć|dotrzec|zdążyć|zdazyc|dojeżdżać|dojezdzac)(?:\\s+na\\s+miejscu|\\s+tam|\\s+u\\s+celu)?\\s+(?:na|o|przed)\\s+(?:godzinę\\s+|godzine\\s+|godz\\s+)?(\\d{1,2})(?:[:.\\s](\\d{2}))?(?:\\s|$)/)||t.match(/^przyjazd\\s+(?:na|o)\\s+(?:godzinę\\s+|godzine\\s+)?(\\d{1,2})(?:[:.\\s](\\d{2}))?$/))){reply(await arrV(+m[1],+(m[2]||0)))   // Wersja 478
    }else if(/(?:kiedy|o której|o ktorej)\\s+(?:najlepiej""")
rep("""['Jedź do domu','Jedź do pracy','Jak dojechać do Sky Tower?','Kraków','Jedź do ostatniego celu','Pokaż ulubione','Dodaj do ulubionych','Otwórz planer']""",
"""['Jedź do domu','Jedź do pracy','Jak dojechać do Sky Tower?','Kraków','Jedź do ostatniego celu','Pokaż ulubione','Dodaj do ulubionych','Otwórz planer','Chcę być na 8:00']""")
rep('<span id="ver">wersja 477<','<span id="ver">wersja 478<')
open(dst,'w').write(s);print('zapisano',dst)
