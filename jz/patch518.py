# Wersja 518: komunikat głosowy na mecie z godziną celu – „Dojechaliśmy do celu – 8 minut przed czasem.” (albo „– 6 minut po czasie.”,
# „– na czas.”); nagrany komunikat (klip) – bez zmian
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  const st=route.steps||[],sd=arrSide(st[st.length-1]);   // Wersja 265
  say(k,'Dojechaliśmy do celu'+(sd?'. Cel jest '+sd+'.':''),[120],'Jesteśmy na miejscu'+(sd?', cel '+sd.replace(' stronie',''):''));""",
"""  const st=route.steps||[],sd=arrSide(st[st.length-1]);   // Wersja 265
  let gs='';try{const gt=goalT();if(gt!=null){const d=Math.round((Date.now()-gt)/60000),mw=k=>k===1?'minutę':plN(k,'minutę','minuty','minut');   /* Wersja 518: godzina celu */
    gs=d>1?' – '+mw(d)+' po czasie':d<-1?' – '+mw(-d)+' przed czasem':' – na czas'}}catch(e){}
  say(k,'Dojechaliśmy do celu'+gs+(sd?'. Cel jest '+sd+'.':gs?'.':''),[120],'Jesteśmy na miejscu'+gs+(sd?', cel '+sd.replace(' stronie',''):''));""")
rep('<span id="ver">wersja 517<','<span id="ver">wersja 518<')
open(dst,'w').write(s);print('zapisano',dst)
