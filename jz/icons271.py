# Wersja 271: ikony skrótów aplikacji (przytrzymanie ikony na ekranie głównym Androida) – zielone tło jak ikona aplikacji, biały piktogram
# z zestawu ikon aplikacji (ICO: home, work, car; lupa jak przycisk wyszukiwania). „any” – zaokrąglony kwadrat, „maskable” – całe pole.
import subprocess,os,sys
OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/ic271'
G='#0f7a3e'
P={
 'dom':'<path d="M4 11l8-7 8 7M6 9.5V20h12V9.5M10 20v-5.5h4V20"/>',
 'praca':'<path d="M4 8h16a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1zM8.5 8V5.5a1 1 0 0 1 1-1h5a1 1 0 0 1 1 1V8M3 13.5h18"/>',
 'szukaj':'<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',
 'auto':'<path d="M5.2 12.8l1.5-4.3A2 2 0 0 1 8.6 7h6.8a2 2 0 0 1 1.9 1.5l1.5 4.3M3.5 12.8h17a1 1 0 0 1 1 1V17a1 1 0 0 1-1 1h-1.2v1.4a.9.9 0 0 1-.9.9h-1.4a.9.9 0 0 1-.9-.9V18H8.1v1.4a.9.9 0 0 1-.9.9H5.8a.9.9 0 0 1-.9-.9V18H3.5a1 1 0 0 1-1-1v-3.2a1 1 0 0 1 1-1zM6.8 15.4v.01M17.2 15.4v.01"/>',
}
def svg(body,mask):
    # piktogram 24×24: „any” – 52% pola (jak krzyż na ikonie aplikacji), „maskable” – 46% (strefa bezpieczna to środkowe 80%)
    S=192;k=(.52 if not mask else .46)*S/24;o=(S-24*k)/2
    bg=f'<rect width="{S}" height="{S}" fill="{G}"/>' if mask else f'<rect x="8" y="8" width="{S-16}" height="{S-16}" rx="40" fill="{G}"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">{bg}'
            f'<g transform="translate({o:.2f} {o:.2f}) scale({k:.4f})" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{body}</g></svg>')
os.makedirs(OUT,exist_ok=True)
for n,b in P.items():
    for m in (False,True):
        f=os.path.join(OUT,'sk-'+n+('-m' if m else ''))
        open(f+'.svg','w').write(svg(b,m))
        subprocess.run(['rsvg-convert','-w','192','-h','192','-o',f+'.png',f+'.svg'],check=True)
        os.remove(f+'.svg')
print('ikony:',sorted(os.listdir(OUT)))
