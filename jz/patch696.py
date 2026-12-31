# Wersja 696: ok. 3 km przed granicą państwa (z obrysów 691/693) – jednorazowe przypomnienie: „Za 2,9 km: Czechy” · „Limity prędkości: 50 w zabudowie,
# 90 poza, 130 na autostradach.” (wartości domyślne z wiki OSM „Default speed limits”, jak w 694) i krótko głosem „Za … wjazd do Czech.”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  try{vgAhead(r.along)}catch(e){}   // Wersja 683: płatna droga z e-winietą przed nami""",
    """  try{vgAhead(r.along)}catch(e){}   // Wersja 683: płatna droga z e-winietą przed nami
  try{bdAhead(r.along)}catch(e){}   // Wersja 696: granica państwa przed nami – limity prędkości kraju""")
rep("""['🎫','toll','warn']];""","""['🎫','toll','warn'],['🏁','flag','info']];   /* 696: granica państwa */""")
rep("""function vgAhead(al){""","""const CTRY_LIM={PL:'50 w zabudowie, 90 poza, 120 na drogach ekspresowych, 140 na autostradach',CZ:'50 w zabudowie, 90 poza, 130 na autostradach',   // Wersja 696: domyślne limity (wiki OSM)
  SK:'50 w zabudowie, 90 poza, 130 na autostradach',DE:'50 w zabudowie, 100 poza, na autostradach zwykle bez limitu (zalecane 130)',AT:'50 w zabudowie, 100 poza, 130 na autostradach',
  HU:'50 w zabudowie, 90 poza, 110 na drogach ekspresowych, 130 na autostradach',SI:'50 w zabudowie, 90 poza, 110 na drogach ekspresowych, 130 na autostradach',
  CH:'50 w zabudowie, 80 poza, 100 na drogach ekspresowych, 120 na autostradach',LT:'50 w zabudowie, 90 poza, 130 na autostradach (od listopada do marca 110)'};
function bdAhead(al){   // Wersja 696: ok. 3 km przed granicą – przypomnienie z limitami prędkości kraju (raz na każde przejście na trasie)
  const R=route;if(!R||!nav||window.preview||window.browse)return;
  const x=slBorders(R)[0];if(!x||!CTRY_LIM[x.to])return;const d=x.al-al;if(d>3000||d<150)return;
  const k=Math.round(x.al/100);R.bdSaid=R.bdSaid||{};if(R.bdSaid[k])return;
  const on=id=>{const e=$(id);return !!e&&getComputedStyle(e).display!=='none'};
  if(on('alarm')||on('wait')||$('dlg').classList.contains('open')||/\\bbad\\b/.test($('banner').className)||$('evToast').style.display==='block')return;   // ważniejsze na ekranie albo inny komunikat (np. o e-winiecie) – przy następnym odczycie
  R.bdSaid[k]=1;
  evToast('🏁 Za '+fmtD(d)+': '+(CTRY_NM[x.to]||x.to),'Limity prędkości: '+CTRY_LIM[x.to]+'.',null,9000);
  try{say('bd'+R.sid+'.'+k,'Za '+sayDist(d)+' wjazd do '+(CTRY_GEN[x.to]||'')+'.',[40],'Wjazd do '+(CTRY_GEN[x.to]||'')+' za '+sayDist(d)+'.')}catch(e){}
  try{bbEv('granica',(x.from||'?')+'→'+x.to+' za '+Math.round(d)+' m')}catch(e){}
}
function vgAhead(al){""")
rep('<span id="ver">wersja 695<','<span id="ver">wersja 696<')
open(dst,'w').write(s);print('zapisano',dst)
