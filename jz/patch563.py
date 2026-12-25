# Wersja 563: pobieranie rozkładu jazdy odporne na zerwane połączenie – gdy serwer przestaje przesyłać dane (słaby zasięg, połączenie
# „wisi”), po 30 s bez nowych danych pobieranie jest przerywane i ponawiane według zwykłego harmonogramu (15 s, 30 s, 1 min…); dotąd takie
# pobieranie mogło wisieć do końca jazdy z napisem „pobieranie…”, a rozkład nie wczytywał się wcale (żadnych ostrzeżeń o pociągach).
# Do tego postęp pobierania w procentach („Rozkład jazdy: pobieranie… 45%”).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  for(const u of urls){
    try{st('pobieranie…');const r=await fetch(u,{cache:'no-cache'});if(!r.ok)throw new Error('HTTP '+r.status);return await r.arrayBuffer()}
    catch(e){err=e.message}
  }""","""  for(const u of urls){   /* Wersja 563: 30 s bez nowych danych – przerywamy (zerwane połączenie potrafi wisieć bez końca); postęp w procentach */
    const ac=new AbortController();let wd=0;const arm=ms=>{clearTimeout(wd);wd=setTimeout(()=>ac.abort(),ms*ttK())};
    try{st('pobieranie…');arm(30000);const r=await fetch(u,{cache:'no-cache',signal:ac.signal});if(!r.ok)throw new Error('HTTP '+r.status);
      const tot=+(r.headers.get('content-length')||0),enc=r.headers.get('content-encoding');
      if(!r.body||!r.body.getReader){arm(240000);return await r.arrayBuffer()}
      const rd=r.body.getReader(),parts=[];let n=0,pc=-1;
      for(;;){arm(30000);const q=await rd.read();if(q.done)break;parts.push(q.value);n+=q.value.length;
        if(tot>0&&!enc&&n<tot){const p=Math.floor(n/tot*100);if(p!==pc){pc=p;st('pobieranie… '+p+'%')}}}
      const out=new Uint8Array(n);let o=0;for(const x of parts){out.set(x,o);o+=x.length}
      return out.buffer}
    catch(e){err=e&&e.name==='AbortError'?'timeout – serwer rozkładu przestał przesyłać dane':String(e&&e.message||e)}
    finally{clearTimeout(wd)}
  }""")
rep('<span id="ver">wersja 562<','<span id="ver">wersja 563<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
