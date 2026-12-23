# Wersja 463: planer – „Lista przejazdów”: przy przejeździe, który według statystyk z tego telefonu bywa zamknięty o tej porze (te same, które
# zdanie nad listą liczy jako „N z nich bywa zamkniętych o tej porze”), dopisek „bywa zamknięty o tej porze” (także dla czytnika);
# w zdaniu poprawna odmiana: „1 z nich bywa zamknięty”, „2 z nich bywają zamknięte” (dotąd zawsze „bywa zamkniętych”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  const W=document.createElement('div');W.className='rxL';""","""  const W=document.createElement('div');W.className='rxL';
  const hk=hourKey(planRoute.dt instanceof Date?planRoute.dt:new Date());   // Wersja 463: pora jak w zdaniu nad listą („bywa zamkniętych o tej porze”)""")
rep("""    b.querySelector('b').textContent=ty;b.querySelector('small').textContent=['Przejazd kolejowy',tr].filter(Boolean).join(' · ');""",
"""    const of=((cstat[c.id]||{})[hk]||0)>=2;   // 463
    b.querySelector('b').textContent=ty;b.querySelector('small').textContent=['Przejazd kolejowy',tr,of?'bywa zamknięty o tej porze':''].filter(Boolean).join(' · ');""")
rep("""    b.dataset.l1=ty+', '+d+' od startu';b.dataset.l2=(tr?', '+tr:'')+' – najbliższe pociągi';b._c=c;rxLbl(b);""",
"""    b.dataset.l1=ty+', '+d+' od startu';b.dataset.l2=(tr?', '+tr:'')+(of?', bywa zamknięty o tej porze':'')+' – najbliższe pociągi';b._c=c;rxLbl(b);""")
rep("""    if(often)t+=' · '+often+' z nich bywa zamkniętych o tej porze';""","""    if(often)t+=' · '+often+' z nich '+plF(often,'bywa zamknięty','bywają zamknięte','bywa zamkniętych')+' o tej porze';   // 463: „1 z nich bywa zamknięty”, „2 z nich bywają zamknięte”""")
rep('<span id="ver">wersja 462<','<span id="ver">wersja 463<')
open(dst,'w').write(s);print('zapisano',dst)
