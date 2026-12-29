# Wersja 649: lista „Przed nami” – przy celu podróży (z godzinami otwarcia z OpenStreetMap), gdy w chwili przyjazdu będzie zamknięty:
# „przyjazd ok. 20:05 · zamknięte, gdy dojedziemy”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  a.S.textContent='przyjazd ok. '+hmR(am)+gs;   // Wersja 510: jak dolny pasek (zaokrąglona do minuty)
}""","""  a.S.textContent='przyjazd ok. '+hmR(am)+gs;   // Wersja 510: jak dolny pasek (zaokrąglona do minuty)
  if(a.dest&&endPt&&(endPt.oh||endPt.osm)){const E=endPt,S=a.S,tx=S.textContent,ea=nowT()*1000+Math.max(0,routeT(route,xal)-routeT(route,al))*1000;   // Wersja 649: cel zamknięty w chwili przyjazdu
    ohFetch(E).then(z=>{if(!z||endPt!==E||!S.isConnected||S.textContent!==tx)return;let st=null;try{st=ohState(ohP(z),ea)}catch(e){}if(st&&!st.open)S.textContent=tx+' · zamknięte, gdy dojedziemy'}).catch(()=>{})}
}""")
rep('<span id="ver">wersja 648<','<span id="ver">wersja 649<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
