# Wersja 643: podpowiedzi wyszukiwania (wyszukiwarka na mapie i pola planera) – odległość od auta w linii prostej z prawej strony wiersza
# (np. „1,2 km”) – łatwiej wybrać właściwą placówkę sieci (np. najbliższy sklep); nazwa i opis miejsca bez zmian (odległość rysuje CSS)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""sm.textContent=it.sub;d.appendChild(b);d.appendChild(sm);if(it.lk)d.className='lk-'+it.lk;d.onclick=()=>{close();placePick(it)};sg.appendChild(d)};""",
    """sm.textContent=it.sub;d.appendChild(b);d.appendChild(sm);if(it.lk)d.className='lk-'+it.lk;sugDk(d,it);d.onclick=()=>{close();placePick(it)};sg.appendChild(d)};   /* 643: odległość */""")
rep("""    b.textContent=it.title;s.textContent=it.sub;d.appendChild(b);d.appendChild(s);if(it.lk)d.className='lk-'+it.lk;   // Wersja 387: własne miejsce – inna ikona""",
    """    b.textContent=it.title;s.textContent=it.sub;d.appendChild(b);d.appendChild(s);if(it.lk)d.className='lk-'+it.lk;sugDk(d,it);   // Wersja 387: własne miejsce – inna ikona; 643: odległość""")
rep("async function geoPhoton(q,b){",r"""// ---- Wersja 643: odległość od auta w podpowiedziach (z prawej strony wiersza) ----
function rkFmt(m){return m<995?Math.max(10,Math.round(m/10)*10)+'\u00a0m':m<9950?(m/1000).toFixed(1).replace('.',',')+'\u00a0km':Math.round(m/1000)+'\u00a0km'}
function sugDk(d,it){
  let q=null;try{q=(typeof gpsOk!=='undefined'&&gpsOk)||last}catch(e){}
  if(!q||!it||!isFinite(+it.lat)||!isFinite(+it.lon)||!isFinite(q.lat)||!isFinite(q.lon))return;
  d.dataset.dk=rkFmt(dist(q.lat,q.lon,+it.lat,+it.lon));   // wyświetlana przez CSS (::after) – treść wiersza (nazwa i opis) bez zmian
}
async function geoPhoton(q,b){""")
rep("/* ===== END Wersja 640 ===== */\n","""/* ===== END Wersja 640 ===== */
/* ===== Wersja 643: odległość w podpowiedziach wyszukiwania ===== */
#srchSug>div[data-dk],:is(body,body.night) #pick #sug>div[data-dk]{padding-right:78px}
#srchSug>div[data-dk]::after,:is(body,body.night) #pick #sug>div[data-dk]::after{content:attr(data-dk);position:absolute;right:12px;top:50%;transform:translateY(-50%);
  font-size:.84rem;font-weight:500;color:var(--u-ink2);font-variant-numeric:tabular-nums;white-space:nowrap;pointer-events:none}
/* ===== END Wersja 643 ===== */
""")
rep('<span id="ver">wersja 642<','<span id="ver">wersja 643<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
