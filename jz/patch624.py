# Wersja 624: godziny otwarcia z OpenStreetMap (opening_hours) – parser podzbioru składni (24/7, dni tygodnia, święta PH – polskie dni wolne,
# miesiące i daty, godziny także przez północ, reguły „;” i „,”, off/open/unknown, komentarze) i lista „W pobliżu” (bez trasy):
# przy stacjach paliw, ładowarkach i parkingach „otwarte do 22:00”, „otwarte całą dobę” albo „zamknięte – otwarcie jutro o 06:00”.
# Czego nie rozumiemy – nic nie pokazujemy; w święto, o którym godziny milczą – też nic (nie zgadujemy).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
OH=r"""// ================= Wersja 624: godziny otwarcia z OpenStreetMap (opening_hours) =================
// Podzbiór składni: 24/7; reguły „;” (późniejsza zastępuje wcześniejsze w swoje dni) i dodatkowe „,” (dokładają godziny; „off” zamyka);
// dni tygodnia (Mo-Fr, Sa,Su), święta PH (polskie dni wolne od pracy), miesiące i daty (Apr-Oct:, Apr 1-Oct 31:, Dec 24,31), godziny
// (08:00-12:00,13:00-17:00, przez północ 22:00-05:00), open / off / closed / unknown, komentarz w cudzysłowie (te dni – bez pewności).
// Czego nie rozumiemy (wschód słońca, numery tygodni, ferie SH, „||”, lata…) – null: wtedy nic nie pokazujemy.
// W święto, o którym godziny milczą (brak PH), też nic nie pokazujemy – sklep czynny „Mo-Sa” w święto zwykle jest zamknięty.
const OH_WD={su:0,mo:1,tu:2,we:3,th:4,fr:5,sa:6},OH_MO={jan:1,feb:2,mar:3,apr:4,may:5,jun:6,jul:7,aug:8,sep:9,oct:10,nov:11,dec:12};
function ohParse(s){
  if(typeof s!=='string')return null;s=s.trim();if(!s||s.length>500||s.includes('||'))return null;
  if(/^24\/7$/.test(s))return {all:1,R:[],ph:0};
  const T=[];
  for(let i=0;i<s.length;){
    const c=s[i],r=s.slice(i);let m;
    if(/\s/.test(c)){i++;continue}
    if(c==='"'){const j=s.indexOf('"',i+1);if(j<0)return null;T.push({k:'cm'});i=j+1;continue}
    if(c===';'||c===','||c===':'){T.push({k:c});i++;continue}
    if(r.startsWith('24/7')){T.push({k:'st',v:'open'});i+=4;continue}
    if(c==='-'||c==='–'||c==='—'){T.push({k:'-'});i++;continue}
    if((m=/^(\d{1,2})[:.](\d{2})(?!\d)/.exec(r))){const h=+m[1],n=+m[2];if(n>59||h>48)return null;T.push({k:'tm',v:h*60+n});i+=m[0].length;continue}
    if((m=/^\d{1,2}(?!\d)/.exec(r))){T.push({k:'n',v:+m[0]});i+=m[0].length;continue}
    if((m=/^[A-Za-z]+/.exec(r))){const w=m[0].toLowerCase();i+=m[0].length;
      if(w in OH_WD)T.push({k:'wd',v:OH_WD[w]});else if(w in OH_MO)T.push({k:'mo',v:OH_MO[w]});
      else if(w==='ph')T.push({k:'ph'});else if(w==='off'||w==='closed')T.push({k:'st',v:'off'});
      else if(w==='open')T.push({k:'st',v:'open'});else if(w==='unknown')T.push({k:'st',v:'unk'});
      else return null;   // SH, week, sunrise, easter…
      continue}
    return null;   // lata, [n], „+”, „/” i inne – nie obsługujemy
  }
  const R=[];let p=0,ph=0;
  const at=k=>T[p]&&T[p].k===k;
  const day=()=>{if(!at('n'))return null;const v=T[p].v;if(v<1||v>31)return undefined;p++;return v};
  while(p<T.length){
    const add=R.length>0&&T[p-1]&&T[p-1].k===',',r={add,D:null,W:null,ph:0,T:[],st:null,cm:0};
    // daty i miesiące (opcjonalnie zakończone „:”)
    if(at('mo')){r.D=[];
      for(;;){if(!at('mo'))return null;const m1=T[p++].v,d1=day();if(d1===undefined)return null;
        let a=m1*100+(d1||1),b=m1*100+(d1||31);
        if(at('-')){p++;
          if(at('mo')){const m2=T[p++].v,d2=day();if(d2===undefined||(d1==null)!==(d2==null))return null;b=m2*100+(d2||31)}
          else{const d2=day();if(d2==null||d1==null)return null;b=m1*100+d2}}
        r.D.push([a,b]);
        while(at(',')&&T[p+1]&&T[p+1].k==='n'&&d1!=null){p++;const d=day();if(!d)return null;r.D.push([m1*100+d,m1*100+d])}   // Dec 24,31
        if(at(',')&&T[p+1]&&T[p+1].k==='mo'){p++;continue}
        break}
      if(at(':'))p++}
    // dni tygodnia i święta
    if(at('wd')||at('ph')){r.W=new Set();
      for(;;){if(at('ph')){p++;r.ph=1;ph=1}
        else if(at('wd')){const a=T[p++].v;if(at('-')){p++;if(!at('wd'))return null;const b=T[p++].v;for(let k=a;;k=(k+1)%7){r.W.add(k);if(k===b)break}}else r.W.add(a)}
        else return null;
        if(at(',')&&T[p+1]&&(T[p+1].k==='wd'||T[p+1].k==='ph')){p++;continue}
        break}}
    // godziny
    while(at('tm')){const a=T[p++].v;if(!at('-'))return null;p++;if(!at('tm'))return null;let b=T[p++].v;
      if(a>=1440)return null;if(b<=a)b+=1440;if(b>a+1440)return null;r.T.push([a,b]);
      if(at(',')&&T[p+1]&&T[p+1].k==='tm'){p++;continue}
      break}
    if(at('st'))r.st=T[p++].v;
    if(at('cm')){p++;r.cm=1}
    if(!r.D&&!r.W&&!r.T.length&&!r.st){if(!r.cm)return null;r.st='unk'}   // sam komentarz
    if(r.cm&&!r.T.length&&!r.st)r.st='unk';   // dni z komentarzem bez godzin („po umówieniu”)
    R.push(r);
    if(p>=T.length)break;
    if(at(';')||at(',')){p++;if(p>=T.length)break;continue}
    return null;   // coś niespodziewanego
  }
  if(!R.length)return null;
  const r0=R[0];
  if(R.length===1&&!r0.D&&!r0.cm&&r0.st!=='off'&&r0.st!=='unk'&&(!r0.W||r0.W.size===7)&&(!r0.T.length||(r0.T.length===1&&r0.T[0][0]===0&&r0.T[0][1]===1440)))return {all:1,R:[],ph:0};   // „Mo-Su 00:00-24:00”, „open” – jak 24/7
  return {all:0,R,ph};
}
function plHol(y){   // polskie dni wolne od pracy w roku y – zbiór „miesiąc*100+dzień”
  const c=plHol.c||(plHol.c={});if(c[y])return c[y];
  const a=y%19,b=Math.floor(y/100),cc=y%100,d=Math.floor(b/4),e=b%4,f=Math.floor((b+8)/25),g=Math.floor((b-f+1)/3),h=(19*a+b-d-g+15)%30,i=Math.floor(cc/4),k=cc%4,
    l=(32+2*e+2*i-h-k)%7,m=Math.floor((a+11*h+22*l)/451),mo=Math.floor((h+l-7*m+114)/31),da=((h+l-7*m+114)%31)+1;   // Wielkanoc (algorytm Meeusa)
  const E=n=>{const x=new Date(y,mo-1,da+n);return (x.getMonth()+1)*100+x.getDate()};
  return (c[y]=new Set([101,106,501,503,815,1101,1111,1225,1226,E(0),E(1),E(49),E(60)].concat(y>=2025?[1224]:[])));   // Wielkanoc, poniedziałek, Zielone Świątki, Boże Ciało; Wigilia od 2025
}
function ohDay(P,y,m,d){   // godziny otwarcia dnia (m: 0–11): {iv:[[od, do] w minutach od północy; „do” może przekraczać 1440], unk}
  const dt=new Date(y,m,d),dow=dt.getDay(),key=(dt.getMonth()+1)*100+dt.getDate(),hol=plHol(dt.getFullYear()).has(key);
  let iv=[],unk=false;
  for(const r of P.R){
    if(r.D&&!r.D.some(([a,b])=>a<=b?key>=a&&key<=b:key>=a||key<=b))continue;
    if(r.W&&!(r.W.has(dow)||(r.ph&&hol)))continue;
    const t=r.T.length?r.T.map(x=>x.slice()):[[0,1440]];
    if(r.st==='off'){
      if(!r.add||!r.T.length)iv=[];
      else iv=iv.flatMap(([a,b])=>{let out=[[a,b]];for(const[c,e]of r.T)out=out.flatMap(([u,w])=>e<=u||c>=w?[[u,w]]:[...(c>u?[[u,c]]:[]),...(e<w?[[e,w]]:[])]);return out});
      if(!r.add)unk=!!r.cm;else unk=unk||!!r.cm;continue}
    if(!r.add){iv=t;unk=r.st==='unk'||!!r.cm}else{iv=iv.concat(t);unk=unk||r.st==='unk'||!!r.cm}
  }
  if(hol&&!P.ph)unk=true;
  return {iv,unk};
}
function ohState(P,ms){   // stan w chwili ms: null (nie wiadomo) albo {open, at: chwila zmiany (ms) albo null, all: otwarte bez przerwy}
  if(!P)return null;if(P.all)return {open:true,at:null,all:true};
  const t0=new Date(ms),Y=t0.getFullYear(),M=t0.getMonth(),D=t0.getDate(),N=8,days=[];
  for(let k=-1;k<=N;k++){const x=ohDay(P,Y,M,D+k);days.push(x)}
  const d0=days[1],dm=days[0];
  if(d0.unk||(dm.unk&&dm.iv.some(x=>x[1]>1440)))return null;
  let lim=Infinity;for(let k=2;k<days.length;k++)if(days[k].unk){lim=new Date(Y,M,D+k-1).getTime();break}   // dalej – dzień bez pewności
  const I=[];
  days.forEach((x,j)=>{if(x.unk&&j>1)return;for(const[a,b]of x.iv)I.push([new Date(Y,M,D+j-1,0,a).getTime(),new Date(Y,M,D+j-1,0,b).getTime()])});
  I.sort((u,w)=>u[0]-w[0]);const G=[];
  for(const x of I){const g=G[G.length-1];if(g&&x[0]<=g[1])g[1]=Math.max(g[1],x[1]);else G.push(x.slice())}
  const end=Math.min(lim,new Date(Y,M,D+N,0,0).getTime());
  const cur=G.find(x=>x[0]<=ms&&ms<x[1]);
  if(cur){if(cur[1]>=end)return {open:true,at:null,all:lim===Infinity&&cur[0]<=new Date(Y,M,D-1,0,0).getTime()};return {open:true,at:cur[1],all:false}}
  const nx=G.find(x=>x[0]>ms);
  return {open:false,at:nx&&nx[0]<end?nx[0]:null,all:false};
}
const OH_DN=['w\u00a0niedzielę','w\u00a0poniedziałek','we wtorek','w\u00a0środę','w\u00a0czwartek','w\u00a0piątek','w\u00a0sobotę'];   // twarda spacja po „w” i „o” – bez jednoliterowych wyrazów na końcu wiersza
function ohHM(ms){return new Date(ms).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})}
function ohTxt(st,ms){   // „otwarte do 22:00”, „otwarte do północy”, „zamknięte – otwarcie o 06:00 / jutro o 06:00 / w poniedziałek o 08:00”, „otwarte całą dobę”
  if(!st)return '';if(st.all)return 'otwarte całą dobę';
  const a=st.at;if(a==null)return st.open?'otwarte':'zamknięte';
  const t=new Date(ms),dd=x=>Math.round((new Date(x.getFullYear(),x.getMonth(),x.getDate())-new Date(t.getFullYear(),t.getMonth(),t.getDate()))/864e5),
    d=new Date(a),mid=d.getHours()===0&&d.getMinutes()===0;
  if(st.open){const e=mid?new Date(a-60000):d,k=dd(e),w=k<=0||(k===1&&!mid&&a-ms<864e5)?'':' '+OH_DN[e.getDay()];
    return 'otwarte do '+(mid?'północy':ohHM(a))+w}
  const k=dd(d);
  if(mid&&k===1)return 'zamknięte – otwarcie o\u00a0północy';
  return 'zamknięte – otwarcie '+(k<=0?'':k===1?'jutro ':OH_DN[d.getDay()]+' ')+'o\u00a0'+ohHM(a);
}
const OHC=new Map();
function ohP(s){if(!s)return null;if(!OHC.has(s)){if(OHC.size>400)OHC.clear();let P=null;try{P=ohParse(s)}catch(e){}OHC.set(s,P)}return OHC.get(s)}
function ohMark(el,s,ms){   // dopisuje do el „ · otwarte do 22:00” (zielone) albo „ · zamknięte – otwarcie o 06:00” (czerwone); zwraca ten tekst ('' – nie wiadomo)
  let st=null;try{st=ohState(ohP(s),ms)}catch(e){}
  const t=ohTxt(st,ms);if(!t)return '';
  const sp=document.createElement('span');sp.className='oh '+(st.open?'on':'off');sp.textContent=t;el.append(' · ',sp);return t;
}
"""
rep("// ---- Wersja 268: „W pobliżu” – bez trasy: stacje paliw, ładowarki i parkingi wokół auta ----\n",OH+"// ---- Wersja 268: „W pobliżu” – bez trasy: stacje paliw, ładowarki i parkingi wokół auta ----\n")
rep("""name:(t.name||t.brand)||'',fee:t.fee,cap:t.capacity}}).filter(x=>x.lat!=null);
    nbC={lat:p.lat,lon:p.lon,at:Date.now(),L};""","""name:(t.name||t.brand)||'',fee:t.fee,cap:t.capacity,oh:t.opening_hours}}).filter(x=>x.lat!=null);   // 624: godziny otwarcia
    nbC={lat:p.lat,lon:p.lon,at:Date.now(),L};""")
rep("""      const sub=fmtD(it.d)+' stąd'+(c.k==='parking'?(o.fee==='yes'?' · płatny':o.fee==='no'?' · bezpłatny':'')+(o.cap&&/^\\d+$/.test(o.cap)?' · '+plN(+o.cap,'miejsce','miejsca','miejsc'):''):'');
      const tb=document.createElement('b'),ts=document.createElement('small');tb.textContent=nm;ts.textContent=sub;tx.append(tb,ts);
      tx.onclick=()=>{pdClose();placePick({title:nm,sub,label:nm,lat:o.lat,lon:o.lon})};
      const a=document.createElement('button');a.type='button';a.className='add';a.textContent='Prowadź';""","""      const sub=fmtD(it.d)+' stąd'+(c.k==='parking'?(o.fee==='yes'?' · płatny':o.fee==='no'?' · bezpłatny':'')+(o.cap&&/^\\d+$/.test(o.cap)?' · '+plN(+o.cap,'miejsce','miejsca','miejsc'):''):'');
      const tb=document.createElement('b'),ts=document.createElement('small');tb.textContent=nm;ts.textContent=sub;tx.append(tb,ts);
      const oht=ohMark(ts,o.oh,nowT()*1000);   // Wersja 624: godziny otwarcia teraz
      tx.onclick=()=>{pdClose();placePick({title:nm,sub:sub+(oht?' · '+oht:''),label:nm,lat:o.lat,lon:o.lon,oh:o.oh})};
      const a=document.createElement('button');a.type='button';a.className='add';a.textContent='Prowadź';""")
rep("/* ===== END Wersja 623 ===== */\n","""/* ===== END Wersja 623 ===== */
/* ===== Wersja 624: godziny otwarcia na listach miejsc ===== */
#srchAlong .ls .t small .oh{font-weight:600}
#srchAlong .ls .t small .oh.on{color:#14803c}
#srchAlong .ls .t small .oh.off{color:#b3261e}
body.night #srchAlong .ls .t small .oh.on{color:#6fe3a0}
body.night #srchAlong .ls .t small .oh.off{color:#ff8f80}
/* ===== END Wersja 624 ===== */
""")
rep('<span id="ver">wersja 623<','<span id="ver">wersja 624<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
