# Wersja 657: planer z zaplanowaną godziną wyjazdu – gdy cel zamknie się, zanim dojedziemy: „… – już po zamknięciu; wyjazd do ok. 19:22, by zdążyć przed zamknięciem”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("    if(!hu&&!st.open&&s0&&s0.open&&!s0.all&&s0.at!=null&&s0.at<=arr)t=ohTxt(s0,dep)+', przyjazd ok. '+hmR(arr)+' – już po zamknięciu';   // Wersja 636: zamknięcie w czasie jazdy\n",
    "    if(!hu&&!st.open&&s0&&s0.open&&!s0.all&&s0.at!=null&&s0.at<=arr){t=ohTxt(s0,dep)+', przyjazd ok. '+hmR(arr)+' – już po zamknięciu';   // Wersja 636: zamknięcie w czasie jazdy\n"
    "      const ld=s0.at-r.duration*1000-6e5;if(ld>nowT()*1000+6e4)t+='; wyjazd do ok. '+hmR(ld)+', by zdążyć przed zamknięciem'}   // Wersja 657: najpóźniejszy wyjazd (10 min zapasu) – gdy jeszcze można\n")
rep('<span id="ver">wersja 656<','<span id="ver">wersja 657<')
open(dst,'w').write(s);print('zapisano',dst)
