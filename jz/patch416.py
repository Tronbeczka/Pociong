# Wersja 416: planer – przy wybranym celu przycisk „Zapisz w ulubionych” (obok „Zapisz jako Dom / Praca”; znika, gdy cel już jest w ulubionych);
# zapisanie domu, pracy albo ulubionego potwierdza okienko „Zapisano …”, a opis trasy w planerze zostaje (dotąd zastępował go napis „Zapisano”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    b.onclick=()=>{places[k]={label:F.to.el.value,lat:F.to.pt.lat,lon:F.to.pt.lon};savePlaces();renderChips();$('rinfo').textContent='Zapisano'};sb.appendChild(b)})}
}""","""    b.onclick=()=>{places[k]={label:F.to.el.value,lat:F.to.pt.lat,lon:F.to.pt.lon};savePlaces();renderChips();try{note('Zapisano jako '+(k==='home'?'Dom':'Praca'),F.to.el.value)}catch(e){}};sb.appendChild(b)})   // Wersja 416: okienko zamiast napisu w opisie trasy
    try{if(!favs.some(f=>same(f,F.to.pt))){const b=document.createElement('button');b.type='button';b.className='sec';b.innerHTML=icoSvg('star');const sp=document.createElement('span');sp.textContent='Zapisz w ulubionych';b.appendChild(sp);   // Wersja 416
      b.onclick=()=>{const lab=F.to.el.value||F.to.pt.label||'Miejsce',ti=lab.split(',')[0].trim()||lab;favs.unshift({title:ti,sub:'',label:lab,lat:F.to.pt.lat,lon:F.to.pt.lon});favs=favs.slice(0,20);LSput('favs',favs);renderChips();try{note('★ Zapisano w ulubionych',ti)}catch(e){}};sb.appendChild(b)}}catch(e){}}
}""")
rep('<span id="ver">wersja 415<','<span id="ver">wersja 416<')
open(dst,'w').write(s);print('zapisano',dst)
