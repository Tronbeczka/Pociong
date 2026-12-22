# Wersja 353: polecenia głosowe „zamknij” (także „zamknij listę”, „schowaj”, „wstecz”) – zamyka otwarte okno jak przycisk „Wstecz”, oraz
# „tryb HUD” / „wyłącz HUD”; „Wstecz” w czasie alarmu „Nadjeżdża pociąg” nic nie robi – podpowiedź o zamykaniu aplikacji była pod alarmem,
# więc drugie dotknięcie zamykało aplikację w najgorszym momencie
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    [()=>op('dlg'),()=>{const n=$('dlgNo');(n.style.display==='none'?$('dlgOk'):n).click()}],""",
    """    [()=>sh('alarm'),()=>{},1],   // Wersja 353: w czasie alarmu „Wstecz” nic nie robi (alarm zamyka „Widzę”); 1 – nie dla „zamknij” głosem
    [()=>op('dlg'),()=>{const n=$('dlgNo');(n.style.display==='none'?$('dlgOk'):n).click()}],""")
rep("""  setInterval(sync,350);window.backSync=sync;""","""  setInterval(sync,350);window.backSync=sync;
  window.backClose=()=>{const p=P.find(q=>{if(q[2])return false;try{return q[0]()}catch(e){return false}});if(!p)return false;try{p[1]()}catch(e){}setTimeout(sync,60);return true};   // Wersja 353: „zamknij” głosem""")
rep("""    }else if(/(gdzie jestem|gdzie ja jestem|""","""    }else if(/(\\bhud\\w*|odbici\\S* na szyb|wyświetlacz\\S* przeziern|wyswietlacz\\S* przeziern)/.test(t)){   // Wersja 353: tryb HUD głosem (przed „zakończ…”, które kończyło trasę)
      const on=getComputedStyle($('hud')).display!=='none';
      if(/(wyłącz|wylacz|zamknij|zakończ|zakoncz|schowaj|koniec)/.test(t)){if(on){$('hudX').click();reply('Wyłączono tryb HUD')}else reply('Tryb HUD jest wyłączony')}
      else{if(!on)$('hudBtn').onclick();reply('Tryb HUD. Połóż telefon pod przednią szybą.')}
    }else if(/^(zamknij|zamknij (to|okno|okienko|listę|liste|panel|kartę|karte|tablicę|tablice|wyszukiwanie|wyszukiwarkę|wyszukiwarke|ustawienia|zgłoszenia|zgloszenia)|schowaj( to| listę| liste)?|wstecz|cofnij)$/.test(t)){   // Wersja 353
      reply(window.backClose&&window.backClose()?'Zamknięte':'Nie ma otwartego okna')
    }else if(/(gdzie jestem|gdzie ja jestem|""")
rep("""['Tryb nocny','Przybliż','Zakończ trasę','Anuluj']];""","""['Tryb nocny','Tryb HUD','Przybliż','Zamknij','Zakończ trasę','Anuluj']];""")
rep('<span id="ver">wersja 352<','<span id="ver">wersja 353<')
open(dst,'w').write(s);print('zapisano',dst)
