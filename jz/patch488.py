# Wersja 488: „jutro” przy godzinach z planera – „Wyjedź jutro o 7:34, żeby być ok. 8:00”, „Prognoza na jutro 7:30”, dolny pasek i „ile do celu”
# („przyjazd jutro 8:00”) – dzień tylko przy godzinie co najmniej 6 h od teraz (jak na tablicy przejazdu); głos: „chcę być jutro na 8:00”,
# „jutro chcę być na 8”, „przyjazd jutro na 9:15”, „czy zdążę jutro na 8” (dotąd „Nie rozumiem” albo dzisiejsza godzina);
# po północy (do 4:00) „jutro” to jeszcze ten ranek
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("function plN(n,one,few,many){return n+' '+plF(n,one,few,many)}\n","""function plN(n,one,few,many){return n+' '+plF(n,one,few,many)}
function dayPfx(d,v){   /* Wersja 488: dzień przy godzinie z planera – tylko co najmniej 6 h od teraz (jak na tablicy przejazdu): „jutro ”, „27.12 ” (v – głosem: „27 grudnia ”) */
  if(!(d instanceof Date)||!isFinite(d.getTime())||d.getTime()-Date.now()<6*3600e3)return '';
  const n=new Date(),t=new Date(n.getFullYear(),n.getMonth(),n.getDate()+1);
  return d.toDateString()===n.toDateString()?'':d.toDateString()===t.toDateString()?'jutro ':d.toLocaleDateString('pl-PL',v?{day:'numeric',month:'long'}:{day:'numeric',month:'numeric'})+' '}
""")
rep("(planRoute.dt?'Prognoza na '+planRoute.dt.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})+' · ':'')",
    "(planRoute.dt?'Prognoza na '+dayPfx(planRoute.dt)+planRoute.dt.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})+' · ':'')")
rep("arrNote='Wyjedź o '+hm(dep)+', żeby być ok. '+hm(at)+' (5 min zapasu) · '",
    "arrNote='Wyjedź '+dayPfx(dep)+'o '+hm(dep)+', żeby być ok. '+hm(at)+' (5 min zapasu) · '")
rep("return 'Do celu '+zw+' '+km+', około '+tt+'. Przyjazd o '+new Date(b0+mins*60000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})+'.';",
    "return 'Do celu '+zw+' '+km+', około '+tt+'. Przyjazd '+dayPfx(new Date(b0+mins*60000),1)+'o '+new Date(b0+mins*60000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})+'.';   // 488: „Przyjazd jutro o …”")
rep("m.textContent=fmtMin(mins);sb.textContent=fmtD(rem)+' · przyjazd '+eta+",
    "m.textContent=fmtMin(mins);sb.textContent=fmtD(rem)+' · przyjazd '+dayPfx(new Date(b0+mins*60000))+eta+")
# arrV: „jutro”
rep("  async function arrV(h,mi){   /* Wersja 478: przyjazd na godzinę głosem */",
    "  async function arrV(h,mi,tm){   /* Wersja 478: przyjazd na godzinę głosem; 488: tm – „jutro” */")
rep("const n=new Date(),at=new Date(n.getFullYear(),n.getMonth(),n.getDate(),h,mi);if(at.getTime()<=n.getTime()+60000)at.setDate(at.getDate()+1);   // ta godzina już była – jutro",
    "const n=new Date(),at=new Date(n.getFullYear(),n.getMonth(),n.getDate(),h,mi);if(tm&&n.getHours()>=4)at.setDate(at.getDate()+1);   /* 488: „jutro” – po północy (do 4:00) to jeszcze ten ranek */\n    if(at.getTime()<=n.getTime()+60000)at.setDate(at.getDate()+1);   // ta godzina już była – jutro")
rep("    if(planRoute.dt instanceof Date&&ri.startsWith('Wyjedź o '))return 'Wyjedź o '+hm(planRoute.dt)+', żeby być na '+hm(at)+' – z pięciominutowym zapasem.';",
    "    if(planRoute.dt instanceof Date&&/^Wyjedź (?!teraz)/.test(ri))return 'Wyjedź '+dayPfx(planRoute.dt,1)+'o '+hm(planRoute.dt)+', żeby być na '+hm(at)+' – z pięciominutowym zapasem.';   // 488: „Wyjedź jutro o …”")
# wyrażenia: opcjonalne „jutro”
rep(r"(?:chcę|chce|muszę|musze|mam|trzeba)\s+(?:być|byc|",r"(?:chcę|chce|muszę|musze|mam|trzeba)(?:\s+jutro)?\s+(?:być|byc|")
rep(r"(?:\s+na\s+miejscu|\s+tam|\s+u\s+celu)?\s+(?:na|o|przed)\s+",r"(?:\s+jutro)?(?:\s+na\s+miejscu|\s+tam|\s+u\s+celu)?(?:\s+jutro)?\s+(?:na|o|przed)\s+")
rep(r"^czy\s+(?:zdążę|",r"^czy(?:\s+jutro)?\s+(?:zdążę|")
rep(r"(?:\s+na\s+miejscu|\s+na\s+miejsce|\s+tam|\s+do\s+celu|\s+u\s+celu)?\s+(?:na|o|przed|do)\s+",r"(?:\s+jutro)?(?:\s+na\s+miejscu|\s+na\s+miejsce|\s+tam|\s+do\s+celu|\s+u\s+celu)?(?:\s+jutro)?\s+(?:na|o|przed|do)\s+")
rep(r"^przyjazd\s+(?:na|o)\s+(?:godzinę\s+|godzine\s+)?(\d{1,2})(?:[:.\s](\d{2}))?$/",r"^przyjazd(?:\s+jutro)?\s+(?:na|o)\s+(?:godzinę\s+|godzine\s+)?(\d{1,2})(?:[:.\s](\d{2}))?(?:\s+jutro)?$/")
rep("reply(await arrV(+m[1],+(m[2]||0)))","reply(await arrV(+m[1],+(m[2]||0),/(?:^|\\s)jutro(?:\\s|$)/.test(t)))")
rep('<span id="ver">wersja 487<','<span id="ver">wersja 488<')
open(dst,'w').write(s);print('zapisano',dst)
