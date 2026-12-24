# Wersja 492: godzina wyjazdu głosem – „wyjazd o 7:30”, „wyjeżdżam jutro o 7”, „ruszamy o 8 15”, „wyjazd za 20 minut”, „wyjazd za pół godziny”;
# „wyjazd teraz”, „usuń godzinę wyjazdu”, „bez godziny przyjazdu” (dotąd „Nie rozumiem”); odpowiedź: „Wyjazd o 07:30 – na miejscu około 07:55.”;
# przykład w pomocy głosowej
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  async function arrV(h,mi,tm){","""  async function depV(h,mi,tm,at0,clr){   /* Wersja 492: godzina wyjazdu głosem; at0 – gotowa godzina („za 20 minut”); clr – „wyjazd teraz” (both), bez godziny wyjazdu (dep) / przyjazdu (arr) */
    if(h!=null&&(h>23||mi>59))return 'Nie rozumiem tej godziny. Powiedz na przykład: wyjazd o 7:30.';
    if(route&&!window.planPend&&!window.planMap&&!window.preview)return 'Jesteśmy już w drodze.';
    if(!F.to.pt&&!F.to.el.value.trim())return clr?'Nie ma wyznaczonej trasy.':'Najpierw powiedz, dokąd jedziemy – wtedy ustawię godzinę wyjazdu.';
    const p=x=>String(x).padStart(2,'0'),hm=d=>d.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}),ed=$('dep'),ea=$('arrBy'),
      fire=e=>{e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))};
    let at=null;
    if(!clr){const n=new Date();at=at0?new Date(at0.getTime()):new Date(n.getFullYear(),n.getMonth(),n.getDate(),h,mi);at.setSeconds(0,0);
      if(!at0){if(tm&&n.getHours()>=4)at.setDate(at.getDate()+1);if(at.getTime()<=n.getTime()+60000)at.setDate(at.getDate()+1)}}   // „jutro” jak w arrV; godzina, która już była – jutro
    if(window.planMap)try{pkMapClose(true)}catch(x){}
    if($('pick').style.display==='none')showPlanner();
    const had=!!route&&!!window.planPend;
    if(clr){if(clr!=='arr'&&ed.value){ed.value='';fire(ed)}if(clr!=='dep'&&ea&&ea.value){ea.value='';fire(ea)}}
    else if(at.getTime()<=Date.now()+300000){if(ea&&ea.value){ea.value='';fire(ea)}ed.value='';fire(ed)}   // za mniej niż 5 min – jak „teraz” (planer i tak tak liczy)
    else{ed.value=at.getFullYear()+'-'+p(at.getMonth()+1)+'-'+p(at.getDate())+'T'+p(at.getHours())+':'+p(at.getMinutes());fire(ed)}   // godzina wyjazdu czyści „Przyjazd na godzinę”
    if(!had){try{await planKeep()}catch(x){}}else{await new Promise(ok=>setTimeout(ok,0));try{await planRoute.cur}catch(x){}}
    if(!route||!window.planPend||!(route.len>0))return 'Nie udało się wyznaczyć trasy.';
    const dt=planRoute.dt instanceof Date?planRoute.dt:null,arr=new Date((dt?dt.getTime():Date.now())+routeRem(route)*1000);
    if(clr==='arr'&&!dt)return 'Bez godziny przyjazdu – wyjazd teraz, na miejscu około '+hm(arr)+'.';
    return (dt?'Wyjazd '+dayPfx(dt,1)+'o '+hm(dt):'Wyjazd teraz')+' – na miejscu około '+hm(arr)+'.'}
  async function arrV(h,mi,tm){""")
rep("    }else if((m=t.match(/(?:chcę|chce|muszę|musze|mam|trzeba)(?:\\s+jutro)?\\s+(?:być|byc|",
    """    }else if((m=t.match(/^(?:wyjazd|wyjeżdżam|wyjezdzam|wyjeżdżamy|wyjezdzamy|ruszam|ruszamy|wyruszam|wyruszamy|jadę|jade|jedziemy)(?:\\s+jutro)?\\s+o\\s+(?:godzinie\\s+|godz\\s+)?(\\d{1,2})(?:[:.\\s](\\d{2}))?(?:\\s+jutro)?$/))){reply(await depV(+m[1],+(m[2]||0),/(?:^|\\s)jutro(?:\\s|$)/.test(t)))   // Wersja 492: godzina wyjazdu głosem
    }else if((m=t.match(/^(?:wyjazd|wyjeżdżam|wyjezdzam|wyjeżdżamy|wyjezdzamy|ruszam|ruszamy|wyruszam|wyruszamy|jadę|jade|jedziemy)\\s+za\\s+(?:(\\d{1,3})\\s+(?:minut|minuty|minutę|minute|min)|(pół godziny|pol godziny|godzinę|godzine))$/))){const k=m[1]?+m[1]:/^p/.test(m[2])?30:60;reply(await depV(null,null,false,new Date(Date.now()+k*60000)))
    }else if(/^(?:wyjazd|wyjeżdżam|wyjezdzam|wyjeżdżamy|wyjezdzamy|ruszam|ruszamy|wyruszam|wyruszamy|jadę|jade|jedziemy)\\s+(?:teraz|od razu|zaraz)$/.test(t)||/^(?:usuń|usun|wyczyść|wyczysc|anuluj|skasuj|bez)\\s+(?:godzin\\S*\\s+)?(?:wyjazdu|przyjazdu)$/.test(t)){reply(await depV(null,null,false,null,/przyjazdu$/.test(t)?'arr':/wyjazdu$/.test(t)?'dep':'both'))
    }else if((m=t.match(/(?:chcę|chce|muszę|musze|mam|trzeba)(?:\\s+jutro)?\\s+(?:być|byc|""")
rep("'Chcę być na 8:00','O której wyjechać, żeby być na 8:00?'],","'Chcę być na 8:00','O której wyjechać, żeby być na 8:00?','Wyjazd o 7:30'],")
rep('<span id="ver">wersja 491<','<span id="ver">wersja 492<')
open(dst,'w').write(s);print('zapisano',dst)
