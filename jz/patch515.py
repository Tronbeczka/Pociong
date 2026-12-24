# Wersja 515: przyjazd z godziną celu – na mecie „Jesteśmy u celu · 8 min przed czasem” (albo „· 6 min po czasie”, „· na czas”),
# w historii przejazdów „· na 08:00: 8 min przed czasem”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  if(dur>180){\n    showReport(trip,dur);",
    "  if(dur>180){\n    const gt=(()=>{try{return goalT()}catch(e){return null}})(),gl=gt!=null?Math.round((Date.now()-gt)/60000):null;   // Wersja 515: godzina celu – spóźnienie (min; ujemne – przed czasem)\n    showReport(trip,dur);")
rep("/* Wersja 437: przejazdy kolejowe i czekanie; 441: położenie celu */LSput('hist',h.slice(0,40));",
    "/* Wersja 437: przejazdy kolejowe i czekanie; 441: położenie celu */if(gt!=null){h[0].g=gt;h[0].gl=gl}/* 515 */LSput('hist',h.slice(0,40));")
rep("    ty[k]=o?{n:o.n+1,avg:(o.avg*o.n+dur)/(o.n+1)}:{n:1,avg:dur};LSput('typ',ty);\n",
    "    ty[k]=o?{n:o.n+1,avg:(o.avg*o.n+dur)/(o.n+1)}:{n:1,avg:dur};LSput('typ',ty);\n    if(gt!=null)out+=' · '+(gl>1?gl+' min po czasie':gl<-1?(-gl)+' min przed czasem':'na czas');   // Wersja 515\n")
rep("      (x.x>0?' · przejazdy kolejowe: '+x.x+(x.xw>=60?', czekanie '+fmtMin(x.xw/60):''):'');   // Wersja 437",
    "      (x.x>0?' · przejazdy kolejowe: '+x.x+(x.xw>=60?', czekanie '+fmtMin(x.xw/60):''):'')+   // Wersja 437\n      (x.g!=null&&isFinite(x.gl)?' · na '+new Date(x.g).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})+': '+(x.gl>1?x.gl+' min po czasie':x.gl<-1?(-x.gl)+' min przed czasem':'na czas'):'');   // Wersja 515: godzina celu")
rep('<span id="ver">wersja 514<','<span id="ver">wersja 515<')
open(dst,'w').write(s);print('zapisano',dst)
