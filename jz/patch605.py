# Wersja 605: teksty bez rodzaju gramatycznego przy dojeździe – baner „Na miejscu” (zamiast „Dojechaliśmy”), pod nim nazwa celu;
# głos: „Jesteśmy na miejscu…”, „Jesteśmy na parkingu…”, „Jesteśmy przy przystanku…”; w pomocy głosowej przykłady „Zróbmy przerwę”
# i „Ile kilometrów dziś?” (zamiast „Jestem zmęczony”, „Ile dziś przejechaliśmy?” – polecenia w każdej formie działają jak dotąd)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("m.textContent='Dojechaliśmy';sb.textContent=arrivedSub","m.textContent='Na miejscu';sb.textContent=arrivedSub")
rep("case 'arrive':return viaList.length?'Dojechaliśmy do przystanku':'Dojechaliśmy do celu';",
    "case 'arrive':return viaList.length?'Jesteśmy przy przystanku':'Jesteśmy na miejscu';")
rep("baner „Dojechaliśmy” zostaje","baner „Na miejscu” zostaje")
rep("setBanner('ok','Dojechaliśmy',arrivedSub)","setBanner('ok','Na miejscu',arrivedSub)",3)
rep("„dojechaliśmy” mówimy dopiero na miejscu (arriveSay)","„jesteśmy na miejscu” mówimy dopiero na miejscu (arriveSay)")
rep("say(k,'Dojechaliśmy do celu'+gs+","say(k,'Jesteśmy na miejscu'+gs+")
rep("// Wersja 258: dojechaliśmy na parking obok celu","// Wersja 258: dojazd na parking obok celu")
rep("'Dojechaliśmy na parking. Do celu jest około '","'Jesteśmy na parkingu. Do celu jest około '")
rep("if(rem<40&&nearR){const cmp=finishTrip();try{arriveSay()}catch(e){}arrivedAt=Date.now();arrivedSub='Jesteśmy u celu'+cmp;",
    "if(rem<40&&nearR){const nm=arrName(F.to&&F.to.el&&F.to.el.value),cmp=finishTrip();try{arriveSay()}catch(e){}arrivedAt=Date.now();arrivedSub=(nm||'Jesteśmy u celu')+cmp;")
rep("say(k,'Dojechaliśmy do przystanku'+(sd?', jest '+sd:'')+'. Prowadzę dalej do '",
    "say(k,'Jesteśmy przy przystanku'+(sd?', jest '+sd:'')+'. Prowadzę dalej do '")
rep("['arrive','Dojazd do celu','Dojechaliśmy do celu.',null],['arriveVia','Dojazd do przystanku','Dojechaliśmy do przystanku.',null]",
    "['arrive','Dojazd do celu','Jesteśmy na miejscu.',null],['arriveVia','Dojazd do przystanku','Jesteśmy przy przystanku.',null]")
rep("'Jestem zmęczony',","'Zróbmy przerwę',")
rep("['Ile dziś przejechaliśmy?',","['Ile kilometrów dziś?',")
rep("// dojazd na miejsce (do 40 m od celu): własne nagranie „arrive”, a bez niego głos\nfunction arriveSay(){",
    "// Wersja 605: nazwa celu na banerze po dojeździe – do pierwszego przecinka; bez samych współrzędnych i ogólnego „Cel”\n"
    "function arrName(l){\n"
    "  l=String(l||'').trim();\n"
    "  if(!l||/^cel$/i.test(l)||/^(Punkt\\s+-?\\d|Wskazany punkt$)/.test(l)||/^-?\\d+(\\.\\d+)?\\s*,\\s*-?\\d/.test(l))return '';\n"
    "  return l.split(',')[0].trim().slice(0,60);\n"
    "}\n"
    "// dojazd na miejsce (do 40 m od celu): własne nagranie „arrive”, a bez niego głos\nfunction arriveSay(){")
rep('<span id="ver">wersja 604<','<span id="ver">wersja 605<')
assert "'Dojechaliśmy" not in s
open(dst,'w').write(s);print('zapisano',dst,len(s))
