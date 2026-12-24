# /tmp/k_*.png ni ustunlarga bo'lib bitta rasmga yig'adi: python3 ustun.py <png> [boshi_px] [ustun_soni] [ustun_boyi]
import sys
from PIL import Image
f=sys.argv[1]; b=int(sys.argv[2]) if len(sys.argv)>2 else 0; n=int(sys.argv[3]) if len(sys.argv)>3 else 4; h=int(sys.argv[4]) if len(sys.argv)>4 else 2600
im=Image.open(f).convert('RGB'); W,H=im.size; o=Image.new('RGB',((W+10)*n,h),'#888')
for i in range(n):
    y=b+i*h
    if y<H: o.paste(im.crop((0,y,W,min(H,y+h))),(i*(W+10),0))
o=o.resize((o.width*2//3,o.height*2//3)); o.save('/tmp/v.png'); print(im.size,o.size)
