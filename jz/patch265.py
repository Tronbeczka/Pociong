# Wersja 265: dwa manewry tuż po sobie w jednej zapowiedzi („Za 200 metrów proszę skręcić w prawo, a zaraz potem skręcić w lewo” – jak w Mapach Google),
# strona celu w zapowiedziach dojazdu („Cel będzie po prawej stronie”) i głos przy osiągnięciu przystanku po drodze (dotąd bez słowa).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
# --- pomocnicze: dopowiedzenie o następnym manewrze i strona celu ---
rep("""function sayDist(d){   // odległość słownie – dowolna (farWords kończy się na 2 km)""","""// ---- Wersja 265: następny manewr do 150 m za bieżącym – w tej samej zapowiedzi (próg jak przy „Zaraz potem” na banerze) ----
function navChain(st,i){   // {inl:', a zaraz potem skręcić w lewo', sen:'Zaraz potem proszę skręcić w lewo'} albo null
  const a=st&&st[i],b=st&&st[i+1];
  if(!a||!b||a.type==='arrive'||a.type==='depart'||!(b.off-a.off<150))return null;
  if(b.type==='arrive'){const w='dojedziemy do '+(i+1<st.length-1?'przystanku':'celu');return {inl:', a zaraz potem '+w,sen:'Zaraz potem '+w}}
  if(b.type==='depart'||b.type==='exit roundabout'||b.type==='exit rotary')return null;   // zjazd z ronda jest już w zapowiedzi ronda
  const t=navSay(b).trim();if(t==='Proszę jechać prosto')return null;
  const q=t.replace(/proszę /i,'').trim(),lo=x=>x.charAt(0).toLowerCase()+x.slice(1);
  return {inl:', a zaraz potem '+lo(q),sen:'Zaraz potem '+lo(t)};
}
function arrSide(s){const m=(s&&s.mod)||'';return m.includes('left')?'po lewej stronie':m.includes('right')?'po prawej stronie':''}   // strona celu względem drogi (OSRM i TomTom)
function viaSay(){   // przystanek po drodze osiągnięty – krótko głosem, prowadzimy dalej
  if(window.preview||!route)return;
  const st=route.steps||[],al=route.along||0;let s=null;
  for(let k=1;k<st.length-1;k++)if(st[k].type==='arrive'&&Math.abs(st[k].off-al)<200){s=st[k];break}
  const sd=arrSide(s),k='n0v'+route.sid+'_'+viaList.length;
  if(clips.arriveVia&&$('voice').checked&&!voiceMuted&&!navOff()){spoken[k]=Date.now();if(navigator.vibrate)try{navigator.vibrate([120])}catch(e){}if(playClip('arriveVia',volNav))return}
  say(k,'Dojechaliśmy do przystanku'+(sd?', jest '+sd:'')+'. Prowadzę dalej do '+(viaList.length?'kolejnego przystanku':'celu')+'.',[120],'Jesteśmy przy przystanku'+(sd?', '+sd.replace(' stronie',''):''));
}
function sayDist(d){   // odległość słownie – dowolna (farWords kończy się na 2 km)""")
# --- zapowiedź dojazdu ze stroną celu ---
rep("""      say('n'+i+'.'+route.sid,'Za '+dm+' metrów dojedziemy do '+(i<st.length-1?'przystanku':'celu'),[120],'Cel za '+dm+' metrów');return}""",
    """      const sd=arrSide(st[i]),vi=i<st.length-1;   // Wersja 265: po której stronie drogi jest cel
      say('n'+i+'.'+route.sid,'Za '+dm+' metrów dojedziemy do '+(vi?'przystanku':'celu')+(sd?'. '+(vi?'Przystanek':'Cel')+' będzie '+sd+'.':''),[120],(vi?'Przystanek':'Cel')+' za '+dm+' metrów'+(sd?', '+sd.replace(' stronie',''):''));return}""")
# --- własne nagrania: dopowiedzenie po kierunku albo po pasie ---
rep("""      {const dv=navDir(st[i]);if(dv)a.push({tts:dv.slice(2)})}   // Wersja 250: kierunek z drogowskazu
      if(lw)a.push({tts:lw.full});""","""      {const dv=navDir(st[i]);if(dv)a.push({tts:dv.slice(2)})}   // Wersja 250: kierunek z drogowskazu
      {const ch=navChain(st,i);if(ch&&!lw)a.push({tts:ch.inl.slice(2)});if(lw)a.push({tts:lw.full});if(ch&&lw)a.push({tts:ch.sen})}   // Wersja 265: następny manewr tuż za tym""")
# --- zwykła zapowiedź: przy wskazówce pasa dopowiedzenie osobnym zdaniem na końcu (pas dotyczy pierwszego manewru) ---
rep("""    say('n'+i+'.'+route.sid,'Za '+dm+' metrów'+(mk?', '+mk+',':'')+' '+t.charAt(0).toLowerCase()+t.slice(1)+dv+(lw?'. '+lw.full:''),[120],(mk?mk.charAt(0).toUpperCase()+mk.slice(1)+' '+t.charAt(0).toLowerCase()+t.slice(1):t)+dv+(lw?'. '+lw.short:''));""",
    """    const ch=navChain(st,i),tl=x=>lw?'. '+x+(ch?'. '+ch.sen:''):(ch?ch.inl:'');   // Wersja 265: „…, a zaraz potem skręcić w lewo”
    say('n'+i+'.'+route.sid,'Za '+dm+' metrów'+(mk?', '+mk+',':'')+' '+t.charAt(0).toLowerCase()+t.slice(1)+dv+tl(lw&&lw.full),[120],(mk?mk.charAt(0).toUpperCase()+mk.slice(1)+' '+t.charAt(0).toLowerCase()+t.slice(1):t)+dv+tl(lw&&lw.short));""")
# --- na miejscu: strona celu ---
rep("""  say(k,'Dojechaliśmy do celu',[120],'Jesteśmy na miejscu');
}""","""  const st=route.steps||[],sd=arrSide(st[st.length-1]);   // Wersja 265
  say(k,'Dojechaliśmy do celu'+(sd?'. Cel jest '+sd+'.':''),[120],'Jesteśmy na miejscu'+(sd?', cel '+sd.replace(' stronie',''):''));
}""")
# --- przystanek osiągnięty: głos ---
rep("""  if(viaList.length&&dist(p.lat,p.lon,viaList[0].lat,viaList[0].lon)<60){viaList.shift();viaPt=viaList[0]||null}   // przystanek osiągnięty – dalsze przeliczenia już bez niego""",
    """  if(viaList.length&&dist(p.lat,p.lon,viaList[0].lat,viaList[0].lon)<60){viaList.shift();viaPt=viaList[0]||null;try{viaSay()}catch(e){}}   // przystanek osiągnięty – dalsze przeliczenia już bez niego""")
# --- „Powtórz wskazówkę” (264) – to samo dopowiedzenie i strona celu ---
rep("""  if(s.type==='arrive')return w?w+' dojedziemy do '+(nav.i<st.length-1?'przystanku':'celu'):'Jesteśmy na miejscu';""",
    """  if(s.type==='arrive'){const sd=arrSide(s),vi=nav.i<st.length-1;return (w?w+' dojedziemy do '+(vi?'przystanku':'celu'):'Jesteśmy na miejscu')+(sd?'. '+(vi?'Przystanek':'Cel')+' '+(w?'będzie ':'jest ')+sd:'')}""")
rep("""  return (w?w+(mk?', '+mk+',':'')+' '+t.charAt(0).toLowerCase()+t.slice(1):t)+dv+(lw&&lw.full?'. '+lw.full:'');""",
    """  const ch=navChain(st,nav.i);
  return (w?w+(mk?', '+mk+',':'')+' '+t.charAt(0).toLowerCase()+t.slice(1):t)+dv+(lw&&lw.full?'. '+lw.full+(ch?'. '+ch.sen:''):(ch?ch.inl:''));""")
rep('<span id="ver">wersja 264<','<span id="ver">wersja 265<')
open(dst,'w').write(s);print('zapisano',dst)
