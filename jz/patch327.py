# Wersja 327: planer trasy – drobne poprawki
# - dwie trasy z „Najszybsza” naraz (druga wolniejsza o mniej niż pół minuty – po zaokrągleniu „+0 min”); teraz „Najszybsza” tylko jedna,
#   pozostałe z prawie tym samym czasem – „Podobny czas” (i „Najkrótsza”, gdy wyraźnie krótsza w km)
# - ostatnie cele bez powtórek domu i pracy (dotąd obok „Dom” drugi przycisk „Dom” z ikoną historii)
# - „Zapisz jako Dom / Praca” nie pojawia się, gdy wybrany cel już jest zapisany jako dom / praca
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  const fast=multi?Math.min(...L.map(x=>x.duration)):0;""",
    """  const fast=multi?Math.min(...L.map(x=>x.duration)):0,fastR=multi?L.find(x=>x.duration===fast):null;   // Wersja 327: „Najszybsza” – tylko jedna""")
rep("""    const tags=(multi?'<em class="tg'+(d<=0?' fast':'')+'">'+(d<=0?'Najszybsza':'+'+d+' min')+'</em>':'')+(shortest===r&&d>0?'<em class="tg">Najkrótsza</em>':'')""",
    """    const tags=(multi?'<em class="tg'+(r===fastR?' fast':'')+'">'+(r===fastR?'Najszybsza':d<=0?'Podobny czas':'+'+d+' min')+'</em>':'')+(shortest===r&&r!==fastR?'<em class="tg">Najkrótsza</em>':'')""")
rep("""  places.recent.slice(0,3).forEach(r=>add('hist',r.label.split(',')[0].slice(0,18),r,r.label));""",
    """  const same=(a,b)=>!!a&&!!b&&Math.abs(a.lat-b.lat)<.0007&&Math.abs(a.lon-b.lon)<.0011;   // Wersja 327: ok. 70 m
  places.recent.filter(r=>!same(r,places.home)&&!same(r,places.work)).slice(0,3).forEach(r=>add('hist',r.label.split(',')[0].slice(0,18),r,r.label));""")
rep("""  if(F.to.pt){[['home','Zapisz jako Dom'],['work','Zapisz jako Praca']].forEach(([k,t])=>{""",
    """  if(F.to.pt){[['home','Zapisz jako Dom'],['work','Zapisz jako Praca']].filter(([k])=>!same(F.to.pt,places[k])).forEach(([k,t])=>{""")
rep('<span id="ver">wersja 326<','<span id="ver">wersja 327<')
open(dst,'w').write(s);print('zapisano',dst)
