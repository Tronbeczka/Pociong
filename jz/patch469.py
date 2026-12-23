# Wersja 469: karta „Awaria przejazdu” jak „Gdzie jestem”: współrzędne w ramce z podpisem („Współrzędne przejazdu”), rodzaj przejazdu
# i odległość od auta; przyciski „Udostępnij współrzędne” i „Powiadom kierowców w aplikacji” z ikonami
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""oraz współrzędne:</div><div class="xr"><span class="xn"><b>'+ll+'</b></span></div>'""",
"""oraz współrzędne:</div><div class="whr"><div><small>Współrzędne przejazdu</small><b class="ll">'+ll+'</b></div>'
   +((k=>k?'<div><small>Rodzaj</small><b>'+k+(last?' · '+fmtKm(dist(last.lat,last.lon,c.lat,c.lon))+' stąd':'')+'</b></div>':last?'<div><small>Odległość</small><b>'+fmtKm(dist(last.lat,last.lon,c.lat,c.lon))+' stąd</b></div>':'')(c.nb?'bez zapór i świateł':c.br&&c.br!=='no'?'z zaporami':c.li==='yes'?'ze światłami':''))+'</div>'   /* Wersja 469: jak „Gdzie jestem” */""")
rep("""   +'<button type="button" id="xShr">Udostępnij współrzędne</button><button type="button" id="xRep">Powiadom kierowców w aplikacji</button><button type="button" id="xBoardX">Zamknij</button>';""",
"""   +'<button type="button" id="xShr">'+icoSvg('share')+'<span>Udostępnij współrzędne</span></button><button type="button" id="xRep">'+icoSvg('megaphone')+'<span>Powiadom kierowców w aplikacji</span></button><button type="button" id="xBoardX">Zamknij</button>';""")
rep('<span id="ver">wersja 468<','<span id="ver">wersja 469<')
open(dst,'w').write(s);print('zapisano',dst)
