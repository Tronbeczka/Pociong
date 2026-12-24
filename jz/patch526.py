# Wersja 526: głos – luki w rozumieniu poleceń (dotąd „Nie rozumiem”): „zatankuj”/„tankuj” – stacje paliw; samo „do domu”, „do pracy”,
# „dom”, „praca” – jak „jedź do domu” (bez zapisanego adresu i z ulubionym o tej nazwie – nadal ulubione); „jak szybko jedziemy” –
# prędkość; „jak długo jeszcze” – dojazd; powitania („cześć”, „dzień dobry”…) – odpowiedź z przykładem; samo „dodaj przystanek” – podpowiedź
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("|zatankowa|tankowa|benzyn|","|zatankowa|tankowa|tankuj|benzyn|")
rep("(?:do\\s+)?(domu|dom|pracy|praca)$/))){   // Wersja 319",
    "(?:do\\s+)?(domu|dom|pracy|praca)$/))||/^(?:do\\s+)?(?:domu|dom|pracy|praca)$/.test(t)&&((/^(?:do\\s+)?dom/.test(t)?places.home:places.work)||!favMatch(t))&&(m=t.match(/^(?:do\\s+)?(domu|dom|pracy|praca)$/))){   /* 526: także samo „do domu”, „dom”, „praca” */   // Wersja 319")
rep("}else if(/(jak szybko jad|z jaką prędkością|","}else if(/(jak szybko jad|^jak szybko(?: jedzi\\S*| jedzie\\S*)?$|z jaką prędkością|")
rep("|^daleko(?: jeszcze| do celu)?$|","|^daleko(?: jeszcze| do celu)?$|^jak (?:długo|dlugo)(?: jeszcze)?(?: jedziemy| będziemy jechać| bedziemy jechac| do celu)?$|")
rep("    }else if(/^(dziękuję|dziekuje|dzięki|dzieki|dziękuję bardzo|dziekuje bardzo|dzięki wielkie|dzieki wielkie)$/.test(t)){reply('Proszę bardzo.')   // Wersja 404",
    """    }else if(/^(dziękuję|dziekuje|dzięki|dzieki|dziękuję bardzo|dziekuje bardzo|dzięki wielkie|dzieki wielkie)$/.test(t)){reply('Proszę bardzo.')   // Wersja 404
    }else if(/^(?:cześć|czesc|hej|hejka|siema|siemka|halo|witaj|witam|elo|dzień dobry|dzien dobry|dobry wieczór|dobry wieczor|dobranoc)$/.test(t)){   /* Wersja 526: powitania – odpowiedź z przykładem (dotąd „Nie rozumiem”) */
      const g=/^dzie/.test(t)?'Dzień dobry!':/^dobry/.test(t)?'Dobry wieczór!':/^dobranoc/.test(t)?'Dobranoc!':'Cześć!';
      reply(g+' '+(route&&!window.planPend&&!window.planMap&&!window.preview?'Powiedz na przykład „co przed nami” albo „pomoc”.':'Powiedz na przykład „jedź do domu” albo „pomoc”.'))
    }else if(/^(?:(?:dodaj|dołóż|doloz)\\s+)?(?:przystanek|postój|postoj)$/.test(t)){   /* 526: samo „dodaj przystanek” – podpowiedź */
      reply(!route||window.preview||!endPt?'Najpierw wyznacz trasę – przystanek dopiszę do niej.':'Gdzie? Powiedz na przykład „dodaj przystanek w Opolu” albo „stacja paliw po drodze”.')""")
rep('<span id="ver">wersja 525<','<span id="ver">wersja 526<')
open(dst,'w').write(s);print('zapisano',dst)
