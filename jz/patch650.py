# Wersja 650: lista „Przed nami” – przystanek po drodze z nazwą („Przystanek: Orlen”) i, gdy ma godziny otwarcia, „zamknięte, gdy dojedziemy”
# w chwili dojazdu; przystanki z planera i z list („Po drodze”, ikonki na mapie) niosą numer obiektu OSM albo godziny
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    {const rest=['via','via2','via3'].filter(k=>F[k].pt).map(k=>({lat:F[k].pt.lat,lon:F[k].pt.lon,label:F[k].pt.label})),ord=[];let cur=a;""",
    """    {const rest=['via','via2','via3'].filter(k=>F[k].pt).map(k=>({lat:F[k].pt.lat,lon:F[k].pt.lon,label:F[k].pt.label,osm:F[k].pt.osm,oh:F[k].pt.oh})),ord=[];let cur=a;   // 650: godziny otwarcia przystanku""")
rep("""  const s={lat:o.lat,lon:o.lon,label:nm},al=o.ra""","""  const s={lat:o.lat,lon:o.lon,label:nm,oh:o.oh,osm:o.osm},al=o.ra""")   # 650
rep("""      const b=document.createElement('b');b.textContent=via?'Przystanek po drodze':n.vb;T.append(b);
      if(it.st.type==='arrive'){const sm=document.createElement('small');T.append(sm);ar={S:sm,dest:!via};slArrUpd(ar,it.al)}   // Wersja 290: godzina przyjazdu; 512: dest – cel podróży""",
    """      let vp=null;if(via){const p=routeAt(route,it.al);let bd=300;for(const q of viaList){const d=dist(p[0],p[1],q.lat,q.lon);if(d<bd){bd=d;vp=q}}}   // Wersja 650: który przystanek (najbliższy końcowi odcinka, do 300 m)
      const b=document.createElement('b');b.textContent=via?(vp&&vp.label?'Przystanek: '+(String(vp.label).split(',')[0].trim()||vp.label):'Przystanek po drodze'):n.vb;T.append(b);
      if(it.st.type==='arrive'){const sm=document.createElement('small');T.append(sm);ar={S:sm,dest:!via,v:vp};slArrUpd(ar,it.al)}   // Wersja 290: godzina przyjazdu; 512: dest – cel podróży""")
rep("""  if(a.dest&&endPt&&(endPt.oh||endPt.osm)){const E=endPt,S=a.S,tx=S.textContent,ea=nowT()*1000+Math.max(0,routeT(route,xal)-routeT(route,al))*1000;   // Wersja 649: cel zamknięty w chwili przyjazdu
    ohFetch(E).then(z=>{if(!z||endPt!==E||!S.isConnected||S.textContent!==tx)return;""",
    """  const E=a.dest?endPt:a.v;   // 650: także przystanek po drodze
  if(E&&(E.oh||E.osm)){const S=a.S,tx=S.textContent,ea=nowT()*1000+Math.max(0,routeT(route,xal)-routeT(route,al))*1000;   // Wersja 649: cel zamknięty w chwili przyjazdu
    ohFetch(E).then(z=>{if(!z||(a.dest?endPt!==E:!viaList.includes(E))||!S.isConnected||S.textContent!==tx)return;""")
rep('<span id="ver">wersja 649<','<span id="ver">wersja 650<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
