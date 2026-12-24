# Wersja 529: głos – „kiedy zachód słońca?”, „kiedy się ściemni?”, „ile jeszcze będzie jasno?” (dotąd czas dojazdu), „wschód słońca”,
# „kiedy będzie jasno?” – godzina z położenia auta (te same obliczenia co tryb nocny), przy zachodzie także „za ile”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  function backV(){const r=window.backClose",
    """  function sunV(rise){   /* Wersja 529: najbliższy zachód (rise – wschód) Słońca w miejscu auta; −0,833° – górny brzeg tarczy z załamaniem światła */
    const p=(typeof gpsOk!=='undefined'&&gpsOk)||last;if(!p)return 'Nie mam jeszcze pozycji GPS.';
    const h0=-.833,now=Date.now(),el=ms=>sunElev(p.lat,p.lon,ms),up=el(now)>h0;
    const nx=w=>{let pv=el(now);for(let k=1;k<=48*60;k++){const ms=now+k*60000,e=el(ms);if(w?pv<=h0&&e>h0:pv>h0&&e<=h0)return ms;pv=e}return null};
    const n=new Date(),tm=new Date(n.getFullYear(),n.getMonth(),n.getDate()+1),
      at=ms=>{const d=new Date(ms);return (d.toDateString()===n.toDateString()?'':d.toDateString()===tm.toDateString()?'jutro ':d.toLocaleDateString('pl-PL',{day:'numeric',month:'long'})+' ')+'o '+d.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})},
      za=ms=>{const k=Math.round((ms-now)/60000),h=Math.floor(k/60),m=k%60;return k<1?'':' – za '+(h?(h===1?'godzinę':plN(h,'godzinę','godziny','godzin'))+(m?' i ':''):'')+(m?(m===1?'minutę':plN(m,'minutę','minuty','minut')):'')};
    const S=nx(false),R=nx(true);if(!S||!R)return 'Nie umiem teraz policzyć godziny wschodu i zachodu Słońca.';
    if(rise)return up?'Słońce już wzeszło. Zachód słońca '+at(S)+za(S)+'.':'Wschód słońca '+at(R)+'.';
    return up?'Zachód słońca '+at(S)+za(S)+'.':'Słońce już zaszło. Wschód słońca '+at(R)+'.'}
  function backV(){const r=window.backClose""")
rep("    }else if(/^(?:wznów|wznow)(?:\\s+(?:trasę|trase|nawigację",
    """    }else if(/(zach(?:ód|od)\\S* (?:słońca|slonca)|(?:zajdzie|zachodzi) (?:słońce|slonce)|ściemni|sciemni|(?:robi|zrobi) (?:się|sie) ciemno|(?:będzie|bedzie) ciemno|zmrok|zmierzch|ile (?:jeszcze )?(?:będzie|bedzie) jasno|do (?:której|ktorej) (?:jest |będzie |bedzie )?jasno)/.test(t)){reply(sunV(false))   /* Wersja 529 */
    }else if(/(wsch(?:ód|od)\\S* (?:słońca|slonca)|(?:wzejdzie|wschodzi) (?:słońce|slonce)|rozjaśni|rozjasni|(?:robi|zrobi) (?:się|sie) jasno|(?:będzie|bedzie) jasno|^(?:o (?:której|ktorej) |kiedy )?(?:świt|swit)$)/.test(t)){reply(sunV(true))   /* 529 */
    }else if(/^(?:wznów|wznow)(?:\\s+(?:trasę|trase|nawigację""")
rep('<span id="ver">wersja 528<','<span id="ver">wersja 529<')
open(dst,'w').write(s);print('zapisano',dst)
