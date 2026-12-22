# Wersja 403: głos – pogoda także na „czy będzie padać”, „czy pada”, „jaka temperatura”, „ile stopni”, „czy będzie ślisko”; data na
# „jaki dziś dzień”, „którego dziś”, „jaka data” („Dziś jest wtorek, 22 grudnia.”). Dotąd te pytania kończyły się „Nie rozumiem”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    }else if(/(pogod|jaka jest temperatura)/.test(t)){""","""    }else if(/(pogod|temperatur|ile (jest )?stopni|czy pada|pada deszcz|pada śnieg|pada snieg|(czy\\s+)?(będzie|bedzie)\\s+(\\S+\\s+)?(padać|padac|padało|padalo|deszcz|śnieg|snieg|burz\\S*|mróz|mroz|ślisko|slisko|zimno|ciepło|cieplo))/.test(t)){   // Wersja 403: więcej pytań o pogodę""")
rep("""    }else if(/((któr|ktor)\\S* (jest )?godzin|jaka (jest )?godzina|^godzina$)/.test(t)){""","""    }else if(/(dzień tygodnia|dzien tygodnia|jaki (jest )?(dziś|dzisiaj|dzis) dzień|jaki (jest )?(dziś|dzisiaj|dzis) dzien|jaki (mamy )?(dziś |dzisiaj |dzis )?(mamy )?(dzień|dzien)$|jaka (jest )?(dziś |dzisiaj |dzis )?data|którego (jest )?(dziś|dzisiaj|dzis)|ktorego (jest )?(dziś|dzisiaj|dzis)|^data$)/.test(t)){reply('Dziś jest '+new Date().toLocaleDateString('pl-PL',{weekday:'long',day:'numeric',month:'long'})+'.')   // Wersja 403
    }else if(/((któr|ktor)\\S* (jest )?godzin|jaka (jest )?godzina|^godzina$)/.test(t)){""")
rep('<span id="ver">wersja 402<','<span id="ver">wersja 403<')
open(dst,'w').write(s);print('zapisano',dst)
