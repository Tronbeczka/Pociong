# Wersja 244: po obróceniu telefonu (pionowo → poziomo → pionowo) strona nie zostaje pomniejszona; mapa, nakładka i przyciski na całym ekranie.
# APP=/tmp/app/v244.html VER="wersja 244" python3 t_v244.py
import asyncio,sys,os,math,json
sys.path.insert(0,'/tmp/pwt')
from h import *
t=T()
APP=os.environ.get('APP','/tmp/app/v244.html');VER=os.environ.get('VER','wersja 244')
INF="""()=>{const vv=window.visualViewport,de=document.documentElement;
  const over=[];for(const e of document.querySelectorAll('body *')){const cs=getComputedStyle(e);if(cs.display==='none'||cs.visibility==='hidden')continue;const r=e.getBoundingClientRect();if(!r.width&&!r.height)continue;
    if(e.closest('#view')||e.id==='__ov')continue;
    if(r.right>de.clientWidth+2||r.bottom>de.clientHeight+2||r.left<-2||r.top<-2)over.push((e.id?'#'+e.id:e.tagName.toLowerCase())+' '+[r.left,r.top,r.right,r.bottom].map(Math.round).join(','))}
  const rr=id=>{const r=$(id).getBoundingClientRect();return [Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)]};
  return {scale:vv?Math.round(vv.scale*1000)/1000:null,client:[de.clientWidth,de.clientHeight],scroll:[de.scrollWidth,de.scrollHeight],vp:[vpW(),vpH()],
    view:rr('view'),mk:rr('mk'),mkpx:[mk.width,mk.height],bar:rr('bar'),speed:rr('speed'),persp:PERSP,over}}"""
# punkt mapy w #rot – położenie wg przeglądarki wobec proj() (nakładka i mapa w tym samym miejscu)
PJCHK="""()=>{const c=vf.cam,out=[],b=rad(-rotV());
  for(const [f,l] of [[60,10],[150,-30],[300,40]]){   // przed autem (w stronę góry ekranu) i trochę w bok, w metrach
    const de=f*Math.sin(b)+l*Math.cos(b),dn=f*Math.cos(b)-l*Math.sin(b);
    const la=c.lat+dn/111195,lo=c.lon+de/vf.kx,u=vf.s*de,v=-vf.s*dn,S=$('rot').clientWidth,d=document.createElement('div');
    d.style.cssText='position:absolute;width:2px;height:2px;margin:-1px 0 0 -1px;left:'+(S/2+u)+'px;top:'+(S/2+v)+'px';$('rot').appendChild(d);
    const r=d.getBoundingClientRect(),q=proj(la,lo);d.remove();out.push(q?Math.hypot(r.left+r.width/2-q.x,r.top+r.height/2-q.y):999)}
  return Math.round(Math.max(...out)*10)/10}"""
def full(r,W,H):
    return r['scale']==1 and r['client']==[W,H] and r['scroll']==[W,H] and r['vp']==[W,H] and r['view'][2:]==[W,H] and r['mk']==[0,0,W,H]
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=411,h=772,dpr=2.625,lat=51.1079,lon=17.0385,night=True,app=APP)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        meta=await pg.evaluate("document.querySelector('meta[name=viewport]').content")
        t('viewport: minimum-scale=1 (strony nie da się pomniejszyć)','minimum-scale=1' in meta,meta)
        await goto(pg,51.1079,17.0385,hd=90,speed=8,zoom=1,tilt=50,wait=1500)
        await plan(pg,51.0905,17.0680);await pg.wait_for_timeout(3000)
        cdp=await pg.context.new_cdp_session(pg)
        async def orient(w,h,land):
            await cdp.send('Emulation.setDeviceMetricsOverride',{'width':w,'height':h,'deviceScaleFactor':2.625,'mobile':True,'screenOrientation':{'type':'landscapePrimary' if land else 'portraitPrimary','angle':90 if land else 0}})
            await pg.set_viewport_size({'width':w,'height':h})
        r=await pg.evaluate(INF);P('pionowo',json.dumps(r))
        t('pionowo na starcie: skala 1, mapa i nakładka na cały ekran',full(r,411,772),r)
        bad=[]
        for i in range(3):   # trzy obroty tam i z powrotem
            await orient(866,355,True);await pg.wait_for_timeout(1800)
            a=await pg.evaluate(INF)
            await orient(411,772,False);await pg.wait_for_timeout(1800)
            r=await pg.evaluate(INF);P('obrót',i+1,'poziomo',json.dumps(a)[:300],'| pionowo',json.dumps(r)[:400])
            if not(full(a,866,355) and full(r,411,772) and not r['over'] and not a['over']):bad.append((a,r))
        t('3× pionowo → poziomo → pionowo: skala strony 1, strona nie szersza od ekranu, mapa, nakładka (budynki, trasa) i przyciski na całym ekranie (dotąd skala 0,475: przyciski w lewej górnej ćwiartce, nakładka 866×1627)',not bad,bad[:1])
        t('po obrotach: prędkość i pasek dolny na ekranie (dotąd prędkość nad górną krawędzią)',r['speed'][1]>300 and r['speed'][1]+r['speed'][3]<=772 and r['bar'][1]+r['bar'][3]<=773 and r['bar'][1]>600,(r['speed'],r['bar']))
        d=await pg.evaluate(PJCHK)
        t('po obrotach: nakładka zgodna z mapą (rzut punktu mapy = położenie w przeglądarce, < 1,5 px)',d<1.5,d)
        await pg.screenshot(path='/tmp/shots/rot244/t244_po.png')
        # coś wystaje poza ekran (np. przesunięty przycisk) – strona i tak nie robi się szersza, obrót bez pomniejszenia
        await pg.evaluate("()=>{const d=document.createElement('div');d.id='__ov';d.style.cssText='position:absolute;left:300px;top:100px;width:900px;height:1400px;background:rgba(255,0,0,.01);pointer-events:none';document.body.appendChild(d)}")
        await pg.wait_for_timeout(300)
        r=await pg.evaluate(INF)
        t('element wystający poza ekran: strona nie poszerza się (body przycina)',r['scroll']==[411,772],r['scroll'])
        await orient(866,355,True);await pg.wait_for_timeout(1500);await orient(411,772,False);await pg.wait_for_timeout(1500)
        r=await pg.evaluate(INF)
        t('…i po obrocie z takim elementem – skala 1, wszystko na cały ekran',full(r,411,772),r)
        await pg.evaluate("()=>{$('__ov').remove()}")
        # strona powiększona (np. szczypnięcie na przycisku): wymiary z układu strony, nie z widocznego wycinka – nakładka nadal zgodna z mapą
        await cdp.send('Emulation.setPageScaleFactor',{'pageScaleFactor':2})
        await pg.wait_for_timeout(1500)
        r=await pg.evaluate(INF);d=await pg.evaluate(PJCHK)
        P('powiększona',json.dumps(r)[:300],d)
        t('strona powiększona ×2: rozmiar nakładki i rzut mapy z układu strony (411×772), nakładka zgodna z mapą',r['scale']==2 and r['vp']==[411,772] and r['mk'][2:]==[411,772] and d<1.5,(r['scale'],r['vp'],r['mk'],d))
        await cdp.send('Emulation.setPageScaleFactor',{'pageScaleFactor':1})
        await pg.wait_for_timeout(800)
        r=await pg.evaluate(INF)
        t('z powrotem ×1: wszystko na cały ekran',full(r,411,772),r)
        # diagnostyka pokazuje powiększenie strony, gdy inne niż 1
        await cdp.send('Emulation.setPageScaleFactor',{'pageScaleFactor':1.5});await pg.wait_for_timeout(500)
        dg=await pg.evaluate("()=>{try{return 'Ekran: '+vpW()+'×'+vpH()+' px'+(window.visualViewport&&Math.abs(visualViewport.scale-1)>.01?' (strona powiększona ×'+visualViewport.scale.toFixed(2)+')':'')}catch(e){return String(e)}}")
        await cdp.send('Emulation.setPageScaleFactor',{'pageScaleFactor':1})
        t('w danych diagnostycznych rozmiar układu i powiększenie strony',dg=='Ekran: 411×772 px (strona powiększona ×1.50)',dg)
        t('bez błędów',(await pg.evaluate("errLog.length"))==0 and not logs,(await pg.evaluate("errLog.map(e=>[e.s,e.m])"),logs[:3]))
        await b.close()
        # iPhone-owy ekran 375×812 z obrotem (dpr 3) – to samo
        b,pg,logs=await launch(p,w=375,h=812,dpr=3,lat=51.1079,lon=17.0385,app=APP,ls={'ortoOn':'false'})
        await goto(pg,51.1079,17.0385,hd=90,speed=0,zoom=1,tilt=64,wait=1200)
        cdp=await pg.context.new_cdp_session(pg)
        await cdp.send('Emulation.setDeviceMetricsOverride',{'width':812,'height':375,'deviceScaleFactor':3,'mobile':True,'screenOrientation':{'type':'landscapePrimary','angle':90}});await pg.set_viewport_size({'width':812,'height':375});await pg.wait_for_timeout(1500)
        await cdp.send('Emulation.setDeviceMetricsOverride',{'width':375,'height':812,'deviceScaleFactor':3,'mobile':True,'screenOrientation':{'type':'portraitPrimary','angle':0}});await pg.set_viewport_size({'width':375,'height':812});await pg.wait_for_timeout(1500)
        r=await pg.evaluate(INF);sk=await pg.evaluate("()=>window.__sky().hz")
        t('375×812, 3D+: po obrocie skala 1, wszystko na cały ekran, perspektywa 900 px, bez nieba u góry',full(r,375,812) and r['persp']==900 and sk==-1,(r,sk))
        t('bez błędów (375×812)',(await pg.evaluate("errLog.length"))==0 and not logs,(await pg.evaluate("errLog.map(e=>[e.s,e.m])"),logs[:3]))
        await b.close()
    t.end()
if __name__=="__main__":asyncio.run(main())
