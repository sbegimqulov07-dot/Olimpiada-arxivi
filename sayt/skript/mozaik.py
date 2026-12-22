# python3 mozaik.py <yil> <papka> rasm1 rasm2 ... → /tmp/v.png
import sys,glob
from PIL import Image
y,k=sys.argv[1:3]; D=f'/root/olimpiada/Olimpiada_arxivi_UZ/IChO/{y}/{k}/'
ims=[]
for f in sys.argv[3:]:
    for g in sorted(glob.glob(D+f+'*')):
        a=Image.open(g).convert('RGB'); a.thumbnail((760,620)); ims.append(a)
W=1540;x=yy=h=0;pos=[]
for a in ims:
    if x+a.width>W: x=0;yy+=h+8;h=0
    pos.append((x,yy)); x+=a.width+8; h=max(h,a.height)
o=Image.new('RGB',(W,yy+h),'white')
for a,p in zip(ims,pos): o.paste(a,p)
o.thumbnail((1540,1900)); o.save('/tmp/v.png'); print(len(ims),o.size)
