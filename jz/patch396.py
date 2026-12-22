# Wersja 396: odporność na uszkodzone dane w pamięci telefonu – ulubione, dom, praca i ostatnie cele są sprawdzane przy starcie (lista,
# współrzędne liczbowe, nazwa); błędne wpisy są pomijane zamiast psuć wyszukiwarkę, podpowiedzi i polecenia głosowe
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""localStorage.setItem('opts',JSON.stringify(opts))}}catch(e){}
""","""localStorage.setItem('opts',JSON.stringify(opts))}}catch(e){}
{const okPt=q=>!!q&&typeof q==='object'&&q.lat!==null&&q.lon!==null&&q.lat!==''&&q.lon!==''&&isFinite(q.lat)&&isFinite(q.lon)&&Math.abs(q.lat)<=90&&Math.abs(q.lon)<=180;   // Wersja 396: uszkodzone dane – pomijane
 const num=q=>Object.assign({},q,{lat:+q.lat,lon:+q.lon});
 if(!places||typeof places!=='object'||Array.isArray(places))places={home:null,work:null,recent:[]};
 ['home','work'].forEach(k=>{const h=places[k];places[k]=h&&okPt(h)&&typeof h.label==='string'?num(h):null});
 places.recent=Array.isArray(places.recent)?places.recent.filter(r=>okPt(r)&&typeof r.label==='string'&&r.label.trim()).map(num):[];
 window.okPt=okPt}
""")
rep("""let favs=LSget('favs',[]);""","""let favs=LSget('favs',[]);
favs=(Array.isArray(favs)?favs:[]).filter(f=>window.okPt(f)).map(f=>Object.assign({},f,{lat:+f.lat,lon:+f.lon,title:typeof f.title==='string'&&f.title.trim()?f.title:String(f.label||'Miejsce')}));   // Wersja 396: uszkodzone dane – pomijane""")
rep('<span id="ver">wersja 395<','<span id="ver">wersja 396<')
open(dst,'w').write(s);print('zapisano',dst)
