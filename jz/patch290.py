# Wersja 290: „Przed nami” – przy celu i przystanku godzina przyjazdu („przyjazd ok. 19:28”, na bieżąco, jak na pasku dolnym);
# szukanie w ustawieniach znajduje też „Osiągnięcia i nowe samochody” („nagrody”, „osiągnięcia”, „samochody”).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""      const b=document.createElement('b');b.textContent=via?'Przystanek po drodze':n.vb;T.append(b);""",
    """      const b=document.createElement('b');b.textContent=via?'Przystanek po drodze':n.vb;T.append(b);
      if(it.st.type==='arrive'){const sm=document.createElement('small');T.append(sm);ar={S:sm};slArrUpd(ar,it.al)}   // Wersja 290: godzina przyjazdu""")
rep("""    let xr=null,jr=null,end=it.al;   // Wersja 266""","""    let xr=null,jr=null,ar=null,end=it.al;   // Wersja 266 (ar – wersja 290)""")
rep("""    r.append(I,T,D);L.append(r);slRows.push({r,D,al:it.al,i:it.k==='m'?it.i:null,xr,jr,end});""",
    """    r.append(I,T,D);L.append(r);slRows.push({r,D,al:it.al,i:it.k==='m'?it.i:null,xr,jr,ar,end});""")
rep("""    if(q.xr)slXUpd(q.xr,q.al);""","""    if(q.xr)slXUpd(q.xr,q.al);if(q.ar)slArrUpd(q.ar,q.al);""")
rep("""function slXUpd(x,xal){""","""function slArrUpd(a,xal){   // Wersja 290: przyjazd do celu / przystanku – tak samo jak na pasku dolnym (pełne minuty od teraz)
  const al=route.along||0,mins=Math.max(1,Math.round(Math.max(0,routeT(route,xal)-routeT(route,al))/60));
  a.S.textContent='przyjazd ok. '+new Date(Date.now()+mins*60000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});
}
function slXUpd(x,xal){""")
# szukanie w ustawieniach: osiągnięcia
rep("""      for(const c of CATS)if(okCat(c))out.push({cat:1,k:c[0],c,t:c[2],n:norm(c[2]),x:norm(c[3])});   // same działy – jeden wynik zamiast wszystkich ich ustawień""",
    """      for(const c of CATS)if(okCat(c))out.push({cat:1,k:c[0],c,t:c[2],n:norm(c[2]),x:norm(c[3])});   // same działy – jeden wynik zamiast wszystkich ich ustawień
      if($('achOpen'))out.push({ach:1,k:'',c:['ach','trophy','Osiągnięcia i nowe samochody','Nagrody, rangi, wyzwania i samochody do odblokowania'],t:'Osiągnięcia i nowe samochody',n:norm('Osiągnięcia i nowe samochody'),x:norm('nagrody rangi wyzwania auta odblokowanie')});   // Wersja 290 (karta osiągnięć jest schowana w czasie szukania – nie sprawdzamy jej widoczności)""")
rep("""        b.onclick=e=>{const el=it.el,kb=!e||e.detail===0;try{I.blur()}catch(er){}setCat(it.k);if(it.cat)return;""",
    """        b.onclick=e=>{const el=it.el,kb=!e||e.detail===0;try{I.blur()}catch(er){}if(it.ach){$('achOpen').click();return}setCat(it.k);if(it.cat)return;""")
rep("""        b.querySelector('b').textContent=it.t;b.querySelector('small').textContent=it.cat?it.c[3]:it.c[2];""",
    """        b.querySelector('b').textContent=it.t;b.querySelector('small').textContent=it.cat||it.ach?it.c[3]:it.c[2];""")
rep("""const b=document.createElement('button');b.type='button';b.className='setRow';const cc=CATC[it.k]||CATC.about;""",
    """const b=document.createElement('button');b.type='button';b.className='setRow';const cc=it.ach?['#f5b31c','#c98a00']:CATC[it.k]||CATC.about;""")
rep('<span id="ver">wersja 289<','<span id="ver">wersja 290<')
open(dst,'w').write(s);print('zapisano',dst)
