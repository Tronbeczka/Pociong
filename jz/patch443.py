# Wersja 443: kopia danych w pliku – Ustawienia → „Historia i dane”: „Zapisz kopię danych (plik)” i „Wczytaj kopię danych” (np. przy zmianie
# telefonu): ulubione miejsca, dom i praca, ostatnie cele, historia przejazdów, osiągnięcia i ustawienia; bez dziennika błędów, stanu bieżącej
# jazdy i kodu trybu właściciela; przed wczytaniem pytanie z datą kopii, potem aplikacja uruchamia się ponownie. Dotąd dane były tylko w tej
# przeglądarce – po zmianie telefonu przepadały
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""// ---- Wersja 422: trasa na mapie z planera (podgląd przed „Jedź”): cała trasa i trasy do wyboru, „Wróć do planera”, „Jedź” ----""","""// ---- Wersja 443: kopia danych w pliku – przeniesienie ulubionych miejsc, domu i pracy, historii i ustawień na inny telefon ----
{
  const sc=document.querySelector('#settings .sc[data-g="data"]');
  const NOX=/^(ownTok|ownFail|errlog|lastpos|resume|tilePrune|seenVer|verAsk|pwaAsk)$/;   // bez kodu właściciela, dziennika błędów, stanu bieżącej jazdy i pamięci podręcznej
  const mk=(id,txt)=>{const b=document.createElement('button');b.id=id;b.className='sec';b.type='button';b.textContent=txt;return b};   // jak „Adres domu” obok – bez ikony
  const bOut=mk('bkOut','Zapisz kopię danych (plik)'),bIn=mk('bkIn','Wczytaj kopię danych'),inp=document.createElement('input');
  inp.type='file';inp.accept='application/json,.json';inp.id='bkFile';inp.hidden=true;inp.setAttribute('aria-hidden','true');inp.tabIndex=-1;
  if(sc)sc.append(bOut,bIn,inp);
  bOut.onclick=()=>{
    const ls={};let n=0;
    try{for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(!k||NOX.test(k))continue;const v=localStorage.getItem(k);if(v!=null&&v.length<400000){ls[k]=v;n++}}}catch(e){}
    const name='przejazdy-kopia-'+new Date().toISOString().slice(0,10)+'.json';
    try{const u=URL.createObjectURL(new Blob([JSON.stringify({app:'przejazd-alert',v:APPV,t:new Date().toISOString(),ls})],{type:'application/json'})),a=document.createElement('a');
      a.href=u;a.download=name;a.style.display='none';document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(u);a.remove()},4000)}
    catch(e){note('Nie udało się zapisać kopii',String(e&&e.message||e));return}
    note('Zapisano kopię danych','Plik „'+name+'”. Na innym telefonie: Ustawienia → Historia i dane → „Wczytaj kopię danych”.')};
  bIn.onclick=()=>{inp.value='';inp.click()};
  inp.onchange=async()=>{
    const f=inp.files&&inp.files[0];if(!f)return;
    let o=null;try{o=JSON.parse(await f.text())}catch(e){o=null}
    if(!o||o.app!=='przejazd-alert'||!o.ls||typeof o.ls!=='object'){note('To nie jest kopia danych tej aplikacji','Wybierz plik zapisany przyciskiem „Zapisz kopię danych”.');return}
    const ks=Object.keys(o.ls).filter(k=>typeof o.ls[k]==='string'&&!NOX.test(k));if(!ks.length){note('Kopia danych jest pusta');return}
    const w=o.t?new Date(o.t):null,wt=w&&isFinite(w.getTime())?w.toLocaleString('pl-PL',{day:'numeric',month:'long',year:'numeric',hour:'2-digit',minute:'2-digit'}):'nieznanej daty';
    if(!await dlg({ic:'down',warn:true,title:'Wczytać kopię danych?',text:'Kopia z '+wt+'. Ulubione miejsca, dom i praca, historia przejazdów i ustawienia z kopii zastąpią obecne. Aplikacja uruchomi się ponownie.',ok:'Wczytaj',no:'Anuluj'}))return;
    try{for(const k of ks)localStorage.setItem(k,o.ls[k])}catch(e){note('Nie udało się wczytać całej kopii','Za mało miejsca w pamięci przeglądarki.');return}
    try{dropResume()}catch(e){}location.reload()};
}
// ---- Wersja 422: trasa na mapie z planera (podgląd przed „Jedź”): cała trasa i trasy do wyboru, „Wróć do planera”, „Jedź” ----""")
rep("""const SYN={ciemn:'noc',""","""const SYN={ekspor:'kopi',import:'kopi',backup:'kopi',zapas:'kopi',przenie:'kopi',ciemn:'noc',""")   # Wersja 443: „eksport”, „kopia zapasowa”, „przenieś dane”
rep('<span id="ver">wersja 442<','<span id="ver">wersja 443<')
open(dst,'w').write(s);print('zapisano',dst)
