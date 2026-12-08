# Wersja 212: pasy w poleceniach głosowych – wskazówka pasa w tej samej zapowiedzi co manewr („Za 300 metrów proszę skręcić w lewo. Proszę zająć jeden z dwóch lewych pasów”),
# dokładniej (ile pasów), na rondzie także pas wg zjazdu; osobna zapowiedź pasa tylko, gdy dane o pasach przyszły po zapowiedzi manewru
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90]);s=s.replace(a,b)
i0=s.index("// słowna zapowiedź pasa: lewy / środkowy / prawy (numer 0 = pas skrajnie lewy)")
i1=s.index("function laneUpdate(st,i,d){")
s=s[:i0]+r"""// słowna wskazówka pasa (numer 0 = pas skrajnie lewy); gdy wszystkie pasy prowadzą dalej albo wystarczy domyślny prawy pas – bez wskazówki.
// Wersja 212: dokładniej – ile pasów prowadzi do manewru („jeden z dwóch lewych pasów”, „drugi pas od lewej”); na rondzie, gdy każdy pas wjeżdża na rondo,
// a zjazd jest w lewo lub dalszy – lewy pas (jak strzałka w panelu); pasy, które nie leżą obok siebie (rzadkie, niepewne dane) – bez wskazówki.
function laneWords(L){
  const n=L.lanes.length,v=[];for(let k=0;k<n;k++)if(L.valid[k])v.push(k);
  if(!v.length||n<2||n>6)return null;
  const NUM=['','jeden','dwóch','trzech','czterech','pięciu'],ORD=['pierwszy','drugi','trzeci','czwarty','piąty','szósty'];
  const w=ph=>({full:'Proszę zająć '+ph,short:'Proszę zająć '+ph,ph});   // jak zapowiedzi manewrów („proszę skręcić…”)
  if(v.length===n)return L.side==='L'?w(n>2?'skrajny lewy pas':'lewy pas'):null;
  const a=v[0],b=v[v.length-1],c=v.length;
  if(b-a+1!==c)return null;
  if(b<n-1){   // prawy skrajny pas nie prowadzi dalej: trzeba przesunąć się w lewo
    if(a===0)return w(c===1?(n>2?'skrajny lewy pas':'lewy pas'):'jeden z '+NUM[c]+' lewych pasów');
    return w(c===1?(n===3?'środkowy pas':ORD[a]+' pas od lewej'):'jeden ze środkowych pasów');
  }
  if(a>0&&((a===b&&n>=3)||n>=4))return w(c===1?'skrajny prawy pas':'jeden z '+NUM[c]+' prawych pasów');   // szersza droga: manewr tylko z prawych pasów
  return null;
}
function laneHint(s){   // wskazówka pasa do zapowiedzi manewru (raz na manewr)
  if(!s||!s.lanes||s.laneSaid)return null;
  const w=laneWords(s.lanes);if(w)s.laneSaid=1;return w;
}
"""+s[i1:]
rep("""  if(L&&d<320&&!s.laneSaid){
    const w=laneWords(L);
    if(w){s.laneSaid=1;say('lane'+i,w.full,[100,60,100],w.short)}
  }""","""  if(L&&d<300&&d>50&&!s.laneSaid&&navSaid[i]){   // Wersja 212: dane o pasach przyszły już po zapowiedzi manewru – osobna, krótka wskazówka (wcześniej jest w zapowiedzi)
    const w=laneWords(L);
    if(w){s.laneSaid=1;say('lane'+i,w.full,[100,60,100],w.short)}
  }""")
rep("""    if(clips[sl]&&$('voice').checked&&!voiceMuted&&!navOff()&&!window.preview){   // własne nagranie manewru
      spoken['n'+i+'.'+route.sid]=Date.now();if(navigator.vibrate)try{navigator.vibrate([120])}catch(e){}
      const a=[];if(st[i].type!=='depart')a.push({tts:'Za '+dm+' metrów'});
      a.push({clip:sl});if(st[i].name&&st[i].type!=='depart')a.push({tts:st[i].name});
      speakSeq(a,volNav);return;
    }
    say('n'+i+'.'+route.sid,'Za '+dm+' metrów '+t.charAt(0).toLowerCase()+t.slice(1),[120],t);""","""    const lw=laneHint(st[i]);   // Wersja 212: pas w tej samej zapowiedzi
    if(clips[sl]&&$('voice').checked&&!voiceMuted&&!navOff()&&!window.preview){   // własne nagranie manewru
      spoken['n'+i+'.'+route.sid]=Date.now();if(navigator.vibrate)try{navigator.vibrate([120])}catch(e){}
      const a=[];if(st[i].type!=='depart')a.push({tts:'Za '+dm+' metrów'});
      a.push({clip:sl});if(st[i].name&&st[i].type!=='depart')a.push({tts:st[i].name});
      if(lw)a.push({tts:lw.full});
      speakSeq(a,volNav);return;
    }
    say('n'+i+'.'+route.sid,'Za '+dm+' metrów '+t.charAt(0).toLowerCase()+t.slice(1)+(lw?'. '+lw.full:''),[120],t+(lw?'. '+lw.short:''));""")
rep('<span id="ver">wersja 211<','<span id="ver">wersja 212<')
open(dst,'w').write(s);print('zapisano',dst)
