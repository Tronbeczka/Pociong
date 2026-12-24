# Wersja 528: głos – „wznów trasę” (przerwana trasa sprzed ponownego uruchomienia, jak „Wznów” w okienku – także po jego zniknięciu),
# samo „ostatni cel” (jak „jedź do ostatniego celu”), „historia przejazdów” / „pokaż historię” (lista przejazdów)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("       t=t.slice(0,a.index);raw=raw.slice(0,a.index);reply('Unikam '+(k==='mw'?'autostrad':'dróg płatnych')+'.')}}\n    let m;\n",
    "       t=t.slice(0,a.index);raw=raw.slice(0,a.index);reply('Unikam '+(k==='mw'?'autostrad':'dróg płatnych')+'.')}}\n"
    "    if(/^(?:ostatni|poprzedni)\\S*\\s+(?:cel|celu|miejsce|adres)$/.test(t)){t='jedź do '+t;raw='jedź do '+raw}   /* Wersja 528: samo „ostatni cel” – jak „jedź do ostatniego celu” */\n"
    "    let m;\n")
rep("    }else if(/^((otwórz|otworz|pokaż|pokaz)\\s+)?ustawienia$/.test(t)){openSettings();reply('Ustawienia')   // Wersja 404",
    """    }else if(/^(?:wznów|wznow)(?:\\s+(?:trasę|trase|nawigację|nawigacje|nawigacja|prowadzenie|jazdę|jazde|podróż|podroz))?$/.test(t)){   /* Wersja 528: wznowienie przerwanej trasy głosem */
      if(route&&!window.preview&&!window.browse&&!window.planPend&&!window.planMap){reply('Trasa jest już wyznaczona.');return}
      const R=LSget('resume',null);
      if(!R||!R.to||!(R.to.lat>-90&&R.to.lat<90)||!(Date.now()-R.t<=4*3600000)){reply('Nie ma przerwanej trasy do wznowienia. Powiedz na przykład „jedź do ostatniego celu”.');return}
      {const et=$('evToast');if(et)et.style.display='none'}
      reply('Wznawiam trasę do: '+String(R.to.label||'celu').split(',')[0]);try{await resumeTrip(R)}catch(e){}
    }else if(/^(?:(?:pokaż|pokaz|otwórz|otworz)\\s+)?(?:historię|historie|historia)(?:\\s+(?:przejazdów|przejazdow|jazd|tras|podróży|podrozy))?$/.test(t)){   /* 528: historia przejazdów */
      const n=(LSget('hist',[])||[]).length;$('hist').click();reply(n?'Historia przejazdów':'Historia przejazdów jest pusta – pojawi się po dojechaniu do celu.')
    }else if(/^((otwórz|otworz|pokaż|pokaz)\\s+)?ustawienia$/.test(t)){openSettings();reply('Ustawienia')   // Wersja 404""")
rep('<span id="ver">wersja 527<','<span id="ver">wersja 528<')
open(dst,'w').write(s);print('zapisano',dst)
