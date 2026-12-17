# Wersja 261: zapowiedzi manewrów z wyprzedzeniem przy dużej prędkości (jak w Mapach Google i Waze): na drodze szybkiego ruchu i poza miastem pierwsza
# zapowiedź ok. 2 km (od 100 km/h) albo 1 km (od 70 km/h) przed manewrem („Za 2 kilometry proszę zjechać zjazdem w prawo, kierunek Katowice”), a główna –
# wcześniej niż 300 m: tyle, ile przejedziemy w 12 s (do 600 m). Dotąd była jedna zapowiedź ok. 250 m przed manewrem – przy 120 km/h to 7–8 s na zmianę pasa.
# W mieście (poniżej 70 km/h) bez zmian.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  laneUpdate(st,i,d);
  if(d<300&&!navSaid[i]){navSaid[i]=1;
    const t=navSay(st[i]),dm=Math.max(50,Math.round(d/50)*50),sl=navSlot(st[i]);""",
"""  laneUpdate(st,i,d);
  // Wersja 261: przy dużej prędkości – zapowiedź z wyprzedzeniem (2 km / 1 km) i główna zapowiedź wcześniej (12 s jazdy, do 600 m)
  const v=gpsOk&&gpsOk.speed>0?gpsOk.speed:0,dMain=Math.min(600,Math.max(300,v*12));
  if(v>=19.4&&!navSaid[i]&&!navSaid['f'+i]&&navFarOk(st[i])){
    const dFar=v>=27.7?2000:1000;
    if(d<=dFar+150&&d>dMain+350){navSaid['f'+i]=1;navFar(st[i],i,d)}
  }
  if(d<dMain&&!navSaid[i]){navSaid[i]=1;
    const t=navSay(st[i]),dm=Math.max(50,Math.round(d/50)*50),sl=navSlot(st[i]);""")
rep("""// dojazd na miejsce (do 40 m od celu): własne nagranie „arrive”, a bez niego głos
function arriveSay(){""","""// Wersja 261: zapowiedź z wyprzedzeniem – tylko manewry, przed którymi trzeba się przygotować (skręt, zjazd, rozwidlenie, rondo, włączanie się)
function navFarOk(s){return !!s&&['turn','end of road','fork','on ramp','off ramp','roundabout','rotary','merge'].includes(s.type)&&!((s.type==='turn'||s.type==='end of road')&&(!s.mod||s.mod==='straight'))}
function farWords(d){return d>=1750?'2 kilometry':d>=1250?'półtora kilometra':d>=800?'kilometr':Math.max(100,Math.round(d/100)*100)+' metrów'}
function navFar(s,i,d){
  if(window.preview)return;
  const t=navSay(s),dv=navDir(s),w=farWords(d);
  say('n'+i+'f.'+route.sid,'Za '+w+' '+t.charAt(0).toLowerCase()+t.slice(1)+dv+'.',[80],'Za '+w+' '+t.charAt(0).toLowerCase()+t.slice(1));
}
// dojazd na miejsce (do 40 m od celu): własne nagranie „arrive”, a bez niego głos
function arriveSay(){""")
rep('<span id="ver">wersja 260<','<span id="ver">wersja 261<')
open(dst,'w').write(s);print('zapisano',dst)
