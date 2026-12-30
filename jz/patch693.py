# Wersja 693: lista „Przed nami” – granice państw na trasie: „Wjazd do Czech” · „granica: Polska – Czechy” (kraje z obrysów 691; próbki co 500 m,
# miejsce przejścia dokładniej – połowieniem; „tam i z powrotem” w odstępie < 2 km – pomijane; kraje spoza obsługiwanych – bez pozycji);
# „co przed nami” słownie – „granica, wjazd do Czech”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("/* ===== END Wersja 689 ===== */\n",
    "/* ===== END Wersja 689 ===== */\n"
    "/* ===== Wersja 693: „Przed nami” – granica państwa ===== */\n"
    "#stepList .slI.g{background:#3c5a99}\n"
    "#stepList .slI.g .ic{width:22px;height:22px;color:#fff}\n"
    "/* ===== END Wersja 693 ===== */\n")
rep("""  for(const v of slVig(route))out.push({k:'v',al:v.al,v});   // Wersja 683: płatna droga z e-winietą""",
    """  for(const v of slVig(route))out.push({k:'v',al:v.al,v});   // Wersja 683: płatna droga z e-winietą
  for(const g of slBorders(route))out.push({k:'g',al:g.al,g});   // Wersja 693: granica państwa""")
rep("""    }else if(it.k==='v'){   // Wersja 683: płatna droga z e-winietą""","""    }else if(it.k==='g'){   // Wersja 693: granica państwa
      I.className='slI g';I.innerHTML=icoSvg('flag');
      const b=document.createElement('b');b.textContent='Wjazd do '+(CTRY_GEN[it.g.to]||it.g.to);T.append(b);
      const sm=document.createElement('small');sm.textContent='granica: '+(CTRY_NM[it.g.from]||it.g.from)+' – '+(CTRY_NM[it.g.to]||it.g.to);T.append(sm);
    }else if(it.k==='v'){   // Wersja 683: płatna droga z e-winietą""")
rep("""    else if(it.k==='v')x='płatna droga '+it.v.ref+', potrzebna '""","""    else if(it.k==='g')x='granica, wjazd do '+(CTRY_GEN[it.g.to]||it.g.to);   // Wersja 693
    else if(it.k==='v')x='płatna droga '+it.v.ref+', potrzebna '""")
rep("""function vgAhead(al){""","""function slBorders(R){   // Wersja 693: przejścia granic na trasie [{al, from, to}] – wyliczone raz na trasę; tylko między obsługiwanymi krajami
  if(!R||!R.pts||!(R.len>0))return [];
  if(!R._bd){const B=[],cAt=d=>{const p=routeAt(R,d);return ctryAt(p[0],p[1])},N=Math.min(4000,Math.max(2,Math.ceil(R.len/500)));let lk=null,ld=0;
    for(let i=0;i<=N;i++){const d=R.len*i/N,c=cAt(d);if(!c)continue;   // morze, kraje spoza obsługiwanych, szczeliny między obrysami – pomijamy
      if(lk&&c!==lk&&d-ld<5000){let a=ld,b=d;while(b-a>50){const m=(a+b)/2;if(cAt(m)===lk)a=m;else b=m}B.push({al:(a+b)/2,from:lk,to:c})}   // dłuższa przerwa (nieznany kraj między) – bez pozycji
      lk=c;ld=d}
    const O=[];for(let i=0;i<B.length;i++){if(i+1<B.length&&B[i+1].al-B[i].al<2000&&B[i].from===B[i+1].to){i++;continue}O.push(B[i])}   // tam i z powrotem w odstępie < 2 km (droga wzdłuż granicy) – pomijamy
    R._bd=O}
  const al=R.along||0;return R._bd.filter(x=>x.al>al+10).slice(0,3);
}
function vgAhead(al){""")
rep('<span id="ver">wersja 692<','<span id="ver">wersja 693<')
open(dst,'w').write(s);print('zapisano',dst)
