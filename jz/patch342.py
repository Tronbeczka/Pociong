# Wersja 342: „gdzie jest najbliższa pizzeria?”, „najbliższy bankomat”, „restauracja”, „hotel”, „kawa” – wyszukiwanie miejsca wokół auta
# (wyszukiwarka adresów), najbliższy wynik głosem i podpowiedź z „Prowadź” (z trasą także „Dodaj przystanek”); dotąd „Nie rozumiem”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""async function wcVoice(){""","""async function nearVoice(q){   // Wersja 342: dowolne miejsce w pobliżu – najbliższy z wyników wyszukiwarki (do 50 km)
  const p=(typeof gpsOk!=='undefined'&&gpsOk)||last;if(!p)return 'Nie mam jeszcze pozycji GPS.';
  let L;try{L=await geocode(q)}catch(e){return 'Nie udało się wyszukać. Sprawdź połączenie z internetem.'}
  const A=(L||[]).map(x=>({x,d:dist(p.lat,p.lon,x.lat,x.lon)})).filter(a=>a.d<50000).sort((a,b)=>a.d-b.d);
  if(!A.length)return 'Nie znaleziono w pobliżu: '+q+'.';
  const it=A[0],pr=String(it.x.title||'').split(' – '),nm=pr.length===2?pr[1]:(it.x.title||it.x.label),st=pr.length===2?pr[0]:'';   // „ulica – nazwa” → nazwa na początku
  const o={lat:it.x.lat,lon:it.x.lon},drv=route&&!window.preview&&!window.browse,sub=[st,it.x.sub].filter(Boolean).join(', ');
  evToast('📍 '+nm,(sub?sub+' · ':'')+fmtD(it.d)+' stąd',drv?[['Dodaj przystanek',()=>pdAddStop(o,nm)],['Prowadź',()=>nbGo(o,nm)]]:[['Prowadź',()=>nbGo(o,nm)]],15000);
  return 'Najbliżej: '+nm+', '+sayDist(it.d)+' stąd.';
}
async function wcVoice(){""")
rep("""    else if(/^(anuluj|koniec|nieważne""","""    else if((m=t.match(/^(?:gdzie (?:jest |są |sa |znajdę |znajde )?)?(?:najbliższ\\S*|najblizsz\\S*|jakaś|jakas|jakiś|jakis|jakieś|jakies)\\s+(.{3,40})$/))||(m=t.match(/^(restauracja|restauracje|pizzeria|kawiarnia|hotel|hotele|bankomat|sklep|market|piekarnia|jedzenie|kawa|nocleg|mcdonald\\S*|kfc)$/))){   // Wersja 342
      const q={jedzenie:'restauracja',kawa:'kawiarnia',nocleg:'hotel'}[m[1]]||m[1];reply(await nearVoice(q))}
    else if(/^(anuluj|koniec|nieważne""")
rep('<span id="ver">wersja 341<','<span id="ver">wersja 342<')
open(dst,'w').write(s);print('zapisano',dst)
