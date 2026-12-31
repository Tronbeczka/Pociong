# Wersja 707: ograniczenia prędkości zależne od pory dnia – tag maxspeed:conditional (np. Holandia: „100 @ (06:00-19:00)” na autostradach z limitem 130;
# Niemcy: „120 @ (22:00-06:00)”; strefy przy szkołach: „30 @ (Mo-Fr 07:00-17:00)”); tylko warunki czasowe (parser godzin otwarcia), pogoda („wet”), masa itp.
# – pomijane; znak ograniczenia i zapowiedź zmiany limitu biorą limit z warunku, gdy ten teraz obowiązuje (stan liczony najwyżej co 30 s)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function spEntry(t,pts,cc){   // 694: cc – kraj drogi (domyślny limit autostrady)""","""function spCond(s){   // Wersja 707: maxspeed:conditional → [{v, P}] – tylko warunki czasowe („100 @ (06:00-19:00)”, „30 @ (Mo-Fr 07:00-17:00)”); null – brak
  if(!s)return null;const out=[];
  for(const part of String(s).split(/;(?![^(]*\\))/)){const m=part.match(/^\\s*([^@]+?)\\s*@\\s*\\(?\\s*(.+?)\\s*\\)?\\s*$/);if(!m)continue;
    const v=parseMaxL(m[1]),c=m[2];if(v==null)continue;
    if(!/\\d{1,2}:\\d{2}/.test(c)||/\\b(wet|snow|AND|OR|weight|hgv|trailer|caravan|maxweight|length)\\b/i.test(c))continue;   // pogoda, rodzaj pojazdu – nie wiemy
    let P=null;try{P=ohP(c)}catch(e){}if(P)out.push({v,P})}
  return out.length?out:null;
}
function spCondV(w){   // Wersja 707: limit z warunku czasowego, gdy teraz obowiązuje (stan najwyżej co 30 s); undefined – żaden
  if(!w||!w.vc)return undefined;const n=Date.now();
  for(const r of w.vc){if(!r._t||Math.abs(n-r._t)>30000){let st=null;try{st=ohState(r.P,n)}catch(e){}r._o=!!(st&&st.open);r._t=n}if(r._o)return r.v}
  return undefined;
}
function spEntry(t,pts,cc){   // 694: cc – kraj drogi (domyślny limit autostrady)""")
rep("""vf:f?parseMaxL(f):null,vb:b?parseMaxL(b):null,ow:""","""vf:f?parseMaxL(f):null,vb:b?parseMaxL(b):null,vc:spCond(t['maxspeed:conditional']),ow:""")   # 707
rep("""  const m=spMatch(D,x,y,hd,maxd);if(!m)return undefined;const w=m.w,sbB=m.sbB;""","""  const m=spMatch(D,x,y,hd,maxd);if(!m)return undefined;const w=m.w,sbB=m.sbB;
  {const cv=spCondV(w);if(cv!==undefined)return cv}   // Wersja 707: limit zależny od pory dnia""")
rep('<span id="ver">wersja 706<','<span id="ver">wersja 707<')
open(dst,'w').write(s);print('zapisano',dst)
