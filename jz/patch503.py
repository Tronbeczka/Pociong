# Wersja 503: godzina przyjazdu na kartach tras w planerze, w podglądzie trasy („odjazd teraz → …”) i w „Nie zdążysz … dojedziesz ok. …”
# zaokrąglona do minuty – tak samo jak dolny pasek i odpowiedzi głosowe od wersji 497 (dotąd karta mogła pokazać minutę wcześniej niż pasek)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("function dayPfx(d,v){","function hmR(ms){return new Date(Math.round(ms/60000)*60000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})}   // Wersja 503: godzina przyjazdu – zaokrąglona do minuty (wszędzie tak samo)\nfunction dayPfx(d,v){")
rep("else arrNote='Nie zdążysz na '+hm(at)+' – wyjeżdżając teraz, dojedziesz ok. '+hm(new Date(Date.now()+r.duration*1000))+' · ';",
    "else arrNote='Nie zdążysz na '+hm(at)+' – wyjeżdżając teraz, dojedziesz ok. '+hmR(Date.now()+r.duration*1000)+' · ';   // 503")
rep("function altArr(dur){return new Date((planRoute.dt instanceof Date?planRoute.dt.getTime():Date.now())+dur*1000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})}",
    "function altArr(dur){return hmR((planRoute.dt instanceof Date?planRoute.dt.getTime():Date.now())+dur*1000)}   // 503: zaokrąglona jak dolny pasek")
rep("' km · odjazd teraz → '+new Date(Date.now()+r.duration*1000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});",
    "' km · odjazd teraz → '+hmR(Date.now()+r.duration*1000);/* 503 */")
rep('<span id="ver">wersja 502<','<span id="ver">wersja 503<')
open(dst,'w').write(s);print('zapisano',dst)
