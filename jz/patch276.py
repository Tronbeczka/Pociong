# Wersja 276: ostrzeżenie „kończy się prawy pas” bez fałszywych alarmów na drogach szybkiego ruchu. Przejazd testowy trasą z TomTom (zastępnik ttstub.py):
# na 15 km A4 i alei Karkonoskiej pięć razy „Za 450 metrów kończy się prawy pas” – to końce pasów rozbiegowych przy cudzych wjazdach (pas dochodzi
# przy łączniku i po kilkuset metrach znika), a auto jedzie pasem zasadniczym. Teraz pas, który zaczął się najwyżej 1,2 km przed swoim końcem
# (wcześniej pasów było mniej) ostrzega tylko wtedy, gdy trasa sama w tym miejscu wjechała na drogę (wjazd/włączenie się/rozwidlenie do 1,5 km przed
# początkiem pasa, skręt do 300 m, albo sama trasa biegnie łącznikiem). Prawdziwe zwężenia (pas biegnący dłużej) – jak dotąd. Skan pasów obejmuje też
# 600 m za autem (początek pasa).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  for(let a=Math.ceil(al/st)*st;a<=a1;a+=st){   // punkty co 10 m od początku trasy (stałe – to samo miejsce przy każdym przeliczeniu)""",
    """  for(let a=Math.ceil(Math.max(0,al-600)/st)*st;a<=a1;a+=st){   // punkty co 10 m od początku trasy (stałe – to samo miejsce przy każdym przeliczeniu); od 600 m za autem – początek pasa rozbiegowego (wersja 276)""")
rep("""  const man=(R.steps||[]).filter(s=>LE_MAN.has(s.type)).map(s=>s.off);
  const nearMan=A=>man.some(o=>Math.abs(o-A)<45);""","""  const man=(R.steps||[]).filter(s=>LE_MAN.has(s.type)).map(s=>s.off);
  const nearMan=A=>man.some(o=>Math.abs(o-A)<45);
  const entr=(R.steps||[]).filter(s=>LE_MAN.has(s.type)).map(s=>({o:s.off,w:s.type==='on ramp'||s.type==='merge'||s.type==='fork'?1500:300}));
  const accel=(i,A)=>{   // Wersja 276: kończący się pas doszedł najwyżej 1,2 km wcześniej (pas rozbiegowy, krótki pas przy skrzyżowaniu), a trasa w tym miejscu
    const r1=runs[i];if(r1.lk)return false;   // nie wjechała na drogę (łącznikiem, skrętem) – auto jedzie dalej swoim pasem, ostrzeżenie byłoby fałszywym alarmem
    for(let k=i-1;k>=0;k--){const rk=runs[k],nx=runs[k+1];
      if(nx.a-rk.b>st+1||A-rk.b>1200)return false;   // przerwa w danych albo pas biegnie dłużej – prawdziwe zwężenie
      if(rk.lk)return false;   // trasa dojechała łącznikiem – auto jest na tym pasie
      if(rk.nAll<r1.nAll){   // tu pasów było mniej – pas doszedł niedawno
        if(entr.some(e=>e.o>=rk.b-e.w&&e.o<=A))return false;   // trasa w tym miejscu wjechała na drogę (wjazd, skręt)
        for(let d=rk.b-150;d<=rk.b-30;d+=20){if(d<0)continue;const q=routeAt(R,d),q2=routeAt(R,d+10);if(rampAt(q[0],q[1],bear(q[0],q[1],q2[0],q2[1])))return false}   // trasa biegła łącznikiem
        return true;
      }
    }
    return false;   // początku pasa nie widać – ostrzegamy jak dotąd
  };""")
rep("""      if(r2&&r2.a-r1.b<=st+1&&r2.n>=r1.n)continue;   // dalej tyle samo pasów – oznaczenie niepewne
      LEX.list.push({A,side,n1:r1.n,n2:r2&&r2.a-r1.b<=st+1?r2.n:null});continue;""","""      if(r2&&r2.a-r1.b<=st+1&&r2.n>=r1.n)continue;   // dalej tyle samo pasów – oznaczenie niepewne
      if(accel(i,A))continue;
      LEX.list.push({A,side,n1:r1.n,n2:r2&&r2.a-r1.b<=st+1?r2.n:null});continue;""")
rep("""    const P=routeAt(R,A);if(leJunction(P))continue;
    LEX.list.push({A,side:null,n1:r1.n,n2:r2.n});""","""    const P=routeAt(R,A);if(leJunction(P))continue;
    if(accel(i,A))continue;   // Wersja 276: zwężenie zaraz za miejscem, gdzie pasów przybyło – pas rozbiegowy albo krótki pas przy skrzyżowaniu
    LEX.list.push({A,side:null,n1:r1.n,n2:r2.n});""")
rep("""  return {id:w.id,k,kc:Math.max(0,LN_K.indexOf(k)),nf,nb,c,ow,N,multi,tf,tb,xf,xb,rb:(t.junction==='roundabout'||t.junction==='circular')?1:0,z:(t.bridge&&t.bridge!=='no')||+t.layer>0?1:0,g:ga};""",
    """  return {id:w.id,k,kc:Math.max(0,LN_K.indexOf(k)),nf,nb,c,ow,N,multi,tf,tb,xf,xb,rb:(t.junction==='roundabout'||t.junction==='circular')?1:0,z:(t.bridge&&t.bridge!=='no')||+t.layer>0?1:0,g:ga,lk:/_link$/.test(t.highway||'')?1:0};   // lk – łącznik (wersja 276)""")
rep("""    cur={id:w.id,fwd:m.fwd,a,b:a,nAll,n:car,xm,tl:(m.fwd?w.tf:w.tb)||'',rb:w.rb};runs.push(cur);""",
    """    cur={id:w.id,fwd:m.fwd,a,b:a,nAll,n:car,xm,tl:(m.fwd?w.tf:w.tb)||'',rb:w.rb,lk:w.lk|0};runs.push(cur);""")
rep("""if(q.a-p.b<=st+1&&q.n===p.n&&q.nAll===p.nAll&&!q.rb&&!p.rb)""","""if(q.a-p.b<=st+1&&q.n===p.n&&q.nAll===p.nAll&&!q.rb&&!p.rb&&q.lk===p.lk)""")
rep("""        if(ra&&ra.length>=4){ra.k=cls;ra.o=owT?1:0;ra.kw=cw;ra.od=owT?((pr.oneway==-1||pr.oneway==='-1')?-1:1):0;if(clK)ra.cl=clK;""",
    """        if(ra&&ra.length>=4){ra.k=cls;ra.o=owT?1:0;ra.kw=cw;ra.od=owT?((pr.oneway==-1||pr.oneway==='-1')?-1:1):0;if(clK)ra.cl=clK;if(pr.ramp==1||pr.ramp==='1')ra.rp=1;""")   # rp – łącznik dowolnej klasy (wersja 276)
rep("""(l.o||(l.o=[])).push(ra.o||0)}""","""(l.o||(l.o=[])).push(ra.o||0);(l.r||(l.r=[])).push(ra.rp||0)}""")
rep("""function snapPoint(lat,lon,hr){""","""function rampAt(lat,lon,hd){   // Wersja 276: czy w tym miejscu (do 8 m, zgodny kierunek) biegnie łącznik – wjazd/zjazd dowolnej klasy, z mapy wektorowej
  const D=vecData;if(!D||!D.RS||!D.RS.length)return false;
  const g=snapGrid(D),CS=40,kx=111195*Math.cos(rad(D.lat)),X=(lon-D.lon)*kx,Y=(lat-D.lat)*111195,hr=rad(hd);
  let best=8,rp=false;const cx=Math.floor(X/CS),cy=Math.floor(Y/CS);
  for(let u=cx-1;u<=cx+1;u++)for(let v=cy-1;v<=cy+1;v++){const l=g.get(u+','+v);if(!l)continue;
    for(let j=0;j<l.length;j+=4){const dx=l[j+2]-l[j],dy=l[j+3]-l[j+1],L2=dx*dx+dy*dy;if(L2<.01)continue;
      let t=((X-l[j])*dx+(Y-l[j+1])*dy)/L2;t=t<0?0:t>1?1:t;const d=Math.hypot(l[j]+dx*t-X,l[j+1]+dy*t-Y);if(d>=best)continue;
      let da=Math.abs(Math.atan2(dx,dy)-hr)%Math.PI;da=Math.min(da,Math.PI-da);if(da>.6)continue;
      best=d;rp=!!(l.r&&l.r[j>>2]);
    }}
  return rp;
}
function snapPoint(lat,lon,hr){""")
rep('<span id="ver">wersja 275<','<span id="ver">wersja 276<')
open(dst,'w').write(s);print('zapisano',dst)
