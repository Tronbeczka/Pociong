# Wersja 287: odmiana rzeczowników po liczbie (napisy i mowa): „1 nagroda / 2 nagrody / 5 nagród” (dotąd zawsze „nagród”),
# podsumowanie tygodnia („3 mijane przejazdy · 1 pociąg”), pobrana trasa offline („2 przejazdy kolejowe”, „1 kafelek mapy”), historia („2 punkty”),
# „Odblokowano 5 nowych nagród” (dotąd „5 nowe nagrody”), paliwo/energia: „stacja za 3 kilometry” (dotąd „3 kilometrów”),
# pytanie głosowe o pociąg: „za minutę / za 3 minuty / za chwilę” (dotąd „za 1 minut”, „za 0 minut”), liczba kursów z opóźnieniami i w rozkładzie.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function speak(text,vol,done){if(voiceMuted&&text!==undefined&&!speak.force){if(done)done();return}""",
    """function plF(n,one,few,many){n=Math.abs(Math.round(n));return n===1?one:(n%10>=2&&n%10<=4&&(n%100<12||n%100>14))?few:many}   // Wersja 287: forma po liczbie (1 nagroda, 2 nagrody, 5 nagród, 22 nagrody, 12 nagród)
function plN(n,one,few,many){return n+' '+plF(n,one,few,many)}
function speak(text,vol,done){if(voiceMuted&&text!==undefined&&!speak.force){if(done)done();return}""")
rep("""  $('achCnt').textContent=achCount()+' nagród';""","""  $('achCnt').textContent=plN(achCount(),'nagroda','nagrody','nagród');""")
rep("""$('achCnt').textContent=achCount()+' nagród';""","""$('achCnt').textContent=plN(achCount(),'nagroda','nagrody','nagród');""")
rep("""a.km.toFixed(1).replace('.',',')+' km · '+a.x+' mijanych przejazdów · '+a.tr+' pociągów',""",
    """a.km.toFixed(1).replace('.',',')+' km · '+plN(a.x,'mijany przejazd','mijane przejazdy','mijanych przejazdów')+' · '+plN(a.tr,'pociąg','pociągi','pociągów'),""")
rep("""  const parts=[res.tiles+' kafelków mapy',res.x>0?res.x+' przejazdów kolejowych':""",
    """  const parts=[plN(res.tiles,'kafelek','kafelki','kafelków')+' mapy',res.x>0?plN(res.x,'przejazd kolejowy','przejazdy kolejowe','przejazdów kolejowych'):""")
rep("""najbliższy pociąg będzie za '+Math.max(0,Math.round((f.t-nowT())/60))+' minut':""",
    """najbliższy pociąg będzie '+(m=>m<1?'za chwilę':m===1?'za minutę':'za '+plN(m,'minutę','minuty','minut'))(Math.max(0,Math.round((f.t-nowT())/60))):""")
rep("""(a.best.km<1?kmTxt(a.best.km).replace(' m',' metrów'):Math.round(a.best.km)+' kilometrów')""",
    """(a.best.km<1?kmTxt(a.best.km).replace(' m',' metrów'):Math.round(a.best.km)+' '+kmhW(Math.round(a.best.km)))""")
rep("""'Odblokowano '+fresh.length+' nowe nagrody.'""","""'Odblokowano '+plN(fresh.length,'nową nagrodę','nowe nagrody','nowych nagród')+'.'""")
rep("""+' · '+t.pts.length+' punktów';""","""+' · '+plN(t.pts.length,'punkt','punkty','punktów');""")
rep("""L.push(liveN?'Opóźnienia: '+liveN+' kursów · źródło: '""","""L.push(liveN?'Opóźnienia: '+plN(liveN,'kurs','kursy','kursów')+' · źródło: '""")
rep("""L.push(liveN?'Opóźnienia pociągów: '+liveN+' kursów, dane sprzed '""","""L.push(liveN?'Opóźnienia pociągów: '+plN(liveN,'kurs','kursy','kursów')+', dane sprzed '""")
rep("""      st('gotowy, '+d.trips.length+' kursów – rozkład sprzed '""","""      st('gotowy, '+plN(d.trips.length,'kurs','kursy','kursów')+' – rozkład sprzed '""")
rep("""      st('gotowy, '+d.trips.length+' kursów (dziś i jutro)'""","""      st('gotowy, '+plN(d.trips.length,'kurs','kursy','kursów')+' (dziś i jutro)'""")
rep("st('gotowy, '+c.trips.length+' kursów (dziś i jutro)","st('gotowy, '+plN(c.trips.length,'kurs','kursy','kursów')+' (dziś i jutro)")
rep("textContent='Rozkład z pamięci: '+c.trips.length+' kursów (dziś i jutro)';","textContent='Rozkład z pamięci: '+plN(c.trips.length,'kurs','kursy','kursów')+' (dziś i jutro)';")
rep("textContent='Rozkład jazdy: gotowy, '+c.trips.length+' kursów (dziś i jutro)'","textContent='Rozkład jazdy: gotowy, '+plN(c.trips.length,'kurs','kursy','kursów')+' (dziś i jutro)'")
rep('<span id="ver">wersja 286<','<span id="ver">wersja 287<')
open(dst,'w').write(s);print('zapisano',dst)
