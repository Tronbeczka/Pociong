# Wersja 549: najbliższy komisariat policji – głosem „gdzie jest policja?”, „komisariat policji”, „jedź na policję” (jak szpital i apteka:
# okienko z „Prowadź” albo od razu trasa); dotąd „Nie rozumiem” albo szukanie miejsca o nazwie „policję”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  pharm:{q:'nwr(around:5000,LA,LO)[amenity=pharmacy];',one:'Apteka',v:['💊 Apteka','Najbliższa apteka','aptek']}};",
    "  pharm:{q:'nwr(around:5000,LA,LO)[amenity=pharmacy];',one:'Apteka',v:['💊 Apteka','Najbliższa apteka','aptek']},\n"
    "  police:{q:'nwr(around:20000,LA,LO)[amenity=police];',one:'Komisariat policji',v:['🚓 Policja','Najbliższy komisariat policji','komisariatów policji']}};   /* Wersja 549 */")
rep("(szpital\\S*|apte\\S*|sor)$/))){   // Wersja 334\n      reply(await nb2Voice(/^apte/.test(m[1])?'pharm':'hosp',true))",
    "(szpital\\S*|apte\\S*|sor|komisariat\\S*|posterun\\S*|komend\\S*|policj\\S*)$/))){   // Wersja 334; 549: także policja\n      reply(await nb2Voice(/^apte/.test(m[1])?'pharm':/^(komisar|posterun|komend|policj)/.test(m[1])?'police':'hosp',true))")
rep("    }else if(/(apte)/.test(t)){reply(await nb2Voice('pharm'))",
    "    }else if(/(apte)/.test(t)){reply(await nb2Voice('pharm'))\n"
    "    }else if(/(komisariat|posterun\\S* policji|komend\\S* policji|(?:gdzie|najbliższ\\S*|najblizsz\\S*)\\s+(?:jest\\s+)?(?:policj|posterun|komend))/.test(t)){reply(await nb2Voice('police'))   /* Wersja 549 */")
rep("['Najbliższy szpital','Gdzie jest apteka?','Wezwij pomoc']","['Najbliższy szpital','Gdzie jest apteka?','Gdzie jest policja?','Wezwij pomoc']")
rep('<span id="ver">wersja 548<','<span id="ver">wersja 549<')
open(dst,'w').write(s);print('zapisano',dst)
