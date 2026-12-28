# Wersja 625: „Po drodze” (w czasie jazdy z trasą) – przy stacjach paliw, ładowarkach i MOP-ach godziny otwarcia w chwili, gdy tam dojedziemy
# („otwarte do 22:00”, „otwarte całą dobę”, „zamknięte, gdy dojedziemy – otwarcie jutro o 06:00”); przy parkingach przy celu – w chwili przyjazdu do celu
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep(r"""function ohTxt(st,ms){   // „otwarte do 22:00”, „otwarte do północy”, „zamknięte – otwarcie o 06:00 / jutro o 06:00 / w poniedziałek o 08:00”, „otwarte całą dobę”
  if(!st)return '';if(st.all)return 'otwarte całą dobę';
  const a=st.at;if(a==null)return st.open?'otwarte':'zamknięte';""",r"""function ohTxt(st,ms,arr){   // „otwarte do 22:00”, „otwarte do północy”, „zamknięte – otwarcie o 06:00 / jutro o 06:00 / w poniedziałek o 08:00”, „otwarte całą dobę”; arr (625) – ms to chwila przyjazdu: „zamknięte, gdy dojedziemy”
  if(!st)return '';if(st.all)return 'otwarte całą dobę';
  const a=st.at,Z=arr?'zamknięte, gdy dojedziemy':'zamknięte';if(a==null)return st.open?'otwarte':Z;""")
rep(r"""  if(mid&&k===1)return 'zamknięte – otwarcie o\u00a0północy';
  return 'zamknięte – otwarcie '+(k<=0?'':k===1?'jutro ':OH_DN[d.getDay()]+' ')+'o\u00a0'+ohHM(a);""",r"""  if(mid&&k===1)return Z+' – otwarcie o\u00a0północy';
  return Z+' – otwarcie '+(k<=0?'':k===1?'jutro ':OH_DN[d.getDay()]+' ')+'o\u00a0'+ohHM(a);""")
rep(r"""function ohMark(el,s,ms){   // dopisuje do el „ · otwarte do 22:00” (zielone) albo „ · zamknięte – otwarcie o 06:00” (czerwone); zwraca ten tekst ('' – nie wiadomo)
  let st=null;try{st=ohState(ohP(s),ms)}catch(e){}
  const t=ohTxt(st,ms);if(!t)return '';""",r"""function ohMark(el,s,ms,arr){   // dopisuje do el „ · otwarte do 22:00” (zielone) albo „ · zamknięte – otwarcie o 06:00” (czerwone); zwraca ten tekst ('' – nie wiadomo)
  let st=null;try{st=ohState(ohP(s),ms)}catch(e){}
  const t=ohTxt(st,ms,arr);if(!t)return '';""")
rep(r"""name:(t.name||t.brand)||'',fee:t.fee,cap:t.capacity}}).filter(x=>x.lat!=null);
    poi=poi.filter(x=>x.kind!=='mop'||poiSide(R,x));""",r"""name:(t.name||t.brand)||'',fee:t.fee,cap:t.capacity,oh:t.opening_hours}}).filter(x=>x.lat!=null);   // 625: godziny otwarcia
    poi=poi.filter(x=>x.kind!=='mop'||poiSide(R,x));""")
rep(r"""      const tb=document.createElement('b'),ts=document.createElement('small');tb.textContent=nm;ts.textContent=sub;tx.append(tb,ts);
      tx.onclick=()=>{pdClose();placePick({title:nm,sub,label:nm,lat:o.lat,lon:o.lon})};
      const a=document.createElement('button');a.type='button';a.className='add';
      if(c.k==='parking')""",r"""      const tb=document.createElement('b'),ts=document.createElement('small');tb.textContent=nm;ts.textContent=sub;tx.append(tb,ts);
      let oht='';if(o.oh){const e=xEtaS(route,c.k==='parking'?route.len:o.ra.al);if(e!=null)oht=ohMark(ts,o.oh,e*1000,1)}   // Wersja 625: godziny otwarcia, gdy tam dojedziemy
      tx.onclick=()=>{pdClose();placePick({title:nm,sub:sub+(oht?' · '+oht:''),label:nm,lat:o.lat,lon:o.lon,oh:o.oh})};
      const a=document.createElement('button');a.type='button';a.className='add';
      if(c.k==='parking')""")
rep('<span id="ver">wersja 624<','<span id="ver">wersja 625<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
