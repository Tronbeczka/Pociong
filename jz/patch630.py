# Wersja 630: „W pobliżu” (bez trasy) – także apteki (do 3 km) z godzinami otwarcia („otwarte do 20:00”, „zamknięte – otwarcie o 08:00”,
# „otwarte całą dobę”) i przyciskiem „Prowadź”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NB_CAT=[['fuel','Stacje paliw','fuel','Stacja paliw'],['charge','Ładowarki','bolt','Ładowarka'],['parking','Parkingi','park','Parking']];""",
    """const NB_CAT=[['fuel','Stacje paliw','fuel','Stacja paliw'],['charge','Ładowarki','bolt','Ładowarka'],['parking','Parkingi','park','Parking'],['pharm','Apteki','pill','Apteka']];   // 630: apteki""")
rep("""nwr(around:1000,'+la+','+lo+')[amenity=parking][access!~"private|customers|no"];);out center tags;';
  nbLoad.busy=fetchOverpass(q).then(j=>{
    const L=(j.elements||[]).map(e=>{const t=e.tags||{};return {id:e.id,kind:t.amenity==='fuel'?'fuel':t.amenity==='charging_station'?'charge':'parking',""",
    """nwr(around:1000,'+la+','+lo+')[amenity=parking][access!~"private|customers|no"];nwr(around:3000,'+la+','+lo+')[amenity=pharmacy];);out center tags;';   // 630: apteki
  nbLoad.busy=fetchOverpass(q).then(j=>{
    const L=(j.elements||[]).map(e=>{const t=e.tags||{};return {id:e.id,kind:t.amenity==='fuel'?'fuel':t.amenity==='charging_station'?'charge':t.amenity==='pharmacy'?'pharm':'parking',""")
rep("""w.textContent='Szukam stacji, ładowarek i parkingów w pobliżu…';""","""w.textContent='Szukam stacji, ładowarek, parkingów i aptek w pobliżu…';""")
rep("""w.textContent='W pobliżu nie ma stacji, ładowarek ani parkingów na mapie.';""","""w.textContent='W pobliżu nie ma stacji, ładowarek, parkingów ani aptek na mapie.';""")
rep('<span id="ver">wersja 629<','<span id="ver">wersja 630<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
