# Wersja 661: mapa w czasie jazdy – ikonka stacji, ładowarki albo parkingu przygaszona, gdy miejsce będzie zamknięte, zanim dojedziemy (godziny z OpenStreetMap)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  for(const it of PO)icPut(icSprite('poi:'+it.kind,it.u,poiGfx,it.kind),it.x,it.y);\n",
    "  for(const it of PO){const sh=poiShut(it.o),ga=mx.globalAlpha;if(sh)mx.globalAlpha=ga*.42;icPut(icSprite('poi:'+it.kind,it.u,poiGfx,it.kind),it.x,it.y);if(sh)mx.globalAlpha=ga}   // 661: zamknięte – przygaszone\n")
rep("function poiGfx(c,u,kind){",
r"""function poiShut(o){   // Wersja 661: stacja, ładowarka, MOP albo parking zamknięte w chwili dojazdu (parking – przy celu); wynik pamiętany 30 s; bez godzin – nie
  if(!o||!o.oh||!route||!route.pts||route.pts.length<2)return false;
  const now=Date.now(),c=o.ohS;if(c&&c.sid===route.sid&&now-c.t<30000)return c.v;
  let v=false;
  try{let al;
    if(o.kind==='parking')al=route.len;
    else{if(!o.ra||o.ra.sid!==route.sid){const m=projRoute(route,o.lat,o.lon,0,route.pts.length-2);o.ra={sid:route.sid,al:m.along,off:m.off}}al=o.ra.al}
    const e=xEtaS(route,al);v=e!=null&&ohShut(o.oh,e*1000)}catch(e){}
  o.ohS={sid:route.sid,t:now,v};return v;
}
function poiGfx(c,u,kind){""")
rep("    row('Parking','Przy celu podróży.',at(1.6,22,22,c=>poiGfx(c,8.5,'parking'))),\n    row('Stacja paliw','',at(1.6,22,22,c=>poiGfx(c,8.5,'fuel'))),\n    row('Ładowarka do aut elektrycznych','',at(1.6,22,22,c=>poiGfx(c,8.5,'charge'))),",
    "    row('Parking','Przy celu podróży. Przygaszony – zamknięty, gdy dojedziemy.',at(1.6,22,22,c=>poiGfx(c,8.5,'parking'))),\n"
    "    row('Stacja paliw','Przygaszona – zamknięta, gdy dojedziemy (godziny z OpenStreetMap).',at(1.6,22,22,c=>poiGfx(c,8.5,'fuel'))),\n"
    "    row('Ładowarka do aut elektrycznych','Przygaszona – zamknięta, gdy dojedziemy.',at(1.6,22,22,c=>poiGfx(c,8.5,'charge'))),")
rep('<span id="ver">wersja 660<','<span id="ver">wersja 661<')
open(dst,'w').write(s);print('zapisano',dst)
