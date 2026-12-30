# Wersja 694: ograniczenia prędkości według kraju (obrysy 691) – autostrada bez tagu maxspeed: Polska 140, Czechy, Słowacja, Austria, Węgry, Słowenia 130,
# Szwajcaria 120, Litwa 130 (listopad–marzec 110), Niemcy – bez ograniczenia (bez znaku); limit domyślny „poza zabudową” (szary znak, gdy mapa nie podaje
# limitu): Niemcy i Austria 100, Szwajcaria 80, pozostałe 90; drogi szybkiego ruchu bez tagu za granicą – bez domyślnego znaku (autostrada czy droga
# ekspresowa – różne limity); poza obsługiwanymi krajami – jak dotąd (polskie)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function spEntry(t,pts){""","""function limMw(cc,ref){   // Wersja 694: domyślny limit autostrady bez tagu maxspeed według kraju (0 – bez ograniczenia); kraj nieznany – oznaczenie D…/M… → 130, inaczej 140
  if(cc==='DE')return 0;if(cc==='CH')return 120;
  if(cc==='LT'){const m=new Date().getMonth();return m>=10||m<=2?110:130}
  if(cc==='CZ'||cc==='SK'||cc==='AT'||cc==='HU'||cc==='SI')return 130;if(cc==='PL')return 140;
  return /^(D|M)\\s?\\d{1,2}\\b/.test(ref||'')?130:140;
}
function limDefCtry(cc,k,urb){   // Wersja 694: limit domyślny (szary znak) według kraju, klasy drogi z mapy (mw – szybkiego ruchu) i zabudowy; null – bez znaku
  if(k==='mw')return !cc||cc==='PL'?120:null;   // za granicą: autostrada czy droga ekspresowa – różne limity, bez zgadywania
  if(urb||k==='rs')return 50;
  return cc==='DE'||cc==='AT'?100:cc==='CH'?80:90;
}
function spEntry(t,pts,cc){   // 694: cc – kraj drogi (domyślny limit autostrady)""")
rep("""  const mv=t.maxspeed?parseMaxL(t.maxspeed):(t.highway==='motorway'?(/^(D|M)\\s?\\d{1,2}\\b/.test(t.ref||'')?130:140):null);""",
    """  const mv=t.maxspeed?parseMaxL(t.maxspeed):(t.highway==='motorway'?limMw(cc,t.ref):null);   // 694: według kraju""")
rep("""    const e=spEntry(t,w.geometry.map(g=>[(g.lon-lon)*kx,(g.lat-lat)*111195]));if(e)SP.push(e);""",
    """    const gm=w.geometry[w.geometry.length>>1],cc=t.highway==='motorway'&&!t.maxspeed?ctryAt(gm.lat,gm.lon):null;   // 694: kraj – tylko gdy potrzebny (autostrada bez tagu)
    const e=spEntry(t,w.geometry.map(g=>[(g.lon-lon)*kx,(g.lat-lat)*111195]),cc);if(e)SP.push(e);""")
rep("""  if(k==='mw'){limDefV=120;return limDefV}""","""  const cc=ctryAt(p.lat,p.lon);   // 694: kraj
  if(k==='mw'){limDefV=limDefCtry(cc,'mw',false);return limDefV}""")
rep("""  limDefV=nb>=6?50:(k==='rs'?50:90);return limDefV;""","""  limDefV=limDefCtry(cc,k,nb>=6);return limDefV;   // 694: poza zabudową – według kraju""")
rep('<span id="ver">wersja 693<','<span id="ver">wersja 694<')
open(dst,'w').write(s);print('zapisano',dst)
