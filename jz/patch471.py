# Wersja 471: planer – „Przyjazd na godzinę” (Więcej opcji): godzina wyjazdu liczy się sama z czasu jazdy (o tej porze, z korkami, gdy są dane)
# i 5 min zapasu – „Wyjedź o 7:34, żeby być ok. 8:00”; za późno – „Nie zdążysz na 8:00 – wyjeżdżając teraz, dojedziesz ok. 8:12”. Prognoza pociągów
# i lista przejazdów liczą się od tej godziny wyjazdu. „Godzina wyjazdu” i „Przyjazd na godzinę” wykluczają się (wpisanie jednej czyści drugą).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep('''    <small>Wyjazd o wybranej godzinie (puste = teraz): prognoza korków i najlepsza pora wyjazdu.</small>''','''    <small>Wyjazd o wybranej godzinie (puste = teraz): prognoza korków i najlepsza pora wyjazdu.</small>
    <div class="lbl">Przyjazd na godzinę</div>
    <div class="fld"><span data-ic="flag"></span><input id="arrBy" type="datetime-local" title="Przyjazd o – godzina wyjazdu policzy się sama" aria-label="Przyjazd na godzinę"></div>
    <small>Chcesz być na miejscu o konkretnej godzinie? Godzina wyjazdu policzy się sama (czas jazdy i 5 min zapasu).</small>''')
rep("""    const dtL=depTime;let r;try{r=await fetchRoute(a,b,null,true)}finally{depTime=null;if(!old())planRoute.dt=dtL}""",
"""    let dtL=depTime,r,arrNote='';try{r=await fetchRoute(a,b,null,true)}finally{depTime=null;if(!old())planRoute.dt=dtL}
    {const av=!dtL&&$('arrBy')?$('arrBy').value:'',at=av?new Date(av):null;   /* Wersja 471: przyjazd na godzinę – wyjazd = przyjazd − czas jazdy − 5 min;
       czas jazdy drugi raz, już dla tej godziny wyjazdu (korki); wyjazd bliżej niż za 5 min – jak „teraz” */
     if(at&&isFinite(at.getTime())&&at.getTime()>Date.now()&&!old()){const hm=d=>d.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}),dq=R=>new Date(Math.floor((at.getTime()-(R.duration+300)*1000)/60000)*60000);
       let dep=dq(r);
       if(dep.getTime()>Date.now()+300000){info('Liczę godzinę wyjazdu…');depTime=dep;let r2=null;try{r2=await fetchRoute(a,b,null,true)}catch(e){r2=null}finally{depTime=null}
         if(old())return planRoute.cur;
         if(r2&&r2.duration>0&&r2.geometry){r=r2;dep=dq(r)}
         if(dep.getTime()>Date.now()+300000){dtL=dep;arrNote='Wyjedź o '+hm(dep)+', żeby być ok. '+hm(at)+' (5 min zapasu) · '}
         else arrNote='Wyjedź teraz, żeby być ok. '+hm(at)+' · '}
       else if(Date.now()+r.duration*1000<=at.getTime())arrNote='Wyjedź teraz, żeby być ok. '+hm(at)+' · ';
       else arrNote='Nie zdążysz na '+hm(at)+' – wyjeżdżając teraz, dojedziesz ok. '+hm(new Date(Date.now()+r.duration*1000))+' · ';
       planRoute.dt=dtL}}""")
rep("""    info((planRoute.dt?'Prognoza na '+planRoute.dt.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})+' · ':'')+'Trasa: '""",
"""    info((arrNote||(planRoute.dt?'Prognoza na '+planRoute.dt.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})+' · ':''))+'Trasa: '""")
rep("""  if(opts.mw)L.push('bez autostrad');if(opts.toll)L.push('bez dróg płatnych');""",
"""  {const av=$('arrBy')?$('arrBy').value:'',d=av?new Date(av):null;   // Wersja 471: przyjazd na godzinę
   if(d&&isFinite(d.getTime())&&d.getTime()>Date.now()){const day=x=>x.toDateString(),tm=new Date(Date.now()+864e5);
     L.push('przyjazd '+(day(d)===day(new Date())?'':day(d)===day(tm)?'jutro ':d.toLocaleDateString('pl-PL',{day:'numeric',month:'numeric'})+' ')+d.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}))}}
  if(opts.mw)L.push('bez autostrad');if(opts.toll)L.push('bez dróg płatnych');""")
rep("""$('dep').addEventListener('change',()=>{try{if(window.viaReplan)window.viaReplan()}catch(e){}});""",
"""$('dep').addEventListener('change',()=>{try{if($('dep').value&&$('arrBy').value)$('arrBy').value=''}catch(e){}try{if(window.viaReplan)window.viaReplan()}catch(e){}});   // 471: wyjazd albo przyjazd
$('arrBy').addEventListener('change',()=>{try{if($('arrBy').value&&$('dep').value)$('dep').value=''}catch(e){}try{moreSum()}catch(e){}try{if(window.viaReplan)window.viaReplan()}catch(e){}});
$('arrBy').addEventListener('input',()=>{try{moreSum()}catch(e){}});""")
rep("""pmBanSet();if(q&&!when&&R.fcShift>=480)fcGoBtn(box,R.fcShift)}).catch(()=>{});""","""pmBanSet();if(q&&!when&&R.fcShift>=480&&!(($('arrBy')||{}).value))fcGoBtn(box,R.fcShift)}).catch(()=>{});   /* 471: przy „Przyjazd na godzinę” – bez przesuwania wyjazdu */""")
rep('<span id="ver">wersja 470<','<span id="ver">wersja 471<')
open(dst,'w').write(s);print('zapisano',dst)
