# Wersja 700: fotoradary w Niemczech i Szwajcarii – kierowcy nie wolno tam korzystać z ostrzeżeń o fotoradarach (Niemcy: § 23 ust. 1c StVO, mandat 75 € i punkt;
# Szwajcaria: zakaz także ostrzegania), więc aplikacja ich tam nie pokazuje i nie ostrzega: warstwa fotoradarów (mapa, „Przed nami”, zapowiedzi głosem),
# okienko znaku „Za 300 m fotoradar”; przed granicą w przypomnieniu (696) i w ramce „Przepisy za granicą” (698) – zdanie o zakazie; „czy są fotoradary?”
# w Niemczech – odpowiedź o zakazie. Przy okazji: wyłączone „Pokazuj fotoradary na mapie i ostrzegaj” wyłącza też okienko znaku fotoradaru
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function ctryLoad(){""","""const CAM_BAN={DE:'w Niemczech',CH:'w Szwajcarii'};   // Wersja 700: kraje, w których kierowcy nie wolno korzystać z ostrzeżeń o fotoradarach
function camBanAt(la,lo){let k=null;try{k=ctryAt(la,lo)}catch(e){}return CAM_BAN[k]?k:''}   // Wersja 700: „DE”, „CH” albo ''
function camBan(c){   // Wersja 700: fotoradar w kraju z zakazem ostrzeżeń (zapamiętane przy fotoradarze)
  if(!c||!isFinite(c.lat)||!isFinite(c.lon))return '';
  if(c._bn===undefined||c._bnK!==c.lat+','+c.lon){c._bn=camBanAt(c.lat,c.lon);c._bnK=c.lat+','+c.lon}
  return c._bn;
}
function ctryLoad(){""")
rep("""  cams=[...m.values()];""","""  cams=[...m.values()].filter(c=>!camBan(c));   // Wersja 700: bez fotoradarów w Niemczech i Szwajcarii (zakaz ostrzeżeń)""")
rep("""    for(const sg of signs.haz){""","""    for(const sg of signs.haz){
      if(sg.kind==='camera'&&(!$('camShow').checked||camBan(sg)))continue;   // Wersja 700: fotoradary wyłączone w ustawieniach albo kraj z zakazem ostrzeżeń""")
rep("""  if(!$('camShow').checked)return 'Fotoradary są wyłączone w ustawieniach mapy.';""","""  if(!$('camShow').checked)return 'Fotoradary są wyłączone w ustawieniach mapy.';
  {const p=(typeof gpsOk!=='undefined'&&gpsOk)||last,k=p?camBanAt(p.lat,p.lon):'';if(k){const w=CAM_BAN[k];return w.charAt(0).toUpperCase()+w.slice(1)+' korzystanie z ostrzeżeń o fotoradarach jest zakazane – aplikacja ich tu nie pokazuje.'}}   // Wersja 700""")
rep("""  evToast('🏁 Za '+fmtD(d)+': '+(CTRY_NM[x.to]||x.to),'Limity prędkości: '+CTRY_LIM[x.to]+'.',null,9000);""","""  evToast('🏁 Za '+fmtD(d)+': '+(CTRY_NM[x.to]||x.to),'Limity prędkości: '+CTRY_LIM[x.to]+'.'+(CAM_BAN[x.to]?' Fotoradarów aplikacja tu nie pokazuje – '+CAM_BAN[x.to]+' korzystanie z ostrzeżeń o nich jest zakazane.':''),null,9000);   // 700: zakaz ostrzeżeń o fotoradarach""")
rep("""    const s1=lab('Limity prędkości:',CTRY_LIM[k]+'.');C.append(s1);""","""    const s1=lab('Limity prędkości:',CTRY_LIM[k]+'.');C.append(s1);
    if(CAM_BAN[k]){const s3=lab('Fotoradary:','korzystanie z ostrzeżeń o nich jest tu zakazane – aplikacja ich nie pokazuje.');s3.className='cb';C.append(s3)}   // Wersja 700""")
rep('<span id="ver">wersja 699<','<span id="ver">wersja 700<')
open(dst,'w').write(s);print('zapisano',dst)
