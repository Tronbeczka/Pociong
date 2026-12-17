# Wersja 269: polecenia głosowe „powtórz” (bieżąca wskazówka jeszcze raz) i „co przed nami” / „co dalej” (lista „Przed nami” na ekranie
# i trzy najbliższe pozycje słownie: manewry, przejazdy z możliwym czekaniem na pociąg, korki, fotoradary, bramki);
# jednorazowa podpowiedź przy pierwszej trasie: „Dotknij górnego paska…” (lista była dotąd do odkrycia tylko przypadkiem).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function stepListClose(){const e=$('stepList');if(e)e.style.display='none'}""","""function stepListClose(){const e=$('stepList');if(e)e.style.display='none'}
// ---- Wersja 269: „co przed nami” słownie – kilka najbliższych pozycji listy ----
function aheadSay(n){
  if(!route||!nav)return '';
  const al=route.along||0,out=[];
  for(const it of stepsAhead()){
    const d=Math.max(0,it.al-al),w=d<60?'Teraz':'Za '+sayDist(d);let x='';
    if(it.k==='m'){const st=it.st;
      if(st.type==='arrive')x=it.i<route.steps.length-1?'przystanek':'cel podróży';
      else{const t=navSay(st).trim();if(t!=='Proszę jechać prosto')x=t.charAt(0).toLowerCase()+t.slice(1)}}
    else if(it.k==='x'){const c=it.c;x='przejazd kolejowy'+(c.nb?' bez zapór i świateł':c.br&&c.br!=='no'?' z zaporami':c.li==='yes'?' ze światłami':'');if(slXInfo(c,it.al).w)x+=', możliwe czekanie na pociąg'}
    else if(it.k==='j')x=it.j.lv>=4?'droga zamknięta':it.j.lv>=3?'korek':'utrudnienia w ruchu';
    else if(it.k==='c')x=it.c.avg?'odcinkowy pomiar prędkości':'fotoradar';
    else if(it.k==='t')x='punkt poboru opłat';
    if(x)out.push(w+' '+x);if(out.length>=n)break;
  }
  return out.length?out.join('. ')+'.':'';
}
// ---- Wersja 269: jednorazowa podpowiedź o liście – przy pierwszej trasie, gdy auto jeszcze stoi lub ledwo rusza ----
var slHintSid=null,slHintAt=0;
setInterval(()=>{
  if(LSget('hintSL',0)||!route||!nav||window.preview||window.browse||demo)return;
  if(route.sid!==slHintSid){slHintSid=route.sid;slHintAt=Date.now();return}
  if(Date.now()-slHintAt>90000||((gpsOk&&gpsOk.speed)||0)>3||bannerLv!=='ok'||uiBusy()||$('evToast').style.display==='block')return;
  LSput('hintSL',1);evToast('💡 Przed nami','Dotknij górnego paska, aby zobaczyć kolejne manewry, przejazdy kolejowe, fotoradary i korki na trasie.',null,9000);
},3000);""")
rep("""  let rec=null;
  async function cmd(txt){""","""  let rec=null;
  window.voiceCmd=t=>cmd(t);   // Wersja 269: dostęp dla testów
  async function cmd(txt){""")
rep("""    }else if(/zgłoś|zgłosz|zglos/.test(t)&&/(awari)/.test(t)){""","""    }else if(/(powtórz|powtorz|jeszcze raz)/.test(t)){reply(navRepeatTxt()||'Nie ma wyznaczonej trasy')   // Wersja 269
    }else if(/(co (jest )?przed nami|co dalej|lista manewr|pokaż wskazówki|pokaz wskazowki|pokaż listę|pokaz liste)/.test(t)){   // Wersja 269
      if(!route||!nav){reply('Nie ma wyznaczonej trasy');return}
      stepListOpen();reply(aheadSay(3)||'Przed nami już tylko cel podróży')
    }else if(/zgłoś|zgłosz|zglos/.test(t)&&/(awari)/.test(t)){""")
rep('<span id="ver">wersja 268<','<span id="ver">wersja 269<')
open(dst,'w').write(s);print('zapisano',dst)
