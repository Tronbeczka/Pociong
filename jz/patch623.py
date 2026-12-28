# Wersja 623: planer – przy trasach alternatywnych znaczek „Omija strefę” przy trasie, która nie wjeżdża do strefy czystego transportu,
# gdy inna z proponowanych tras do niej wjeżdża (np. przejazd przez Warszawę obwodnicą zamiast przez centrum)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  const shortest=multi?(()=>{const fr=L.find(x=>x.duration===fast),mn=Math.min(...L.map(x=>x.distance)),c=L.filter(x=>x.distance<mn+50);return c.length===1&&fr&&fr.distance-mn>=300?c[0]:null})():null;   // Wersja 252
""","""  const shortest=multi?(()=>{const fr=L.find(x=>x.duration===fast),mn=Math.min(...L.map(x=>x.distance)),c=L.filter(x=>x.distance<mn+50);return c.length===1&&fr&&fr.distance-mn>=300?c[0]:null})():null;   // Wersja 252
  const sctZ=multi&&SCT&&featOn('sctOn')?L.map(x=>sctOf(x)):null,sctAv=sctZ&&sctZ.some(Boolean)?L.filter((x,k)=>!sctZ[k]):[];   // Wersja 623: trasy bez strefy czystego transportu, gdy inna do niej wjeżdża
""")
rep("""(r.tollKm>=1?'<em class="tg toll" title="Odcinki płatne: ok. '+Math.round(r.tollKm)+' km">Opłaty</em>':'');   /* 552 */""",
    """(r.tollKm>=1?'<em class="tg toll" title="Odcinki płatne: ok. '+Math.round(r.tollKm)+' km">Opłaty</em>':'')+(sctAv.includes(r)?'<em class="tg sct" title="Trasa omija strefę czystego transportu">'+icoSvg('leaf')+'Omija strefę</em>':'');   /* 552; 623 */""")
rep("/* ===== END Wersja 617 ===== */\n","""/* ===== END Wersja 617 ===== */
/* ===== Wersja 623: znaczek „Omija strefę” przy trasie alternatywnej ===== */
:is(body,body.night) #pick #altlist .alt .tg.sct{display:inline-flex;align-items:center;gap:3px;background:#dff3e6;color:#126635}
body.night #pick #altlist .alt .tg.sct{background:#173a27;color:#6fe3a0}
#pick #altlist .alt .tg.sct .ic{flex:none;width:12px;height:12px}
/* ===== END Wersja 623 ===== */
""")
rep('<span id="ver">wersja 622<','<span id="ver">wersja 623<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
