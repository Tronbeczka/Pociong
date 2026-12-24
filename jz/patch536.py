# Wersja 536: wyszukiwarka – przy ulubionych, domu i pracy, zaparkowanym aucie i ostatnich celach odległość od auta w linii prostej
# („850 m”, „2,3 km”, „21 km”), wyrównana do prawej (jak w popularnych nawigacjach); bez pozycji GPS – bez odległości
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("function renderFavs(){",
    """function rkAdd(d,p){   /* Wersja 536: odległość miejsca od auta (w linii prostej) na końcu wiersza listy miejsc */
  try{const q=(typeof gpsOk!=='undefined'&&gpsOk)||last;if(!q||!p||!isFinite(+p.lat)||!isFinite(+p.lon))return;const m=dist(q.lat,q.lon,+p.lat,+p.lon);
    const s=document.createElement('small');s.className='rk';s.textContent=m<995?Math.max(10,Math.round(m/10)*10)+'\\u00a0m':m<9950?(m/1000).toFixed(1).replace('.',',')+'\\u00a0km':Math.round(m/1000)+'\\u00a0km';d.appendChild(s)}catch(e){}}
function renderFavs(){""")
rep("    d.appendChild(sp);d.appendChild(favEditBtn(f));d.appendChild(x);b.appendChild(d)});   // Wersja 427: ołówek – własna nazwa",
    "    d.appendChild(sp);rkAdd(d,f);d.appendChild(favEditBtn(f));d.appendChild(x);b.appendChild(d)});   // Wersja 427: ołówek – własna nazwa; 536: odległość")
rep("    d.appendChild(sp);b.insertBefore(d,b.firstChild)}\n}",
    "    d.appendChild(sp);rkAdd(d,P);b.insertBefore(d,b.firstChild)}   /* 536 */\n}")
rep("    d.appendChild(sp);b.insertBefore(d,b.firstChild);\n  };\n}",
    "    d.appendChild(sp);rkAdd(d,P);b.insertBefore(d,b.firstChild);   /* 536 */\n  };\n}")
rep("    d.append(sp,x);b.appendChild(d)});\n}",
    "    d.append(sp);rkAdd(d,r);d.append(x);b.appendChild(d)});   /* 536 */\n}")
rep("/* ===== END Wersja 505 ===== */",
    "/* ===== END Wersja 505 ===== */\n"
    "/* ===== Wersja 536 ===== */\n"
    "#srchFavs>div>small.rk,#srchRec>div>small.rk{flex:none;font-size:.84rem;font-weight:500;color:var(--u-ink2);font-variant-numeric:tabular-nums;white-space:nowrap;padding:0 2px 0 4px}\n"
    "#srchFavs>div>small.rk:last-child{padding-right:10px}\n"
    "/* ===== END Wersja 536 ===== */")
rep('<span id="ver">wersja 535<','<span id="ver">wersja 536<')
open(dst,'w').write(s);print('zapisano',dst)
