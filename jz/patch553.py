# Wersja 553: głos – „zapory nie działają”, „rogatki się nie zamykają”, „światła na przejeździe nie działają”, „awaria przejazdu”, „przejazd nie
# działa” – pytanie „Zgłosić awarię przejazdu?” (najbliższego, do 400 m) z przyciskami i odpowiedzią głosem; zgłoszenie dopiero po
# potwierdzeniu, przy zgłoszeniu przypomnienie o 112 i numerze z tabliczki (dotąd „Nie rozumiem” – działało tylko „zgłoś awarię przejazdu”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("    }else if((m=t.match(/^(?:jest |tu jest |tutaj jest |uwaga |uwaga na )?(policja|radiowóz|",
    """    }else if(/^(?:tu |tutaj )?(?:(?:zapory|zapora|rogatki|rogatka|szlaban|szlabany)(?: na przejeździe| na przejezdzie| przejazdu)?|(?:sygnalizacja|światła|swiatla|sygnały|sygnaly)(?: na przejeździe| na przejezdzie| przejazdu| kolejowe)) (?:nie działają|nie dzialaja|nie działa|nie dziala|się nie zamykają|sie nie zamykaja|się nie zamyka|sie nie zamyka|nie opadają|nie opadaja|są zepsute|sa zepsute|nie świecą|nie swieca)$|^(?:awaria|uszkodzony|zepsuty) (?:przejazdu|przejazd)(?: kolejowego| kolejowy)?$|^przejazd(?: kolejowy)? (?:nie działa|nie dziala|jest zepsuty|uszkodzony)$/.test(t)){   /* Wersja 553: awaria przejazdu – pytanie, czy zgłosić */
      const c=nearestX(400),go=()=>{reportEvent('xfail',c?{lat:c.lat,lon:c.lon}:undefined)};
      evToast('🚦 Zgłosić awarię '+(c?'najbliższego przejazdu':'przejazdu w tym miejscu')+'?','Gdy ktoś utknął na torach albo grozi wypadek – dzwoń pod 112 i podaj numer z tabliczki przy przejeździe.',[['Zgłoś',go],['Nie',()=>{}]],15000);
      reply('Zgłosić awarię '+(c?'najbliższego przejazdu':'przejazdu w tym miejscu')+'?')
    }else if((m=t.match(/^(?:jest |tu jest |tutaj jest |uwaga |uwaga na )?(policja|radiowóz|""")
rep('<span id="ver">wersja 552<','<span id="ver">wersja 553<')
open(dst,'w').write(s);print('zapisano',dst)
