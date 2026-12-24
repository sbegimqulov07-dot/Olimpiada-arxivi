# PDF betlarini bitta rasmga terish: python3 betlar.py <pdf> <chiqish.png> <dpi> <ustun> bet[,bet...]  (bet:y0-y1 — foizda kesma)
import sys, pymupdf
from PIL import Image
pdf, out, dpi, k = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); d = pymupdf.open(pdf); ims = []
for q in sys.argv[5].split(','):
    b, _, y = q.partition(':'); pg = d[int(b) - 1]; r = pg.rect; a, z = (float(v) for v in y.split('-')) if y else (0, 100)
    px = pg.get_pixmap(dpi=dpi, clip=pymupdf.Rect(r.x0, r.height * a / 100, r.x1, r.height * z / 100)); im = Image.frombytes('RGB', (px.width, px.height), px.samples)
    ims.append(im)
W = max(i.width for i in ims); rows = [ims[i:i + k] for i in range(0, len(ims), k)]; H = sum(max(i.height for i in r) + 6 for r in rows); o = Image.new('RGB', ((W + 6) * min(k, len(ims)), H), '#888'); y = 0
for r in rows:
    for j, i in enumerate(r): o.paste(i, (j * (W + 6), y))
    y += max(i.height for i in r) + 6
o.save(out); print(out, o.size)
