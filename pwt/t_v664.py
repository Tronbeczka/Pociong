# Wersja 664: okna (dlg) większe przy większym rozmiarze interfejsu: „większy” ×1,1, „największy” ×1,2 (małe ekrany i poziomo: ×1,05 / ×1,1);
# okno zawsze w ekranie, przycisk widoczny; okno godzin otwarcia – wiersze w oknie; normalny rozmiar – bez zmian
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
from ohdlg import LAY
APP=os.environ.get('APP','/tmp/app/v664.html');VER=os.environ.get('VER','wersja 664')
M="""()=>{const c=document.querySelector('#dlg .dlgc').getBoundingClientRect(),t=$('dlgT').getBoundingClientRect(),o=$('dlgOk').getBoundingClientRect();
  return {th:t.height,c:[c.left,c.top,c.right,c.bottom],o:[o.left,o.top,o.right,o.bottom],W:innerWidth,H:innerHeight,z:getComputedStyle($('dlg')).zoom}}"""
async def one(p,w,h,ui,t,base):
    b,pg,logs=await launch(p,w=w,h=h,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true','uiSize':ui})
    if ui=='0' and w==390:t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
    await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=500)
    await pg.evaluate("()=>{dlg({title:'Test okna',text:'Krótki tekst do sprawdzenia rozmiaru okna.',no:'Anuluj',ok:'OK'})}");await pg.wait_for_timeout(300)
    m=await pg.evaluate(M)
    c,o=m['c'],m['o']
    inside=c[0]>=-0.5 and c[1]>=-0.5 and c[2]<=m['W']+0.5 and c[3]<=m['H']+0.5 and o[1]>=0 and o[3]<=m['H']+0.5 and o[0]>=0 and o[2]<=m['W']+0.5
    await pg.evaluate("()=>{$('dlgOk').click()}");await pg.wait_for_timeout(150)
    # okno godzin otwarcia
    await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",'2026-12-28T21:00')
    await pg.evaluate("()=>{enterBrowse({title:'Apteka Pod Złotym Lwem',sub:'',label:'Apteka',lat:51.11,lon:17.03,oh:'Mo-Fr 08:00-12:00,13:00-20:00; Sa 09:00-14:00; Su off'})}");await pg.wait_for_timeout(900)
    await pg.evaluate("()=>{ohWeekDlg('Mo-Fr 08:00-12:00,13:00-20:00; Sa 09:00-14:00; Su off',{title:'Apteka Pod Złotym Lwem'})}");await pg.wait_for_timeout(300)
    m2=await pg.evaluate(M);lay=await pg.evaluate(LAY)
    c2=m2['c'];in2=c2[0]>=-0.5 and c2[1]>=-0.5 and c2[2]<=m2['W']+0.5 and c2[3]<=m2['H']+0.5 and m2['o'][3]<=m2['H']+0.5
    await pg.screenshot(path=f'/tmp/shots/v664_{w}x{h}_ui{ui}.png')
    err=[l for l in logs if 'pageerror' in l]
    await b.close()
    return m,inside,in2,lay,err
async def main():
    t=T()
    async with async_playwright() as p:
        B={}   # wysokość tytułu przy normalnym rozmiarze – osobno dla każdego ekranu (poziomo tytuł jest z założenia mniejszy)
        for w,h,ui,exp in ((390,844,'0',1.0),(390,844,'1',1.1),(390,844,'2',1.2),(412,915,'2',1.2),(360,740,'1',1.1),(320,568,'2',1.1),(360,600,'1',1.05),(844,390,'2',1.1),(740,360,'1',1.05)):
            if (w,h) not in B:B[(w,h)]=(await one(p,w,h,'0',t,None))[0]['th']
            m,inside,in2,lay,err=await one(p,w,h,ui,t,None)
            r=round(m['th']/B[(w,h)],3)
            t(f'{w}×{h} rozmiar {ui}: powiększenie ×{exp} (tytuł ×{r}), okno w ekranie, przycisk widoczny; okno godzin w ekranie, wiersze w oknie; bez błędów',
              abs(r-exp)<=0.03 and inside and in2 and lay==[] and not err,(r,m['c'],m['o'],m['W'],m['H'],in2,lay,err[:2]))
    t.end()
asyncio.run(main())
