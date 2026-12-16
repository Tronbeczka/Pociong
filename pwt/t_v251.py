# Wersja 251: ikony manewrów – rondo z drogą do zjazdu i numerem, rozwidlenie, zjazd/wjazd, włączanie się, ostry skręt
import asyncio,sys,os,math,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v251.html');VER=os.environ.get('VER','wersja 251')
OUT='/tmp/shots/v251';os.makedirs(OUT,exist_ok=True)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        r=await pg.evaluate("""()=>{const ic=s=>navStep(s,true).ic;return {
          rb1:ic({type:'roundabout',mod:'right',exit:1}),rb2:ic({type:'roundabout',mod:'straight',exit:2}),rb3:ic({type:'rotary',mod:'left',exit:3}),
          rbN:ic({type:'roundabout',mod:'',exit:3}),rbT:ic({type:'roundabout turn',mod:'slight left'}),
          fL:ic({type:'fork',mod:'slight left'}),fR:ic({type:'fork',mod:'slight right'}),oR:ic({type:'off ramp',mod:'slight right'}),nL:ic({type:'on ramp',mod:'left'}),
          mL:ic({type:'merge',mod:'slight left'}),mR:ic({type:'merge',mod:'slight right'}),mS:ic({type:'merge',mod:''}),
          shR:ic({type:'turn',mod:'sharp right'}),shL:ic({type:'end of road',mod:'sharp left'}),tR:ic({type:'turn',mod:'right'}),sR:ic({type:'turn',mod:'slight right'}),
          ex:ic({type:'exit roundabout',mod:'right'}),tt1:ic({type:'roundabout',mod:'right',exit:2,ang:62.4}),tt2:ic({type:'roundabout',mod:'uturn',exit:4,ang:180}),tt3:ic({type:'roundabout',mod:'left',exit:3,ang:-118}),tt4:ic({type:'roundabout',mod:'right',exit:1,ang:-80}),txt:navStep({type:'roundabout',mod:'left',exit:3,name:'Legnicka',ref:'94'},true).txt}}""")
        t('rondo: kąt zjazdu z kierunku manewru i numer zjazdu',r['rb1']=='rb|90|1' and r['rb2']=='rb|0|2' and r['rb3']=='rb|-90|3',r)
        t('rondo bez kierunku: kąt z numeru zjazdu; małe rondo – bez numeru',r['rbN']=='rb|-90|3' and r['rbT']=='rb|-45|',r)
        t('rozwidlenie, zjazd, wjazd, włączanie się – własne ikony',[r[k] for k in ('fL','fR','oR','nL','mL','mR','mS')]==['forkL','forkR','rampR','rampL','mergeL','mergeR','straight'],r)
        t('ostry skręt – własna ikona; zwykły i lekki bez zmian; zjazd z ronda – prosto',[r[k] for k in ('shR','shL','tR','sR','ex')]==['shright','shleft','right','sright','straight'],r)
        t('rondo z kątem z TomTom: dokładny kierunek zjazdu; 180° – zawracanie; kąt niezgodny z kierunkiem – z kierunku manewru',[r['tt1'],r['tt2'],r['tt3'],r['tt4']]==['rb|62|2','rb|-150|4','rb|-118|3','rb|90|1'],r)
        t('tekst wskazówki bez zmian (z tablicą numeru drogi)',r['txt']=='Na rondzie zjedź 3. zjazdem · DK94 Legnicka',r['txt'])
        g=await pg.evaluate("""()=>{
          const K=['straight','right','left','sright','sleft','shright','shleft','uturn','forkL','forkR','rampR','rampL','mergeL','mergeR','arrive','round'];
          for(const t of [135,90,45,0,-45,-90,-135,-150])K.push('rb|'+t+'|'+3);
          const out={};
          for(const k of K){const s=document.createElementNS('http://www.w3.org/2000/svg','svg');s.setAttribute('viewBox','0 0 40 40');s.style.cssText='position:fixed;left:0;top:0;width:40px;height:40px';
            s.innerHTML=navIcon(k);document.body.appendChild(s);const bb=s.getBBox();out[k]=[+bb.x.toFixed(1),+bb.y.toFixed(1),+(bb.x+bb.width).toFixed(1),+(bb.y+bb.height).toFixed(1),s.querySelectorAll('path,circle,text').length];s.remove()}
          return out}""")
        bad={k:v for k,v in g.items() if v[4]==0 or v[0]<-0.5 or v[1]<-0.5 or v[2]>40.5 or v[3]>40.5}
        t('wszystkie ikony rysują się i mieszczą w polu 40×40',not bad,bad)
        a=await pg.evaluate("()=>[navIcon('rb|90|1'),navIcon('rb|-90|3'),navIcon('rb|0|')]")
        t('rondo w prawo: krótszy łuk przeciwnie do wskazówek zegara; w lewo – dłuższy łuk; numer w środku',' 0 0 0 ' in a[0] and ' 0 1 0 ' in a[1] and '>1</text>' in a[0] and '>3</text>' in a[1] and '<text' not in a[2],a)
        # na trasie: rondo przy Świdnickiej i wjazd na A4
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1200)
        await plan(pg,51.0300,16.7700)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        st=await pg.evaluate("()=>route.steps.map(s=>({type:s.type,mod:s.mod,exit:s.exit,name:s.name,off:s.off}))")
        co,_=osrm_route((51.1079,17.0385),(51.0300,16.7700));cum,at=poly(co)
        k=next((i for i,s in enumerate(st) if s['type']=='roundabout'),None)
        t('trasa ma rondo',k is not None,st)
        if k is not None:
            la,lo,hh=at(max(5,st[k]['off']-90))
            await goto(pg,la,lo,hd=hh,speed=9,zoom=1,tilt=50,wait=900)
            await fix(pg,la,lo,hh,9);await pg.wait_for_timeout(600)
            q=await pg.evaluate("()=>({n:nav&&nav.i,ic:$('bicon').innerHTML,txt:(document.querySelector('#bicon text')||{}).textContent})")
            ex=st[k]['exit'] or 1
            t(f'baner: ikona ronda z numerem zjazdu ({ex})',q['n']==k and q['txt']==str(ex) and '<circle' in q['ic'],q)
            await pg.screenshot(path=f'{OUT}/t_rondo.png')
        k2=next((i for i,s in enumerate(st) if s['type']=='on ramp'),None)
        if k2 is not None:
            la,lo,hh=at(st[k2]['off']-150)
            await goto(pg,la,lo,hd=hh,speed=14,zoom=1,tilt=50,wait=900)
            await fix(pg,la,lo,hh,14);await pg.wait_for_timeout(600)
            q=await pg.evaluate("()=>{const ic=navStep(route.steps[nav.i],true).ic,s=document.createElementNS('http://www.w3.org/2000/svg','svg');s.innerHTML=navIcon(ic);return {n:nav&&nav.i,same:$('bicon').innerHTML===s.innerHTML,ic}}")
            t('baner: ikona wjazdu na drogę szybkiego ruchu',q['n']==k2 and q['ic'] in ('rampR','rampL') and q['same'],q)
            await pg.screenshot(path=f'{OUT}/t_ramp.png')
        await b.close()
    t.end()
asyncio.run(main())
