# Wersja 550: głos – godziny słowami w poleceniach o czasie: „chcę być na ósmą”, „wyjazd o siódmej trzydzieści”, „o wpół do ósmej”, „na
# dwudziestą pierwszą piętnaście”, „czy zdążymy na ósmą” – jak „na 8:00”, „o 7:30” (dotąd „Nie rozumiem”); tylko gdy po godzinie nic
# więcej nie ma (albo „rano”, „wieczorem”, „jutro”) – „dojedziemy do drugiej bramy” zostaje bez zmian
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("    raw=raw.replace(/[.,!?;:…\"„”«»“()\\[\\]]+/g,' ').replace(/\\s+/g,' ').trim();t=raw.toLowerCase();   // Wersja 354: bez znaków przestankowych (ta sama zamiana w obu – pozycje się zgadzają)",
    """    raw=raw.replace(/[.,!?;:…"„”«»“()\\[\\]]+/g,' ').replace(/\\s+/g,' ').trim();t=raw.toLowerCase();   // Wersja 354: bez znaków przestankowych (ta sama zamiana w obu – pozycje się zgadzają)
    /* Wersja 550: godziny słowami → cyfry (przed gałęziami poleceń) */if(/(być|byc|wyjazd|wyjeżdż|wyjezdz|wyjecha|rusz|wyrusz|zdąż|zdaz|zdąrz|dojecha|dojad|dojedz|dotrze|dotrę|dotre|przyjazd|przyjecha|godzin|jutro)/.test(t)){
      const HS=[['dwunast',12],['jedenast',11],['trzynast',13],['czternast',14],['piętnast',15],['pietnast',15],['szesnast',16],['siedemnast',17],['osiemnast',18],['dziewiętnast',19],['dziewietnast',19],['dwudziest',20],['dziesiąt',10],['dziesiat',10],['dziewiąt',9],['dziewiat',9],['pierwsz',1],['drug',2],['trzeci',3],['trzec',3],['czwart',4],['piąt',5],['piat',5],['szóst',6],['szost',6],['siódm',7],['siodm',7],['ósm',8],['osm',8]];
      const hw=x=>{if(!x)return null;const y=x.replace(/(?:iej|ią|ia|ej|ą|a)$/,'');for(const [k,v] of HS)if(y===k)return v;return null};
      const MW={zero:0,'pięć':5,piec:5,'dziesięć':10,dziesiec:10,'piętnaście':15,pietnascie:15,'dwadzieścia':20,dwadziescia:20,'trzydzieści':30,trzydziesci:30,'czterdzieści':40,czterdziesci:40,'pięćdziesiąt':50,piecdziesiat:50};
      const U={jeden:1,dwa:2,trzy:3,cztery:4,'pięć':5,piec:5,'sześć':6,szesc:6,siedem:7,osiem:8,'dziewięć':9,dziewiec:9};
      const w=t.split(' '),rw=raw.split(' '),ok=w.length===rw.length,o=[],oR=[];
      for(let i=0;i<w.length;i++){
        if(ok&&/^(na|o|przed|około|okolo|do)$/.test(w[i])&&i+1<w.length){
          let j=i+1,h=null,mi=0,hf=false;const pre=[];
          if(/^(godzinę|godzine|godz)$/.test(w[j])){pre.push(j);j++}
          if((w[j]==='wpół'||w[j]==='wpol')&&w[j+1]==='do'){const x=hw(w[j+2]);if(x!=null){h=(x+23)%24;mi=30;hf=true;j+=3}}
          else{const x=hw(w[j]);if(x!=null){h=x;j++;if(x===20){const y=hw(w[j]);if(y!=null&&y<=4){h=20+y;j++}}
            if(w[j]!=null&&MW[w[j]]!=null){mi=MW[w[j]];j++;if(mi>=20&&w[j]!=null&&U[w[j]]!=null){mi+=U[w[j]];j++}}else if(w[j]!=null&&/^\\d{2}$/.test(w[j])){mi=+w[j];j++}}}
          if(h!=null&&w[j]==='wieczorem'&&h<12){h+=12;j++}else if(h!=null&&(w[j]==='rano'||w[j]==='wieczorem'))j++;   // „na ósmą wieczorem” – 20:00
          if(h!=null&&h<24&&mi<60&&(j>=w.length||/^(jutro|dzisiaj|dziś|dzis)$/.test(w[j]))){
            const tm=String(h)+(mi||hf?' '+String(mi).padStart(2,'0'):'');o.push(w[i]);oR.push(rw[i]);for(const k of pre){o.push(w[k]);oR.push(rw[k])}o.push(tm);oR.push(tm);i=j-1;continue}
        }
        o.push(w[i]);oR.push(rw[i])}
      if(o.join(' ')!==t){t=o.join(' ');raw=oR.join(' ')}}""")
rep('<span id="ver">wersja 549<','<span id="ver">wersja 550<')
open(dst,'w').write(s);print('zapisano',dst)
