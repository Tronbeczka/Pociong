# Wersja 686: karty tras – „E-winieta” przy trasie z płatną drogą z e-winietą (w opisie oznaczenia dróg), „Opłaty” tylko za inne odcinki płatne:
# trasa z samą D1 – tylko „E-winieta”; z samą A4 – tylko „Opłaty”; z A4 i D1 – oba; bez dróg płatnych – żadnego
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v686.html');VER=os.environ.get('VER','wersja 686')
OUT='/tmp/shots/v686';os.makedirs(OUT,exist_ok=True)
def L(R):return sum(math.hypot((R[i][0]-R[i-1][0])*111195,(R[i][1]-R[i-1][1])*111195*math.cos(math.radians(R[i][0]))) for i in range(1,len(R)))
A=(50.44,16.24);B=(50.40,16.15)
def route(steps,bend,v):
    M=((A[0]+B[0])/2+bend,(A[1]+B[1])/2+bend)
    R=[(A[0]+(M[0]-A[0])*k/10,A[1]+(M[1]-A[1])*k/10) for k in range(11)]+[(M[0]+(B[0]-M[0])*k/10,M[1]+(B[1]-M[1])*k/10) for k in range(1,11)]
    co=[[y,x] for x,y in R];d=L(R);n=len(steps)
    st=[{'maneuver':{'type':'depart','location':co[0]},'name':'Start','ref':'','distance':0,'duration':0,'intersections':[{'location':co[0],'classes':[]}]}]
    for i,(ref,toll) in enumerate(steps):
        p=co[min(19,1+i*(18//max(1,n)))]
        st.append({'maneuver':{'type':'continue','modifier':'straight','location':p},'name':'','ref':ref,'distance':d/n,'duration':d/n/v,
                   'intersections':[{'location':p,'classes':(['toll','motorway'] if toll else [])}]*2})
    st.append({'maneuver':{'type':'arrive','location':co[-1]},'name':'','ref':'','distance':0,'duration':0,'intersections':[{'location':co[-1],'classes':[]}]})
    return {'geometry':{'type':'LineString','coordinates':co},'distance':d,'duration':d/v,'legs':[{'steps':st}]}
RT=[route([('',False),('D1',True)],0.0,25),route([('A4',True),('',False)],0.01,22),route([('A4',True),('D1;E 50',True)],-0.01,20)]
async def osrm(rt,req):
    await rt.fulfill(status=200,content_type='application/json',body=json.dumps({'code':'Ok','routes':RT}))
CARDS="()=>[...document.querySelectorAll('#altlist .alt')].map(c=>[...c.querySelectorAll('.tg')].filter(g=>/Opłaty|E-winieta/.test(g.textContent)).map(g=>[g.textContent,g.title]))"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',osrm)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=200,speed=0,zoom=1,tilt=50,wait=400)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate("(x)=>{showSug([{title:'Cel',sub:'',label:'Cel testowy',lat:x[0],lon:x[1]}],'to');$('sug').firstChild.click()}",list(B))
        for _ in range(80):
            if await pg.evaluate("()=>document.querySelectorAll('#altlist .alt').length===3"):break
            await pg.wait_for_timeout(250)
        await pg.wait_for_timeout(500)
        c=await pg.evaluate(CARDS)
        k1=c[0] if c else None
        t('trasa z samą D1 – tylko „E-winieta” (opis: „Płatne drogi z e-winietą: D1”)',bool(c) and len(c)==3 and k1==[['E-winieta','Płatne drogi z e-winietą: D1']],c)
        if not (c and len(c)==3 and k1 and k1[0][0]=='E-winieta'):
            await b.close();t.end();return
        t('trasa z samą A4 – tylko „Opłaty”',len(c[1])==1 and c[1][0][0]=='Opłaty' and c[1][0][1].startswith('Odcinki płatne: ok. '),c[1])
        t('trasa z A4 i D1 – „Opłaty” (za A4) i „E-winieta”',[x[0] for x in c[2]]==['Opłaty','E-winieta'] and c[2][1][1]=='Płatne drogi z e-winietą: D1',c[2])
        await pg.screenshot(path=f'{OUT}/cards_{VER.split()[-1]}.png')
        k=await pg.evaluate("""()=>[...document.querySelectorAll('#altlist .tg.toll')].map(g=>{let e=g,bg='rgba(0, 0, 0, 0)';while(e&&/rgba\\(.*, 0\\)$|transparent/.test(bg=getComputedStyle(e).backgroundColor))e=e.parentElement;
          const c=getComputedStyle(g).color,P=s=>s.match(/[\\d.]+/g).map(Number),Lm=v=>{v=v/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},Y=a=>.2126*Lm(a[0])+.7152*Lm(a[1])+.0722*Lm(a[2]);
          const a=Y(P(c)),b=Y(P(bg));return Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100})""")
        t('znaczki czytelne (kontrast ≥ 4,5)',k and all(x>=4.5 for x in k),k)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
