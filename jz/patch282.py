# Wersja 282: bateria
#  • tryb oszczędny włączony automatycznie (bateria < 20%, bez ładowania) – jednorazowa informacja, czemu mapa jest prostsza i kiedy tryb się wyłączy;
#  • bateria ≤ 10% w czasie jazdy (trasa albo ruch > 10 km/h) – „Podłącz ładowarkę” głosem i na ekranie, raz na rozładowanie (od nowa po podłączeniu);
#  • poprawka: ręcznie włączony tryb oszczędny nie działał po ponownym uruchomieniu w przeglądarkach bez Battery API (Safari, Firefox) –
#    późniejsza deklaracja „var ecoOn=false” zerowała wartość ustawioną przez blok baterii (zostawała tylko klasa CSS).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep(""" toll:'M6 21V5.5M4 21h4M6 9.5h14v3.5H6zM10.5 9.5v3.5M15 9.5v3.5'
};""",""" toll:'M6 21V5.5M4 21h4M6 9.5h14v3.5H6zM10.5 9.5v3.5M15 9.5v3.5',
 bat:'M4.5 7.5h13A1.5 1.5 0 0 1 19 9v6a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 3 15V9a1.5 1.5 0 0 1 1.5-1.5zM21.5 10.5v3M6.5 10.5v3'
};""")
rep("""['🎯','target','ok'],['📅','cal','info']];""","""['🎯','target','ok'],['📅','cal','info'],['🪫','bat','warn']];""")
rep("""// --- tryb oszczędny baterii ---
{
  let manual=LSget('eco',false),bat=null;""","""var batSt={b:null,m:false,eco:0,low:0};   // Wersja 282: stan baterii dla komunikatów (przed blokiem – upd() działa już przy starcie)
// --- tryb oszczędny baterii ---
{
  let manual=LSget('eco',false),bat=null;""")
rep("""  const upd=()=>{ecoOn=manual||(bat&&!bat.charging&&bat.level<.2);$('eco').checked=manual;document.body.classList.toggle('eco',!!ecoOn)};""",
    """  const upd=()=>{const was=!!ecoOn;ecoOn=manual||(bat&&!bat.charging&&bat.level<.2);$('eco').checked=manual;document.body.classList.toggle('eco',!!ecoOn);batSt.b=bat;batSt.m=manual;try{batWatch(was)}catch(e){}};""")
rep("""  upd();
}
// --- log jazdy do kalibracji""","""  upd();
}
// ---- Wersja 282: informacja o automatycznym trybie oszczędnym i „Podłącz ładowarkę” w czasie jazdy ----
function batWatch(was){
  const b=batSt.b;if(!b||demo||sim)return;
  const lv=Math.round(b.level*100);
  if(b.charging){batSt.low=0;batSt.eco=0;return}   // ładowanie – przy następnym rozładowaniu oba komunikaty od nowa
  if(!batSt.m&&ecoOn&&!was&&!batSt.eco){batSt.eco=1;
    evToastQ('🪫 Bateria '+lv+'% – tryb oszczędny','Mniej animacji, bez rzeźby terenu. Wyłączy się po podłączeniu ładowarki.',[],7000)}
  const drv=!!route||((gpsOk&&gpsOk.speed)||0)>3;
  if(lv<=10&&drv&&!batSt.low&&!document.hidden){batSt.low=1;
    say('batlow','Bateria jest prawie rozładowana. Proszę podłączyć ładowarkę.',[120,80,120],'Podłącz ładowarkę');
    evToastQ('🪫 Bateria '+lv+'% – podłącz ładowarkę','Nawigacja z włączonym ekranem szybko zużywa baterię.',[],8000)}
}
setInterval(()=>{try{batWatch(!!ecoOn)}catch(e){}},30000);   // poziom zmienia się rzadko – a jazda może zacząć się przy już niskim
// --- log jazdy do kalibracji""")
rep("""var ecoOn=false,fcnt=0;""","""var ecoOn=!!window.ecoOn,fcnt=0;   // Wersja 282: bez zerowania – wartość ustawia wcześniej blok baterii (ręczny tryb oszczędny po ponownym uruchomieniu)""")
rep('<span id="ver">wersja 281<','<span id="ver">wersja 282<')
open(dst,'w').write(s);print('zapisano',dst)
