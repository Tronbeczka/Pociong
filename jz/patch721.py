# Wersja 721: granica przekraczana promem (np. Gdynia → Karlskrona, Świnoujście → Ystad) – dotąd przerwa nad morzem (> 5 km bez obsługiwanego kraju)
# nie dawała przejścia granicy; teraz, gdy przerwę obejmuje odcinek promowy trasy, granica jest tam, gdzie trasa promu wchodzi w pas morza przy brzegu
# kraju docelowego (najdalej w porcie zejścia z promu): na liście „Przed nami” „Wjazd do Szwecji” · „prom: Polska – Szwecja”, przypomnienie z limitami
# ok. 3 km wcześniej; przerwa bez promu (nieznany kraj, np. obwód królewiecki) – jak dotąd, bez pozycji
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""      if(lk&&c!==lk&&d-ld<5000){let a=ld,b=d;while(b-a>50){const m=(a+b)/2;if(cAt(m)===lk)a=m;else b=m}B.push({al:(a+b)/2,from:lk,to:c})}   // dłuższa przerwa (nieznany kraj między) – bez pozycji""",
    """      if(lk&&c!==lk&&d-ld<5000){let a=ld,b=d;while(b-a>50){const m=(a+b)/2;if(cAt(m)===lk)a=m;else b=m}B.push({al:(a+b)/2,from:lk,to:c})}   // dłuższa przerwa (nieznany kraj między) – bez pozycji
      else if(lk&&c!==lk){const f=(R.steps||[]).find(q=>(q.fe||q.type==='ferry')&&q.off!=null&&q.off<d&&q.off+(+q.dist||0)>ld);   // Wersja 721: przerwa nad morzem pod promem – granica przy pierwszym punkcie kraju docelowego (najdalej przy zejściu z promu)
        if(f)B.push({al:Math.min(d,Math.max(ld,f.off+(+f.dist||0))),from:lk,to:c,fe:1})}""")
rep("""      const sm=document.createElement('small');sm.textContent='granica: '+(CTRY_NM[it.g.from]||it.g.from)+' – '+(CTRY_NM[it.g.to]||it.g.to);T.append(sm);""",
    """      const sm=document.createElement('small');sm.textContent=(it.g.fe?'prom: ':'granica: ')+(CTRY_NM[it.g.from]||it.g.from)+' – '+(CTRY_NM[it.g.to]||it.g.to);T.append(sm);   // 721: promem""")
rep('<span id="ver">wersja 720<','<span id="ver">wersja 721<')
open(dst,'w').write(s);print('zapisano',dst)
