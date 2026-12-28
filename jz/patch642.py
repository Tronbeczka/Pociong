# Wersja 642: wyniki wyszukiwania (Photon) – rodzaj miejsca przed adresem, np. „apteka · Wrocław, 50-001”, „stacja paliw · …”, „ulica · …”,
# „wieś · …” – łatwiej odróżnić aptekę od ulicy o tej samej nazwie albo miasto od wsi
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep(r"""    return {lat:f.geometry.coordinates[1],lon:f.geometry.coordinates[0],title,sub:[city,p.postcode,p.state].filter(Boolean).join(', '),label:title+(city?', '+city:''),osm};""",
    r"""    const cat=osmCat(p.osm_key,p.osm_value,p.type),adr=[city,p.postcode,p.state].filter(Boolean).join(', ');   // Wersja 642: rodzaj miejsca
    return {lat:f.geometry.coordinates[1],lon:f.geometry.coordinates[0],title,sub:cat?cat+(adr?' · '+adr:''):adr,label:title+(city?', '+city:''),osm};""")
rep("async function geoPhoton(q,b){",r"""// ---- Wersja 642: rodzaj miejsca z klucza OSM (Photon: osm_key, osm_value) po polsku – tylko najczęstsze; reszta bez opisu ----
const OSM_CAT={'amenity=pharmacy':'apteka','amenity=fuel':'stacja paliw','amenity=charging_station':'ładowarka','amenity=parking':'parking','amenity=hospital':'szpital',
  'amenity=clinic':'przychodnia','amenity=doctors':'lekarz','amenity=dentist':'dentysta','amenity=restaurant':'restauracja','amenity=fast_food':'bar szybkiej obsługi',
  'amenity=cafe':'kawiarnia','amenity=bar':'bar','amenity=pub':'pub','amenity=bank':'bank','amenity=atm':'bankomat','amenity=post_office':'poczta','amenity=police':'policja',
  'amenity=fire_station':'straż pożarna','amenity=school':'szkoła','amenity=kindergarten':'przedszkole','amenity=university':'uczelnia','amenity=library':'biblioteka',
  'amenity=place_of_worship':'miejsce kultu','amenity=townhall':'urząd','amenity=courthouse':'sąd','amenity=cinema':'kino','amenity=theatre':'teatr',
  'amenity=marketplace':'targowisko','amenity=car_wash':'myjnia','amenity=car_rental':'wypożyczalnia aut','amenity=toilets':'toaleta','amenity=veterinary':'weterynarz',
  'amenity=bus_station':'dworzec autobusowy','amenity=ferry_terminal':'przeprawa promowa','amenity=community_centre':'dom kultury',
  'shop=supermarket':'supermarket','shop=convenience':'sklep spożywczy','shop=bakery':'piekarnia','shop=butcher':'sklep mięsny','shop=car':'salon samochodowy',
  'shop=car_repair':'warsztat samochodowy','shop=car_parts':'części samochodowe','shop=tyres':'opony','shop=doityourself':'market budowlany','shop=hardware':'sklep żelazny',
  'shop=mall':'centrum handlowe','shop=department_store':'dom towarowy','shop=clothes':'odzież','shop=shoes':'obuwie','shop=electronics':'elektronika',
  'shop=florist':'kwiaciarnia','shop=hairdresser':'fryzjer','shop=kiosk':'kiosk','shop=chemist':'drogeria','shop=furniture':'meble','shop=optician':'optyk',
  'shop=alcohol':'sklep monopolowy','shop=books':'księgarnia','shop=pet':'sklep zoologiczny','shop=garden_centre':'centrum ogrodnicze','shop=sports':'sklep sportowy',
  'shop=greengrocer':'warzywniak','shop=bicycle':'sklep rowerowy','shop=mobile_phone':'telefony',
  'tourism=hotel':'hotel','tourism=motel':'motel','tourism=guest_house':'pensjonat','tourism=hostel':'hostel','tourism=apartment':'apartament','tourism=camp_site':'kemping',
  'tourism=museum':'muzeum','tourism=attraction':'atrakcja','tourism=viewpoint':'punkt widokowy','tourism=zoo':'zoo','tourism=theme_park':'park rozrywki',
  'tourism=information':'informacja turystyczna','leisure=park':'park','leisure=sports_centre':'centrum sportowe','leisure=swimming_pool':'basen','leisure=stadium':'stadion',
  'leisure=fitness_centre':'siłownia','leisure=playground':'plac zabaw','leisure=water_park':'aquapark','leisure=ice_rink':'lodowisko',
  'railway=station':'stacja kolejowa','railway=halt':'przystanek kolejowy','highway=bus_stop':'przystanek autobusowy','aeroway=aerodrome':'lotnisko',
  'place=city':'miasto','place=town':'miasto','place=village':'wieś','place=hamlet':'osada','place=suburb':'dzielnica','place=quarter':'osiedle','place=neighbourhood':'osiedle'};
const OSM_HW=/^(motorway|trunk|primary|secondary|tertiary|unclassified|residential|living_street|service|pedestrian|road)$/;
function osmCat(k,v,ty){
  k=String(k||'');v=String(v||'');if(!k)return '';
  if(OSM_CAT[k+'='+v])return OSM_CAT[k+'='+v];
  if(k==='highway'&&OSM_HW.test(v)&&ty!=='house')return 'ulica';
  if(k==='shop'&&v&&v!=='yes')return 'sklep';
  return '';
}
async function geoPhoton(q,b){""")
rep('<span id="ver">wersja 641<','<span id="ver">wersja 642<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
