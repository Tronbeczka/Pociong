# Wersja 533: głos – „jak daleko do Krakowa?”, „ile do Opola?”, „ile kilometrów do domu?” – odległość do wskazanego miejsca (dotąd „jak
# daleko do …” odpowiadało czasem dojazdu do bieżącego celu, nawet innego, a „ile do …” – „Nie rozumiem”): cel trasy – jak „ile do celu”;
# inne miejsce – w linii prostej, z nazwą znalezionego miejsca; „ile do skrętu/zjazdu/ronda” – najbliższy manewr; „ile do stacji” – stacje
# paliw; „ile do korka” – korki; pytania o pociąg i przejazd – jak dotąd (osobne gałęzie)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  function backV(){const r=window.backClose",
    """  async function farV(x,q){   /* Wersja 533: odległość do miejsca wskazanego głosem; x – małymi literami, q – jak usłyszane */
    const p=(typeof gpsOk!=='undefined'&&gpsOk)||last;if(!p)return 'Nie mam jeszcze pozycji GPS.';
    const say=d=>d<10000?kmSay(d,50,true):(Math.round(d/1000)===1?'1 kilometra':Math.round(d/1000)+' kilometrów');
    const at=(nm,lat,lon)=>{if(route&&endPt&&!window.preview&&!window.browse&&dist(endPt.lat,endPt.lon,lat,lon)<=1500){const e=etaText();if(e)return e}   // cel trasy – pozostała droga i przyjazd
      return nm+' – w linii prostej około '+say(dist(p.lat,p.lon,lat,lon))+'.'};
    if(/^(?:domu|pracy)$/.test(x)){const h=x==='domu',pl=h?places.home:places.work;if(!pl)return 'Adres '+x+' nie jest zapisany. Zapisz go w planerze trasy.';return at(h?'Dom':'Praca',pl.lat,pl.lon)}
    {const fv=favMatch(x);if(fv)return at(fv.title,fv.lat,fv.lon)}
    let l=null;try{l=await geocode(q)}catch(e){return 'Nie mogę teraz wyszukać „'+q+'” – brak połączenia z internetem.'}
    const fold=y=>String(y||'').toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').replace(/ł/g,'l');
    const fit=it=>{const hw=fold((it.title||'')+' '+(it.label||'')).split(/[^a-z0-9]+/).filter(Boolean);return fold(x).split(/[^a-z0-9]+/).filter(w=>w.length>=3).every(w=>hw.some(h=>h.startsWith(w.slice(0,3))))};   // 3 litery: odmiana („Kątów” – „Kąty”, „Piły” – „Piła”)
    l=(l||[]).filter(fit);if(!l.length)return 'Nie znaleziono: '+q+'.';
    const it=l[0];return at(it.title||it.label,it.lat,it.lon)}
  function backV(){const r=window.backClose""")
rep("    }else if((/(ile (\\S+ )?do celu|jak daleko|kiedy dojad|ile jeszcze|",
    """    }else if((m=t.match(/^(?:jak daleko|ile(?: jeszcze)?(?: (?:kilometrów|kilometrow|km))?)(?: (?:jest|mamy|zostało|zostalo))? do\\s+(.+)$/))&&!/(przejazd|przejeźd|przejezd|pociąg|pociag|fotoradar|radar)/.test(m[1])){   /* Wersja 533 */
      const x=m[1],q=raw.length===t.length?raw.slice(raw.length-x.length):x;
      if(/^(?:celu|cel|końca|konca|mety|miejsca)(?:\\s|$)/.test(x)){reply(etaText()||'Nie ma wyznaczonej trasy');return}   // „ile do końca trasy” – jak „ile do celu”
      if(/^(?:(?:najbliższ|najblizsz|następn|nastepn|kolejn)\\S* )?(?:skrętu|skretu|zakrętu|zakretu|manewru|zjazdu|ronda|skrzyżowania|skrzyzowania)(?:\\s|$)/.test(x)){reply(navRepeatTxt()||'Nie ma wyznaczonej trasy');return}
      if(/^(?:(?:najbliższ|najblizsz)\\S* )?stacj\\S*(?: (?:paliw|benzynow\\S*))?$/.test(x)){reply(await pdVoice('fuel'));return}
      if(/^(?:(?:najbliższ|najblizsz|następn|nastepn)\\S* )?(?:korka|korków|korkow|zatoru)$/.test(x)){reply(jamVoice());return}   // „ile do korka” – jak „czy są korki”
      reply(await farV(x.replace(/^(?:najbliższ|najblizsz)\\S*\\s+/,''),q.replace(/^(?:najbliższ|najblizsz)\\S*\\s+/i,'')))   // „ile do najbliższej apteki” – szukamy „apteki”
    }else if((/(ile (\\S+ )?do celu|jak daleko|kiedy dojad|ile jeszcze|""")
rep('<span id="ver">wersja 532<','<span id="ver">wersja 533<')
open(dst,'w').write(s);print('zapisano',dst)
