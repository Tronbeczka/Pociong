# Wersja 244: po obróceniu telefonu (pionowo → poziomo → pionowo) strona zostawała pomniejszona (Android, Chrome: skala ok. 0,5) – przyciski i mapa
# w lewej górnej ćwiartce ekranu, a nakładka (budynki 3D, trasa, światła auta) na całym ekranie, w innym miejscu niż mapa.
# Przyczyna: płótno nakładki (#mk) miało rozmiar z window.innerWidth/innerHeight. Tuż po obrocie było jeszcze „poziome” (866 px szerokości) i wystawało
# poza stronę, więc Chrome pomniejszał stronę, żeby zmieściła się cała szerokość; potem innerWidth/innerHeight (obszar widoczny, już po pomniejszeniu:
# 866×1627) znów dawały za duże płótno – stan się utrwalał. Te same wartości brały też obliczenia rzutu mapy i układ przycisków (prędkość nad ekranem).
# 1) wymiary z układu strony (document.documentElement.clientWidth/clientHeight – obszar, w którym leży mapa i przyciski), nie z obszaru widocznego,
# 2) body przycina zawartość (position:relative; overflow:clip) – nic nie może poszerzyć strony,
# 3) minimum-scale=1 – strony nie da się pomniejszyć poniżej 1.
import sys,re
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep('<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">',
    '<meta name="viewport" content="width=device-width, initial-scale=1, minimum-scale=1, viewport-fit=cover">')
rep("""html,body{height:100%;margin:0;overflow:hidden;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#e8e4da;color:var(--fg)}
""","""html,body{height:100%;margin:0;overflow:hidden;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#e8e4da;color:var(--fg)}
body{position:relative;overflow:hidden;overflow:clip}   /* Wersja 244: body przycina wszystko, co wystaje (także elementy position:absolute) – strona nie robi się szersza od ekranu, więc przeglądarka nie pomniejsza jej po obrocie */
""")
# diagnostyka: rozmiar układu + powiększenie strony, jeśli inne niż 1
rep("""    'Ekran: '+innerWidth+'×'+innerHeight+' px, gęstość '""","""    'Ekran: '+vpW()+'×'+vpH()+' px'+(window.visualViewport&&Math.abs(visualViewport.scale-1)>.01?' (strona powiększona ×'+visualViewport.scale.toFixed(2)+')':'')+', gęstość '""")
rep("""screen:window.innerWidth+'x'+window.innerHeight,""","""screen:vpW()+'x'+vpH(),pageScale:window.visualViewport?Math.round(visualViewport.scale*100)/100:null,""")
n1=len(re.findall(r'window\.innerWidth',s));n2=len(re.findall(r'window\.innerHeight',s))
n3=len(re.findall(r'(?<![\w.$])innerWidth(?![\w$])',s));n4=len(re.findall(r'(?<![\w.$])innerHeight(?![\w$])',s))
assert (n1,n2,n3,n4)==(30,30,5,6),(n1,n2,n3,n4)
s=re.sub(r'window\.innerWidth','vpW()',s);s=re.sub(r'window\.innerHeight','vpH()',s)
s=re.sub(r'(?<![\w.$])innerWidth(?![\w$])','vpW()',s);s=re.sub(r'(?<![\w.$])innerHeight(?![\w$])','vpH()',s)
assert 'innerWidth' not in s and 'innerHeight' not in s
rep("""<script>
const $=id=>document.getElementById(id);
""","""<script>
const $=id=>document.getElementById(id);
// Wersja 244: szerokość i wysokość obszaru strony (px CSS), w którym leżą mapa i przyciski – z układu strony, a nie z obszaru widocznego (innerWidth/innerHeight).
// Różnią się, gdy strona jest powiększona albo pomniejszona (np. Chrome po obróceniu telefonu): wtedy innerWidth/innerHeight dawały złe wymiary płótna nakładki i rzutu mapy.
function vpW(){const d=document.documentElement;return (d&&d.clientWidth)||window.innerWidth||0}
function vpH(){const d=document.documentElement;return (d&&d.clientHeight)||window.innerHeight||0}
""")
rep('<span id="ver">wersja 243<','<span id="ver">wersja 244<')
open(dst,'w').write(s);print('zapisano',dst)
