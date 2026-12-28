# Wersja 626: wybór „najbliższego” miejsca omija miejsca zamknięte, gdy dojedziemy (godziny otwarcia z OpenStreetMap):
# „stacja paliw / ładowarka / MOP / parking po drodze”, „jedź do najbliższej stacji…”, „najbliższa apteka / komisariat”, podpowiedź „Zatankuj: …”
# przy małym zasięgu; komunikat na ekranie podaje stan („otwarte do 22:00”, „zamknięte, gdy dojedziemy…”). Nieznane godziny – jak czynne;
# gdy wszystkie znane są zamknięte – najbliższe z uwagą „Może być wtedy zamknięte”. Szpitale – bez zmian (godziny w OSM to zwykle przychodnia, nie SOR).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep(r"""  const sp=document.createElement('span');sp.className='oh '+(st.open?'on':'off');sp.textContent=t;el.append(' · ',sp);return t;
}
""",r"""  const sp=document.createElement('span');sp.className='oh '+(st.open?'on':'off');sp.textContent=t;el.append(' · ',sp);return t;
}
function ohStr(s,ms,arr){if(!s)return '';let st=null;try{st=ohState(ohP(s),ms)}catch(e){}return ohTxt(st,ms,arr)}   // Wersja 626: sam tekst stanu
function ohShut(s,ms){if(!s)return false;let st=null;try{st=ohState(ohP(s),ms)}catch(e){}return !!(st&&!st.open)}   // wiadomo, że w chwili ms zamknięte
function ohPick(L,ms){   // L – [{o}] od najbliższego, ms(it) – chwila dojazdu: pierwsze miejsce nie zamknięte (nieznane godziny – jak czynne); wszystkie zamknięte – pierwsze
  for(let i=0;i<L.length;i++)if(!ohShut(L[i].o&&L[i].o.oh,ms(L[i])))return {it:L[i],i,shut:false};
  return {it:L[0],i:0,shut:true};
}
""")
rep("""const PD_VO={fuel:['⛽ Stacja paliw','Najbliższa stacja paliw','stacji paliw'],charge:['🔌 Ładowarka','Najbliższa ładowarka','ładowarek'],mop:['🛣 MOP','Najbliższy MOP','MOP-ów'],parking:['🅿 Parking','Najbliższy parking','parkingów']};""",
    """const PD_VO={fuel:['⛽ Stacja paliw','Najbliższa stacja paliw','stacji paliw','Najbliższa czynna stacja paliw','Bliższe stacje','zamknięta'],charge:['🔌 Ładowarka','Najbliższa ładowarka','ładowarek','Najbliższa czynna ładowarka','Bliższe ładowarki','zamknięta'],mop:['🛣 MOP','Najbliższy MOP','MOP-ów','Najbliższy czynny MOP','Bliższe MOP-y','zamknięty'],parking:['🅿 Parking','Najbliższy parking','parkingów','Najbliższy czynny parking','Bliższe parkingi','zamknięty']};   // 626: „czynna” – gdy bliższe są zamknięte""")
# pdVoice – z trasą: parking przy celu
rep("""      const L=pdList(k);if(!L.length)return 'Przy celu nie ma parkingów na mapie.';
      const it=L[0],o=it.o,nm=o.name||one,fee=o.fee==='yes'?'płatny':o.fee==='no'?'bezpłatny':'';
      evToast(V[0]+' przy celu',nm+' · '+Math.max(10,Math.round(it.goal/10)*10)+' m od celu'+(fee?' · '+fee:''),[['Prowadź',()=>parkGo(o)],['Więcej',()=>pdMore(k)]],15000);
      return (o.name?V[1]+' przy celu: '+o.name+', '+sayDist(it.goal)+' od celu':V[1]+' jest '+sayDist(it.goal)+' od celu')+(fee?', '+fee:'')+'.';""",
    """      const L=pdList(k);if(!L.length)return 'Przy celu nie ma parkingów na mapie.';
      const ea=()=>{const e=xEtaS(route,route.len);return e==null?nowT()*1000:e*1000},pk=ohPick(L,ea),V1=pk.i?V[3]:V[1];   // Wersja 626: czynny w chwili przyjazdu
      const it=pk.it,o=it.o,nm=o.name||one,fee=o.fee==='yes'?'płatny':o.fee==='no'?'bezpłatny':'',ohs=ohStr(o.oh,ea(),1);
      evToast(V[0]+' przy celu',nm+' · '+Math.max(10,Math.round(it.goal/10)*10)+' m od celu'+(fee?' · '+fee:'')+(ohs?' · '+ohs:''),[['Prowadź',()=>parkGo(o)],['Więcej',()=>pdMore(k)]],15000);
      return (o.name?V1+' przy celu: '+o.name+', '+sayDist(it.goal)+' od celu':V1+' jest '+sayDist(it.goal)+' od celu')+(fee?', '+fee:'')+'.'+(pk.shut?' Może być wtedy '+V[5]+'.':'');""")
# pdVoice – z trasą: stacje, ładowarki, MOP-y
rep("""    const L=pdList(k);if(!L.length)return 'Na trasie przed nami nie ma '+V[2]+'.';
    const it=L[0],nm=it.o.name||one;
    evToast(V[0]+' po drodze',nm+' · za '+fmtD(it.d)+(it.off>=60?' · '+Math.round(it.off/10)*10+' m od trasy':''),[['Dodaj przystanek',()=>pdAddStop(it.o,nm)],['Więcej',()=>pdMore(k)]],15000);
    return it.o.name?V[1]+' na trasie: '+nm+', za '+sayDist(it.d)+'.':V[1]+' na trasie jest za '+sayDist(it.d)+'.';""",
    """    const L=pdList(k);if(!L.length)return 'Na trasie przed nami nie ma '+V[2]+'.';
    const eta=x=>{const e=xEtaS(route,x.o.ra.al);return e==null?nowT()*1000:e*1000},pk=ohPick(L,eta),V1=pk.i?V[3]:V[1];   // Wersja 626: czynne, gdy dojedziemy
    const it=pk.it,nm=it.o.name||one,ohs=ohStr(it.o.oh,eta(it),1);
    evToast(V[0]+' po drodze',nm+' · za '+fmtD(it.d)+(it.off>=60?' · '+Math.round(it.off/10)*10+' m od trasy':'')+(ohs?' · '+ohs:''),[['Dodaj przystanek',()=>pdAddStop(it.o,nm)],['Więcej',()=>pdMore(k)]],15000);
    return (it.o.name?V1+' na trasie: '+nm+', za '+sayDist(it.d)+'.':V1+' na trasie jest za '+sayDist(it.d)+'.')+(pk.shut?' Może być wtedy '+V[5]+'.':'');""")
# pdVoice – bez trasy (w pobliżu)
rep("""  if(!L.length)return 'W pobliżu nie ma '+V[2]+' na mapie.';
  const it=L[0],nm=it.o.name||one;
  evToast(V[0]+' w pobliżu',nm+' · '+fmtD(it.d)+' stąd',[['Prowadź',()=>nbGo(it.o,nm)],['Więcej',()=>pdMore(k)]],15000);
  return it.o.name?V[1]+': '+nm+', '+sayDist(it.d)+' stąd.':V[1]+' jest '+sayDist(it.d)+' stąd.';""",
    """  if(!L.length)return 'W pobliżu nie ma '+V[2]+' na mapie.';
  const now=()=>nowT()*1000,pk=ohPick(L,now),V1=pk.i?V[3]:V[1],it=pk.it,nm=it.o.name||one,ohs=ohStr(it.o.oh,now());   // Wersja 626: czynne teraz
  evToast(V[0]+' w pobliżu',nm+' · '+fmtD(it.d)+' stąd'+(ohs?' · '+ohs:''),[['Prowadź',()=>nbGo(it.o,nm)],['Więcej',()=>pdMore(k)]],15000);
  return (it.o.name?V1+': '+nm+', '+sayDist(it.d)+' stąd.':V1+' jest '+sayDist(it.d)+' stąd.')+(pk.shut?' Teraz może być '+V[5]+'.':'');""")
# pdGoVoice – z trasą
rep("""      const L=pdList(k);if(!L.length)return 'Przy celu nie ma parkingów na mapie.';
      const it=L[0];parkGo(it.o);
      return 'Prowadzę na parking'+(it.o.name?': '+it.o.name:'')+', '+sayDist(it.goal)+' od celu.';""",
    """      const L=pdList(k);if(!L.length)return 'Przy celu nie ma parkingów na mapie.';
      const pk=ohPick(L,()=>{const e=xEtaS(route,route.len);return e==null?nowT()*1000:e*1000}),it=pk.it;parkGo(it.o);   // Wersja 626: czynny w chwili przyjazdu
      return 'Prowadzę na parking'+(it.o.name?': '+it.o.name:'')+', '+sayDist(it.goal)+' od celu.'+(pk.i?' '+V[4]+' będą wtedy zamknięte.':pk.shut?' Może być wtedy '+V[5]+'.':'');""")
rep("""    const L=pdList(k);if(!L.length)return 'Na trasie przed nami nie ma '+V[2]+'.';
    const it=L[0],nm=it.o.name||one;pdAddStop(it.o,nm);
    return 'Dodaję przystanek: '+nm+', za '+sayDist(it.d)+'.';""",
    """    const L=pdList(k);if(!L.length)return 'Na trasie przed nami nie ma '+V[2]+'.';
    const pk=ohPick(L,x=>{const e=xEtaS(route,x.o.ra.al);return e==null?nowT()*1000:e*1000}),it=pk.it,nm=it.o.name||one;pdAddStop(it.o,nm);   // Wersja 626: czynne, gdy dojedziemy
    return 'Dodaję przystanek: '+nm+', za '+sayDist(it.d)+'.'+(pk.i?' '+V[4]+' będą wtedy zamknięte.':pk.shut?' Może być wtedy '+V[5]+'.':'');""")
rep("""  if(!L.length)return 'W pobliżu nie ma '+V[2]+' na mapie.';
  const it=L[0],nm=it.o.name||one;nbGo(it.o,nm);voiceGo(true);   // Wersja 325: po wyznaczeniu trasy – odliczanie na „Jedź”
  return 'Wyznaczam trasę: '+nm+', '+sayDist(it.d)+' stąd.';""",
    """  if(!L.length)return 'W pobliżu nie ma '+V[2]+' na mapie.';
  const pk=ohPick(L,()=>nowT()*1000),it=pk.it,nm=it.o.name||one;nbGo(it.o,nm);voiceGo(true);   // Wersja 325: po wyznaczeniu trasy – odliczanie na „Jedź”; 626: czynne teraz
  return 'Wyznaczam trasę: '+nm+', '+sayDist(it.d)+' stąd.'+(pk.i?' '+V[4]+' są teraz zamknięte.':pk.shut?' Teraz może być '+V[5]+'.':'');""")
# zasięg paliwa: „Zatankuj: …” – najdalsza w zasięgu, która będzie czynna
rep("""    return {name:x.name,km:(x._al-route.along)/1000,off:x._off}}).filter(x=>x.off<250&&x.km>=0).sort((a,b)=>a.km-b.km);""",
    """    return {name:x.name,km:(x._al-route.along)/1000,off:x._off,oh:x.oh,al:x._al}}).filter(x=>x.off<250&&x.km>=0).sort((a,b)=>a.km-b.km);   // 626: godziny otwarcia""")
rep("""  let best=null;if(route&&(short||range<60)){const st=fuelStations().filter(x=>x.km<=Math.max(0,range-10));best=st[st.length-1]||null}""",
    """  let best=null;if(route&&(short||range<60)){const st=fuelStations().filter(x=>x.km<=Math.max(0,range-10)),op=st.filter(x=>!ohShut(x.oh,(e=>e==null?nowT()*1000:e*1000)(xEtaS(route,x.al))));best=op[op.length-1]||st[st.length-1]||null}   // Wersja 626: najdalsza w zasięgu, która będzie czynna""")
# apteka, komisariat
rep("""  pharm:{q:'nwr(around:5000,LA,LO)[amenity=pharmacy];',one:'Apteka',v:['💊 Apteka','Najbliższa apteka','aptek']},
  police:{q:'nwr(around:20000,LA,LO)[amenity=police];',one:'Komisariat policji',v:['🚓 Policja','Najbliższy komisariat policji','komisariatów policji']}};   /* Wersja 549 */""",
    """  pharm:{q:'nwr(around:5000,LA,LO)[amenity=pharmacy];',one:'Apteka',v:['💊 Apteka','Najbliższa apteka','aptek','Najbliższa czynna apteka','Bliższe apteki','zamknięta'],oh:1},
  police:{q:'nwr(around:20000,LA,LO)[amenity=police];',one:'Komisariat policji',v:['🚓 Policja','Najbliższy komisariat policji','komisariatów policji','Najbliższy czynny komisariat policji','Bliższe komisariaty','zamknięty'],oh:1}};   /* Wersja 549; 626: oh – wybór według godzin otwarcia (szpital – nie: godziny w OSM to zwykle przychodnia, nie SOR) */""")
rep("""      C=nb2C[k]={lat:p.lat,lon:p.lon,at:Date.now(),L:(j.elements||[]).map(e=>{const t=e.tags||{};return {id:e.id,kind:k,lat:e.lat??(e.center&&e.center.lat),lon:e.lon??(e.center&&e.center.lon),name:t.name||''}}).filter(x=>x.lat!=null)}}""",
    """      C=nb2C[k]={lat:p.lat,lon:p.lon,at:Date.now(),L:(j.elements||[]).map(e=>{const t=e.tags||{};return {id:e.id,kind:k,lat:e.lat??(e.center&&e.center.lat),lon:e.lon??(e.center&&e.center.lon),name:t.name||'',oh:D.oh?t.opening_hours:undefined}}).filter(x=>x.lat!=null)}}""")
rep("""  const it=A[0],nm=it.o.name||D.one,drv=route&&!window.preview&&!window.browse;""",
    """  const now=()=>nowT()*1000,pk=D.oh?ohPick(A,now):{it:A[0],i:0,shut:false},V1=pk.i?D.v[3]:D.v[1],ohs=D.oh?ohStr(pk.it.o.oh,now()):'',it=pk.it,nm=it.o.name||D.one,drv=route&&!window.preview&&!window.browse;   // Wersja 626: czynne teraz (szpital – zawsze najbliższy)""")
rep("""    if(drv&&k==='pharm'){if(rerouting)return 'Chwileczkę, wyznaczam trasę.';pdAddStop(it.o,nm);return 'Dodaję przystanek: '+nm+', '+sayDist(it.d)+' stąd.'}
    nbGo(it.o,nm);voiceGo(true);return 'Wyznaczam trasę: '+nm+', '+sayDist(it.d)+' stąd.';
  }
  evToast(D.v[0]+' w pobliżu',nm+' · '+fmtD(it.d)+' stąd',drv?""",
    """    const x=pk.i?' '+D.v[4]+' są teraz zamknięte.':pk.shut?' Teraz może być '+D.v[5]+'.':'';
    if(drv&&k==='pharm'){if(rerouting)return 'Chwileczkę, wyznaczam trasę.';pdAddStop(it.o,nm);return 'Dodaję przystanek: '+nm+', '+sayDist(it.d)+' stąd.'+x}
    nbGo(it.o,nm);voiceGo(true);return 'Wyznaczam trasę: '+nm+', '+sayDist(it.d)+' stąd.'+x;
  }
  evToast(D.v[0]+' w pobliżu',nm+' · '+fmtD(it.d)+' stąd'+(ohs?' · '+ohs:''),drv?""")
rep("""  return (it.o.name?D.v[1]+': '+nm+', ':D.v[1]+' jest ')+sayDist(it.d)+' stąd.';
}""","""  return (it.o.name?V1+': '+nm+', ':V1+' jest ')+sayDist(it.d)+' stąd.'+(pk.shut?' Teraz może być '+D.v[5]+'.':'');
}""")
rep('<span id="ver">wersja 625<','<span id="ver">wersja 626<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
