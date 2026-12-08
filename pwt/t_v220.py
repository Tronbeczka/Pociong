# Wersja 220: podpowiedzi adresów – gdy Photon nie odpowiada, wyszukiwarka TomTom; adres przytrzymanego miejsca tak samo.
# APP=/tmp/app/v220.html VER="wersja 220" python3 t_v220.py
import asyncio,sys,os,json,time
sys.path.insert(0,'/tmp/pwt')
from h import *
t=T()
APP=os.environ.get('APP','/tmp/app/v220.html');VER=os.environ.get('VER','wersja 220')
M={'pho':'ok','tt':'ok'};C={'pho':0,'tt':0,'ttrev':0,'phorev':0};U=[]
PHO={'features':[{'geometry':{'coordinates':[17.0320,51.1100]},'properties':{'name':'Rynek','city':'Wrocław','postcode':'50-101','state':'dolnośląskie'}}]}
TT={'results':[{'type':'Street','position':{'lat':51.1101,'lon':17.0322},'address':{'streetName':'Rynek','municipality':'Wrocław','postalCode':'50-101','countrySubdivision':'dolnośląskie'}},
               {'type':'POI','position':{'lat':51.1095,'lon':17.0330},'poi':{'name':'Ratusz'},'address':{'streetName':'Rynek','streetNumber':'1','municipality':'Wrocław'}},
               {'type':'Geography','position':{'lat':51.1,'lon':17.03},'address':{'municipality':'Wrocław','freeformAddress':'Wrocław','countrySubdivision':'dolnośląskie'}}]}
async def pho(route,req):
    u=req.url;U.append(u)
    if '/reverse' in u:C['phorev']+=1
    else:C['pho']+=1
    if M['pho']=='fail':return await route.fulfill(status=503,body='')
    if M['pho']=='hang':
        await asyncio.sleep(9);
        try:return await route.abort()
        except Exception:return
    if '/reverse' in u:return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'features':[{'geometry':{'coordinates':[17.03,51.11]},'properties':{'street':'Świdnicka','housenumber':'5','city':'Wrocław'}}]}))
    return await route.fulfill(status=200,content_type='application/json',headers={'Access-Control-Allow-Origin':'*'},body=json.dumps(PHO))
async def tt(route,req):
    u=req.url;U.append(u)
    if '/reverseGeocode/' in u:
        C['ttrev']+=1
        if M['tt']=='fail':return await route.fulfill(status=503,body='')
        return await route.fulfill(status=200,content_type='application/json',headers={'Access-Control-Allow-Origin':'*'},body=json.dumps({'addresses':[{'address':{'streetName':'Piłsudskiego','streetNumber':'12','municipality':'Wrocław'},'position':'51.1,17.03'}]}))
    C['tt']+=1
    if M['tt']=='fail':return await route.fulfill(status=503,body='')
    return await route.fulfill(status=200,content_type='application/json',headers={'Access-Control-Allow-Origin':'*'},body=json.dumps(TT))
async def typ(pg,txt,wait=1500):
    await pg.evaluate("(v)=>{$('sug').innerHTML='';$('rinfo').textContent='';const e=F.to.el;e.value=v;e.dispatchEvent(new Event('input'))}",txt)
    if wait<1000:
        await pg.wait_for_timeout(wait)
    else:
        for i in range(30):
            await pg.wait_for_timeout(250)
            if await pg.evaluate("()=>$('sug').children.length>0||$('rinfo').textContent!==''"):break
        await pg.wait_for_timeout(300)
    return await pg.evaluate("()=>({sug:[...$('sug').children].map(d=>d.textContent),info:$('rinfo').textContent})")
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,app=APP)
        await pg.context.route('https://photon.komoot.io/**',pho)
        await pg.context.route('https://api.tomtom.com/search/**',tt)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        await pg.evaluate("document.getElementById('pick').style.display='flex'")
        r=await typ(pg,'Rynek Wro')
        t('Photon działa: podpowiedzi z Photona, TomTom nie pytany',r['sug']==['RynekWrocław, 50-101, dolnośląskie'] and C['tt']==0,(r,C))
        M['pho']='fail'
        r=await typ(pg,'Rynek Wroc')
        P('awaria Photona:',r,C)
        t('Photon nie odpowiada: podpowiedzi z TomTom, bez komunikatu o błędzie',C['tt']==1 and len(r['sug'])==3 and r['sug'][0].startswith('Rynek') and 'Rynek 1 – Ratusz' in r['sug'][1] and r['sug'][2].startswith('Wrocław') and r['info']=='',r)
        await pg.evaluate("()=>{$('sug').children[1].click()}")
        st=await pg.evaluate("()=>({v:F.to.el.value,pt:F.to.pt})")
        t('wybór podpowiedzi z TomTom ustawia cel',st['v']=='Rynek 1 – Ratusz, Wrocław' and abs(st['pt']['lat']-51.1095)<1e-6,st)
        n=C['pho']
        r=await typ(pg,'Rynek Wrocł')
        t('po awarii Photon pomijany (od razu TomTom)',C['pho']==n and C['tt']==2 and len(r['sug'])==3,(C,r))
        M['tt']='fail'
        r=await typ(pg,'Rynek Wrocła')
        t('obie usługi nie odpowiadają: komunikat o błędzie',r['info'].startswith('Podpowiedzi niedostępne'),r)
        M['tt']='ok'
        r=await typ(pg,'Rynek Wrocław')
        t('kolejne udane wyszukanie usuwa komunikat o błędzie',r['info']=='' and len(r['sug'])==3,r)
        # adres przytrzymanego miejsca
        a=await pg.evaluate("revGeo(51.11,17.03)")
        t('adres miejsca przy awarii Photona: z TomTom',a=='Piłsudskiego 12, Wrocław' and C['ttrev']==1,(a,C))
        await pg.evaluate("phoDown=0");M['pho']='ok'
        a=await pg.evaluate("revGeo(51.11,17.03)")
        t('adres miejsca: Photon, gdy działa',a=='Świdnicka 5, Wrocław' and C['ttrev']==1,(a,C))
        # Photon zawiesza się: po 5 s TomTom
        M['pho']='hang';await pg.evaluate("()=>{phoDown=0;$('sug').innerHTML=''}")
        t0=time.time();r=await typ(pg,'Rynek Wr',300)
        for i in range(40):
            r=await pg.evaluate("()=>({sug:[...$('sug').children].map(d=>d.textContent),info:$('rinfo').textContent})")
            if r['sug']:break
            await pg.wait_for_timeout(250)
        dt=time.time()-t0
        t('Photon zawieszony: podpowiedzi TomTom po ok. 5 s',r['sug'] and len(r['sug'])==3 and 4<dt<8,(r,dt))
        u=[x for x in U if 'api.tomtom.com/search' in x][0]
        t('zapytanie TomTom: tryb podpowiedzi, po polsku, z kluczem i punktem odniesienia','typeahead=true' in u and 'language=pl-PL' in u and 'key=' in u and '&lat=' in u,u)
        ft=await pg.evaluate("document.querySelector('.pkFoot').textContent")
        t('stopka: Adresy: Photon / TomTom','Photon / TomTom' in ft,ft)
        t('brak błędów strony',not [l for l in logs if 'pageerror' in l],logs[:5])
        await b.close()
    t.end()
asyncio.run(main())
