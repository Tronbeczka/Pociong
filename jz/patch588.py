# Wersja 588: w wyjaśnieniu żółtego napisu u góry („Co oznacza to ostrzeżenie?”) – przycisk „Sprawdź telefon przed jazdą” (587) między
# wyjaśnieniem a szczegółami: z ostrzeżenia prosto do listy, która pokazuje, co jeszcze nie działa i jak to naprawić.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  if(await dlg({ic:'warn',title:'Co oznacza to ostrzeżenie?',text:L.join('\\n\\n')+(det?'\\n\\nSzczegóły:\\n'+det:''),left:true,ok:'Spróbuj ponownie',no:'Zamknij'})){\n",
    "  const main=L.join('\\n\\n'),pr=dlg({ic:'warn',title:'Co oznacza to ostrzeżenie?',text:main+(det?'\\n\\nSzczegóły:\\n'+det:''),left:true,ok:'Spróbuj ponownie',no:'Zamknij'});\n"
    "  try{const P=$('dlgP'),bt=document.createElement('button');   /* Wersja 588: przycisk do listy „Sprawdź telefon przed jazdą” – między wyjaśnieniem a szczegółami */\n"
    "    if(P&&P.textContent.startsWith(main)){bt.type='button';bt.className='sec chkLink';bt.textContent='Sprawdź telefon przed jazdą';\n"
    "      bt.onclick=()=>{$('dlgNo').click();setTimeout(()=>{try{chkPhone()}catch(e){}},60)};\n"
    "      P.replaceChildren(document.createTextNode(main),bt,document.createTextNode(det?'Szczegóły:\\n'+det:''))}}catch(e){}\n"
    "  if(await pr){\n")
rep("/* ===== END Wersja 587 ===== */\n",
    "/* ===== END Wersja 587 ===== */\n"
    "/* ===== Wersja 588: przycisk „Sprawdź telefon przed jazdą” w wyjaśnieniu ostrzeżenia ===== */\n"
    "#dlgP .chkLink{display:block;width:100%;margin:14px 0 12px;padding:11px 14px;border-radius:14px;font-weight:700;text-align:center;white-space:normal}\n"
    "/* ===== END Wersja 588 ===== */\n")
rep('<span id="ver">wersja 587<','<span id="ver">wersja 588<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
