# Wersja 245: wygląd „Semafor” – ekran jazdy (baner nawigacji, przyciski, pasek dolny). Styl w /tmp/design/v245.css (wklejany na końcu arkusza).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
css=open('/tmp/design/v245.css').read()
rep("""/* ===== END Wersja 232 ===== */
</style>""","""/* ===== END Wersja 232 ===== */
"""+css+"""</style>""")
# tytuł banera w częściach: czasownik manewru i ulica (tekst całości bez zmian – „Skręć w lewo · Oławska”)
rep("""function setBanner(level,big,sub,navSub){bannerLv=level;try{syncBanner()}catch(e){}sub=nbsp(sub);const b=$('banner');b.className=level==='ok'?'':level;$('carIcon').classList.toggle('bad',level==='bad');$('bar').className=level==='ok'?'':level;$('bar').dataset.ban=big;$('big').textContent=big;{const lg=big.length>17;$('big').style.fontSize=lg?'.84em':''}barTrip();   // długi tytuł (np. „0 przejazdów kolejowych”) mieści się w jednej linii""",
"""// Wersja 245: tytuł banera w osobnych częściach – przy wskazówce nawigacji czasownik („Skręć w lewo”, mały, obok odległości) i ulica (duża, niżej);
// tekst całości bez zmian („Skręć w lewo · Oławska”). Dotąd długi tytuł stanu (np. „0 przejazdów kolejowych”) zmniejszał czcionkę do 84% – także
// wskazówek nawigacji, które wtedy miały 13 px. Teraz tytuł mieści się w dwóch liniach.
function bigSet(t,nv){
  const e=$('big');if(!e)return;t=t==null?'':String(t);const k=(nv?'n|':'t|')+t;if(e.dataset.k===k&&e.firstChild)return;e.dataset.k=k;
  const i=nv?t.indexOf(' · '):-1,mk=(c,x)=>{const q=document.createElement('span');q.className=c;q.textContent=x;return q};
  e.textContent='';if(i>0)e.append(mk('vb',t.slice(0,i)),mk('sep',' · '),mk('st',t.slice(i+3)));else e.append(mk('st',t));
}
function setBanner(level,big,sub,navSub){bannerLv=level;try{syncBanner()}catch(e){}sub=nbsp(sub);const b=$('banner');b.className=level==='ok'?'':level;$('carIcon').classList.toggle('bad',level==='bad');$('bar').className=level==='ok'?'':level;$('bar').dataset.ban=big;if(!(level==='ok'&&nav))bigSet(big);barTrip();""")
rep("""  if(level==='ok'&&nav){$('bicon').innerHTML=nav.icon;$('big').textContent=nav.txt;""","""  if(level==='ok'&&nav){$('bicon').innerHTML=nav.icon;bigSet(nav.txt,true);""")
rep("""  $('big').textContent='Czas przejazdu: '+t;""","""  bigSet('Czas przejazdu: '+t);""")
rep("""  $('big').textContent=it.title;""","""  bigSet(it.title);""")
rep("""setBanner(age>180?'warn':'ok',ttl,sub);$('big').textContent=ttl;""","""setBanner(age>180?'warn':'ok',ttl,sub);bigSet(ttl);""")
# podgląd skrzyżowania w poziomie: nie większy niż miejsce między banerem a znakiem ograniczenia (wyższy baner nie może go nasunąć na znak)
rep("""    if(jp){jp.style.left=(land?10+lf.offsetWidth+10:10)+'px';jp.style.top=(Math.max(tb,nb)+8)+'px'}
  };""","""    if(jp){const jt=Math.max(tb,nb)+8;jp.style.left=(land?10+lf.offsetWidth+10:10)+'px';jp.style.top=jt+'px';
      // Wersja 245: w poziomie podgląd (168 px) leży nad znakiem ograniczenia i paskiem dolnym – gdy brakuje miejsca, jest mniejszy (najmniej 96 px)
      if(land&&!jp.dataset.moved){const lo=shown(lim)?H-(limB+lh):H-bt,s2=Math.max(96,Math.min(168,lo-8-jt));jp.style.width=jp.style.height=s2+'px'}else if(jp.style.width){jp.style.width=jp.style.height=''}}
  };""")
rep('<span id="ver">wersja 244<','<span id="ver">wersja 245<')
open(dst,'w').write(s);print('zapisano',dst)
