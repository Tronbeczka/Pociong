# Wersja 658: wyszukiwarka – po wpisaniu „apteka”, „stacja (paliw)”, „ładowarka”, „parking” albo „MOP” na górze skrót do listy „W pobliżu” / „Po drodze”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep('<div id="srchAlong"></div><div id="srchSug"></div>','<div id="srchAlong"></div><div id="srchCat"></div><div id="srchSug"></div>')
rep("/* ===== END Wersja 656 ===== */\n",
    "/* ===== END Wersja 656 ===== */\n"
    "/* ===== Wersja 658: wyszukiwarka – skrót do listy „W pobliżu” / „Po drodze” ===== */\n"
    "#srchCat{margin-top:8px}\n"
    "#srchCat:empty{display:none}\n"
    "#srchCat button{display:flex;align-items:center;gap:12px;width:100%;min-height:52px;padding:9px 10px 9px 6px;border-radius:14px;background:var(--u-accSoft);color:var(--u-ink);text-align:left;border:0;box-shadow:none;font-weight:600}\n"
    "#srchCat button .ic{flex:none;width:32px;height:32px;padding:7px;box-sizing:border-box;border-radius:50%;background:var(--u-surf);color:var(--u-acc)}\n"
    "#srchCat button span{min-width:0}\n"
    "#srchCat button b{display:block;font-size:1rem;font-weight:600;line-height:1.25}\n"
    "#srchCat button small{display:block;font-size:.84rem;font-weight:500;line-height:1.3;color:var(--u-ink2);margin-top:1px}\n"
    "/* ===== END Wersja 658 ===== */\n")
# kategoria wybrana z zewnątrz (skrót) – po narysowaniu listy (także po wczytaniu „W pobliżu”)
rep("  cats.forEach(c=>{const x=document.createElement('button');x.type='button';x.dataset.k=c.k;x.innerHTML=icoSvg(c.ic);const n=document.createElement('span');n.className='n';n.textContent=c.l.length;x.append(c.t+' ',n);x.onclick=()=>show(c);ch.append(x)});   // Wersja 352: liczba jako znaczek\n",
    "  cats.forEach(c=>{const x=document.createElement('button');x.type='button';x.dataset.k=c.k;x.innerHTML=icoSvg(c.ic);const n=document.createElement('span');n.className='n';n.textContent=c.l.length;x.append(c.t+' ',n);x.onclick=()=>show(c);ch.append(x)});   // Wersja 352: liczba jako znaczek\n"
    "  pdWantGo(ch);   // Wersja 658: kategoria ze skrótu w wyszukiwarce\n",cnt=2)
rep("function pdClose(){$('srchBox').style.display='none';",
r"""// ---- Wersja 658: skrót w wyszukiwarce – wpisane „apteka”, „stacja”, „ładowarka”, „parking”, „MOP” → lista „W pobliżu” / „Po drodze” z tą kategorią ----
var pdWant=null;   // {k, t} – kategoria do wybrania po narysowaniu listy (najwyżej 15 s)
function pdWantGo(ch){
  if(!pdWant)return;if(Date.now()-pdWant.t>15000){pdWant=null;return}
  const c=[...ch.children].find(x=>x.dataset.k===pdWant.k);if(!c)return;
  pdWant=null;c.click();try{c.focus({preventScroll:true});c.scrollIntoView({block:'nearest'})}catch(e){}
}
const SRCH_CAT=[['pharm',['aptek']],['fuel',['stacj','paliw','tankow','tankuj','benzyn','lpg','cpn']],['charge',['ladowar','ladowan']],['parking',['parkin']],['mop',['mop']]];
function srchCatK(q){   // kategoria list pasująca do wpisanych słów; null – brak (także „stacja kolejowa”, „ulica Parkingowa”…)
  const f=String(q||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/ł/g,'l'),w=f.split(/[^a-z0-9]+/).filter(Boolean);
  if(!w.length||w.length>4)return null;
  if(w.some(x=>/^(kolej|pkp|dworz|dworc|glown|metr|narc|obslug|kontrol|pomp|transform|meteo|ulic|ul$|al$|aleja|plac|os$|osiedl)/.test(x)))return null;
  for(const[k,S]of SRCH_CAT)if(w.some(x=>S.some(s=>x.startsWith(s)||(x.length>=4&&s.startsWith(x)))))return k;
  return null;
}
function srchCatShow(q){
  const box=$('srchCat');if(!box)return;box.textContent='';
  if(!q||q.length<3||window.preview||window.browse)return;   // w podglądzie (miejsca, trasy) list „W pobliżu” / „Po drodze” nie ma
  const k=srchCatK(q);if(!k)return;
  const rt=!!route;
  if(rt?!PD_CAT.some(c=>c[0]===k):!NB_CAT.some(c=>c[0]===k))return;   // tej kategorii nie ma na liście (np. apteki w czasie jazdy)
  if(rt?!pdList(k).length:(nbC&&Date.now()-nbC.at<600000&&last&&dist(nbC.lat,nbC.lon,last.lat,last.lon)<700&&!nbC.L.some(o=>o.kind===k)))return;   // wiadomo, że pusto
  const T={pharm:['Apteki w pobliżu','najbliższe, z godzinami otwarcia','pill'],fuel:rt?['Stacje paliw po drodze','przed nami na trasie, z godzinami otwarcia','fuel']:['Stacje paliw w pobliżu','najbliższe, z godzinami otwarcia','fuel'],
    charge:rt?['Ładowarki po drodze','przed nami na trasie, ze złączami i mocą','bolt']:['Ładowarki w pobliżu','najbliższe, ze złączami i mocą','bolt'],
    parking:rt?['Parkingi przy celu','najbliżej celu, z opłatami','park']:['Parkingi w pobliżu','najbliższe, z opłatami i liczbą miejsc','park'],mop:['MOP-y po drodze','przed nami na trasie','mop']}[k];
  const b=document.createElement('button');b.type='button';b.innerHTML=icoSvg(T[2]);
  const sp=document.createElement('span'),t1=document.createElement('b'),t2=document.createElement('small');t1.textContent=T[0];t2.textContent=T[1];sp.append(t1,t2);b.append(sp);
  b.onclick=()=>{const i=$('srchIn');i.value='';i.dispatchEvent(new Event('input'));pdWant={k,t:Date.now()};try{pdRender()}catch(e){}};
  box.append(b);
}
$('srchIn').addEventListener('input',()=>{try{srchCatShow($('srchIn').value.trim())}catch(e){}});
$('srchfab').addEventListener('click',()=>{try{srchCatShow('')}catch(e){}});
function pdClose(){$('srchBox').style.display='none';""")
rep('<span id="ver">wersja 657<','<span id="ver">wersja 658<')
open(dst,'w').write(s);print('zapisano',dst)
