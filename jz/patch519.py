# Wersja 519: „Podsumowanie tygodnia” (osiągnięcia) – przyjazdy z godziną celu: „Przyjazdy na godzinę: 4 z 5 na czas” (z historii przejazdów)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""   +'<br>Mijane przejazdy kolejowe: <b>'+a.x+'</b> · czekanie przed przejazdem: <b>'+a.xw+'</b> · zobaczone pociągi: <b>'+a.tr+'</b>'
""","""   +'<br>Mijane przejazdy kolejowe: <b>'+a.x+'</b> · czekanie przed przejazdem: <b>'+a.xw+'</b> · zobaczone pociągi: <b>'+a.tr+'</b>'
   +(()=>{try{const H=LSget('hist',[]).filter(x=>x&&x.g!=null&&isFinite(x.gl)&&Date.now()-x.t<7*864e5),ok=H.filter(x=>x.gl<=1).length;   /* Wersja 519: przyjazdy z godziną celu */
     return H.length?'<br>Przyjazdy na godzinę: <b>'+ok+' z '+H.length+'</b> na czas':''}catch(e){return ''}})()
""")
rep('<span id="ver">wersja 518<','<span id="ver">wersja 519<')
open(dst,'w').write(s);print('zapisano',dst)
