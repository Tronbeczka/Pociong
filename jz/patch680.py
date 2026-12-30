# Wersja 680: godziny otwarcia z OSM – parser rozumie też n-ty dzień tygodnia w miesiącu („Su[-1]” – ostatnia niedziela, „Sa[1,3]”, „Su[1-2]”; np. niedziele
# handlowe) i dwukropek po dniach tygodnia („Mo-Fr: 08:00-16:00”); dotąd takie wpisy w ogóle nie dawały godzin
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    return null;   // lata, [n], „+”, „/” i inne – nie obsługujemy
  }""","""    if(c==='['){const m2=/^\\[([^\\]]{1,20})\\]/.exec(r);if(!m2)return null;const S=new Set();   // Wersja 680: n-ty dzień tygodnia w miesiącu – „Su[-1]” (ostatnia niedziela), „Sa[1,3]”, „Su[1-2]”
      for(const g of m2[1].split(',')){const q=/^\\s*(-?[1-5])\\s*(?:-\\s*(-?[1-5])\\s*)?$/.exec(g);if(!q)return null;const a=+q[1],b=q[2]!=null?+q[2]:a;if((a<0)!==(b<0)||b<a)return null;for(let k=a;k<=b;k++)S.add(k)}
      T.push({k:'nth',v:S});i+=m2[0].length;continue}
    return null;   // lata, „+”, „/” i inne – nie obsługujemy
  }""")
rep("""    if(at('wd')||at('ph')){r.W=new Set();
      for(;;){if(at('ph')){p++;r.ph=1;ph=1}
        else if(at('wd')){const a=T[p++].v;if(at('-')){p++;if(!at('wd'))return null;const b=T[p++].v;for(let k=a;;k=(k+1)%7){r.W.add(k);if(k===b)break}}else r.W.add(a)}
        else return null;
        if(at(',')&&T[p+1]&&(T[p+1].k==='wd'||T[p+1].k==='ph')){p++;continue}
        break}}""","""    if(at('wd')||at('ph')){r.W=new Set();const F=new Set();   // 680: F – dni bez „[n]” (każdy taki dzień miesiąca)
      for(;;){if(at('ph')){p++;r.ph=1;ph=1}
        else if(at('wd')){const a=T[p++].v;if(at('-')){p++;if(!at('wd'))return null;const b=T[p++].v;for(let k=a;;k=(k+1)%7){r.W.add(k);F.add(k);if(k===b)break}}
          else{r.W.add(a);if(at('nth')){const S=T[p++].v,N=r.N||(r.N=new Map()),o=N.get(a);N.set(a,o?new Set([...o,...S]):S)}else F.add(a)}}   // 680: „Su[-1]”, „Su[1],Su[3]”
        else return null;
        if(at(',')&&T[p+1]&&(T[p+1].k==='wd'||T[p+1].k==='ph')){p++;continue}
        break}
      if(r.N){for(const k of F)r.N.delete(k);if(!r.N.size)r.N=null}
      if(at(':'))p++}   // 680: „Mo-Fr: 08:00-16:00” (częsty zapis z dwukropkiem)""")
rep("""  if(R.length===1&&!r0.D&&!r0.cm&&r0.st!=='off'""","""  if(R.length===1&&!r0.D&&!r0.N&&!r0.cm&&r0.st!=='off'""")
rep("""    if(r.W&&!(r.W.has(dow)||(r.ph&&hol)))continue;""",
    """    if(r.W&&!((r.W.has(dow)&&(!r.N||!r.N.has(dow)||ohNth(r.N.get(dow),dt)))||(r.ph&&hol)))continue;   // 680: n-ty dzień tygodnia w miesiącu""")
rep("""function ohDay(P,y,m,d){""","""function ohNth(S,dt){   // Wersja 680: czy dt to n-ty (S: 1…5) albo n-ty od końca (−1…−5) taki dzień tygodnia w miesiącu
  const d=dt.getDate(),L=new Date(dt.getFullYear(),dt.getMonth()+1,0).getDate();return S.has(Math.ceil(d/7))||S.has(-Math.ceil((L-d+1)/7));
}
function ohDay(P,y,m,d){""")
rep('<span id="ver">wersja 679<','<span id="ver">wersja 680<')
open(dst,'w').write(s);print('zapisano',dst)
