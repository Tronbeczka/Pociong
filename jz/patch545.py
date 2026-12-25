# Wersja 545: głos – samo „policja”, „kontrola drogowa”, „wypadek”, „kolizja”, „roboty drogowe”, „przeszkoda”, „dziura w drodze”, „zwierzę na
# drodze”, „mgła”, „ślisko” – pytanie „Zgłosić …?” z przyciskami (i odpowiedzią głosem „tak”/„nie”), przy wypadku także „Pomoc – 112”;
# zgłoszenie dopiero po potwierdzeniu (dotąd „Nie rozumiem” albo szukanie miejsca); samo „112” – jak „wezwij pomoc” (gdzie jestem, 112)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("    }else if(/zgłoś|zgłosz|zglos/.test(t)&&/(ślisk|slisk|mgł|mgl|gołoled)/.test(t)){reportEvent('hazard');reply('Zgłaszam trudne warunki na drodze')\n",
    "    }else if(/zgłoś|zgłosz|zglos/.test(t)&&/(ślisk|slisk|mgł|mgl|gołoled)/.test(t)){reportEvent('hazard');reply('Zgłaszam trudne warunki na drodze')\n"
    "    }else if((m=t.match(/^(?:jest |tu jest |tutaj jest |uwaga |uwaga na )?(policja|radiowóz|radiowoz|kontrola(?: drogowa| policji| prędkości| predkosci)?|wypadek|kolizja|stłuczka|stluczka|roboty(?: drogowe)?|remont(?: drogi)?|przeszkoda(?: na drodze)?|dziura(?: w drodze| na drodze)?|zwierzę(?: na drodze)?|zwierze(?: na drodze)?|coś na drodze|cos na drodze|mgła|mgla|ślisko|slisko|gołoledź|gololedz|oblodzenie)$/))){   /* Wersja 545: pytanie, czy zgłosić */\n"
    "      const w=m[1],ty=/^(policja|radiow|kontrola)/.test(w)?'police':/^(wypadek|kolizja|stłuczka|stluczka)/.test(w)?'accident':/^(roboty|remont)/.test(w)?'works':/^(mgła|mgla|ślisko|slisko|gołoled|gololed|oblodz)/.test(w)?'hazard':'obstacle';\n"
    "      const acc={police:'policję',accident:'wypadek',works:'roboty drogowe',hazard:'trudne warunki na drodze',obstacle:'przeszkodę na drodze'}[ty],T=EV_TYPES[ty];\n"
    "      const B=[['Zgłoś',()=>{reportEvent(ty)}]];if(ty==='accident')B.push(['Pomoc – 112',()=>{showWhere()}]);B.push(['Nie',()=>{}]);\n"
    "      evToast(T.ic+' Zgłosić '+acc+'?','Inni kierowcy zobaczą zgłoszenie na mapie.'+(ty==='accident'?' Jeśli potrzebna jest pomoc – „Pomoc – 112”.':''),B,15000);reply('Zgłosić '+acc+'?')\n")
rep("|(zadzwoń|zadzwon|dzwoń|dzwon)\\s+(\\S+\\s+)?(112|pogotowi|policj|straż|straz|alarmow)|^(pomocy|ratunku|sos)$/.test(t)){   // Wersja 334",
    "|(zadzwoń|zadzwon|dzwoń|dzwon)\\s+(\\S+\\s+)?(112|pogotowi|policj|straż|straz|alarmow)|^(pomocy|ratunku|sos)$|^(?:112|1 1 2|sto dwanaście|sto dwanascie|jeden jeden dwa)$/.test(t)){   // Wersja 334; 545: samo „112”")
rep('<span id="ver">wersja 544<','<span id="ver">wersja 545<')
open(dst,'w').write(s);print('zapisano',dst)
