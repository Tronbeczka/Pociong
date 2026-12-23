# Wersja 449: głos – „jakie przejazdy na trasie”, „lista przejazdów”, „przejazdy przed nami”: ile przejazdów kolejowych zostało i trzy najbliższe
# (odległość, rodzaj zabezpieczenia), np. „Najbliższe: za 1,6 kilometra, z zaporami; za 4,5 kilometra, ze światłami; …”; dotąd tylko liczba
# („ile przejazdów”), a te pytania kończyły się „Nie rozumiem”; przykład w pomocy głosowej
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    }else if(/ile.*przejazd/.test(t)){""","""    }else if(/^(?:jakie|które|ktore)\\s+(?:są\\s+|sa\\s+)?przejazd\\S*(?:\\s+kolejow\\S*)?(?:\\s+(?:na\\s+trasie|przed\\s+nami))?$|^lista\\s+przejazd\\S*(?:\\s+kolejow\\S*)?$|^przejazdy(?:\\s+kolejowe)?\\s+(?:na\\s+trasie|przed\\s+nami)$/.test(t)){reply(xListV())   // Wersja 449
    }else if(/ile.*przejazd/.test(t)){""")
rep("""  function routeV(){""","""  function xListV(){   // Wersja 449: przejazdy na trasie przed nami – ile zostało i trzy najbliższe (odległość, rodzaj zabezpieczenia)
    if(!route||!route.xs)return 'Nie ma wyznaczonej trasy';
    const al=route.along||0,L=[];for(const c of route.xs){let rc=null;try{rc=routeCross(c)}catch(e){}if(rc&&rc.off<20&&rc.along>al-15)L.push({c,d:Math.max(0,rc.along-al)})}
    const n=L.length;if(!n)return 'Na trasie nie zostały już przejazdy kolejowe';
    L.sort((a,b)=>a.d-b.d);
    const ty=c=>c.nb?'bez zapór i świateł':c.br&&c.br!=='no'?'z zaporami':c.li==='yes'?'ze światłami':'',one=x=>'za '+kmSay(x.d,50)+(ty(x.c)?', '+ty(x.c):'');
    if(n===1)return 'Na trasie został 1 przejazd kolejowy – '+one(L[0])+'.';
    return 'Na trasie '+plF(n,'','zostały','zostało')+' '+plN(n,'','przejazdy kolejowe','przejazdów kolejowych')+'. Najbliższe: '+L.slice(0,3).map(one).join('; ')+'.'}
  function routeV(){""")
rep("""'Gdzie jestem?','Kiedy najbliższy pociąg?','Najbliższy przejazd'],""","""'Gdzie jestem?','Kiedy najbliższy pociąg?','Najbliższy przejazd','Jakie przejazdy na trasie?'],""")
rep('<span id="ver">wersja 448<','<span id="ver">wersja 449<')
open(dst,'w').write(s);print('zapisano',dst)
