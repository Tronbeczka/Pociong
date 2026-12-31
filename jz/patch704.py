# Wersja 704: e-winiety w Rumunii (rovinieta – drogi krajowe) i Bułgarii (autostrady i drogi krajowe) – kraj z obrysów (703): w planerze zdanie z oficjalnym
# sklepem (erovinieta.ro, bgtoll.bg; bez przycisku „Trasa bez dróg płatnych” – winieta obowiązuje na wszystkich drogach krajowych), znaczek „E-winieta”
# na karcie trasy, przed granicą w przypomnieniu (696) – zdanie o e-winiecie
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function vgNote(r){   // notatka pod kartami (wybrana trasa)
  const el=$('vginfo');if(!el)return;el.textContent='';const v=vigOf(r);if(!v)return;""",
"""const VIG_RB={   // Wersja 704: e-winieta na drogach krajowych – całe kraje (bez rozróżniania odcinków płatnych)
  RO:{kr:'W Rumunii',dr:'na drogach krajowych',ex:' (rovinieta)',h:'https://www.erovinieta.ro/',ht:'erovinieta.ro'},
  BG:{kr:'W Bułgarii',dr:'na autostradach i drogach krajowych',ex:'',h:'https://www.bgtoll.bg/',ht:'bgtoll.bg'}};
function vgRB(r){const c=ctryList(r);return c?c.L.filter(k=>VIG_RB[k]):[]}   // Wersja 704: kraje z e-winietą na całej sieci dróg krajowych, po kolei
function vgNote(r){   // notatka pod kartami (wybrana trasa)
  const el=$('vginfo');if(!el)return;el.textContent='';const v=vigOf(r),RB=vgRB(r);if(!v&&!RB.length)return;   // 704: także Rumunia i Bułgaria""")
rep("""  if(v.cs.length)el.append('Trasa prowadzi płatn'+""","""  if(v&&v.cs.length)el.append('Trasa prowadzi płatn'+""")
rep("""  if(v.hu.length)el.append((v.cs.length?' ':'')+'Na Węgrzech (autostrad'""","""  if(v&&v.hu.length)el.append((v.cs.length?' ':'')+'Na Węgrzech (autostrad'""")
rep("""    if(v[k]&&v[k].length)el.append((el.childNodes.length?' ':'')+kr+' ('+lst(v[k])+') potrzebna jest '""","""    if(v&&v[k]&&v[k].length)el.append((el.childNodes.length?' ':'')+kr+' ('+lst(v[k])+') potrzebna jest '""")
rep("""  const av=$('avToll');if(av&&!av.checked){const b=document.createElement('button');b.type='button';b.className='vgAv';b.textContent='Trasa bez dróg płatnych';   // Wersja 685""",
"""  for(const k of RB){const q=VIG_RB[k];el.append((el.childNodes.length?' ':'')+q.kr+' '+q.dr+' potrzebna jest ',B('e‑winieta'),q.ex+', kupiona przed wjazdem. Oficjalny sklep: ',A(q.h,q.ht),'.')}   // Wersja 704
  const av=$('avToll');if(v&&av&&!av.checked){const b=document.createElement('button');b.type='button';b.className='vgAv';b.textContent='Trasa bez dróg płatnych';   // Wersja 685; 704: tylko przy odcinkach płatnych""")
rep("""(vgT?'<em class="tg toll" title="Płatne drogi z e-winietą: '+vgT.cs.concat(vgT.hu,vgT.at||[],vgT.si||[],vgT.ch||[]).join(', ')+'">E-winieta</em>':''))(vigOf(r))""",
    """(vgT?'<em class="tg toll" title="Płatne drogi z e-winietą: '+vgT.cs.concat(vgT.hu,vgT.at||[],vgT.si||[],vgT.ch||[]).join(', ')+'">E-winieta</em>':vgRB(r).length?'<em class="tg toll" title="E-winieta: '+vgRB(r).map(k=>CTRY_NM[k]).join(', ')+'">E-winieta</em>':''))(vigOf(r))""")   # 704
rep("""'Limity prędkości: '+CTRY_LIM[x.to]+'.'+(CAM_BAN[x.to]?""","""'Limity prędkości: '+CTRY_LIM[x.to]+'.'+(VIG_RB[x.to]?' '+VIG_RB[x.to].dr.charAt(0).toUpperCase()+VIG_RB[x.to].dr.slice(1)+' potrzebna jest e‑winieta'+VIG_RB[x.to].ex+'.':'')+(CAM_BAN[x.to]?""")   # 704
rep('<span id="ver">wersja 703<','<span id="ver">wersja 704<')
open(dst,'w').write(s);print('zapisano',dst)
