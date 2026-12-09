# Wersja 233: auta dopracowane graficznie (widok z tyłu – ikona, widok z góry); ten sam rozmiar i kształt, lakier, tablica, światła stopu jak dotąd.
# APP=/tmp/app/v233.html VER="wersja 233" python3 t_v233.py
import asyncio,sys,os,math,time,json
sys.path.insert(0,'/tmp/pwt')
from h import *
from PIL import Image
t=T()
APP=os.environ.get('APP','/tmp/app/v233.html');VER=os.environ.get('VER','wersja 233')
CHK="""()=>{const out={bad:[],ids:{},refs:[],n:0};const dp=new DOMParser();
  for(const k in CARS){for(const kind of ['rear','top']){const s=kind==='rear'?carSvg(k):carTopSvg(k).svg;out.n++;
    if(/NaN|undefined|__ID__/.test(s))out.bad.push(k+' '+kind+': NaN/undefined/__ID__');
    const d=dp.parseFromString(s.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" '),'image/svg+xml');if(d.querySelector('parsererror'))out.bad.push(k+' '+kind+': parse');
    const ids=new Set([...d.querySelectorAll('[id]')].map(e=>e.id));for(const m of s.matchAll(/url\\(#([^)]+)\\)/g))if(!ids.has(m[1]))out.refs.push(k+' '+kind+' '+m[1]);
    out.ids[k+'_'+kind]=[...ids].length}}
  const all=[...document.querySelectorAll('svg [id]')].map(e=>e.id),dup=all.filter((x,i)=>all.indexOf(x)!==i);out.dup=[...new Set(dup)].slice(0,10);out.nid=all.length;
  return out}"""
async def main():
    async with async_playwright() as p:
        la,lo,hd,tg=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        b,pg,logs=await launch(p,lat=la,lon=lo,app=APP)
        await goto(pg,la,lo,hd=hd,speed=0,zoom=1.0,tilt=50,wait=800)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        r=await pg.evaluate(CHK);P('rysunki:',r['n'],'złe',r['bad'][:5],'odwołania',r['refs'][:5],'duplikaty',r['dup'],'id w dokumencie',r['nid'])
        t('wszystkie modele (25 × z tyłu i z góry): poprawny SVG, bez NaN',r['n']==50 and not r['bad'],r['bad'][:5])
        t('każde odwołanie do gradientu ma swój gradient w tym samym rysunku',not r['refs'],r['refs'][:5])
        t('id gradientów niepowtarzalne w całym dokumencie (ikona, wybór auta, osiągnięcia)',not r['dup'] and r['nid']>100,(r['dup'],r['nid']))
        # lakier: kolory wymienione, cieniowanie zostaje
        lk=await pg.evaluate("""()=>{const prev=colOf('sedan');setColOf('sedan','red');const s=carSvg('sedan'),T=carTopSvg('sedan').svg;setColOf('sedan',prev);
          return {red:s.includes('#d62828')&&s.includes('#e04a4a'),blue:s.includes('#2b6cb0')||s.includes('#3d82cc'),grad:(s.match(/url\\(#b/g)||[]).length,tred:T.includes('#d62828'),tblue:T.includes('#2b6cb0')}}""")
        t('lakier: czerwony sedan z tyłu i z góry – bez niebieskiego, z cieniowaniem',lk['red'] and not lk['blue'] and lk['grad']>=2 and lk['tred'] and not lk['tblue'],lk)
        # ikona na ekranie: rozmiar jak dotąd, cieniowanie (górna część nadwozia jaśniejsza od dolnej), miękki cień pod kołami
        await pg.evaluate("()=>{carKind='sedan';showCar()}");await pg.wait_for_timeout(500)
        g=await pg.evaluate("()=>{const r=$('carIcon').getBoundingClientRect();return {x:r.left,y:r.top,w:r.width,h:r.height,top:$('carTopW').style.display}}")
        P('ikona:',g)
        t('ikona auta: 96 × 77 px jak dotąd (bez trasy)',abs(g['w']-96)<.6 and abs(g['h']-77)<.6,g)
        await pg.evaluate("()=>{$('carIcon').style.filter='none'}")   # sam rysunek (bez cienia CSS)
        path='/tmp/shots/v233_icon.png';await pg.screenshot(path=path,clip={'x':g['x'],'y':g['y'],'width':g['w'],'height':g['h']})
        im=Image.open(path).convert('RGB');sx=im.size[0]/100;sy=im.size[1]/80
        L=lambda q:.2126*q[0]+.7152*q[1]+.0722*q[2]
        up=sum(L(im.getpixel((int(50*sx),int(y*sy)))) for y in (32.5,33.5,34.5))/3;lowp=sum(L(im.getpixel((int(50*sx),int(y*sy)))) for y in (47.5,48.5,49.5))/3
        P('nadwozie (środek, pod dachem / nad tablicą):',round(up,1),round(lowp,1))
        t('nadwozie cieniowane: u góry jaśniejsze niż u dołu (o ≥ 10; dotąd jednolite)',up-lowp>=10,(up,lowp))
        await pg.evaluate("()=>{$('carIcon').style.filter=''}")
        # tablica w prostokącie tablicy nowego rysunku (także modele z genCar – dotąd tablica stała obok)
        pl=await pg.evaluate("""async()=>{const res={};for(const k of ['sedan','hatch','van','sport']){carKind=k;showCar();plate='DW 1234';plateEl();fitPlate();await new Promise(r=>setTimeout(r,60));
            const e=$('carPlate'),q=$('carIcon').querySelector('rect[fill="#eee"]');if(!e||!q){res[k]=null;continue}const a=e.getBoundingClientRect(),c=q.getBoundingClientRect();
            res[k]=[Math.round((a.left+a.width/2-(c.left+c.width/2))*10)/10,Math.round((a.top+a.height/2-(c.top+c.height/2))*10)/10]}carKind='sedan';showCar();return res}""")
        P('tablica – przesunięcie środka względem prostokąta:',pl)
        t('tablica rejestracyjna w prostokącie tablicy (±1 px) – sedan, miejski, van, sportowy',all(v and abs(v[0])<=1 and abs(v[1])<=1 for v in pl.values()),pl)
        # światła stopu: lampy i trzecie światło
        bk=await pg.evaluate("""async()=>{$('carIcon').classList.add('brk');await new Promise(r=>setTimeout(r,450));const L=[...$('carIcon').querySelectorAll('.tl')].map(e=>getComputedStyle(e).fill);$('carIcon').classList.remove('brk');return L}""")
        t('hamowanie: świecą obie lampy i trzecie światło stopu',len(bk)==3 and all(x=='rgb(255, 48, 48)' for x in bk),bk)
        # widok z góry: wymiary rysunku jak dotąd (te same CTOP), lampy stopu, obrys
        tp=await pg.evaluate("""()=>{const o={};for(const k in CARS){const D=carTopSvg(k),c=CTOP[k]||CTOP.sedan;o[k]=[D.Wu===Math.round(c.W*20),D.Lu===Math.round(c.L*20),D.m===Math.max(3,Math.round(Math.round(c.W*20)*.12)),(D.svg.match(/class="tl"/g)||[]).length]}return o}""")
        badt={k:v for k,v in tp.items() if not (v[0] and v[1] and v[2]) or (k not in ('arrow',) and v[3]<1)}
        t('z góry: wymiary rysunku jak dotąd (25 modeli), światła stopu w każdym aucie',not badt,badt)
        # auto z góry na ekranie (widok 2D) – położenie i rozmiar jak dotąd
        await cam(pg,1.0,0);await pg.wait_for_timeout(1200)
        q=await pg.evaluate("()=>{const r=$('carTop').getBoundingClientRect(),c=proj(carGeo.lat,carGeo.lon);return {w:r.width,h:r.height,cx:r.left+r.width/2,cy:r.top+r.height/2,px:c.x,py:c.y,on:$('carTopW').style.display}}")
        P('z góry:',q)
        t('auto z góry w widoku 2D: środek w miejscu auta (±1,5 px)',q['on']=='block' and abs(q['cx']-q['px'])<=1.5 and abs(q['cy']-q['py'])<=1.5,q)
        await pg.screenshot(path='/tmp/shots/v233_top2d.png')
        t('brak błędów strony',not [l for l in logs if 'pageerror' in l or 'console' in l],logs[:5])
        await b.close()
    t.end()
if __name__=='__main__':asyncio.run(main())
