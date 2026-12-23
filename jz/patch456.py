# Wersja 456: tablica przejazdu otwarta z „Listy przejazdów” w planerze: „Będziesz tu ok. 10:15 (według trasy)”, a gdy przy tym przejeździe
# jest „możliwy pociąg” – ten sam pociąg w zdaniu i wyróżniony na liście pociągów; odświeżanie tablicy (co 10 s) zachowuje te informacje
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 454 ===== */""","""/* ===== END Wersja 454 ===== */
/* ===== Wersja 456 ===== */
#xBoard .xs.xme{color:var(--u-ink)}
#xBoard .xs.xme.hit{padding:9px 11px;border-radius:12px;background:#fff3d4;color:#6b4300;font-weight:600}
#xBoard .xs.xme.hit .ic{color:#c77d00}
body.night #xBoard .xs.xme.hit{background:#3b2d10;color:#ffd98a}
body.night #xBoard .xs.xme.hit .ic{color:#f5a524}
#xBoard .xr.me{box-shadow:inset 4px 0 0 #fbbc04;padding-left:12px}
/* ===== END Wersja 456 ===== */""")
rep("""function showBoard(c){""","""function showBoard(c,o){   // Wersja 456: o – {R, al}: przejazd z listy w planerze (trasa i miejsce na niej)""")
rep("""  const shown=new Set();""","""  const shown=new Set();
  if(o)B._me=Object.assign({id:String(c.id)},o);   /* Wersja 456: kiedy tu będziemy (wg trasy z planera) i „możliwy pociąg” – ten sam co na liście przejazdów;
     zostaje przy odświeżaniu tablicy, dopóki trasa ta sama */
  let me=null,fd=null;{const m=B._me&&B._me.id===String(c.id)&&B._me.R===route?B._me:null;
   if(m){me=xEtaS(m.R,m.al);if(me!=null&&m.R.fcHit)for(const [k,v] of m.R.fcHit)if(String(k.id)===String(c.id)){fd=v;break}}}
  const hit=x=>!!fd&&x.name===fd.name&&Math.abs(x.t-fd.t)<120;""")
rep("""   if(own.length)h+='<div class="xs xi">'+icoSvg('chart')+'<span>'+own.join(' · ')+'</span></div>'}""","""   if(own.length)h+='<div class="xs xi">'+icoSvg('chart')+'<span>'+own.join(' · ')+'</span></div>'}
  if(me!=null){const d=new Date(me*1000),n=new Date(),dd=Math.round((new Date(d.getFullYear(),d.getMonth(),d.getDate())-new Date(n.getFullYear(),n.getMonth(),n.getDate()))/864e5);
    h+='<div class="xs xi xme'+(fd?' hit':'')+'">'+icoSvg('clock')+'<span>Będziesz tu '+(dd===1?'jutro ':dd>1?d.toLocaleDateString('pl-PL',{day:'numeric',month:'long'})+' ':'')+'ok. '+hh(me)+' (według trasy)'+(fd?' – możliwy pociąg ok. '+hh(fd.t):'')+'</span></div>'}""")
rep("""h+='<div class="xr hot"><span class="xt" style="min-width:76px;font-size:.95rem">'""","""h+='<div class="xr hot'+(hit(x)?' me':'')+'"><span class="xt" style="min-width:76px;font-size:.95rem">'""")
rep("""h+='<div class="xr"><span class="xt">'+hh(x.t)+'</span><span class="xn">'+nm[0]""","""h+='<div class="xr'+(hit(x)?' me':'')+'"><span class="xt">'+hh(x.t)+'</span><span class="xn">'+nm[0]""")
rep("""  $('xBoardX').onclick=()=>{B.style.display='none';B.dataset.c=''};""","""  $('xBoardX').onclick=()=>{B.style.display='none';B.dataset.c='';B._me=null};""")
rep("""    b.onclick=()=>{try{showBoard(c)}catch(e){}};W.append(b)}""","""    b.onclick=()=>{try{showBoard(c,{R,al})}catch(e){}};W.append(b)}   // Wersja 456: tablica wie, kiedy tu będziemy""")
rep('<span id="ver">wersja 455<','<span id="ver">wersja 456<')
open(dst,'w').write(s);print('zapisano',dst)
