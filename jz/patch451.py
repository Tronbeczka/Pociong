# Wersja 451: kopia danych w pliku – także zapisane przejazdy (ślady GPS, eksport GPX) i przejechane ulice; wczytuje również kopię z „Eksport
# ustawień” (diagnostyka); przejazdy i ulice z kopii dołączane do tych z telefonu
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    try{const u=URL.createObjectURL(new Blob([JSON.stringify({app:'przejazd-alert',v:APPV,t:new Date().toISOString(),ls})],{type:'application/json'})),a=document.createElement('a');""",
"""    let ix=null;try{ix={tracks:tracks.slice(0,12),vis:[...vis]}}catch(e){ix=null}   // Wersja 451: przejazdy (ślady GPS) i przejechane ulice
    try{const u=URL.createObjectURL(new Blob([JSON.stringify({app:'przejazd-alert',v:APPV,t:new Date().toISOString(),ls,idb:ix})],{type:'application/json'})),a=document.createElement('a');""")
rep("""    if(!o||o.app!=='przejazd-alert'||!o.ls||typeof o.ls!=='object'){note('To nie jest kopia danych tej aplikacji','Wybierz plik zapisany przyciskiem „Zapisz kopię danych”.');return}
    const ks=Object.keys(o.ls).filter(k=>typeof o.ls[k]==='string'&&!NOX.test(k));if(!ks.length){note('Kopia danych jest pusta');return}""",
"""    const LS=o&&o.app==='przejazd-alert'&&o.ls&&typeof o.ls==='object'?o.ls:o&&o.app==='przejazd'&&o.data&&typeof o.data==='object'?o.data:null;   // 451: także „Eksport ustawień”
    if(!LS){note('To nie jest kopia danych tej aplikacji','Wybierz plik zapisany przyciskiem „Zapisz kopię danych”.');return}
    const ks=Object.keys(LS).filter(k=>typeof LS[k]==='string'&&!NOX.test(k));if(!ks.length){note('Kopia danych jest pusta');return}""")
rep("""    try{for(const k of ks)localStorage.setItem(k,o.ls[k])}catch(e){note('Nie udało się wczytać całej kopii','Za mało miejsca w pamięci przeglądarki.');return}""",
"""    try{for(const k of ks)localStorage.setItem(k,LS[k])}catch(e){note('Nie udało się wczytać całej kopii','Za mało miejsca w pamięci przeglądarki.');return}
    try{const I=o.idb;if(I&&typeof I==='object'){   // Wersja 451: przejazdy i ulice z kopii dołączone do tych z telefonu
      if(Array.isArray(I.tracks)&&I.tracks.length){const cur=(await idbGet('tracks').catch(()=>null))||[],ids=new Set(cur.map(t=>t&&t.t0));
        await idbSet('tracks',cur.concat(I.tracks.filter(t=>t&&Array.isArray(t.pts)&&!ids.has(t.t0))).sort((a,b)=>b.t0-a.t0).slice(0,12))}
      if(Array.isArray(I.vis)&&I.vis.length){const cv=(await idbGet('vis').catch(()=>null))||[];await idbSet('vis',[...new Set(cv.concat(I.vis.filter(k=>typeof k==='string')))])}}}catch(e){}""")
rep('<span id="ver">wersja 450<','<span id="ver">wersja 451<')
open(dst,'w').write(s);print('zapisano',dst)
