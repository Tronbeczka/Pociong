# Wersja 302: polecenie głosowe „jakie ograniczenie?” / „ile mogę jechać?” – ograniczenie prędkości w tym miejscu
# („Ograniczenie prędkości: 50 kilometrów na godzinę.”, przy ograniczeniu wynikającym z przepisów, bez znaku w danych – „…, ogólne dla tego typu drogi.”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    }else if(/(powtórz|powtorz|jeszcze raz)/.test(t)){reply(navRepeatTxt()||'Nie ma wyznaczonej trasy')   // Wersja 269""",
    """    }else if(/(ograniczeni\\w* prędko|ograniczeni\\w* predko|jakie (jest )?ograniczenie|jaki (jest )?limit|ile (mogę|moge) jechać|ile (mogę|moge) jechac|dozwolon\\w* prędko|dozwolon\\w* predko)/.test(t)){   // Wersja 302
      const on=limV!=null&&Date.now()-limShow<10000;
      reply(on?'Ograniczenie prędkości: '+limV+' kilometrów na godzinę'+(limImp?', ogólne dla tego typu drogi.':'.'):'Nie znam ograniczenia prędkości w tym miejscu.')
    }else if(/(powtórz|powtorz|jeszcze raz)/.test(t)){reply(navRepeatTxt()||'Nie ma wyznaczonej trasy')   // Wersja 269""")
rep("""['Stacja paliw po drodze','Ładowarka','Najbliższy MOP'],""","""['Stacja paliw po drodze','Ładowarka','Najbliższy MOP'],['Jakie ograniczenie?','Ile mogę jechać?'],""")
rep('<span id="ver">wersja 301<','<span id="ver">wersja 302<')
open(dst,'w').write(s);print('zapisano',dst)
