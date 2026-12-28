# Wersja 636: planer – gdy cel jest otwarty przy wyjeździe, ale zamknie się przed przyjazdem: „Cel: otwarte do 20:00, przyjazd ok. 20:05 –
# już po zamknięciu (godziny z OpenStreetMap)” (dotąd tylko „zamknięte, gdy dojedziemy – otwarcie jutro o 08:00”, bez godziny zamknięcia)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    const arr=(planRoute.dt instanceof Date?planRoute.dt.getTime():nowT()*1000)+r.duration*1000;
    let st=null;try{st=ohState(ohP(s),arr)}catch(e){}
    const t=ohTxt(st,arr,1);if(!t)return;""","""    const dep=planRoute.dt instanceof Date?planRoute.dt.getTime():nowT()*1000,arr=dep+r.duration*1000;
    let st=null,s0=null;try{const P=ohP(s);st=ohState(P,arr);s0=ohState(P,dep)}catch(e){}
    let t=ohTxt(st,arr,1);if(!t)return;
    if(!st.open&&s0&&s0.open&&!s0.all&&s0.at!=null&&s0.at<=arr)t=ohTxt(s0,dep)+', przyjazd ok. '+hmR(arr)+' – już po zamknięciu';   // Wersja 636: zamknięcie w czasie jazdy""")
rep('<span id="ver">wersja 635<','<span id="ver">wersja 636<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
