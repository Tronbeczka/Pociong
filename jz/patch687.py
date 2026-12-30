# Wersja 687: ograniczenia prędkości za granicą – parser limitów zna domyślne wartości krajów sąsiednich zapisane w OSM jako maxspeed=CZ:urban, SK:motorway,
# DE:rural, HU:trunk, AT:rural, LT:rural, SI:trunk… (wartości z wiki OSM „Default speed limits”; dotąd takie drogi dostawały polski limit domyślny),
# „none” / „DE:motorway” (bez ograniczenia, np. niemiecka autostrada) – bez znaku zamiast domyślnych 120; autostrada bez tagu z oznaczeniem D… (Czechy,
# Słowacja) albo M… (Węgry) – 130 zamiast polskich 140; limity przy fotoradarach – bez zmian
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  const d={'pl:urban':50,'pl:rural':90,'pl:expressway':120,'pl:motorway':140,'urban':50,'rural':90,'walk':20,'living_street':20};""",
    """  const d={'pl:urban':50,'pl:rural':90,'pl:expressway':120,'pl:motorway':140,'urban':50,'rural':90,'walk':20,'living_street':20,
    // Wersja 687: domyślne limity krajów sąsiednich (wiki OSM „Default speed limits”)
    'cz:urban':50,'cz:rural':90,'cz:living_street':20,'cz:pedestrian_zone':20,'cz:urban_motorway':80,'cz:urban_trunk':80,'cz:trunk':110,'cz:motorroad':110,'cz:motorway':130,
    'sk:urban':50,'sk:rural':90,'sk:living_street':20,'sk:trunk':90,'sk:motorway':130,'sk:motorway_urban':90,
    'de:urban':50,'de:rural':100,'de:bicycle_road':30,'at:urban':50,'at:rural':100,'at:motorway':130,
    'hu:urban':50,'hu:rural':90,'hu:living_street':20,'hu:trunk':110,'hu:motorway':130,'lt:urban':50,'lt:rural':90,
    'si:urban':50,'si:rural':90,'si:trunk':110,'si:motorway':130};""")
rep("""function parseMax(v){""","""function parseMaxL(v){   // Wersja 687: limit drogi – jak parseMax, ale „none” i „DE:motorway” (bez ograniczenia) → 0
  const s=String(v).trim().toLowerCase();return s==='none'||s==='de:motorway'?0:parseMax(v);
}
function parseMax(v){""")
rep("""  const mv=t.maxspeed?parseMax(t.maxspeed):(t.highway==='motorway'?140:null);""",
    """  const mv=t.maxspeed?parseMaxL(t.maxspeed):(t.highway==='motorway'?(/^(D|M)\\s?\\d{1,2}\\b/.test(t.ref||'')?130:140):null);   // 687: bez ograniczenia → 0; autostrady D… (Czechy, Słowacja) i M… (Węgry) – 130""")
rep("""vf:f?parseMax(f):null,vb:b?parseMax(b):null""","""vf:f?parseMaxL(f):null,vb:b?parseMaxL(b):null""")
rep("""  if(v==null){const dv=limDefault(p);if(dv!=null){v=dv;imp=true}}   // brak tagu maxspeed: przepisy domyślne (zabudowa 50, poza nią 90)""",
    """  if(v===0){limV=null;limShow=0;limImp=false;overSince=0;$('lim').style.display='none';$('lim').classList.remove('imp');$('speed').classList.remove('over');return}   // Wersja 687: droga bez ograniczenia (np. niemiecka autostrada) – bez znaku
  if(v==null){const dv=limDefault(p);if(dv!=null){v=dv;imp=true}}   // brak tagu maxspeed: przepisy domyślne (zabudowa 50, poza nią 90)""")
rep("""  const v=spPick(D,x,y,hd,16);return v==null?null:v;   // droga bez tagu: nie zapowiadamy zmiany limitu""",
    """  const v=spPick(D,x,y,hd,16);return v==null||v===0?null:v;   // droga bez tagu: nie zapowiadamy zmiany limitu; 687: bez ograniczenia – też nie""")
rep('<span id="ver">wersja 686<','<span id="ver">wersja 687<')
open(dst,'w').write(s);print('zapisano',dst)
