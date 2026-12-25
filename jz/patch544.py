# Wersja 544: głos – „ile do przystanku?”, „jak daleko do następnego przystanku?”, „kiedy przystanek?”, „kiedy dojedziemy do przystanku?”
# – droga i czas do najbliższego przystanku na trasie (dotąd: od wersji 533 szukanie miejsca o nazwie „przystanku”, a „kiedy dojedziemy
# do przystanku” – czas dojazdu do celu); bez przystanków na trasie – podpowiedź
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  function backV(){const r=window.backClose",
    """  function viaV(){   /* Wersja 544: droga i czas do najbliższego przystanku na trasie (viaList[0] – ten sam, który śledzi routeUpdate) */
    if(!route||!endPt||window.preview||window.browse||!route.pts||route.pts.length<2)return 'Nie ma wyznaczonej trasy';
    const v=(viaList||[])[0];if(!v)return 'Na trasie nie ma przystanków. Powiedz na przykład „dodaj przystanek w Opolu”.';
    const q=projRoute(route,v.lat,v.lon,0,route.pts.length-2),al=route.along||0,va=Math.max(al,q.along);
    const rem=Math.max(0,va-al),mins=Math.max(1,Math.round((routeT(route,va)-routeT(route,al))/60));
    if(rem<40)return 'Jesteśmy przy przystanku.';
    const r=Math.round(rem/100)/10,zw=Math.round(rem/10)*10<1000||r%1?'zostało':plF(r,'został','zostały','zostało');
    const hh=Math.floor(mins/60),mm=mins%60,mw=n=>n+(n===1?' minuty':' minut'),tt=hh?hh+(hh===1?' godziny':' godzin')+(mm?' i '+mw(mm):''):mw(mins);
    return 'Do przystanku '+zw+' '+kmSay(rem)+', około '+tt+'.'}
  function backV(){const r=window.backClose""")
rep("    }else if((m=t.match(/^(?:jak daleko|ile(?: jeszcze)?(?: (?:kilometrów|kilometrow|km))?)(?: (?:jest|mamy|zostało|zostalo))? do\\s+(.+)$/))&&!/(przejazd|przejeźd|przejezd|pociąg|pociag|fotoradar|radar)/.test(m[1])){   /* Wersja 533 */",
    "    }else if(/^(?:za ile|ile|jak daleko|kiedy|o (?:której|ktorej))(?:\\s|$)/.test(t)&&/(przystan|postoj|postój)/.test(t)&&!/(dodaj|pomiń|pomin|usuń|usun)/.test(t)){reply(viaV())   /* Wersja 544: „ile do przystanku?” */\n"
    "    }else if((m=t.match(/^(?:jak daleko|ile(?: jeszcze)?(?: (?:kilometrów|kilometrow|km))?)(?: (?:jest|mamy|zostało|zostalo))? do\\s+(.+)$/))&&!/(przejazd|przejeźd|przejezd|pociąg|pociag|fotoradar|radar)/.test(m[1])){   /* Wersja 533 */")
rep('<span id="ver">wersja 543<','<span id="ver">wersja 544<')
open(dst,'w').write(s);print('zapisano',dst)
