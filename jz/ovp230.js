// zapytanie do serwerów Overpass. Wersja 230: najpierw do jednego; następny dopiero po błędzie poprzedniego albo gdy ten nie odpowiada przez 4 s
// (poprzedni pracuje dalej – wygrywa pierwsza poprawna odpowiedź). Dotąd każde zapytanie szło od razu do trzech serwerów – trzy razy więcej połączeń.
function fetchOverpass(q,ms,tag){
  const urls=['https://overpass-api.de/api/interpreter','https://overpass.private.coffee/api/interpreter','https://overpass.kumi.systems/api/interpreter'];
  const ctl=urls.map(()=>new AbortController());
  return new Promise((ok,no)=>{let fails=0,err='',won=false,started=0,hed=null;
    const t0=performance.now(),rec=tag?{t:Date.now(),tag,r:{}}:null,note=(i,x)=>{if(rec&&rec.r[i]&&rec.r[i].s==null){rec.r[i].s=x;rec.r[i].ms=Math.round(performance.now()-t0)}};   // Wersja 170: wynik każdego serwera do okna ze stanem danych
    if(rec){urls.forEach((u,i)=>{rec.r[i]={h:u.split('/')[2],s:null,ms:0,on:0}});X_LOG.ov.push(rec);if(X_LOG.ov.length>8)X_LOG.ov.shift()}
    const to=setTimeout(()=>{ctl.forEach(c=>c.abort());for(let k=started;k<urls.length;k++)note(k,'nie pytano (koniec czasu)');if(!won)no(new Error(err||'brak odpowiedzi'))},window.__ovTo||ms||26000);   // zawieszone połączenie: po 26 s (szybkie zapytania: krócej) rezygnujemy
    const done=f=>x=>{clearTimeout(to);clearTimeout(hed);f(x)};ok=done(ok);no=done(no);
    const next=()=>{if(won||started>=urls.length)return;const i=started++,u=urls[i];if(rec)rec.r[i].on=1;
      clearTimeout(hed);if(started<urls.length)hed=setTimeout(next,window.__ovHedge||4000);   // nie odpowiada – pytamy też następny
      fetch(u,{method:'POST',body:'data='+encodeURIComponent(q),signal:ctl[i].signal})
        .then(r=>{if(!r.ok)throw new Error('HTTP '+r.status);return r.json()})
        .then(j=>{if(!j||!Array.isArray(j.elements)||(j.remark&&/runtime error|timed out|out of memory/i.test(j.remark)))throw new Error('overpass: '+(j&&j.remark||'bad'));   // przeciążony serwer odpowiada kodem 200 i uwagą o przekroczonym czasie
          if(won)return;won=true;note(i,'ok');ctl.forEach((c,k)=>{if(k!==i)c.abort()});for(let k=started;k<urls.length;k++)note(k,'nie pytano (odpowiedział wcześniejszy)');ok(j)})
        .catch(e=>{note(i,won?'przerwano (wygrał inny serwer)':ctl[i].signal.aborted?'brak odpowiedzi w '+Math.round((window.__ovTo||ms||26000)/1000)+' s':String((e&&e.message)||e).slice(0,50));if(won)return;err=e.message;
          if(++fails>=urls.length)no(new Error(err));else if(!ctl[i].signal.aborted)next()});   // błąd – od razu następny serwer
    };
    next();
  });
}
