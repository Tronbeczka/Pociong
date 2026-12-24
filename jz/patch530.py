# Wersja 530: głos – „ile dziś przejechaliśmy?”, „ile kilometrów w tym tygodniu?”, „statystyki”, „przebieg” – kilometry dziś, w tym
# tygodniu i razem (z licznika osiągnięć); „osiągnięcia”, „nagrody”, „odznaki” – ekran osiągnięć (dotąd „Nie ma” / szukanie miejsca)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  function backV(){const r=window.backClose",
    """  function kmV(){   /* Wersja 530: przejechane kilometry – dziś, w tym tygodniu (od poniedziałku) i razem, z licznika osiągnięć */
    const k=x=>{const n=Math.round(x);return n===1?'1 kilometr':plN(n,'kilometr','kilometry','kilometrów')};
    const d=(ACH_ST.d||{})[dayKey()]||0,w=weekKm(0),all=ACH_ST.km||0;
    if(all<.5)return 'Nie ma jeszcze przejechanych kilometrów – liczą się w czasie jazdy.';
    return (d<.5?'Dzisiaj jeszcze bez jazdy.':'Dzisiaj '+k(d)+'.')+' W tym tygodniu '+k(w)+', razem '+k(all)+'.'}
  function backV(){const r=window.backClose""")
rep("    }else if(/^((otwórz|otworz|pokaż|pokaz)\\s+)?ustawienia$/.test(t)){openSettings();reply('Ustawienia')   // Wersja 404",
    """    }else if(/^ile (?:dziś|dzis|dzisiaj)(?: już| juz)? (?:przejecha\\S*|zrobili\\S*|zrobi\\S*)$|^ile (?:już |juz )?przejecha\\S*(?: dziś| dzis| dzisiaj| w tym tygodniu| razem| łącznie| lacznie| w sumie)?$|^ile (?:kilometrów|kilometrow|km) (?:dziś|dzis|dzisiaj|w tym tygodniu|razem|łącznie|lacznie|w sumie|przejecha\\S*)$|^(?:moje |moja )?(?:statystyki|przebieg)(?: jazdy| jazd| dzisiaj| dziś| dzis)?$/.test(t)){reply(kmV())   /* Wersja 530 */
    }else if(/^(?:(?:pokaż|pokaz|otwórz|otworz|moje)\\s+)?(?:osiągnięcia|osiagniecia|nagrody|odznaki)$/.test(t)){$('achOpen').click();reply('Osiągnięcia')   /* 530 */
    }else if(/^((otwórz|otworz|pokaż|pokaz)\\s+)?ustawienia$/.test(t)){openSettings();reply('Ustawienia')   // Wersja 404""")
rep('<span id="ver">wersja 529<','<span id="ver">wersja 530<')
open(dst,'w').write(s);print('zapisano',dst)
