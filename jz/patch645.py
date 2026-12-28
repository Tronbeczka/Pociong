# Wersja 645: ekran startowy – od 27 grudnia do 6 stycznia życzenia „Szczęśliwego Nowego Roku! 🥂” (z konfetti wśród płatków śniegu)
# zamiast „Wesołych Świąt!”; do 26 grudnia – jak dotąd „Wesołych Świąt! 🎄”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  const em=seasonCur.b?['🎉','✨','🎈','❄️','🎊']:hal?['🎃','🦇','👻','🕸️','🍂']:['❄️','✨','🎄','❄️','⭐'];""",
    """  const ny=!hal&&!seasonCur.b&&seasonNY(new Date());   // Wersja 645: między świętami a Trzema Królami – Nowy Rok
  const em=seasonCur.b?['🎉','✨','🎈','❄️','🎊']:hal?['🎃','🦇','👻','🕸️','🍂']:ny?['❄️','✨','🎉','❄️','🎊']:['❄️','✨','🎄','❄️','⭐'];""")
rep("""  }else if(sb){const g=document.createElement('div');g.className='sg';g.textContent=hal?'Wesołego Halloween! 🎃':'Wesołych Świąt! 🎄';sb.after(g)}""",
    """  }else if(sb){const g=document.createElement('div');g.className='sg';g.textContent=hal?'Wesołego Halloween! 🎃':ny?'Szczęśliwego Nowego Roku! 🥂':'Wesołych Świąt! 🎄';sb.after(g)}""")
rep("""let seasonCur=seasonNow();""","""function seasonNY(d){const m=d.getMonth()+1,dd=d.getDate();return (m===12&&dd>=27)||(m===1&&dd<=6)}   // Wersja 645: okres noworoczny (27.12–6.01)
let seasonCur=seasonNow();""")
rep('<span id="ver">wersja 644<','<span id="ver">wersja 645<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
