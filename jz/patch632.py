# Wersja 632: miejsca z list („W pobliżu”, „Po drodze”), ulubione i ostatnie cele pamiętają numer obiektu OpenStreetMap – godziny otwarcia
# także w podglądzie zapisanego miejsca i w planerze („Cel: …”) przy celu z ulubionych, z ostatnich celów i z „Prowadź” na liście „W pobliżu”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""fee:t.fee,cap:t.capacity,oh:t.opening_hours,ev:t.amenity==='charging_station'?evInfo(t):''}}).filter(x=>x.lat!=null);""",
    """fee:t.fee,cap:t.capacity,oh:t.opening_hours,ev:t.amenity==='charging_station'?evInfo(t):'',osm:osmId(e)}}).filter(x=>x.lat!=null);""",2)   # 632
rep("""tx.onclick=()=>{pdClose();placePick({title:nm,sub:sub+(oht?' · '+oht:''),label:nm,lat:o.lat,lon:o.lon,oh:o.oh})};""",
    """tx.onclick=()=>{pdClose();placePick({title:nm,sub:sub+(oht?' · '+oht:''),label:nm,lat:o.lat,lon:o.lon,oh:o.oh,osm:o.osm})};""",2)
rep("""  pdClose();window.browseIt={title:nm,sub:'',label:nm,lat:o.lat,lon:o.lon};$('brwGo').onclick();""",
    """  pdClose();window.browseIt={title:nm,sub:'',label:nm,lat:o.lat,lon:o.lon,oh:o.oh,osm:o.osm};$('brwGo').onclick();   // 632: godziny otwarcia celu""")
rep("""favs.unshift({title:ti,sub:'',label:lab,lat:F.to.pt.lat,lon:F.to.pt.lon});""","""favs.unshift({title:ti,sub:'',label:lab,lat:F.to.pt.lat,lon:F.to.pt.lon,osm:osmOk(F.to.pt.osm)});""")
rep("""favs.unshift({title:it.title,sub:it.sub||'',label:it.label,lat:it.lat,lon:it.lon});""","""favs.unshift({title:it.title,sub:it.sub||'',label:it.label,lat:it.lat,lon:it.lon,osm:osmOk(it.osm)});""")
rep("""sp.onclick=()=>{$('srchBox').style.display='none';placePick({title:ti,sub,label:r.label,lat:r.lat,lon:r.lon})};""",
    """sp.onclick=()=>{$('srchBox').style.display='none';placePick({title:ti,sub,label:r.label,lat:r.lat,lon:r.lon,osm:osmOk(r.osm)})};""")
rep("""places.recent=[{label:F.to.el.value,lat:b.lat,lon:b.lon}]""","""places.recent=[{label:F.to.el.value,lat:b.lat,lon:b.lon,osm:osmOk(b.osm)}]""")   # 632: numer obiektu OSM (godziny otwarcia); brak – pole pominięte w zapisie
rep("// ---- Wersja 627: podgląd miejsca – godziny otwarcia (OpenStreetMap) nad „Prowadź tutaj” ----\n",r"""// ---- Wersja 632: numer obiektu OSM („N123”, „W45”, „R6”) – z odpowiedzi Overpass i do zapisu (ulubione, ostatnie cele) ----
function osmId(e){const k=e&&({node:'N',way:'W',relation:'R'})[e.type];return k&&/^\d{1,12}$/.test(String(e.id))?k+e.id:undefined}
function osmOk(x){return typeof x==='string'&&/^[NWR]\d{1,12}$/.test(x)?x:undefined}
// ---- Wersja 627: podgląd miejsca – godziny otwarcia (OpenStreetMap) nad „Prowadź tutaj” ----
""")
rep('<span id="ver">wersja 631<','<span id="ver">wersja 632<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
