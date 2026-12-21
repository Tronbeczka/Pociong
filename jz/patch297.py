# Wersja 297: liczby dziesiętne po polsku (z przecinkiem) w podsumowaniu jazdy i statystykach przejazdów („3,2 min” zamiast „3.2 min”),
# „2 postoje / 5 postojów” zamiast „postoje/ów”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""['Czekanie na przejazdach',Math.round(tr.xw/60*10)/10+' min ('""","""['Czekanie na przejazdach',pl1(tr.xw/60)+' min ('""")
rep("""+', razem '+Math.round(tot.s/60*10)/10+' min.';b.appendChild(p);""","""+', razem '+pl1(tot.s/60)+' min.';b.appendChild(p);""")
rep("""d.querySelector('small').textContent=o.n+' '+(o.n===1?'postój':'postoje/ów')+' · śr. '+Math.round(o.s/o.n)+' s · razem '+Math.round(o.s/60*10)/10+' min'+when;""",
    """d.querySelector('small').textContent=plN(o.n,'postój','postoje','postojów')+' · śr. '+Math.round(o.s/o.n)+' s · razem '+pl1(o.s/60)+' min'+when;""")
rep('<span id="ver">wersja 296<','<span id="ver">wersja 297<')
open(dst,'w').write(s);print('zapisano',dst)
