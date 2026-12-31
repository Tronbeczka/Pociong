# Wersja 717: limity sezonowe z mapy – „maxspeed:conditional” z warunkiem „winter” (w Finlandii tak zapisane są zimowe limity: autostrady 120 → 100, drogi
# 100 → 80; dawny zapis „maxspeed:seasonal:winter” też) i z okresem w roku („80 @ (Nov-Mar)”, „90 @ (Oct 15-Apr 15)”) – tylko gdy limit sezonowy jest NIŻSZY
# od zwykłego (wyższy, np. letnie 110 na Łotwie zamiast 90, mógłby zawyżać, gdy znaki zmienia się w innym dniu – pomijany); zima: w Finlandii od 1 XI
# (drogi ze znakami zmiennymi – od 1 XII, bo do końca listopada mogą tam być letnie limity) do 31 III – Väylävirasto: zimowe limity w całym kraju do
# końca października, letnie – zwykle na przełomie marca i kwietnia; gdzie indziej – XII–II; na przełomie pór roku (Finlandia: od 15 X i do 15 V, gdzie
# indziej: listopad i marzec) – niższy limit jako szary znak (niepewny: bez upomnień głosem i bez zapowiedzi zmiany limitu)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function spCond(s){   // Wersja 707: maxspeed:conditional → [{v, P}] – tylko warunki czasowe („100 @ (06:00-19:00)”, „30 @ (Mo-Fr 07:00-17:00)”); null – brak
  if(!s)return null;const out=[];
  for(const part of String(s).split(/;(?![^(]*\\))/)){const m=part.match(/^\\s*([^@]+?)\\s*@\\s*\\(?\\s*(.+?)\\s*\\)?\\s*$/);if(!m)continue;
    const v=parseMaxL(m[1]),c=m[2];if(v==null)continue;
    if(!/\\d{1,2}:\\d{2}/.test(c)||/\\b(wet|snow|AND|OR|weight|hgv|trailer|caravan|maxweight|length)\\b/i.test(c))continue;   // pogoda, rodzaj pojazdu – nie wiemy
    let P=null;try{P=ohP(c)}catch(e){}if(P)out.push({v,P})}
  return out.length?out:null;
}""","""function spCond(s,t){   // Wersja 707: maxspeed:conditional → [{v, P}] – warunki czasowe („100 @ (06:00-19:00)”, „30 @ (Mo-Fr 07:00-17:00)”); null – brak
  const out=[];   // Wersja 717: też limity sezonowe – {v, W: zima} („100 @ winter”), {v, S: [[od, do]] – okresy w roku (miesiąc·100 + dzień)} („80 @ (Nov-Mar)”); t – tagi drogi
  if(s)for(const part of String(s).split(/;(?![^(]*\\))/)){const m=part.match(/^\\s*([^@]+?)\\s*@\\s*\\(?\\s*(.+?)\\s*\\)?\\s*$/);if(!m)continue;
    const v=parseMaxL(m[1]),c=m[2];if(v==null)continue;
    if(/\\b(wet|snow|AND|OR|weight|hgv|trailer|caravan|maxweight|length)\\b/i.test(c))continue;   // pogoda, rodzaj pojazdu – nie wiemy
    if(/^winter$/i.test(c)){out.push({v,W:1});continue}   // 717: zima (Finlandia)
    let P=null;try{P=ohP(c)}catch(e){}if(!P)continue;
    if(P.R&&P.R.length&&P.R.every(r=>r.D&&!r.W&&!r.T.length&&!r.st&&!r.cm&&!r.ph)){out.push({v,S:P.R.flatMap(r=>r.D)});continue}   // 717: sam okres w roku
    if(/\\d{1,2}:\\d{2}/.test(c))out.push({v,P})}   // 707: pora dnia
  const sw=t&&t['maxspeed:seasonal:winter'];if(sw&&!out.some(r=>r.W)){const v=parseMaxL(sw);if(v!=null)out.push({v,W:1})}   // 717: dawny zapis limitu zimowego
  if(t&&(t['maxspeed:variable']||t['maxspeed:variable:max']))for(const r of out)if(r.W)r.VS=1;   // 717: znaki zmienne
  return out.length?out:null;
}
function spWin(r,k,D,x,y){   // Wersja 717: limit zimowy („@ winter”) w dniu k (miesiąc·100 + dzień): 2 – obowiązuje, 1 – możliwe (przełom pór roku), 0 – nie
  if(r._c===undefined){let c=null;try{c=ctryAt(D.lat+y/111195,D.lon+x/(111195*Math.cos(rad(D.lat))))}catch(e){}r._c=c||''}   // kraj drogi – raz
  if(r._c==='FI')return k>=(r.VS?1201:1101)||k<=331?2:k>=1015||k<=515?1:0;   // Finlandia: zimowe limity w całym kraju do końca października (znaki zmienne – do końca listopada mogą pokazywać letnie), letnie – zwykle na przełomie marca i kwietnia, na północy później
  return k>=1201||k<=229?2:k>=1101||k<=331?1:0;   // gdzie indziej: grudzień–luty; listopad i marzec – możliwe
}
var spUnc=false;   // Wersja 717: ostatni limit ze spPick niepewny (przełom pór roku) – szary znak, bez upomnień i zapowiedzi
function spSeasV(w,v,D,x,y){   // Wersja 717: limit sezonowy, który teraz obowiązuje – tylko NIŻSZY od zwykłego v (bez znanego v – tylko zimowy); {v, u: niepewny} albo null
  let best=null;const n=Date.now();
  for(const r of w.vc){if(!r.W&&!r.S)continue;
    if(!r._t||Math.abs(n-r._t)>30000){const d=new Date(n),k=(d.getMonth()+1)*100+d.getDate();
      r._o=r.W?spWin(r,k,D,x,y):r.S.some(([a,b])=>a<=b?k>=a&&k<=b:k>=a||k<=b)?2:0;r._t=n}
    if(!r._o||!(r.v>0)||!(v===0||(v!=null?r.v<v:r.W)))continue;
    if(!best||r.v<best.v||(r.v===best.v&&r._o>best.o))best={v:r.v,o:r._o}}
  return best&&{v:best.v,u:best.o<2};
}""")
rep("""function spCondV(w){   // Wersja 707: limit z warunku czasowego, gdy teraz obowiązuje (stan najwyżej co 30 s); undefined – żaden
  if(!w||!w.vc)return undefined;const n=Date.now();
  for(const r of w.vc){if(!r._t""","""function spCondV(w){   // Wersja 707: limit z warunku czasowego, gdy teraz obowiązuje (stan najwyżej co 30 s); undefined – żaden
  if(!w||!w.vc)return undefined;const n=Date.now();
  for(const r of w.vc){if(r.W||r.S)continue;if(!r._t""")   # 717: sezonowe – osobno (spSeasV)
rep("""function spPick(D,x,y,hd,maxd){
  const m=spMatch(D,x,y,hd,maxd);if(!m)return undefined;const w=m.w,sbB=m.sbB;
  {const cv=spCondV(w);if(cv!==undefined)return cv}   // Wersja 707: limit zależny od pory dnia
  if(w.vf!=null||w.vb!=null){
    let fw=true;if(hd!=null){const df=Math.abs(sbB-hd)%360,a=df>180?360-df:df;fw=a<90}
    if(w.ow<0)fw=!fw;
    const dv=fw?w.vf:w.vb;if(dv!=null)return dv;
  }
  return w.v;
}""","""function spPick(D,x,y,hd,maxd){
  spUnc=false;   // 717
  const m=spMatch(D,x,y,hd,maxd);if(!m)return undefined;const w=m.w,sbB=m.sbB;
  let v=spCondV(w);   // Wersja 707: limit zależny od pory dnia
  if(v===undefined){v=w.v;
    if(w.vf!=null||w.vb!=null){
      let fw=true;if(hd!=null){const df=Math.abs(sbB-hd)%360,a=df>180?360-df:df;fw=a<90}
      if(w.ow<0)fw=!fw;
      const dv=fw?w.vf:w.vb;if(dv!=null)v=dv;
    }}
  const s=w.vc&&spSeasV(w,v,D,x,y);if(s){spUnc=s.u;return s.v}   // Wersja 717: limit zimowy / sezonowy – tylko niższy
  return v;
}""")
rep("""    v=spPick(D,x,y,hd,22);if(v===undefined)v=null;
  }
  let imp=false;""","""    v=spPick(D,x,y,hd,22);if(v===undefined)v=null;
  }
  let imp=v!=null&&v!==0&&spUnc;   // Wersja 717: limit sezonowy niepewny (przełom pór roku) – szary znak, bez upomnień""")
rep("""  const v=spPick(D,x,y,hd,16);return v==null||v===0?null:v;""","""  const v=spPick(D,x,y,hd,16);return v==null||v===0||spUnc?null:v;   // 717: niepewny limit sezonowy – bez zapowiedzi""")
rep("""vc:spCond(t['maxspeed:conditional'])""","""vc:spCond(t['maxspeed:conditional'],t)""")
rep('<span id="ver">wersja 716<','<span id="ver">wersja 717<')
open(dst,'w').write(s);print('zapisano',dst)
