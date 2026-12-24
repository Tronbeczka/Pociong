# przycięty tekst: elementy z tekstem, w których treść nie mieści się w poziomie (scrollWidth > clientWidth) i jest ucinana bez „…”,
# albo wystają poza ekran – w wielu stanach interfejsu, 320 i 360 px, dzień. Użycie: python3 x470ovf.py APP
import asyncio,sys,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1]
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))],a=at(.7),b=at(.2),c=at(.45);
  return {elements:[{type:'node',id:9101,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'no','crossing:light':'no'}},
    {type:'node',id:9102,lat:b[0],lon:b[1],tags:{railway:'level_crossing','crossing:barrier':'full',tracks:'2'}},
    {type:'node',id:9103,lat:c[0],lon:c[1],tags:{railway:'level_crossing','crossing:light':'yes'}}],full:true}};
  gtfs=[];xDepartures=c=>{const R=route;if(!R||!R.pts)return [];const m=projRoute(R,c.lat,c.lon,0,R.pts.length-2),eta=nowT()+Math.max(0,routeT(R,m.along)-routeT(R,R.along||0));
    return (c.id===9103?[25,205,325]:[700]).map((o,i)=>({t:eta+o,late:0,name:'IC 610'+i+' → Kraków Główny',live:true,along:null,sp:null}))}}"""
SCAN="""(st)=>{const W=innerWidth,out=[];
  for(const e of document.querySelectorAll('body *')){
    if(!e.offsetParent&&getComputedStyle(e).position!=='fixed')continue;
    const r=e.getBoundingClientRect();if(!r.width||!r.height||r.bottom<0||r.top>innerHeight)continue;
    const own=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());if(!own)continue;
    const cs=getComputedStyle(e);if(cs.visibility==='hidden'||+cs.opacity===0)continue;
    const id=(e.id?'#'+e.id:e.tagName.toLowerCase()+(e.className&&typeof e.className==='string'?'.'+e.className.trim().split(/\\s+/).join('.'):''));
    if(e.scrollWidth>e.clientWidth+1&&/(hidden|clip)/.test(cs.overflowX)&&cs.textOverflow!=='ellipsis')out.push(st+' | ucięty: '+id+' | '+e.textContent.trim().slice(0,50));
    let sc=false;for(let q=e.parentElement;q&&q!==document.body;q=q.parentElement){const o=getComputedStyle(q).overflowX;if(o==='auto'||o==='scroll'){sc=true;break}}   // w przewijanym pasku (np. modele aut) – w porządku
    if(!sc&&(r.right>W+1||r.left<-1))out.push(st+' | poza ekranem: '+id+' | '+Math.round(r.left)+'..'+Math.round(r.right)+' | '+e.textContent.trim().slice(0,40))}
  return out}"""
async def main():
    async with async_playwright() as p:
        allr=[]
        for w in (320,360):
            b,pg,logs=await launch(p,w=w,h=720,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1','hintSL':'1','hist':json.dumps([{'t':1766400000000,'to':'Kąty Wrocławskie, Rynek 1','km':25.9,'min':23,'est':21,'x':3,'xw':240,'lat':51.03,'lon':16.77}]),
              'xwait':json.dumps({'9101':{'n':3,'s':300,'lat':51.1101,'lon':17.0402}})})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=2.4,tilt=50,wait=900)
            await pg.evaluate(STUB)
            async def st(name,js,wait=500):
                try:await asyncio.wait_for(pg.evaluate(js),15)
                except Exception as e:print('!',name,str(e)[:100])
                await pg.wait_for_timeout(wait);allr.extend(await pg.evaluate(SCAN,f'{w}:{name}'))
            await st('mapa',"()=>{}")
            await st('szukaj',"()=>{$('srchfab').click()}",900);await pg.evaluate("()=>{$('srchX').click()}")
            await st('zgłoszenia',"()=>{$('repfab').click()}",600);await pg.evaluate("()=>{$('repCancel').click()}")
            await st('ustawienia',"()=>{openSettings()}",600)
            for c in ['look','snd','car','drive','data','about']:
                await st('ust:'+c,f"()=>{{setCat('{c}')}}",400)
                await st('ust:'+c+' dół',f"()=>{{const s=document.querySelector('#settings .sc[data-g=\"{c}\"]');if(s)s.scrollIntoView({{block:'end'}})}}",300)
            await pg.evaluate("()=>{closeSettings()}")
            await st('historia',"()=>{$('hist').click()}",500);await pg.evaluate("()=>{$('histbox').style.display='none'}")
            await st('statystyki',"()=>{openSettings();setCat('data');$('xstat').click()}",500);await pg.evaluate("()=>{$('histbox').style.display='none'}")
            await st('pomoc głosowa',"()=>{voiceHelp()}",600);await pg.evaluate("()=>{$('dlgOk').click()}")
            await st('planer',"()=>{showPlanner()}",500)
            await st('planer z trasą',"()=>{showSug([{title:'Kąty Wrocławskie',sub:'Rynek',label:'Kąty Wrocławskie, Rynek',lat:51.03,lon:16.77}],'to');$('sug').firstChild.click()}",7000)
            await st('lista przejazdów',"()=>{$('rxDet').open=true;$('rxDet').scrollIntoView({block:'center'})}",500)
            await st('więcej opcji',"()=>{const m=$('more');m.open=true;m.scrollIntoView({block:'center'})}",500)
            await st('tablica z listy',"()=>{$('rxList').querySelectorAll('.rxr')[1].click()}",700);await pg.evaluate("()=>{const x=$('xBoardX');if(x)x.click()}")
            await st('trasa na mapie',"()=>{if(getComputedStyle($('pkMap')).display!=='none')$('pkMap').click()}",1800);await pg.evaluate("()=>{if(window.planMap)$('pkMapBack').click()}")
            await fix(pg,51.1079,17.0385,30,0);await pg.evaluate("()=>{try{voiceGo.stop()}catch(e){}$('go').click()}")
            for _ in range(4):await pg.wait_for_timeout(600);await fix(pg,51.1079,17.0385,30,0)
            await st('jazda',"()=>{}",1000)
            await st('przed nami',"()=>{stepListOpen()}",600);await pg.evaluate("()=>{stepListClose()}")
            await st('tablica w jeździe',"()=>{const c=xAll.get(9103);if(c)showBoard(c,xCtx(c))}",600);await pg.evaluate("()=>{const x=$('xBoardX');if(x)x.click()}")
            await st('awaria',"()=>{const c=xAll.get(9103);if(c){showBoard(c);$('xFail').click()}}",500);await pg.evaluate("()=>{const x=$('xBoardX');if(x)x.click()}")
            await st('gdzie jestem',"()=>{showWhere()}",800);await pg.evaluate("()=>{const x=$('xBoardX');if(x)x.click()}")
            await st('HUD',"()=>{$('hudBtn').click()}",900);await pg.evaluate("()=>{$('hudX').click()}")
            print(w,'błędy strony:',[l for l in logs if 'pageerror' in l][:2],flush=True)
            await b.close()
        print('\n'.join(sorted(set(allr))) or '(brak)')
asyncio.run(main())
