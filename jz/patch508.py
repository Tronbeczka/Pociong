# Wersja 508: wznowienie trasy po odświeżeniu strony (np. gdy telefon zamknął aplikację w tle) – także godzina celu
# („Przyjazd na godzinę” albo „chcę być na …”): ostrzeżenia o spóźnieniu, „czy zdążymy” i kolor godziny przyjazdu działają dalej;
# w pytaniu „Wznowić trasę?” – „na 08:00”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  LSput('resume',{t:Date.now(),to:{lat:endPt.lat,lon:endPt.lon,label:(F.to&&F.to.el&&F.to.el.value)||'cel'},via:(viaList||[]).slice(0,3).map(v=>({lat:v.lat,lon:v.lon}))});
}""","""  let goal=null;try{const g=window.arrGoal;   /* Wersja 508: godzina celu – z ostrzeganiem albo z „Przyjazd na godzinę” */
    if(g&&g.t>Date.now()&&dist(endPt.lat,endPt.lon,g.lat,g.lon)<=1500)goal={t:g.t,lat:g.lat,lon:g.lon};
    else{const v=($('arrBy')||{}).value,d=v?new Date(v):null;if(d&&isFinite(d.getTime())&&d.getTime()>Date.now())goal={t:d.getTime(),lat:endPt.lat,lon:endPt.lon}}}catch(e){}
  LSput('resume',{t:Date.now(),to:{lat:endPt.lat,lon:endPt.lon,label:(F.to&&F.to.el&&F.to.el.value)||'cel'},via:(viaList||[]).slice(0,3).map(v=>({lat:v.lat,lon:v.lon})),goal});
}""")
rep("""  try{await $('go').onclick()}finally{['via','via2','via3'].forEach(k=>{F[k].el.value='';F[k].pt=null})}   // przystanki zostają w trasie (viaList), pola zostają puste
}""","""  try{await $('go').onclick()}finally{['via','via2','via3'].forEach(k=>{F[k].el.value='';F[k].pt=null})}   // przystanki zostają w trasie (viaList), pola zostają puste
  try{const g=R.goal;if(g&&g.t>Date.now()&&route&&endPt&&dist(endPt.lat,endPt.lon,g.lat,g.lon)<=1500)window.arrGoal={t:g.t,lat:g.lat,lon:g.lon,w:null}}catch(e){}   // Wersja 508: godzina celu wraca
}""")
rep("""    evToast('🧭 Wznowić trasę?','Do: '+String(R.to.label||'celu').slice(0,60),[['Wznów',()=>{resumeTrip(R)}],['Nie',dropResume]],25000);""",
    """    evToast('🧭 Wznowić trasę?','Do: '+String(R.to.label||'celu').slice(0,60)+(R.goal&&R.goal.t>Date.now()?' · na '+new Date(R.goal.t).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}):''),[['Wznów',()=>{resumeTrip(R)}],['Nie',dropResume]],25000);   // 508: „na 08:00”""")
rep("  if(g.w==null){g.w=late>=3?late:0;return}   // pierwsze sprawdzenie: spóźnienie znane już przy starcie nie jest ostrzeżeniem",
    "  if(g.w==null){g.w=late>=3?late:0;try{saveResume()}catch(e){}return}   // pierwsze sprawdzenie: spóźnienie znane już przy starcie nie jest ostrzeżeniem; 508: godzina do wznowienia trasy")
rep('<span id="ver">wersja 507<','<span id="ver">wersja 508<')
open(dst,'w').write(s);print('zapisano',dst)
