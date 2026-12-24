# HTML ni telefonda o'qishga qulay ko'rinishga keltirish: rasm o'lchami, izohlar, a) b) c) ro'yxatlari, mavzu teglari.
import os, re
from PIL import Image
PT_PX = 1.5   # manbadagi 1 pt → CSS px (11 pt matn ≈ sayt matni kattaligida ko'rinadi)
_kesh = {}
def rasm_olcham(f):
    """(en, bo'y) CSS px da — asl PDF dagi jismoniy o'lcham bo'yicha."""
    k = (f, os.path.getmtime(f))
    if k not in _kesh:
        im = Image.open(f); w, h = im.size; dpi = float((im.info.get('dpi') or (0,))[0] or 0)
        z = dpi / 72 if dpi > 100 else w / 480
        _kesh[k] = (max(24, round(w / z * PT_PX)), max(12, round(h / z * PT_PX)))
    return _kesh[k]
RX_IMG = re.compile(r'<img\b[^>]*?src="([^"]+)"[^>]*>')
def _img(x, ildiz):
    src = x.group(1); alt = re.search(r'alt="([^"]*)"', x.group(0)); alt = alt.group(1) if alt else 'Rasm'
    f = f'{ildiz}/{src}'; o = ''
    if src.endswith('.png') and os.path.exists(f): w, h = rasm_olcham(f); o = f' width="{w}" height="{h}"'
    return f'<img loading="lazy" src="{src}" alt="{alt}"{o}>'
MARKER = r'(?:☐\s*)?(?:<strong>|<em>)?\s*(?:\(?(?:[a-zA-Z]|[ivxIVX]{1,4}|\d{1,2})\)|(?:[a-zA-Z]|[ivxIVX]{1,4}|\d{1,2})[.)](?=\s|<)|☐|□)'
def _ul(x):
    li = re.findall(r'<li>(.*?)</li>', x.group(0), flags=re.S)
    if li and all(re.match(r'\s*(?:<p>)?\s*' + MARKER, i) for i in li): return x.group(0).replace('<ul>', '<ul class="belgili">', 1)
    return x.group(0)
def _qatorla(x):
    """(a) … (b) … (c) … bir qatorda kelsa — har biri yangi qatordan."""
    t = x.group(2)
    if '<br' in t or '<math' in t and len(t) > 1500: return x.group(0)
    hs = re.findall(r'(?:^|\s)(?:<strong>)?\(([a-h])\)(?=\s|<)', t)
    if len(hs) >= 2 and hs == list('abcdefgh')[:len(hs)]:
        t = re.sub(r'\s+((?:<strong>)?\([b-h]\)(?=\s|<))', r'<br>\1', t)
        return x.group(1) + t + '</p>'
    return x.group(0)
IZOH = r"(?:Rasm(?:dagi|ning)? (?:yozuv|izoh|belgi)[^:<]{0,40}|Sxemadagi yozuvlar[^:<]{0,20}|Rasmda|Grafikdagi yozuvlar|Chizmadagi yozuvlar|Diagrammadagi yozuvlar)"
def _izoh(x):
    ich = x.group(1); uz = len(re.sub(r'<[^>]+>', '', ich))
    ich = re.sub(r'^\s*<em>|</em>\s*$', '', ich); ich = re.sub(r'</em>(.*?)<em>', r'<em>\1</em>', ich, flags=re.S)
    if ich.count('<em>') != ich.count('</em>'): ich = re.sub(r'</?em>', '', ich)
    if uz > 230:
        ich = re.sub(rf'^{IZOH}:\s*', '', ich)
        return f'<details class="rasm-izoh"><summary>Rasmdagi yozuvlar tarjimasi</summary>{ich}</details>'
    return f'<p class="rasm-izoh">{ich}</p>'
def _aralash(x):
    """Matn orasidagi rasm: xatboshi ichidan chiqarib, alohida rasm blokiga aylantiradi (teglar buzilmasa)."""
    q = re.split(r'(<img [^>]*>)', x.group(1)); o = []
    for i, z in enumerate(q):
        if i % 2: o.append(f'<figure class="rasm">{z}</figure>'); continue
        z = re.sub(r'^(?:\s*<br\s*/?>)+|(?:<br\s*/?>\s*)+$', '', z.strip())
        if any(len(re.findall(f'<{t}[ >]', z)) != z.count(f'</{t}>') for t in ('em', 'strong', 'sub', 'sup', 'span', 'math', 'a', 'del')): return x.group(0)
        if z.strip(): o.append(f'<p>{z}</p>')
    return ''.join(o)
def bezak(h, ildiz):
    if not h: return h
    h = re.sub(r'<figure class="rasm">(<img[^>]*>)</figure>', r'<p>\1</p>', h)
    h = RX_IMG.sub(lambda x: _img(x, ildiz), h)
    h = re.sub(r'<colgroup>.*?</colgroup>\s*', '', h, flags=re.S)
    h = re.sub(r'<table[^>]*style="[^"]*"', '<table', h)
    h = re.sub(r'(<div class="jadval">)?(<table.*?</table>)', lambda x: x.group(0) if x.group(1) else '<div class="jadval">' + x.group(2) + '</div>', h, flags=re.S)
    h = re.sub(r'(?<!<span class="tenglama">)(<math display="block".*?</math>)', r'<span class="tenglama">\1</span>', h, flags=re.S)
    h = re.sub(r'<p>\s*((?:<img [^>]*>\s*(?:<br\s*/?>\s*)?)+)</p>', lambda x: ''.join(f'<figure class="rasm">{i}</figure>' for i in re.findall(r'<img [^>]*>', x.group(1))), h)
    h = re.sub(r'<p>((?:(?!</?p>).)*?<img (?:(?!</?p>).)*?)</p>', _aralash, h, flags=re.S)
    h = re.sub(rf'<p>(\s*<em>\s*(?:{IZOH}|Rasm osti yozuv)(?:(?!</p>).)*?)</p>', _izoh, h, flags=re.S)
    h = re.sub(r'(?<=</figure>)(\s*)<p>(\s*<em>(?:(?!</p>|</em>).)*?(?:(?:<em>|</em>)(?!</p>)(?:(?!</p>).)*?)?</em>)\s*</p>', lambda x: x.group(1) + _izoh(re.match(r'(.*)', x.group(2), re.S)), h, flags=re.S)
    h = re.sub(r'<p>(?:<em>)?\s*\[?(?:<em>)?(Tarjimon izohi:.*?)\]?(?:</em>)?\s*\]?(?:</em>)?</p>', r'<p class="tarjimon">\1</p>', h, flags=re.S)
    h = re.sub(r'<ul>(?:(?!</?ul>).)*?</ul>', _ul, h, flags=re.S)
    h = re.sub(r'(<p>)(\s*(?:<strong>)?\(a\)(?=\s|<).*?)</p>', _qatorla, h, flags=re.S)
    h = re.sub(r'<p>(?:(?!</p>).)*?</p>', lambda x: re.sub(r'\s+•\s+', '<br>• ', x.group(0)), h, flags=re.S)
    return h

TEG = {'termokimyo': 'termodinamika', 'kislota-asos muvozanati': 'kislota-asos muvozanati', 'kompleks birikmalar': 'koordinatsion kimyo', 'kristallokimyo': 'kristallar va qattiq jism',
       'kristallografiya': 'kristallar va qattiq jism', 'qattiq jism': 'kristallar va qattiq jism', 'organik kimyo': 'organik sintez', 'organik mexanizm': 'mexanizm', 'polimerlar kimyosi': 'polimerlar',
       'kimyoviy bog\'lanish': 'tuzilish va bog\'lanish', 'magnit xossalari': 'tuzilish va bog\'lanish', 'molekula tuzilishi': 'tuzilish va bog\'lanish', 'YaMR': 'spektroskopiya', 'mass-spektrometriya': 'spektroskopiya',
       'yuza kimyosi': 'yuza va nanokimyo', 'nanokimyo': 'yuza va nanokimyo', 'kolloid kimyosi': 'yuza va nanokimyo', 'sirt kimyosi': 'yuza va nanokimyo', 'gaz qonunlari': 'gazlar', 'geterotsikllar': 'organik sintez',
       'izotoplar': 'yadro kimyosi', 'radiokimyo': 'yadro kimyosi', 'eritmalar': 'eritmalar', 'eruvchanlik': 'muvozanat', 'fermentlar': 'biokimyo', 'noorganik kimyo': 'elementlar kimyosi', 'titrlash': 'analitik kimyo'}
TEGLAR = ['analitik kimyo', 'biokimyo', 'elektrokimyo', 'elementlar kimyosi', 'eritmalar', 'fotokimyo', 'gazlar', 'kataliz', 'kinetika', 'kislota-asos muvozanati', 'koordinatsion kimyo', 'kristallar va qattiq jism',
          'kvant kimyosi', 'mexanizm', 'muvozanat', 'organik sintez', 'polimerlar', 'spektroskopiya', 'stereokimyo', 'stexiometriya', 'termodinamika', 'tuzilish va bog\'lanish', 'yadro kimyosi', 'yuza va nanokimyo']
def teg_uz(tt):
    o = []
    for t in tt:
        t = TEG.get(t, t)
        if t not in o: o.append(t)
    return o

def norm(x):
    x = re.sub(r'\\(?:mathrm|text|mathbf|,|;|!|quad|left|right|dfrac|frac)', '', x)
    x = re.sub(r"[*_~^$\\{}\s'‘’ʻ`\"“”«»]", '', x).replace('−', '-').replace('–', '-').replace('—', '-').replace('·', '').replace('⋅', '').lower()
    return x.strip('.,;:')
BOSH = r'(?:☐|□)?\s*\(?\*{0,2}\(?(?:[a-zA-Z]|[ivxIVX]{1,4}|\d{1,2})[).]\)?\*{0,2}\)?\s+'
def _yalang(x): return re.sub(r'^\s*(?:[-*•]\s+)?(?:☐|□)?\s*(?:' + BOSH + r')?', '', x.strip())
def _elementlar(blok):
    """Blokdagi variantlar: har qator bittadan yoki bitta qatorda (a) … (b) … / ☐ … ☐ …"""
    o = []
    for q in blok.strip().split('\n'):
        q = re.sub(r'^\s*[-*•]\s+', '', q.strip())
        if not q: continue
        if q.count('☐') + q.count('□') >= 2: o += [x for x in re.split(r'[☐□]', q) if x.strip()]
        elif len(re.findall(r'(?:^|\s)\*{0,2}\([a-h]\)\*{0,2}(?=\s)', q)) >= 2: o += [x for x in re.split(r'(?:^|\s)\*{0,2}\([a-h]\)\*{0,2}\s', q) if x.strip()]
        elif re.match(r'(?:☐|□)|' + BOSH, q): o.append(q)
        else: return None
    return o or None
def variantsiz(shart, maydonlar):
    """Savoldagi ro'yxat tugmalardagi variantlar bilan aynan bir xil bo'lsa, uni savoldan oladi (ikki marta o'qilmasin)."""
    tn = [f for f in maydonlar if f['tur'] == 'tanlov' and not f.get('oz')]
    if not tn: return shart
    bs = re.split(r'(\n[ \t]*\n)', shart)
    for f in tn:
        V = [norm(_yalang(v)) for v in f['variantlar']]
        if len(V) < 2 or all(len(v) <= 2 for v in V): continue
        for i in range(2, len(bs), 2):
            for j in range(i, len(bs), 2):   # ketma-ket bir nechta blok (har variant alohida xatboshi) ham bo'lishi mumkin
                el = []
                for k in range(i, j + 1, 2):
                    e = _elementlar(bs[k])
                    if e is None: el = None; break
                    el += e
                if el is None: break
                if len(el) == len(V) and sorted(norm(_yalang(x)) for x in el) == sorted(V):
                    qol = bs[:i - 1] + bs[j + 1:]
                    return variantsiz(''.join(qol).strip(), [g for g in maydonlar if g is not f])
    return shart
