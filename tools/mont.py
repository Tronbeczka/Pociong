# montaż zrzutów: python3 mont.py OUT H plik1 plik2 ... (wysokość każdego = H)
import sys
from PIL import Image,ImageDraw
out=sys.argv[1];Hh=int(sys.argv[2]);fs=sys.argv[3:]
ims=[]
for f in fs:
    i=Image.open(f).convert('RGB');i=i.resize((max(1,i.width*Hh//i.height),Hh));ims.append(i)
W=sum(i.width for i in ims)+8*(len(ims)-1)
m=Image.new('RGB',(W,Hh),'white');x=0
for i in ims:m.paste(i,(x,0));x+=i.width+8
m.save(out);print(out,m.size)
