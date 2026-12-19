# Wersja 239: iPhone w poziomie – przyciski i napisy poza wcięciem ekranu, zaokrąglonymi rogami i paskiem „home”.
# Marginesy iPhone’a symulowane przez CDP (Emulation.setSafeAreaInsetsOverride): poziomo 59/59/21 px (iPhone 14 Pro), pionowo 59/34 px.
# APP=/tmp/app/v239.html VER="wersja 239" python3 t_v239.py   (REF – poprzednia wersja do porównania układu bez marginesów, domyślnie v238)
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
t=T()
APP=os.environ.get('APP','/tmp/app/v239.html');VER=os.environ.get('VER','wersja 239');REF=os.environ.get('REF') or '/tmp/app/v238.html'
A=(51.1079,17.0385);B=(51.1175,16.9900)
MAPUI=['#top','#lfab','#rfab','#setfab','#repfab','#sndfab','#compass','#speed','#lim','#limn','#tcard','#bar','#nextStrip','#jp','#attr','#evToast']
AUDIT="""(a)=>{const ins=a.ins,roots=a.roots,W=innerWidth,H=innerHeight,out=[];
  const vis=e=>{for(let p=e;p&&p!==document.body;p=p.parentElement){const cs=getComputedStyle(p);if(cs.display==='none'||cs.visibility==='hidden'||+cs.opacity<0.05)return false}const r=e.getBoundingClientRect();return r.width>2&&r.height>2};
  const clip=e=>{const r=e.getBoundingClientRect();let x0=r.left,y0=r.top,x1=r.right,y1=r.bottom;
    for(let p=e.parentElement;p&&p!==document.documentElement;p=p.parentElement){const cs=getComputedStyle(p);const q=p.getBoundingClientRect();
      if(cs.overflowX!=='visible'){x0=Math.max(x0,q.left);x1=Math.min(x1,q.right)}if(cs.overflowY!=='visible'){y0=Math.max(y0,q.top);y1=Math.min(y1,q.bottom)}}
    return [Math.max(0,x0),Math.max(0,y0),Math.min(W,x1),Math.min(H,y1)]};
  for(const rs of roots){const R=document.querySelector(rs);if(!R||!vis(R))continue;
    const C=[R,...R.querySelectorAll('button,a,input,select,label,[role=button],h2,h3,b,small,span,svg,#dist,#big,#sub,#bmain,#bsub,#spd,#limv')];
    for(const e of C){if(!vis(e))continue;if(e.closest('svg')&&e.tagName.toLowerCase()!=='svg')continue;
      const c=clip(e);if(c[2]-c[0]<2||c[3]-c[1]<2)continue;
      if(e===R&&(c[2]-c[0]>W*0.9||c[3]-c[1]>H*0.9))continue;   // tło panelu na cały ekran – liczy się jego treść
      if(e.tagName==='SPAN'&&!e.textContent.trim()&&!e.querySelector('svg'))continue;
      const bad=[];if(c[0]<ins.l-0.5)bad.push('L'+Math.round(ins.l-c[0]));if(c[2]>W-ins.r+0.5)bad.push('R'+Math.round(c[2]-(W-ins.r)));
      const scr=(()=>{for(let p=e.parentElement;p&&p!==document.body;p=p.parentElement){const cs=getComputedStyle(p);if((cs.overflowY==='auto'||cs.overflowY==='scroll')&&p.scrollHeight>p.clientHeight+1)return true}return false})();
      if(c[1]<ins.t-0.5)bad.push('T'+Math.round(ins.t-c[1]));if(c[3]>H-ins.b+0.5&&!scr)bad.push('B'+Math.round(c[3]-(H-ins.b)));
      if(!bad.length)continue;
      if((e===R||e.id==='banner')&&(getComputedStyle(e).backgroundColor!=='rgba(0, 0, 0, 0)'||getComputedStyle(e).backgroundImage!=='none')&&e.children.length)continue;   // pasek przy krawędzi z tłem: sprawdzamy jego treść (baner od wersji 281 ma rolę przycisku – nadal pasek z tłem)
      out.push((rs+' '+e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+' „'+(e.textContent||e.getAttribute('aria-label')||'').trim().slice(0,24)+'” '+bad.join(' ')))}}
  return [...new Set(out)]}"""
GEOM="""(sels)=>{const o={};for(const s of sels){const e=document.querySelector(s);if(!e){o[s]=null;continue}const r=e.getBoundingClientRect(),c=getComputedStyle(e);
  o[s]=c.display==='none'?'ukryty':[Math.round(r.left*2)/2,Math.round(r.top*2)/2,Math.round(r.width*2)/2,Math.round(r.height*2)/2].join(',')}return o}"""
GSEL=MAPUI+['#bl','#bt','#strip','#info','#closeNav','#ovBtn','#srchfab','#mic','#zin','#tilt','#setBack','#settings .sBody .setRow','#srchIn','#srchX','#xBoard h3','#repGrid button','#hudMir','#hudX','#histbox button']
async def setins(pg,t_,l,b_,r):
    cdp=await pg.context.new_cdp_session(pg)
    await cdp.send('Emulation.setSafeAreaInsetsOverride',{'insets':{'top':t_,'topMax':t_,'left':l,'leftMax':l,'bottom':b_,'bottomMax':b_,'right':r,'rightMax':r}})
    await pg.wait_for_timeout(250);await pg.evaluate("()=>{try{window.fitUI&&window.fitUI()}catch(e){}}");await pg.wait_for_timeout(250)
STATES=[('jazda',None,MAPUI),
        ('komunikat',"()=>{evToast('Zapisano miejsce parkowania','Znajdziesz je pod lupą',null,9000)}",['#evToast']),
        ('ustawienia',"()=>{$('evToast').style.display='none';openSettings()}",['#settings']),
        ('ustawienia: wygląd',"()=>{setCat('look')}",['#settings']),
        ('osiągnięcia',"()=>{setCat('');$('achOpen').click()}",['#achv']),
        ('plan trasy',"()=>{$('achBack').click();closeSettings();try{showPlanner()}catch(e){$('pick').style.display='flex'}}",['#pick']),
        ('wyszukiwarka',"()=>{$('pick').style.display='none';$('srchfab').click()}",['#srchBox']),
        ('zgłoszenie',"()=>{$('srchBox').style.display='none';$('repfab').click()}",['#repSheet']),
        ('tablica przejazdu',"()=>{$('repSheet').style.display='none';let b=null,bd=1e9;for(const c of xAll.values()){const d=dist(last.lat,last.lon,c.lat,c.lon);if(d<bd){bd=d;b=c}}if(b)showBoard(b)}",['#xBoard']),
        ('historia',"()=>{$('xBoard').style.display='none';$('hist').click()}",['#histbox']),
        ('HUD',"()=>{$('histbox').style.display='none';openSettings();setCat('drive');$('hudBtn').click()}",['#hudCtl'])]
async def run(p,app,w,h,ins,geom_only=False):
    b,pg,logs=await launch(p,w=w,h=h,lat=A[0],lon=A[1],app=app)
    if ins:await setins(pg,*ins)
    await goto(pg,A[0],A[1],hd=270,speed=0,zoom=2.0,tilt=50,wait=1500)
    await plan(pg,B[0],B[1]);await pg.wait_for_timeout(3000)
    await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
    for k in range(4):await fix(pg,A[0],A[1]-0.0002*k,270,9);await pg.wait_for_timeout(450)
    res={}
    for nm,js,roots in STATES:
        if js:await pg.evaluate(js)
        await pg.wait_for_timeout(650)
        g=await pg.evaluate(GEOM,GSEL)
        a=None if geom_only else await pg.evaluate(AUDIT,{'ins':{'t':ins[0],'l':ins[1],'b':ins[2],'r':ins[3]} if ins else {'t':0,'l':0,'b':0,'r':0},'roots':roots})
        res[nm]=(g,a)
    errs=[l for l in logs if l.startswith('pageerror')]
    el=await pg.evaluate("()=>errLog.map(e=>e.m)")
    await b.close()
    return res,errs,el
async def main():
    async with async_playwright() as p:
        # 1) z marginesami iPhone’a: nic ważnego pod wcięciem, w rogu ani na pasku „home”
        for ori,(w,h),ins in (('poziomo',(844,390),(0,59,21,59)),('pionowo',(390,844),(59,0,34,0))):
            res,errs,el=await run(p,APP,w,h,ins)
            if ori=='poziomo':
                b0,pg0,_=await launch(p,app=APP);t(VER,await pg0.evaluate("document.getElementById('ver').textContent")==VER);await b0.close()
            for nm,(g,a) in res.items():
                t(f'{ori}, {nm}: przyciski i napisy poza wcięciem, rogami i paskiem „home”',not a,a[:6])
            t(f'{ori}: brak błędów strony i aplikacji',not errs and not el,(errs[:2],el[:3]))
        # 2) bez marginesów (Android, starsze iPhone’y, iPad): układ taki sam jak w poprzedniej wersji
        if VER=='wersja 239' and os.path.exists(REF):
            for ori,(w,h) in (('poziomo',(844,390)),('pionowo',(390,844)),('iPad poziomo',(1180,820))):
                r1,_,_=await run(p,APP,w,h,None,True);r0,_,_=await run(p,REF,w,h,None,True)
                diff=[]
                def near(a,b):
                    if a==b:return True
                    if not isinstance(a,str) or not isinstance(b,str) or ',' not in a or ',' not in b:return False
                    return all(abs(float(x)-float(y))<=1 for x,y in zip(a.split(','),b.split(',')))
                for nm in r1:
                    for s in GSEL:
                        if s in ('#compass','#jp','#evToast'):continue   # zależne od chwili (animacja kompasu, podgląd skrzyżowania, komunikat o GPS)
                        if w<h*1.5 and False:pass
                        if (w,h)==(844,390) and nm=='zgłoszenie' and s=='#repGrid button':continue   # w poziomie celowo ciaśniej
                        if not near(r1[nm][0].get(s),r0[nm][0].get(s)):diff.append((nm,s,r0[nm][0].get(s),r1[nm][0].get(s)))
                t(f'bez marginesów ({ori}, {w}×{h}): położenie wszystkich elementów jak w poprzedniej wersji',not diff,diff[:6])
        # 3) w poziomie z marginesami: przesunięcie o margines (nie więcej), dolny pasek nad paskiem „home”
        b,pg,logs=await launch(p,w=844,h=390,lat=A[0],lon=A[1],app=APP)
        await setins(pg,0,59,21,59)
        await goto(pg,A[0],A[1],hd=270,speed=0,zoom=2.0,tilt=50,wait=1500)
        await plan(pg,B[0],B[1]);await pg.wait_for_timeout(2500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        g=await pg.evaluate("""()=>{const r=s=>document.querySelector(s).getBoundingClientRect();return {lfab:r('#lfab').left,speed:r('#speed').left,setfab:innerWidth-r('#setfab').right,rfab:innerWidth-r('#rfab').right,bar:innerHeight-r('#bar').bottom,barL:r('#bar').left,ban:r('#banner').left,ic:r('#bicon').left,dist:r('#dist').left}}""")
        P('poziomo z marginesami',g)
        t('poziomo: lewa kolumna i prędkość 59 + 10 px od krawędzi, prawa kolumna i ustawienia 59 + 10 px, dolny pasek 21 + 8 px od dołu',abs(g['lfab']-69)<=1 and abs(g['speed']-69)<=1 and abs(g['setfab']-69)<=1 and abs(g['rfab']-69)<=1 and abs(g['bar']-29)<=1 and abs(g['barL']-69)<=1,g)
        t('poziomo: tło banera od krawędzi ekranu, znak manewru i odległość odsunięte o margines (wersja 245: bez osobnego tła pod strzałką)',g['ban']<=0.5 and g['ic']>=59 and g['dist']>=59,g)
        await pg.evaluate("()=>{$('repfab').click()}");await pg.wait_for_timeout(600)
        z=await pg.evaluate("()=>{const s=$('repSheet');s.scrollTop=1e4;const c=$('repCancel').getBoundingClientRect(),r=s.getBoundingClientRect();return {ov:getComputedStyle(s).overflowY,cb:Math.round(c.bottom),sb:Math.round(r.bottom),H:innerHeight}}")
        P('zgłoszenie poziomo',z)
        t('poziomo: panel „Zgłoś zdarzenie” przewijany – „Anuluj” da się przewinąć na ekran, nad pasek „home”',z['ov'] in ('auto','scroll') and z['cb']<=z['H']-21+1,z)
        await b.close()
    t.end()
asyncio.run(main())
