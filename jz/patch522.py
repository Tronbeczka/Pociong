# Wersja 522: głos – pytania o przyjazd, których aplikacja nie rozumiała: „kiedy dojedziemy”, „o której dojedziemy”, „za ile dojedziemy”,
# „daleko jeszcze”, „godzina przyjazdu”, „o której przyjazd” – odpowiedź jak „ile do celu”; „jaka jest godzina przyjazdu” – dotąd podawała
# obecną godzinę; „za ile będziemy na przejeździe” – jak „kiedy będę na przejeździe”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("    }else if(/((któr|ktor)\\S* (jest )?godzin|jaka (jest )?godzina|^godzina$)/.test(t)){",
    "    }else if(/((któr|ktor)\\S* (jest )?godzin|jaka (jest )?godzina|^godzina$)/.test(t)&&!/(przyjazd|dojazd|dojad|dojedz|na miejscu)/.test(t)){   // 522: „godzina przyjazdu” – nie obecna godzina\n     ")
rep("    }else if((/^(?:ile|jak daleko|jak długo|jak dlugo|daleko)(?:\\s|$)/.test(t)&&/przejazd/.test(t)&&!/przejazd(?:ów|ow|y)(?:\\s|$)/.test(t))||(/^(?:kiedy|o której|o ktorej)\\s+(?:będę|",
    "    }else if((/^(?:za\\s+ile|ile|jak daleko|jak długo|jak dlugo|daleko)(?:\\s|$)/.test(t)&&/przejazd/.test(t)&&!/przejazd(?:ów|ow|y)(?:\\s|$)/.test(t))||(/^(?:kiedy|o której|o ktorej|za\\s+ile)\\s+(?:będę|")
rep("    }else if(/(ile (\\S+ )?do celu|jak daleko|kiedy dojad|ile jeszcze|ile czasu|czas dojazdu|kiedy (będę|bede|będziemy|bedziemy|dotrę|dotre|dotrzemy)|o (której|ktorej) (dojad|będę|bede|będziemy|bedziemy|dotrę|dotre|dotrzemy))/.test(t)&&!/(pociąg|pociag)/.test(t)){",
    "    }else if((/(ile (\\S+ )?do celu|jak daleko|kiedy dojad|ile jeszcze|ile czasu|czas dojazdu|kiedy (będę|bede|będziemy|bedziemy|dotrę|dotre|dotrzemy)|o (której|ktorej) (dojad|będę|bede|będziemy|bedziemy|dotrę|dotre|dotrzemy))/.test(t)||/(kiedy dojedz|o (?:której|ktorej) dojedz|za ile (?:dojedz|dojad|będziemy|bedziemy|będę|bede|dotrzemy|dotrę|dotre)|^daleko(?: jeszcze| do celu)?$|godzin\\S* (?:przyjazdu|dojazdu)|(?:o (?:której|ktorej)|kiedy) (?:jest )?przyjazd|czas przyjazdu|przyjazd o (?:której|ktorej))/.test(t))&&!/(pociąg|pociag|przejazd|przejeźd|przejezd)/.test(t)){   // 522: „kiedy dojedziemy”, „godzina przyjazdu”…\n     ")
rep('<span id="ver">wersja 521<','<span id="ver">wersja 522<')
open(dst,'w').write(s);print('zapisano',dst)
