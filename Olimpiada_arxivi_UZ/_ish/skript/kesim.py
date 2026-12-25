# Rasmlarni asl PDF dan aniq kesish: rasmning haqiqiy chegarasi PDF obyektlaridan (chizma, rasm, yozuv) topiladi,
# atrofdagi inglizcha matn, kolontitul va javob katagining ramkasi olinmaydi.
#
#   python3 kesim.py avto <stem> [...]            — hujjatdagi hamma [[RASM]] ni avtomatik kesadi (qo'lda tuzatilganlariga tegmaydi)
#   python3 kesim.py korish <stem> <n>            — n-rasm sahifasini raqamlangan bo'laklar bilan /tmp/kesim_<stem>_<n>.png ga chizadi
#   python3 kesim.py tanla <stem> <n> 3,5,7 [oq=8,9] [chet=6] — shu bo'laklar birlashmasini kesadi (oq= — oqlab tashlanadigan bo'laklar; ramka=1 — jadval/katak chiziqlari saqlansin)
#   python3 kesim.py foiz <stem> <n> x0 y0 x1 y1 [oq=x0:y0:x1:y1,...] — sahifa foizlarida to'g'ridan-to'g'ri
#   python3 kesim.py bet <stem> <n> <bet>          — rasm aslida boshqa betda bo'lsa, betni almashtirib qayta avto kesadi
#   python3 kesim.py varaq <stem> [n1-n2] [chiqish.png] — kesilgan rasmlar jadvali (tekshirish uchun)
# Natija: <org>/<yil>/<stem>_UZ_rasmlar/rNNN_bP.png va _ish/kesim/<stem>.json (sozlamalar, qayta yig'ishda ham saqlanadi).
import json, os, re, sys, glob
import cv2, numpy as np
import pymupdf
from PIL import Image, ImageDraw, ImageFont
ILDIZ = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
U = ILDIZ + '/Olimpiada_arxivi_UZ'; ISH = U + '/_ish'; KD = ISH + '/kesim'
RX = re.compile(r'^\s*\[\[RASM:(\d+)(?::(\d+)\s*-\s*(\d+))?\]\]\s*$')
RXI = re.compile(r'\[\[RASM:(\d+)(?::(\d+)\s*-\s*(\d+))?\]\]')
KATTA = 1500  # chiqish rasmining eng katta eni (px)

def yol(p): return p.replace('/mnt/project-files', ILDIZ)
def navbat():
    by = {}
    for cid, stem, src, a, b, _ in json.load(open(ISH + '/navbat.json')): by.setdefault(stem, []).append((cid, a, b, yol(src)))
    return by
def papka(stem):
    org = 'IMChO' if stem.startswith('IMChO') else 'IChO'
    y = re.search(r'ChO(\d{4})', stem).group(1)
    return f'{U}/{org}/{y}/{stem}_UZ_rasmlar'
def havolalar(stem, by):
    """[(n, bet, y0, y1, src)] — yigish.py bilan bir xil tartib va raqamlash."""
    out = []; ichki = []; n = 0
    for c, a, b, src in by[stem]:
        f = f'{ISH}/qismlar/{c}.md'
        if not os.path.exists(f): continue
        for ln in open(f, encoding='utf-8').read().splitlines():
            m = RX.match(ln)
            if m: n += 1; out.append((n, int(m[1]), float(m[2] or 0), float(m[3] or 100), src)); continue
            for m in RXI.finditer(ln): ichki.append((200 + len(ichki) + 1, int(m[1]), float(m[2] or 0), float(m[3] or 100), src))   # qator ichidagi havolalar: 201 dan
    return out + ichki

# ── sahifa tahlili ──
SOZ = re.compile(r"^[(“\"'‘]*[A-Za-zА-Яа-яЁёÀ-ÿ][a-zа-яёà-ÿ'’-]{2,}[,.;:)?!”\"’]*$")
BALL = re.compile(r'^\(?[-–+]?\s*\d+(?:[.,]\d+)?\s*(?:x\s*\d+(?:[.,]\d+)?\s*)?(?:p|pt|pts|points?|marks?|балл\w*|б\.?)\b.*$', re.I)
def qatorlar(page):
    """Bir asosiy chiziqdagi bo'laklar birlashtirilgan matn qatorlari: [rect, matn, tik, abzas_mi]."""
    qs = []
    for b in page.get_text('dict', flags=pymupdf.TEXT_PRESERVE_LIGATURES | pymupdf.TEXT_PRESERVE_WHITESPACE)['blocks']:
        L = []
        for l in b.get('lines', []):
            t = ''.join(s['text'] for s in l['spans']).strip()
            if t: L.append([pymupdf.Rect(l['bbox']), t, abs(l['dir'][1]) > 0.5, False])
        # abzas: ketma-ket kamida 2 qator, jami 10 dan ortiq oddiy so'z, qatorlar chapdan tekis
        soz = sum(1 for q in L for w in q[1].split() if SOZ.match(w)); ys = len({round(q[0].y0 / 4) for q in L})
        if (ys >= 2 and soz >= 10 and soz >= 2.4 * ys) or (ys >= 4 and soz >= 12 and soz >= 1.5 * ys):
            for q in L: q[3] = True
        qs += L
    qs.sort(key=lambda q: (round(q[0].y0), q[0].x0)); out = []
    for r, t, tik, ab in qs:
        for o in reversed(out[-14:]):
            if tik or o[2]: continue
            v = min(o[0].y1, r.y1) - max(o[0].y0, r.y0)
            if v > 0.55 * min(o[0].height, r.height) and -3 < r.x0 - o[0].x1 < 9:
                o[1] += ' ' + t; o[0] |= r; o[3] = o[3] or ab; break
        else: out.append([pymupdf.Rect(r), t, tik, ab])
    # chapdan tekis, bir xil balandlikdagi ketma-ket qatorlar zanjiri ham abzas
    zan = []
    for q in out:
        if q[2]: continue
        for z in zan:
            o = z[-1]
            if abs(o[0].x0 - q[0].x0) < 4 and -2 < q[0].y0 - o[0].y1 < 1.4 * o[0].height and abs(o[0].height - q[0].height) < 0.3 * o[0].height: z.append(q); break
        else: zan.append([q])
    for z in zan:
        n = sum(1 for q in z for w in q[1].split() if SOZ.match(w))
        if len(z) >= 2 and n >= 8 and n >= 1.7 * len(z):
            for q in z: q[3] = True
    # tekislangan qatorning keng bo'shliq bilan ajralib qolgan bo'laklari
    for _ in range(3):
        for q in out:
            if q[3] or q[2] or not any(SOZ.match(w) for w in q[1].split()): continue
            if any(o[3] and min(o[0].y1, q[0].y1) - max(o[0].y0, q[0].y0) > 0.7 * q[0].height and masofa(o[0], q[0])[0] < 45 for o in out): q[3] = True
    return out
def tana_mi(t, r, W):
    s = [w for w in t.split() if SOZ.match(w)]
    if len(s) >= 5: return True
    if len(s) >= 4 and r.width > 0.22 * W: return True
    if len(s) >= 3 and r.width > 0.38 * W: return True
    return False

class Hujjat:
    def __init__(self, src):
        self.d = pymupdf.open(src); self.kesh = {}; self._suv_belgisi(); self.kol = self._kolontitul()
    def _suv_belgisi(self):
        """Har betda takrorlanadigan kulrang diagonal yozuv (IChO 2019 "Official English version") — kolontitul artefakti ichidan olib tashlanadi."""
        rx = re.compile(rb'/Artifact\s*<<[^>]*Pagination[^>]*>>\s*BDC')
        def tekshir(c):
            for m in rx.finditer(c):
                ch = 1; i = m.end()
                for z in re.finditer(rb'\b(BDC|BMC|EMC)\b', c[i:]):
                    ch += -1 if z[1] == b'EMC' else 1
                    if ch == 0:
                        ich = c[i:i + z.start()]
                        if len(re.findall(rb'\sc\s', ich)) > 150 and re.search(rb'\b0\.[5-9]\d* g\b', ich): return m.start(), i + z.end()
                        break
            return None
        for pg in list(self.d)[4:7]:
            if not tekshir(pg.read_contents()): return
        for pg in self.d:
            c = pg.read_contents(); g = tekshir(c)
            if g:
                x = self.d.get_new_xref(); self.d.update_object(x, '<<>>'); self.d.update_stream(x, c[:g[0]] + b'\n' + c[g[1]:]); pg.set_contents(x)
    def _kolontitul(self):
        """Ko'p betda takrorlanadigan qator va logotiplar."""
        from collections import Counter
        c = Counter(); g = Counter(); N = len(self.d)
        for p in list(range(N))[:80]:
            pg = self.d[p]; H = pg.rect.height; ko = set(); gg = set()
            for r, t, *_ in qatorlar(pg):
                if r.y0 < 0.13 * H or r.y1 > 0.88 * H: ko.add(re.sub(r'\d+', '#', t)[:60])
            for i in pg.get_image_info():
                b = i['bbox']; gg.add(tuple(round(v / 6) for v in b))
            c.update(ko); g.update(gg)
        n = min(N, 80); ch = max(3, 0.25 * n)
        return {k for k, v in c.items() if v >= ch}, {k for k, v in g.items() if v >= max(4, 0.3 * n)}
    def tahlil(self, p):
        if p in self.kesh: return self.kesh[p]
        pg = self.d[p - 1]; W, H = pg.rect.width, pg.rect.height
        mat, bel, kol = [], [], []
        for r, t, tik, ab in qatorlar(pg):
            if (r.y0 < 0.13 * H or r.y1 > 0.88 * H) and (re.sub(r'\d+', '#', t)[:60] in self.kol[0] or re.fullmatch(r'[\s\d/|.-]{1,9}', t)): kol.append((r, t)); continue
            (mat if ab or tana_mi(t, r, W) else bel).append((r, t))
        chiz = []; ram = []; shub = []
        for i in pg.get_image_info():
            r = pymupdf.Rect(i['bbox']) & pg.rect
            if r.is_empty or r.width < 6 or r.height < 6: continue
            if tuple(round(v / 6) for v in i['bbox']) in self.kol[1]: continue
            if r.get_area() > 0.8 * pg.rect.get_area():
                if mat: continue
            chiz.append(r)
        try: dr = pg.get_drawings()
        except Exception: dr = []
        for q in dr:
            r = pymupdf.Rect(q['rect']); fill, col = q.get('fill'), q.get('color')
            if fill is None and col is None: continue
            oqf = fill is not None and min(fill) > 0.97; oqc = col is not None and min(col) > 0.97
            if (fill is None or oqf) and (col is None or oqc): continue
            r = pymupdf.Rect(r.x0, r.y0, max(r.x1, r.x0 + .4), max(r.y1, r.y0 + .4)) & pg.rect
            if r.is_empty and r.width <= 0 and r.height <= 0: continue
            w, h = r.width, r.height; ing = min(w, h) < 2.2
            if ing and max(w, h) > 14 and all(it[0] in ('re', 'l') for it in q['items']) and len(q['items']) <= 4: shub.append(r); continue
            # Word jadvallari chegarasi mayda to'rtburchaklardan yig'iladi (burchak 0.5×0.5, qisqa bo'laklar) — ular ham chegara nomzodi
            if min(w, h) < 0.85 and len(q['items']) == 1 and q['items'][0][0] == 're' and fill is not None: shub.append(r); continue
            if w > 0.5 * W and h > 12 and len(q['items']) <= 5 and all(it[0] in ('re', 'l', 'qu') for it in q['items']): ram.append(r); continue
            chiz.append(r)
        # ingichka chiziqlar: burchaklarda tutashib to'r hosil qilsa — jadval yoki javob katagi; yakka chiziq (strelka, o'q, sath) — chizma
        ota = list(range(len(shub)))
        def top(i):
            while ota[i] != i: ota[i] = ota[ota[i]]; i = ota[i]
            return i
        if len(shub) < 900:
            for i in range(len(shub)):
                a = shub[i]; e = pymupdf.Rect(a.x0 - 1.6, a.y0 - 1.6, a.x1 + 1.6, a.y1 + 1.6)
                for j in range(i + 1, len(shub)):
                    if e.intersects(shub[j]): ota[top(i)] = top(j)
        gr = {}
        for i, a in enumerate(shub): gr.setdefault(top(i), []).append(a)
        for v in gr.values():
            bb = pymupdf.Rect(v[0]); [bb.include_rect(x) for x in v[1:]]
            yot = sum(1 for x in v if x.width > x.height); tik_ = len(v) - yot
            grid = (yot >= 2 and tik_ >= 2 and bb.width > 0.3 * W and bb.height > 14) or (bb.width > 0.8 * W)
            soz = sum(1 for m, _ in mat + bel if bb.contains(m)) if grid else 0
            # grafik ramkasi: ichida keng chizma bor, jumla yo'q — ramka emas
            if grid and soz == 0 and bb.width < 0.72 * W:
                ic = [c for c in chiz if bb.contains(c) and c.get_area() > 1]
                if ic:
                    b2 = pymupdf.Rect(ic[0]); [b2.include_rect(c) for c in ic[1:]]
                    if b2.width > 0.5 * bb.width and b2.height > 0.35 * bb.height: grid = False
            # zich katakli grafik (millimetrli to'r) — chizma; ichida matn yoki keng kataklar bo'lsa — ramka
            if grid and yot >= 8 and tik_ >= 8 and soz == 0 and bb.width < 0.85 * W: grid = False
            (ram if grid else chiz).extend(v)
        self.kesh[p] = dict(W=W, H=H, mat=mat, bel=bel, kol=kol, chiz=chiz, ram=ram)
        return self.kesh[p]

def birlashtir(rs, gx, gy):
    """To'rtburchaklarni (gx, gy) masofada guruhlash (niqob + bog'langan sohalar)."""
    if not rs: return []
    K = 2; X = int(max(r.x1 for r in rs) * K) + 40; Y = int(max(r.y1 for r in rs) * K) + 40; m = np.zeros((Y, X), np.uint8)
    for r in rs: cv2.rectangle(m, (int(r.x0 * K), int(r.y0 * K)), (int(r.x1 * K) + 1, int(r.y1 * K) + 1), 255, -1)
    k = cv2.getStructuringElement(cv2.MORPH_RECT, (max(1, int(gx * K)), max(1, int(gy * K)))); d = cv2.dilate(m, k)
    _, lab = cv2.connectedComponents(d, connectivity=4); g = {}
    for r in rs:
        i = lab[min(Y - 1, int((r.y0 + r.y1) / 2 * K)), min(X - 1, int((r.x0 + r.x1) / 2 * K))]
        if i in g: g[i] |= r
        else: g[i] = pymupdf.Rect(r)
    return list(g.values())
def masofa(a, b):
    dx = max(0, max(a.x0, b.x0) - min(a.x1, b.x1)); dy = max(0, max(a.y0, b.y0) - min(a.y1, b.y1)); return dx, dy
def boyit(r, t):
    """Rasmga tegishli qisqa yozuvlarni (atom belgilari, o'q nomlari, A/B/C harflari) qo'shadi."""
    r = pymupdf.Rect(r); bor = set()
    for _ in range(4):
        oz = False
        for i, (b, s) in enumerate(t['bel']):
            if i in bor or BALL.match(s): continue
            dx, dy = masofa(r, b)
            if (dx == 0 and dy <= 11) or (dy == 0 and dx <= 13) or (dx <= 6 and dy <= 6):
                if any(m[0].intersects(pymupdf.Rect(min(r.x0, b.x0), b.y0, max(r.x1, b.x1), b.y1)) and dy > 0 for m in t['mat']): continue
                r |= b; bor.add(i); oz = True
        for c in t['chiz']:
            if r.contains(c): continue
            dx, dy = masofa(r, c)
            if dx <= 2 and dy <= 2 and c.get_area() < 4 * max(r.get_area(), 1): r |= c; oz = True
        if not oz: break
    return r
def guruhlar(t):
    g = birlashtir(t['chiz'], 16, 10)
    return [x for x in g if x.width > 7 and x.height > 5 and x.get_area() > 90]
def avto(t, y0, y1, boshqa=()):
    """(rect, belgi) — taxminiy foizlarga mos rasm chegarasi."""
    H = t['H']; a, b = y0 / 100 * H, y1 / 100 * H
    def tanla(gs):
        c = []
        for g in gs:
            u = min(b, g.y1) - max(a, g.y0); oz = u / max(g.height, 1); hin = u / max(b - a, 1)
            eng = max([(min(q[1], g.y1) - max(q[0], g.y0)) / max(g.height, 1) for q in boshqa] or [-9])
            if (oz >= 0.45 or hin >= 0.6) and (oz > eng + 0.12 or (oz >= eng - 0.12 and all(abs((g.y0 + g.y1 - a - b) / 2) <= abs((g.y0 + g.y1 - q[0] - q[1]) / 2) + 1 for q in boshqa if (min(q[1], g.y1) - max(q[0], g.y0)) / max(g.height, 1) > 0.3))): c.append(g)
        return c
    gs = guruhlar(t); c = tanla(gs)
    if c and any(g.height > 1.7 * (b - a) and g.height > 0.18 * H for g in c):
        k = tanla([x for x in birlashtir(t['chiz'], 12, 3.5) if x.get_area() > 90 and x.width > 7 and x.height > 5])
        if k: c = k
    bel = ''
    if not c:
        yaq = sorted(gs, key=lambda g: abs((g.y0 + g.y1) / 2 - (a + b) / 2))
        if yaq and abs((yaq[0].y0 + yaq[0].y1) / 2 - (a + b) / 2) < 0.13 * H: c = [yaq[0]]; bel = 'yaqin'
    if not c:
        # chizma yo'q: taxminiy oraliq, yarim qolgan qatorlarsiz
        L = [r for r, _ in t['mat'] + t['bel']]; ic = [r for r in L if r.y0 >= a - 4 and r.y1 <= b + 4]
        if ic:
            r = pymupdf.Rect(ic[0]); [r.include_rect(x) for x in ic]; return r, 'matn'
        return pymupdf.Rect(0, a, t['W'], b), 'bosh'
    r = pymupdf.Rect(c[0]); [r.include_rect(x) for x in c[1:]]
    r = boyit(r, t)
    if r.height > 0.62 * H: bel = (bel + ' katta').strip()
    return r, bel
def oqlash(r, t):
    """Kesma ichiga tushib qolgan jumlalar (tarjimasi matnda bor) — oqlanadi, agar chizma ustida turmasa."""
    o = []; r = pymupdf.Rect(r.x0 - 6, r.y0 - 6, r.x1 + 6, r.y1 + 6)
    for m, s in t['mat']:
        if not m.intersects(r): continue
        us = sum((c & m).get_area() for c in t['chiz'] if c.intersects(m) and c.get_area() < 0.6 * r.get_area() and c.width > 3 and c.height > 3)
        if us < 0.3 * m.get_area(): o.append(pymupdf.Rect(m.x0 - 2, m.y0 - 1.5, m.x1 + 2, m.y1 + 1.5))
    for m, s in t['kol']:
        if m.intersects(r): o.append(m)
    return o
def ramka_chiziqlari(t):
    """Javob katagi / jadval chegaralari — ingichka to'rtburchaklar ko'rinishida."""
    o = []
    for r in t['ram']:
        if min(r.width, r.height) < 2.2: o.append(pymupdf.Rect(r.x0 - .6, r.y0 - .6, r.x1 + .6, r.y1 + .6))
        else:
            for q in ((r.x0, r.y0, r.x1, r.y0), (r.x0, r.y1, r.x1, r.y1), (r.x0, r.y0, r.x0, r.y1), (r.x1, r.y0, r.x1, r.y1)): o.append(pymupdf.Rect(q[0] - 1.1, q[1] - 1.1, q[2] + 1.1, q[3] + 1.1))
    return o
def siyoh(h, p):
    """Sahifaning siyoh niqobi (2 px/pt): jumlalar, kolontitul va ramkalarsiz."""
    if ('s', p) in h.kesh: return h.kesh[('s', p)]
    t = h.tahlil(p); px = h.d[p - 1].get_pixmap(matrix=pymupdf.Matrix(2, 2), alpha=False, colorspace=pymupdf.csGRAY)
    a = np.frombuffer(px.samples, np.uint8).reshape(px.height, px.stride)[:, :px.width] < 238; a = a.copy()
    for m in [x for x, _ in t['mat'] + t['kol']] + ramka_chiziqlari(t): a[max(0, int(m.y0 * 2)):int(m.y1 * 2) + 1, max(0, int(m.x0 * 2)):int(m.x1 * 2) + 1] = False
    h.kesh[('s', p)] = a; return a
def kengaytir(h, p, r, chegara=70, bosh=3):
    """Chet chizig'i siyohni kesib o'tsa — toza oq joygacha tashqariga suradi (kesilgan harf va halqalar bo'lmasligi uchun)."""
    a = siyoh(h, p); Y, X = a.shape; b = [max(0, int(r.x0 * 2)), max(0, int(r.y0 * 2)), min(X, int(r.x1 * 2) + 1), min(Y, int(r.y1 * 2) + 1)]; b0 = b[:]; L = chegara * 2; g = bosh * 2
    for _ in range(3):
        oz = False
        while b[0] > 0 and b0[0] - b[0] < L and a[b[1]:b[3], max(0, b[0] - g):b[0] + 1].any(): b[0] -= 1; oz = True
        while b[2] < X and b[2] - b0[2] < L and a[b[1]:b[3], b[2] - 1:min(X, b[2] + g)].any(): b[2] += 1; oz = True
        while b[1] > 0 and b0[1] - b[1] < L and a[max(0, b[1] - g):b[1] + 1, b[0]:b[2]].any(): b[1] -= 1; oz = True
        while b[3] < Y and b[3] - b0[3] < L and a[b[3] - 1:min(Y, b[3] + g), b[0]:b[2]].any(): b[3] += 1; oz = True
        if not oz: break
    return pymupdf.Rect(b[0] / 2, b[1] / 2, b[2] / 2, b[3] / 2)
def chiqar(h, p, r, oq, out, chet=5, ramka=True):
    pg = h.d[p - 1]; R = pymupdf.Rect(r.x0 - chet, r.y0 - chet, r.x1 + chet, r.y1 + chet) & pg.rect
    z = min(4.0, max(2.0, KATTA / max(R.width, 1))); z = min(z, 2600 / max(R.height, 1))
    y_ = re.search(r'IChO(19[89]\d)', h.d.name or '')
    if y_ and 1986 <= int(y_[1]) <= 1993: pymupdf.TOOLS.set_graphics_min_line_width(0.62 * z)   # bu yillarda bog'lar 0 qalinlikda chizilgan — ko'rinmay qoladi
    px = pg.get_pixmap(matrix=pymupdf.Matrix(z, z), clip=R, alpha=False)
    pymupdf.TOOLS.set_graphics_min_line_width(0)
    im = Image.frombytes('RGB', (px.width, px.height), px.samples); d = ImageDraw.Draw(im)
    for q in list(oq) + (ramka_chiziqlari(h.tahlil(p)) if ramka else []): 
        x = [(q.x0 - R.x0) * z, (q.y0 - R.y0) * z, (q.x1 - R.x0) * z, (q.y1 - R.y0) * z]
        if x[2] > x[0] and x[3] > x[1]: d.rectangle(x, fill='white')
    # oq chetlarni kesish va katta bo'sh yo'laklarni qisqartirish (kataklar orasidagi bo'shliq telefonda rasmni maydalab yubormasin)
    a = np.asarray(im.convert('L')) < 246
    if a.any():
        def tanla(q, kat, chet_):
            ids = np.flatnonzero(q); b, e = ids[0], ids[-1]; qol = []; bosh = 0
            for i in range(max(0, b - chet_), min(len(q), e + 1 + chet_)):
                bosh = 0 if q[i] else bosh + 1
                if bosh <= kat: qol.append(i)
            return np.array(qol)
        k = int(4 * z); x = np.asarray(im); im = Image.fromarray(x[tanla(a.any(1), int(17 * z), k)][:, tanla(a.any(0), int(26 * z), k)])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    rang = im.convert('P', palette=Image.ADAPTIVE, colors=64)
    q = rang.convert('RGB'); s1 = im.resize((60, 60)).tobytes(); s2 = q.resize((60, 60)).tobytes()
    foto = max(abs(a - b) for a, b in zip(s1, s2)) > 40
    (im if foto else rang).save(out, dpi=(72 * z, 72 * z))
    return im.size

def soz_yukla(stem):
    f = f'{KD}/{stem}.json'; return json.load(open(f)) if os.path.exists(f) else {}
def soz_saqla(stem, s):
    os.makedirs(KD, exist_ok=True); json.dump(s, open(f'{KD}/{stem}.json', 'w'), ensure_ascii=False, indent=0, sort_keys=True)
def nomi(stem, n, bet): return f'{papka(stem)}/r{n:03d}_b{bet}.png'
def R2(v): return [round(x, 1) for x in v]
def bitta(h, stem, n, bet, y0, y1, s, boshqa=()):
    k = s.get(str(n));
    if k and k.get('qol') and k.get('hint') == [bet, y0, y1]:
        chiqar(h, k.get('bet', bet), pymupdf.Rect(k['r']), [pymupdf.Rect(q) for q in k.get('oq', [])], nomi(stem, n, bet), k.get('chet', 5), not k.get('ramka')); return k
    p = (k or {}).get('bet', bet) if (k or {}).get('hint') == [bet, y0, y1] else bet
    t = h.tahlil(p); r, b = avto(t, y0, y1, boshqa) if p == bet else avto(t, 0, 100)
    r = kengaytir(h, p, r); oq = oqlash(r, t); chiqar(h, p, r, oq, nomi(stem, n, bet))
    v = {'hint': [bet, y0, y1], 'r': R2(r), 'oq': [R2(q) for q in oq], 'belgi': b}
    if p != bet: v['bet'] = p
    s[str(n)] = v; return v

def buyruq_qayta(stem, ns, by):
    """Saqlangan chegaralar bilan rasmlarni qayta chizadi (chegara o'zgarmaydi)."""
    s = soz_yukla(stem); hs = {}
    for n, bet, y0, y1, src in havolalar(stem, by):
        if n in ns and str(n) in s:
            k = s[str(n)]; h = hs.get(src) or hs.setdefault(src, Hujjat(src)); f = nomi(stem, n, bet); e = Image.open(f).size if os.path.exists(f) else None
            print(n, e, chiqar(h, k.get('bet', bet), pymupdf.Rect(k['r']), [pymupdf.Rect(q) for q in k.get('oq', [])], f, k.get('chet', 5), not k.get('ramka')))
def buyruq_avto(stem, by):
    hv = havolalar(stem, by); s = soz_yukla(stem); hs = {}; bel = {}
    for n, bet, y0, y1, src in hv:
        h = hs[src] if src in hs else hs.setdefault(src, Hujjat(src)); H = h.d[bet - 1].rect.height
        bosh = [(q[2] / 100 * H, q[3] / 100 * H) for q in hv if q[1] == bet and q[4] == src and q[0] != n and (q[2], q[3]) != (y0, y1)]
        v = bitta(h, stem, n, bet, y0, y1, s, bosh)
        if v.get('belgi'): bel[n] = v['belgi']
    # bir xil kesma ikki marta ishlatilganmi
    kor = {}
    for n, bet, *_ in hv:
        k = (bet, tuple(s[str(n)]['r']))
        if k in kor and not s[str(n)].get('qol'): bel[n] = (bel.get(n, '') + f' takror={kor[k]}').strip(); s[str(n)]['belgi'] = bel[n]
        kor.setdefault(k, n)
    soz_saqla(stem, s); return len(hv), bel

def bolaklar(t):
    """Tanlash uchun raqamlangan bo'laklar: chizma guruhlari (mayda), yozuvlar, matn qatorlari."""
    g = [('C', r) for r in sorted(birlashtir(t['chiz'], 7, 4), key=lambda r: (round(r.y0 / 12), r.x0)) if r.get_area() > 20]
    ic = lambda r: any(c.contains(r) for _, c in g)
    g += [('Y', r) for r, s in t['bel'] if not ic(r)] + [('M', r) for r, s in t['mat']] + [('K', r) for r, s in t['kol']]
    return g
def buyruq_korish(stem, n, by):
    q = next(x for x in havolalar(stem, by) if x[0] == n); _, bet, y0, y1, src = q
    s = soz_yukla(stem).get(str(n), {}); p = s.get('bet', bet); h = Hujjat(src); t = h.tahlil(p); pg = h.d[p - 1]; z = 1.75
    px = pg.get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=False); im = Image.frombytes('RGB', (px.width, px.height), px.samples); d = ImageDraw.Draw(im)
    try: ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15)
    except Exception: ft = None
    rang = {'C': '#d00000', 'Y': '#0060d0', 'M': '#008040', 'K': '#888888'}
    for i, (k, r) in enumerate(bolaklar(t), 1):
        x = [v * z for v in r]; d.rectangle(x, outline=rang[k], width=2 if k == 'C' else 1); d.text((max(0, x[0] - 2), max(0, x[1] - 15)) if k == 'C' else (max(0, x[0] - 24), x[1]), str(i), fill=rang[k], font=ft)
    if s.get('r'): d.rectangle([v * z for v in s['r']], outline='#ff9900', width=3)
    out = f'/tmp/kesim_{stem}_{n}.png'; im.save(out); print(out, im.size, f'bet {p}, taxmin {y0}-{y1}%, hozirgi kesma to\'q sariq; C qizil=chizma, Y ko\'k=yozuv, M yashil=matn')
def qolda(stem, n, by, rect, oq, chet=5, bet_yangi=None, ramka=False):
    _, bet, y0, y1, src = next(x for x in havolalar(stem, by) if x[0] == n); s = soz_yukla(stem); k = s.get(str(n), {})
    v = {'hint': [bet, y0, y1], 'r': R2(rect), 'oq': [R2(q) for q in oq], 'qol': 1, 'chet': chet}
    if bet_yangi or k.get('bet'): v['bet'] = bet_yangi or k['bet']
    if ramka: v['ramka'] = 1
    s[str(n)] = v; soz_saqla(stem, s); h = Hujjat(src); print(nomi(stem, n, bet), chiqar(h, v.get('bet', bet), pymupdf.Rect(rect), oq, nomi(stem, n, bet), chet, not ramka))
def buyruq_varaq(stem, a, b, out, by):
    hv = [q for q in havolalar(stem, by) if a <= q[0] <= b]; s = soz_yukla(stem); W = 1500; K = 3; cw = W // K
    try: ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17)
    except Exception: ft = None
    kl = []
    for n, bet, *_ in hv:
        im = Image.open(nomi(stem, n, bet)).convert('RGB'); im.thumbnail((cw - 14, 430)); kl.append((n, bet, im))
    y = 0; sat = [];
    for i in range(0, len(kl), K):
        r = kl[i:i + K]; hh = max(x[2].height for x in r) + 30; sat.append((y, r)); y += hh
    c = Image.new('RGB', (W, max(y, 10)), '#c9d3df'); d = ImageDraw.Draw(c)
    for yy, r in sat:
        for j, (n, bet, im) in enumerate(r):
            bl = s.get(str(n), {}); d.text((j * cw + 6, yy + 4), f'#{n} b{bet} {bl.get("belgi", "")}{" QOLDA" if bl.get("qol") else ""}', fill='#7a0000' if bl.get('belgi') else '#102030', font=ft); c.paste(im, (j * cw + 6, yy + 26))
    c.save(out); print(out, c.size, len(kl))

if __name__ == '__main__':
    am, arg = sys.argv[1], sys.argv[2:]; by = navbat()
    kv = dict(x.split('=', 1) for x in arg if '=' in x); arg = [x for x in arg if '=' not in x]
    if am == 'avto':
        for stem in arg: print(stem, *buyruq_avto(stem, by))
    elif am == 'korish': buyruq_korish(arg[0], int(arg[1]), by)
    elif am == 'tanla':
        stem, n = arg[0], int(arg[1]); _, bet, y0, y1, src = next(x for x in havolalar(stem, by) if x[0] == n)
        p = soz_yukla(stem).get(str(n), {}).get('bet', bet); B = bolaklar(Hujjat(src).tahlil(p))
        r = pymupdf.Rect(B[int(arg[2].split(',')[0]) - 1][1]); [r.include_rect(B[int(i) - 1][1]) for i in arg[2].split(',')]
        qolda(stem, n, by, r, [B[int(i) - 1][1] for i in kv.get('oq', '').split(',') if i], float(kv.get('chet', 5)), ramka='ramka' in kv)
    elif am == 'foiz':
        stem, n = arg[0], int(arg[1]); _, bet, y0, y1, src = next(x for x in havolalar(stem, by) if x[0] == n)
        p = soz_yukla(stem).get(str(n), {}).get('bet', bet); R = pymupdf.open(src)[p - 1].rect; f = lambda v: pymupdf.Rect(v[0] / 100 * R.width, v[1] / 100 * R.height, v[2] / 100 * R.width, v[3] / 100 * R.height)
        qolda(stem, n, by, f([float(x) for x in arg[2:6]]), [f([float(v) for v in q.split(':')]) for q in kv.get('oq', '').split(',') if q], float(kv.get('chet', 0)), ramka='ramka' in kv)
    elif am == 'bet':
        stem, n, p = arg[0], int(arg[1]), int(arg[2]); s = soz_yukla(stem); q = next(x for x in havolalar(stem, by) if x[0] == n)
        s[str(n)] = {'hint': [q[1], q[2], q[3]], 'bet': p}; soz_saqla(stem, s); bitta(Hujjat(q[4]), stem, n, q[1], q[2], q[3], s); soz_saqla(stem, s); print(s[str(n)])
    elif am == 'varaq':
        a, b = (arg[1].split('-') + [None])[:2] if len(arg) > 1 and re.match(r'^\d', arg[1]) else (1, 9999)
        out = next((x for x in arg[1:] if x.endswith('.png')), f'/tmp/varaq_{arg[0]}.png'); buyruq_varaq(arg[0], int(a), int(b or a), out, by)
