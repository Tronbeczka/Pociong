# Wersja 381: głos – przerwy i przystanki. „Jestem zmęczony”, „chce mi się spać”, „muszę odpocząć”, „zróbmy przerwę”, „przerwa na kawę” –
# (przy zmęczeniu ostrzeżenie) i najbliższy MOP na trasie, a gdy go nie ma – stacja paliw, z przyciskiem „Dodaj przystanek”; bez trasy –
# najbliższa stacja paliw (dotąd: „Nie rozumiem”). „Dodaj przystanek na stacji”, „postój na MOP-ie”, „przerwa na stacji”, „zatrzymaj się
# przy ładowarce”, „jestem zmęczony, zatrzymaj się na stacji” – od razu przystanek na najbliższej stacji, ładowarce albo MOP-ie przed autem
# (dotąd aplikacja szukała miejscowości „stacji”, a „…na stacji paliw” tylko podawała odległość). „Przystanek w Oławie” (bez „dodaj”) – jak
# „dodaj przystanek w Oławie”; „stacja po drodze”, „stacja ładowania po drodze” – jak „stacja paliw” / „ładowarka” (dotąd „Nie rozumiem”).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
KIND=r"(stacj\S*|ładowar\S*|ladowar\S*|mop\S*|miejsc\S* obsługi|miejsc\S* obslugi)(\s.*)?$"
PRE=r"(?:w|we|na|do|przy|pod)\s+(?:najbliższ\S*\s+|najblizsz\S*\s+)?"
FAT=r"/(zmęczon|zmeczon|śpiąc|spiac|\bsenn[yaei]\b|chce mi się spać|chce mi sie spac|zasypiam|oczy mi się zamykają|oczy mi sie zamykaja)/"
REST=r"/((muszę|musze|chcę|chce|chciałbym|chcialbym|chciałabym|chcialabym|gdzie (mogę |moge )?)\s*odpocz|(zrobić|zrobic|zróbmy|zrobmy|zrobię|zrobie|zrób|zrob|potrzebuję|potrzebuje|czas na|pora na)\s+(\S+\s+)?przerw|^przerwa$|^odpoczynek$|^przerw\S* na (kawę|kawe|kawkę|kawke|odpoczynek|chwilę|chwile)$)/"
rep(r"""    }else if(/(toalet|\bwc\b|łazienk|lazienk|ubikacj)/.test(t)){reply(await wcVoice())""",
r"""    }else if("""+FAT+r""".test(t)||"""+REST+r""".test(t)){   // Wersja 381: zmęczenie, przerwa
      const tired="""+FAT+r""".test(t),drv=route&&!window.preview&&!window.browse,no=x=>/^Na trasie przed nami nie ma/.test(x);
      const pre=tired?'Zmęczenie za kierownicą jest groźne – zrób przerwę w bezpiecznym miejscu.':'';
      const km=t.match(/\s"""+PRE+KIND+r"""/);   // „…zatrzymaj się na stacji” – od razu przystanek
      if(km){const w=km[1]+(km[2]||'');reply((pre?pre+' ':'')+await pdGoVoice(/(ładow|ladow)/.test(w)?'charge':/^(mop|miejsc)/.test(w)?'mop':'fuel'));return}
      let a='';
      if(drv){a=await pdVoice('mop');if(no(a)){const b=await pdVoice('fuel');a=no(b)?'':b}}
      else{const b=await pdVoice('fuel');a=/^Najbliższa/.test(b)?b:''}
      reply([pre,a].filter(Boolean).join(' ')||'Zatrzymaj się w bezpiecznym miejscu.')
    }else if((m=t.match(/^(?:(?:dodaj|dołóż|doloz|zrób|zrob|zróbmy|zrobmy)\s+)?(?:przystanek|postój|postoj|przerwę|przerwe|przerwa)\s+"""+PRE+KIND+r"""/))||(m=t.match(/^(?:zatrzymaj|zatrzymajmy|stańmy|stanmy|staniemy)\s+(?:się\s+|sie\s+)?"""+PRE+KIND+r"""/))){   // Wersja 381: przystanek na stacji / przy ładowarce / na MOP-ie
      const w=m[1]+(m[2]||'');
      reply(await pdGoVoice(/(ładow|ladow)/.test(w)?'charge':/^(mop|miejsc)/.test(w)?'mop':'fuel'))
    }else if(/(toalet|\bwc\b|łazienk|lazienk|ubikacj)/.test(t)){reply(await wcVoice())""")
rep(r"""    }else if(/(stacj\w* (paliw|benzyn)|zatankowa""",r"""    }else if(/(stacj\w* (paliw|benzyn|ładowania|ladowania)|stacj\S* (po drodze|na trasie)|zatankowa""")
rep(r"""reply(await pdVoice(/(ładowar|ladowar|naładowa|naladowa)/.test(t)?'charge'""",r"""reply(await pdVoice(/(ładowar|ladowar|naładowa|naladowa|ładowania|ladowania)/.test(t)?'charge'""")
rep(r"""    }else if((m=t.match(/^(?:dodaj|dołóż|doloz)\s+(?:przystanek|postój|postoj)(?:\s+(?:w|we|na|do|przy|pod))?\s+(.+)/))){   // Wersja 303""",
r"""    }else if((m=t.match(/^(?:dodaj|dołóż|doloz)\s+(?:przystanek|postój|postoj)(?:\s+(?:w|we|na|do|przy|pod))?\s+(.+)/))||(m=t.match(/^(?:przystanek|postój|postoj)\s+(?:w|we|na|do|przy|pod)\s+(.+)/))){   // Wersja 303; 381: także bez „dodaj”""")
rep('<span id="ver">wersja 380<','<span id="ver">wersja 381<')
open(dst,'w').write(s);print('zapisano',dst)
