# Wersja 294: fotoradar i odcinkowy pomiar – w zapowiedzi ograniczenie prędkości, gdy jest w danych (tag maxspeed punktu albo relacji odcinka):
# „Za 300 metrów fotoradar. Ograniczenie do pięćdziesięciu kilometrów na godzinę.” (dotąd „Proszę zachować dozwoloną prędkość.”), krótko: „Fotoradar, limit 50”.
# Bez danych o ograniczeniu – jak dotąd.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function camRebuild(){""","""function camLim(c){   // Wersja 294: ograniczenie przy fotoradarze – tag maxspeed punktu albo relacji odcinkowego pomiaru (km/h albo null)
  let v=null;try{v=c&&c.ms?parseMax(c.ms):null}catch(e){}
  if(v==null&&c&&c.avg)for(const r of oppRels.values()){if(r.ms&&r.from.some(f=>dist(f.lat,f.lon,c.lat,c.lon)<60)){v=r.ms;break}}
  return v>=5&&v<=140?Math.round(v):null;
}
function camSay(avg,dm,lim){   // pełna i krótka zapowiedź (wersja 294)
  if(avg)return lim?['Za '+dm+' metrów odcinkowy pomiar prędkości. Ograniczenie do '+lim+' kilometrów na godzinę na całym odcinku.','Odcinkowy pomiar, limit '+lim]
    :['Za '+dm+' metrów odcinkowy pomiar prędkości. Proszę zachować dozwoloną prędkość na całym odcinku.','Odcinkowy pomiar'];
  return lim?['Za '+dm+' metrów fotoradar. Ograniczenie do '+lim+' kilometrów na godzinę.','Fotoradar, limit '+lim]:['Za '+dm+' metrów fotoradar. Proszę zachować dozwoloną prędkość.','Fotoradar'];
}
function camRebuild(){""")
rep("""    if(c.avg)say('cam'+c.id,'Za '+dm+' metrów odcinkowy pomiar prędkości. Proszę zachować dozwoloną prędkość na całym odcinku.',[150,80,150],'Odcinkowy pomiar');
    else say('cam'+c.id,'Za '+dm+' metrów fotoradar. Proszę zachować dozwoloną prędkość.',[150,80,150],'Fotoradar');""",
    """    {const q=camSay(c.avg,dm,camLim(c));say('cam'+c.id,q[0],[150,80,150],q[1])}   // Wersja 294: z ograniczeniem, gdy jest w danych""")
rep("""      else if(K==='camera'){if(best.sg.avg)speak(vbose==='short'?'Odcinkowy pomiar':'Za '+dd+' metrów odcinkowy pomiar prędkości. Proszę zachować dozwoloną prędkość na całym odcinku.');else if(!playClip('camera',volRoad))speak(vbose==='short'?'Fotoradar':'Za '+dd+' metrów fotoradar. Proszę zachować dozwoloną prędkość.')}""",
    """      else if(K==='camera'){const q=camSay(best.sg.avg,dd,camLim(best.sg));if(best.sg.avg)speak(vbose==='short'?q[1]:q[0]);else if(!playClip('camera',volRoad))speak(vbose==='short'?q[1]:q[0])}   // Wersja 294""")
rep("camera:(best.sg.avg?'odcinkowy pomiar prędkości':'fotoradar')+(best.sg.ms?' · limit '+best.sg.ms:''),","camera:(best.sg.avg?'odcinkowy pomiar prędkości':'fotoradar')+(camLim(best.sg)?' · limit '+camLim(best.sg):''),")   # „PL:urban” → 50
rep('<span id="ver">wersja 293<','<span id="ver">wersja 294<')
open(dst,'w').write(s);print('zapisano',dst)
