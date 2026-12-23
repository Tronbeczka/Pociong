# Wersja 433: trasa na mapie z planera – bez przycisku wyszukiwarki (wybrane w niej miejsce otwierało podgląd miejsca na wierzchu podglądu
# trasy: dwa paski przycisków naraz, a „Wstecz” wracało do planera pod podglądem miejsca); cel zmienia się w planerze („Wróć do planera”);
# nowy cel głosem („jedź do …”) na mapie z planera – planer z nową trasą i odliczaniem do ruszenia (dotąd zostawał pasek „Wróć do planera / Jedź”,
# a nowa trasa już prowadziła)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""body.planmap #curRoad,body.planmap #oppBox{display:none!important}""","""body.planmap #curRoad,body.planmap #oppBox{display:none!important}
body.planmap #srchfab{display:none!important}   /* Wersja 433: wyszukiwarka – w planerze */""")
rep("""function tripFresh(){
  F.from.el.value='';F.from.pt=null;""","""function tripFresh(){
  if(window.planMap){try{pkMapClose(false);showPlanner()}catch(e){}}   /* Wersja 433: nowy cel głosem na mapie z planera – planer z nową trasą i odliczaniem do ruszenia (dotąd zostawał pasek
     „Wróć do planera / Jedź” przy trasie, która już prowadziła) */
  F.from.el.value='';F.from.pt=null;""")
rep('<span id="ver">wersja 432<','<span id="ver">wersja 433<')
open(dst,'w').write(s);print('zapisano',dst)
