# Wersja 697: planer – przy trasie przez granicę w opisie trasy: „ · kraje: Polska → Czechy → Austria” (obrysy z 691, po kolei; kraj liczy się od ok. 2 km
# drogi, a kraj celu – także krócej, gdy cel leży ponad 1,5 km od granicy; dłuższy odcinek poza znanymi krajami – bez listy); także po wyborze innej trasy
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""' km'+typicalTxt(a,b,r.duration)+pickNote+""","""' km'+typicalTxt(a,b,r.duration)+pickNote+ctryVia(r)+""")   # 697
rep("""  $('rinfo').textContent='Wybrana trasa: '+fmtMin(r.duration/60)+' · '+(r.distance/1000).toFixed(1).replace('.',',')+' km';""",
    """  $('rinfo').textContent='Wybrana trasa: '+fmtMin(r.duration/60)+' · '+(r.distance/1000).toFixed(1).replace('.',',')+' km'+ctryVia(r);   // 697: kraje na trasie""")
rep("""function vgAhead(al){""","""function ctryList(r){   // Wersja 697: kraje na trasie po kolei – {L: [„PL”, „CZ”…], unk: dłuższy odcinek poza znanymi krajami}; null – brak geometrii
  const co=r&&r.geometry&&r.geometry.coordinates;if(!Array.isArray(co)||co.length<2)return null;
  if(r._cl)return r._cl;
  const S=[],at=(x,y)=>S.push(ctryAt(x,y));let acc=0,next=0;   // próbki co 1 km
  for(let i=1;i<co.length;i++){const a=co[i-1],b=co[i],d=dist(a[1],a[0],b[1],b[0]);
    while(next<=acc+d){const f=d>0?(next-acc)/d:0;at(a[1]+(b[1]-a[1])*f,a[0]+(b[0]-a[0])*f);next+=1000}
    acc+=d}
  const e=co[co.length-1];at(e[1],e[0]);
  const R=[];for(const k of S){const l=R[R.length-1];if(l&&l.k===k)l.n++;else R.push({k,n:1})}
  // odcinek liczy się od ok. 2 km drogi (3 próbki z rzędu); krótszy – tylko na końcu, gdy cel na pewno leży w tym kraju (ponad 1,5 km od granicy)
  const C=[];let unk=false;
  for(let i=0;i<R.length;i++){const x=R[i];
    if(!(x.n>=3||(i===R.length-1&&x.k&&ctrySure(e[1],e[0])===x.k)))continue;
    if(!x.k){unk=true;continue}
    if(!C.includes(x.k))C.push(x.k)}
  return r._cl={L:C,unk};
}
function ctryVia(r){   // Wersja 697: „ · kraje: Polska → Czechy → Austria” – tylko przez granicę i gdy cała trasa w znanych krajach (inaczej lista byłaby niepełna)
  const c=ctryList(r);return c&&!c.unk&&c.L.length>1?' · kraje: '+c.L.map(k=>CTRY_NM[k]).join(' → '):'';
}
function vgAhead(al){""")
rep('<span id="ver">wersja 696<','<span id="ver">wersja 697<')
open(dst,'w').write(s);print('zapisano',dst)
