# Wersja 566: odchudzony rozkład jazdy – aplikacja pobiera najpierw pt_app.zip (ok. 7,5 MB zamiast ok. 29 MB pełnego pliku: tylko pociągi,
# kursy z najbliższych dni, potrzebne kolumny, tory zapisane przyrostowo i bez strat w shapes_d.txt – tools/gtfs_slim.py), a gdy go nie ma
# albo jest niepełny – pełny polish_trains.zip, jak dotąd. Mniej danych komórkowych każdego dnia, szybsze wczytanie i dużo mniej pamięci przy
# rozpakowywaniu (ok. 31 MB tekstu zamiast ok. 102 MB) – mniejsze ryzyko, że słabszy telefon zamknie stronę. Z obu plików aplikacja liczy
# dokładnie te same kursy i tory (sprawdzone na prawdziwym rozkładzie – x566real.py).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  const urls=['https://raw.githubusercontent.com/'+user+'/'+repo+'/gtfs-data/polish_trains.zip'];",
    "  const base='https://raw.githubusercontent.com/'+user+'/'+repo+'/gtfs-data/',urls=[base+'pt_app.zip',base+'polish_trains.zip'];   /* Wersja 566: najpierw odchudzony rozkład, w razie kłopotu – pełny */\n  const slimU=u=>/\\/pt_app\\.zip$/.test(u),zipHas=b=>{try{const n=new Set();fflate.unzipSync(new Uint8Array(b),{filter:f=>{n.add(f.name);return false}});return ['trips.txt','stop_times.txt','stops.txt'].every(x=>n.has(x))}catch(e){return false}};")
rep("      if(!r.body||!r.body.getReader){arm(240000);return await r.arrayBuffer()}",
    "      if(!r.body||!r.body.getReader){arm(240000);const b0=await r.arrayBuffer();if(slimU(u)&&!zipHas(b0))throw new Error('niepełny odchudzony rozkład');return b0}")
rep("      const out=new Uint8Array(n);let o=0;for(const x of parts){out.set(x,o);o+=x.length}\n      return out.buffer}",
    "      const out=new Uint8Array(n);let o=0;for(const x of parts){out.set(x,o);o+=x.length}\n      if(slimU(u)&&!zipHas(out.buffer))throw new Error('niepełny odchudzony rozkład');   // Wersja 566: uszkodzony albo niepełny – pełny plik\n      return out.buffer}")
rep("    const want=['stops.txt','trips.txt','routes.txt','stop_times.txt','calendar.txt','calendar_dates.txt','shapes.txt'];",
    "    const want=['stops.txt','trips.txt','routes.txt','stop_times.txt','calendar.txt','calendar_dates.txt','shapes.txt','shapes_d.txt'];   // 566: shapes_d – tory z odchudzonego rozkładu")
rep("""  if(need.size&&f['shapes.txt']){
    say('Wczytywanie torów…');await pause();
    const raw=new Map();
    eachRow(f['shapes.txt'],(c,ix)=>{const id=c[ix.shape_id];if(!need.has(id))return;
      let a=raw.get(id);if(!a)raw.set(id,a=[]);a.push([+c[ix.shape_pt_sequence],+c[ix.shape_pt_lat],+c[ix.shape_pt_lon]])});""",
"""  if(need.size&&(f['shapes.txt']||f['shapes_d.txt'])){
    say('Wczytywanie torów…');await pause();
    const raw=new Map();
    if(f['shapes_d.txt']){   /* Wersja 566: odchudzony rozkład – jeden tor w wierszu „id;szer0,dł0,Δszer,Δdł,…” w jednostkach 0,000001° (bez strat) */
      const T=f['shapes_d.txt'];let p=0;
      while(p<T.length){let e=T.indexOf('\\n',p);if(e<0)e=T.length;const l=T.slice(p,e).replace(/\\r$/,'');p=e+1;
        const k=l.indexOf(';');if(k<1)continue;const id=l.slice(0,k);if(!need.has(id))continue;
        const v=l.slice(k+1).split(','),a=[];let la=0,lo=0;
        for(let i=0;i+1<v.length;i+=2){la+=+v[i];lo+=+v[i+1];a.push([i>>1,la/1e6,lo/1e6])}
        if(a.length)raw.set(id,a)}
    }else eachRow(f['shapes.txt'],(c,ix)=>{const id=c[ix.shape_id];if(!need.has(id))return;
      let a=raw.get(id);if(!a)raw.set(id,a=[]);a.push([+c[ix.shape_pt_sequence],+c[ix.shape_pt_lat],+c[ix.shape_pt_lon]])});""")
rep('<span id="ver">wersja 565<','<span id="ver">wersja 566<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
