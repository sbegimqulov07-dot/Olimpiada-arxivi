import re
YIL['25n'] = dict(mas='IChO2025_nazariy_masalalar_UZ.md', yec=None, yecf='IChO2025_nazariy_yechimlar_UZ.md', mm=r'^## (\d+)\. (.+)$', mp=r'^\*\*(\d+\.\d+[a-d]?)\*\*\s*',
    javobjoy=True, malumot=(r'^### Fizik doimiylar va formulalar', r'^## 1\. '),
    ulush={1: 6, 2: 6.5, 3: 7.5, 4: 6, 5: 6.5, 6: 6, 7: 7, 8: 7.5, 9: 7}, nom={1: 'Izokariofillen, kloven va gumulen'})

def _ball24(x):
    x = re.sub(r'^\s*\((?:\d+(?:\.\d+)?) ball\)\.?\s*', '', x); return re.sub(r'\*\(\d+(?:\.\d+)? ball\)\*', '', x)
YIL['24n'] = dict(mas='IChO2024_nazariy_masalalar_UZ.md', yec='IChO2024_nazariy_yechimlar_UZ.md', mm=r'^## (\d+)-masala\. (?!.*[Jj]avob varaqasi)(.+)$', mstop=r'^###? .*[Jj]avob varaqasi', qisqa=True,
    ym=r'^## (\d+)-masala\. (?!.*[Jj]avob varaqasi)(.+)$', ystop=r'^(?:### Javob varaqasi|###? \d-masala\..*[Jj]avob varaqasi)', mp=r'^\*\*(\d\.\d+)\.?\*\*\s*', yp=r'^(?:### (\d\.\d+)\.?|\*\*(\d\.\d+)\*\*|\|\s*\*\*(\d\.\d+)\*\*)',
    ytol=lambda n, x, t: x.group(1) or x.group(2) or x.group(3), shart=_ball24, kes=True, malumot=(r'^## Doimiylar va formulalar', r'^## Masalalar va baholash'),
    ulush={1: 7.5, 2: 6, 3: 7.5, 4: 6, 5: 6, 6: 6, 7: 7.5, 8: 6, 9: 7.5})

def _tuz23(M, Y):
    Y = Y.replace('## Organik sintezda elektroliz — Yechimlar', '## 9-masala. Organik sintezda elektroliz').replace('## Shveytsariya — farmatsevtika mamlakati — Yechimlar', '## 10-masala. Shveytsariya — farmatsevtika mamlakati')
    return re.sub(r'\n## Javob varaqasi.*', '', M, flags=re.S), Y
YIL['23n'] = dict(mas='IChO2023_nazariy_masalalar_UZ.md', yec='IChO2023_nazariy_yechimlar_UZ.md', mm=r'^## (\d+)-masala\. (.+)$', ym=r'^## (\d+)-masala\. (.+)$', tuzat=_tuz23, qisqa=True, kes=True,
    mp=r'^(?:### (\d+\.\d+)|\*\*(10\.\d)\*\*)\s*', mtol=lambda n, x, t: x.group(1) or x.group(2), yp=r'^(?:### (\d+\.\d+)|\*\*(\d+\.\d+)\*\*)', ytol=lambda n, x, t: x.group(1) or x.group(2), shart=_ball24, malumot=(r'^## Fizik doimiylar', r'^### Aminokislotalar|^## 1-masala'),
    ulush={1: 5, 2: 5, 3: 6, 4: 6, 5: 7, 6: 7, 7: 7, 8: 5, 9: 6, 10: 6})

def _tuz22(M, Y):
    Y = re.sub(r'^## \[Baholash mezoni\] (\d+)-masala\.', r'## \1-masala.', Y, flags=re.M)
    Y = re.sub(r'^## (\d+)-masala\. (.*?)\s*—\s*baholash mezoni\s*$', r'## \1-masala. \2', Y, flags=re.M)
    return M, Y
YIL['22n'] = dict(mas='IChO2022_nazariy_masalalar_UZ.md', yec='IChO2022_nazariy_yechimlar_UZ.md', mm=r'^## (\d+)-masala\. (.+)$', ym=r'^## (\d+)-masala\. (.+)$',
    tuzat=_tuz22, qisqa=True, kes=True, mp=r'^\*\*(\d+\.\d+)\*\*\s*', yp=r'^\*\*(\d+\.\d+)\*\*\s*', shart=_ball24, javobjoy=True,
    malumot=(r'^## Fizik doimiylar va tenglamalar', r'^## 1-masala'), ulush={1: 9, 2: 11, 3: 14, 4: 16, 5: 15, 6: 7, 7: 9, 8: 10, 9: 9})

_N21 = {'Ruxning oksidlanish-qaytarilish kimyosi': 4, 'Sirli kremniy': 5, "O'tish metallarining qattiq jismlar kimyosi": 6, 'Q7. Benzoid bo\'lmagan aromatiklik bilan o\'yin': 7, 'Q8. Dinamik organik molekulalar va ularning xiralligi': 8}
def _tuz21(M, Y):
    for nom, n in _N21.items(): Y = Y.replace(f'\n## {nom}\n', f'\n## {n}-masala. {nom}\n')
    M = M.replace('## 5-masala. Sirli kremniy (davomi)', '### (davomi)')
    return M, Y
YIL['21n'] = dict(mas='IChO2021_nazariy_masalalar_UZ.md', yec='IChO2021_nazariy_yechimlar_UZ.md', mm=r'^## (\d+)-masala\. (.+)$', ym=r'^## (\d+)-masala\. (.+)$',
    tuzat=_tuz21, qisqa=True, kes=True, mp=r'^(?:\*\*([ABC]\.\d+)\*\*|### ([ABC]\.\d+)\.?)\s*(?=\(|\*|[A-Z0-9$*]|$)', yp=r'^(?:\*\*([ABC]\.\d+)\*\*|### ([ABC]\.\d+)\.?)\s*',
    mtol=lambda n, x, t: f'{n}.{x.group(1) or x.group(2)}', ytol=lambda n, x, t: f'{n}.{x.group(1) or x.group(2)}', shart=_ball24, javobjoy=True,
    malumot=(r'^## Fizik doimiylar va tenglamalar', r'^## 1-masala'), ulush={1: 9, 2: 12, 3: 10, 4: 12, 5: 12, 6: 13, 7: 10, 8: 12, 9: 10})

def _tuz20(M, Y):
    M = re.sub(r'^\|\s*\*\*(\d+\.\d+)\*\*\s*\|\s*(.*?)\s*\|\s*([\d.]+ ball)?\s*\|\s*$', lambda x: f"**{x.group(1)}** ({x.group(3) or ''}) {x.group(2)}\n", M, flags=re.M)
    M = re.sub(r'^\|\s*\|\s*\|\s*\|?\s*$|^\|[-: |]+\|\s*$', '', M, flags=re.M)
    return M, Y
YIL['20n'] = dict(tuzat=_tuz20, mas='IChO2020_nazariy_masalalar_UZ.md', yec='IChO2020_nazariy_yechimlar_UZ.md', mm=r'^## (\d+)-masala\. (.+)$', ym=r'^## (\d+)-masala\. (.+)$',
    qisqa=True, kes=True, mp=r'^\*\*(\d+\.\d+)\.?\*\*\s*', yp=r'^\*\*(\d+\.\d+)\.?\*\*\s*', shart=_ball24, javobjoy=True,
    malumot=(r'^## Fizik doimiylar va tenglamalar', r'^## 1-masala'), ulush={1: 11, 2: 12, 3: 10, 4: 11, 5: 11, 6: 15, 7: 10, 8: 10, 9: 10})

_RX19 = r'^## (?:Masala T(\d+)|T(\d+) masala)\. (.+)$'
def _n19(x): return int(x.group(1) or x.group(2))
YIL['19n'] = dict(mas='IChO2019_nazariy_masalalar_UZ.md', yec='IChO2019_nazariy_yechimlar_UZ.md', mm=_RX19, ym=_RX19, bolaknom=3,
    qisqa=True, kes=True, mp=r'^(?:\*\*(\d+)\.\*\*|(\d{1,2})\.(?= \S))\s*', yp=r'^(?:\*\*(\d+)\.\*\*|(\d{1,2})\.(?= \S))\s*',
    mtol=lambda n, x, t: f"{n}.{x.group(1) or x.group(2)}", ytol=lambda n, x, t: f"{n}.{x.group(1) or x.group(2)}",
    shart=_ball24, javobjoy=True, malumot=(r'^## Fizik doimiylar va tenglamalar', r'^## Davriy jadval'),
    ulush={1: 9, 2: 11, 3: 9, 4: 12, 5: 12, 6: 12, 7: 11, 8: 12, 9: 12})

YIL['18n'] = dict(mas='IChO2018_nazariy_masalalar_UZ.md', yec='IChO2018_nazariy_yechimlar_UZ.md', mm=r'^## (\d+)-masala\. (.+)$', ym=r'^## (\d+)-masala\. (.+)$',
    qisqa=True, kes=True, mp=r'^\*\*(\d+\.\d+)\*\*\s*', yp=r'^\*\*(\d+\.\d+)\*\*\s*', shart=_ball24, javobjoy=True,
    malumot=(r'^## Fizik doimiylar va tenglamalar', r'^## 1-masala'), ulush={1: 13, 2: 12, 3: 12, 4: 12, 5: 13, 6: 12, 7: 13, 8: 13})

YIL['15n'] = dict(mas='IChO2015_nazariy_masalalar_UZ.md', yec='IChO2015_nazariy_yechimlar_UZ.md', mm=r'^## (\d+)-masala\. (.+)$', ym=r'^## (\d+)-masala\. (.+)$',
    qisqa=True, kes=True, mp=r'^(?:\*\*(\d+(?:\.\d+)?)\.?\*\*|(\d+(?:\.\d+)?)\.(?= \S))\s*', yp=r'^(?:\*\*(\d+(?:\.\d+)?)\.?\*\*|(\d+(?:\.\d+)?)\.(?= \S))\s*',
    mtol=lambda n, x, t: f"{n}.{x.group(1) or x.group(2)}", ytol=lambda n, x, t: f"{n}.{x.group(1) or x.group(2)}", shart=_ball24, javobjoy=True,
    malumot=(r'^## Fizik doimiylar', r'^## 1-masala'), ulush={1: 12, 2: 13, 3: 12, 4: 12, 5: 13, 6: 12, 7: 13, 8: 13})

def _tol14(n, x, t):
    raw = x.group(1) or x.group(2)
    return raw if re.fullmatch(rf'{n}[a-z]', raw) else f'{n}.{raw}'

YIL['14n'] = dict(mas='IChO2014_nazariy_masalalar_UZ.md', yec='IChO2014_nazariy_yechimlar_UZ.md', mm=r'^## (\d+)-masala\. (.+)$', ym=r'^## (\d+)-masala\. (.+)$',
    qisqa=True, kes=True, mp=r'^(?:\*\*(\d+(?:\.\d+)?[a-z]?)\.?\*\*|(\d+(?:\.\d+)?[a-z]?)\.(?= \S))\s*', yp=r'^(?:\*\*(\d+(?:\.\d+)?[a-z]?)\.?\*\*|(\d+(?:\.\d+)?[a-z]?)\.(?= \S))\s*',
    mtol=_tol14, ytol=_tol14, shart=_ball24, javobjoy=True,
    tashla=lambda raq, h: raq in ('1.5', '3.1', '3.2', '3.4', '4.1', '4.2', '4.3'),
    malumot=(r'^## Fizik doimiylar', r'^## 1-masala'), ulush={1: 11, 2: 11, 3: 11, 4: 11, 5: 11, 6: 11, 7: 11, 8: 11, 9: 12})

def _bir13(raq, tana):
    ps = re.split(r'\n\s*\n', tana.strip('\n'))
    if not ps: return '', '', ''
    q, rest = ps[0], ps[1:]
    last = -1
    for i, p in enumerate(rest):
        if re.search(r'\d\s*ball', p): last = i
    if last < 0: return q, '\n\n'.join(rest), ''
    return q, '\n\n'.join(rest[:last + 1]), '\n\n'.join(rest[last + 1:])

YIL['13n'] = dict(mas='IChO2013_nazariy_masalalar_va_yechimlar_UZ.md', yec=None, mm=r'^## (\d+)-masala\. (.+)$', ym=r'^## (\d+)-masala\. (.+)$',
    bir=_bir13, kes=False, mp=r'^(?:\*\*(\d+[a-z]?)\.\*\*|(\d+[a-z]?)\.(?= \S))\s*', mtol=lambda n, x, t: f'{n}.{x.group(1) or x.group(2)}', shart=_ball24,
    malumot=(r'^## Fizik doimiylar', r'^## 1-masala'), ulush={1: 8, 2: 7, 3: 8, 4: 6, 5: 7, 6: 7, 7: 8, 8: 9})

_S12 = {}
def _tol12(n, x, t):
    k = (n, id(t))
    if x.re.groups > 2 and x.group(1) and len(x.group(1)) == 1 and x.group(0).startswith('###'):
        _S12[k] = x.group(1); return f'{n}.{x.group(1)}'
    g = next((v for v in x.groups() if v), '')
    if re.fullmatch(r'[a-h]', g):
        _S12[k] = g; return f'{n}.{g}'
    sec = _S12.get(k)
    return f'{n}{sec}.{g}' if sec else f'{n}.{g}'

YIL['12n'] = dict(mas='IChO2012_nazariy_masalalar_UZ.md', yec='IChO2012_nazariy_yechimlar_UZ.md',
    mm=r'^## (\d+)-[mM][aA][sS][aA][lL][aA].*$', ym=r'^## (\d+)-[mM][aA][sS][aA][lL][aA].*$', bolaknom=None,
    qisqa=False, kes=True, mp=r'^(?:### ([a-z])\.\s|\*\*([a-z]+)\.\*\*|([ivx]+)\.(?= \S))', mtol=_tol12, ytol=_tol12, shart=_ball24, javobjoy=True,
    tashla=lambda raq, h: bool(re.fullmatch(r'\d+\.[a-z]', raq)) and any(r.startswith(raq.replace('.', '') + '.') for r in h),
    nom={1: 'Bor birikmalari', 2: 'Platina(II) birikmalari va trans-effekt', 3: 'Tiomolibdat muvozanatlari',
         4: "YBCO — yuqori haroratli o'tkazgich", 5: "DNK ni alkillovchi agentlar", 6: "Vareniklin sintezi",
         7: "Sun'iy fermentlar va Diels-Alder reaksiyasi", 8: 'Qutidagi elektronlar: benzoldan grafengacha'},
    malumot=(r'^## Fizik doimiylar', r'^## Davriy jadval'), ulush={1: 7.5, 2: 7.8, 3: 7.5, 4: 7.8, 5: 7.0, 6: 6.6, 7: 7.5, 8: 8.3})

_RX11a = re.compile(r"(chizing|yozing|aniqlang|ko'rsating|tushuntiring|hisoblang|taklif qiling)\.")
_RX11 = re.compile(r"(chizing|yozing|aniqlang|ko'rsating|tushuntiring|hisoblang|taklif qiling|tanlang|belgilang)\.\s*$")

def _tuz11(M, Y):
    qat, n, harf = [], 0, 0
    for q in M.split('\n'):
        g = re.match(r'^## (\d+)-masala', q)
        if g: n, harf = int(g.group(1)), 0
        if n >= 7 and (_RX11.search(q) or (q.startswith('**') and _RX11a.search(q))) and not re.match(r'^\*\*[a-z]+\.\*\*', q):
            q = f"**{chr(97 + harf)}.** " + q; harf += 1
        qat.append(q)
    return '\n'.join(qat), Y

YIL['11n'] = dict(tuzat=_tuz11, mas='IChO2011_nazariy_masalalar_va_yechimlar_UZ.md', yec=None,
    mm=r'^## (\d+)-masala.*$', ym=r'^## (\d+)-masala.*$', bolaknom=None, bir=_bir13, kes=False,
    mp=r'^(?:\*\*([a-z]+)\.\*\*|([ivx]+)\.(?= \S))', mtol=_tol12, shart=_ball24,
    tashla=lambda raq, h: bool(re.fullmatch(r'\d+\.[a-z]', raq)) and any(r.startswith(raq.replace('.', '') + '.') for r in h),
    nom={1: "Azot oksidlari kinetikasi", 2: "Suvsiz ammiak — muqobil yoqilg'i", 3: "Ikki atomli molekulaning energiyasi",
         4: "Vodorod energiya tashuvchi sifatida", 5: "Politazot birikmalar", 6: "Oltinni sianidsiz ajratib olish",
         7: "Karbashakar sintezi", 8: "Klik-kimyo"},
    malumot=(r'^### Doimiylar va formulalar', r'^## 1-masala'),
    ulush={1: 7.0, 2: 7.0, 3: 8.0, 4: 9.0, 5: 7.0, 6: 7.0, 7: 8.5, 8: 8.0})

YIL['10n'] = dict(mas='IChO2010_nazariy_masalalar_va_yechimlar_UZ.md', yec=None,
    mm=r'^## (\d+)-masala.*$', ym=r'^## (\d+)-masala.*$', bolaknom=None, bir=_bir13, kes=False,
    mp=r'^\*\*([a-z])\)\*\*\s*', mtol=lambda n, x, t: f'{n}.{x.group(1)}', shart=_ball24,
    nom={1: "Rayleigh va argonning kashf etilishi", 2: "Ishqoriy metall galogenidlari va Solvay jarayoni",
         3: "Kimyoviy kislorod sarfi (KKS)", 4: "Litiy-ionli akkumulyator", 5: "Fotoelektron spektroskopiya",
         6: "Izomer organik birikmalar", 7: "Tetrodotoksin — fugu zahari", 8: "Eterifikatsiya va makrotsikllar",
         9: "α-Siklodekstrin"},
    malumot=(r'^### Doimiylar va formulalar', r'^## 1-masala'),
    ulush={1: 8, 2: 6, 3: 7, 4: 6, 5: 7, 6: 6, 7: 8, 8: 7, 9: 8})

def _bir08(raq, tana):
    m = re.search(r'^\*(Baholash mezoni|Yechim)', tana, re.M)
    if m: return tana[:m.start()].rstrip(), tana[m.start():].strip(), ''
    return _bir13(raq, tana)

def _tuz08(M, Y):
    M = M.replace('Quyidagi reaksiya sxemasida berilgan', 'a) Quyidagi reaksiya sxemasida berilgan')
    return M, Y

YIL['08n'] = dict(tuzat=_tuz08, mas='IChO2008_nazariy_va_amaliy_masalalar_yechimlar_UZ.md', yec=None,
    mm=r'^## (\d+)-masala.*$', ym=r'^## (\d+)-masala.*$', bolaknom=None, bir=_bir08, kes=False,
    mstop=r'^# 40-Xalqaro kimyo olimpiadasi', mp=r'^([a-z])\)\s+', mtol=lambda n, x, t: f'{n}.{x.group(1)}', shart=_ball24,
    nom={1: "Noma'lum kislotani aniqlash", 2: "Naftalindan azulengacha: A–H", 3: "Vinpocetin va uning metabolitlari",
         4: "Epoksidlarning ochilishi", 5: "Bariy birikmalari A–F", 6: "Gaz gidratlari (klatratlar)",
         7: "Ditionat ioni kimyosi", 8: "Ce(III) eritmasining fotokimyosi", 9: "Talliy va yod birikmalari"},
    malumot=(r'^## Doimiylar va formulalar', r'^## 1-masala'),
    ulush={1: 6, 2: 7, 3: 6, 4: 6, 5: 7, 6: 7, 7: 8, 8: 7, 9: 6})

def _tuz07(M, Y):
    g = re.search(r'^# NAZARIY TUR$', M, re.M)
    i = g.start()
    return M[:i], (Y or M)[i:]

YIL['07n'] = dict(tuzat=_tuz07, mas='IChO2007_nazariy_va_amaliy_masalalar_yechimlar_UZ.md',
    yec='IChO2007_nazariy_va_amaliy_masalalar_yechimlar_UZ.md',
    mm=r'^## (\d+)-masala\. (.+)$', ym=r'^## (\d+)-masala\. (.+)$', qisqa=True, kes=True,
    mstop=r'^# NAZARIY TUR$', ystop=r'^# AMALIY TUR$',
    mp=r'^\*\*(\d+\.\d+(?:\.\d+)?)\.?\*\*\s*', yp=r'^### (\d+\.\d+(?:\.\d+)?)\.?\s*', shart=_ball24, javobjoy=True,
    malumot=(r'^## Doimiylar va foydali formulalar', r'^## 1-masala'),
    ulush={1: 12, 2: 12, 3: 12, 4: 12, 5: 13, 6: 13, 7: 13, 8: 13})

_BIR04 = ('1.2', '3.4', '5.4', '5.5')
def _tuz04(M, Y):
    g = re.search(r'^## 1-masala\. Yechimlar', M, re.M)
    q, y = M[:g.start()], (Y or M)[g.start():]
    def f(x):
        n, h, qol = x.group(1), x.group(2), x.group(3)
        if n not in _BIR04: return x.group(0)
        return f'### {n} {qol}' if h == 'a' else f'**{h}) {qol}**'
    y = re.sub(r'^### (\d+\.\d+) ([a-z])\)\s*(.*)$', f, y, flags=re.M)
    return q, y

YIL['04n'] = dict(tuzat=_tuz04, mas='IChO2004_nazariy_va_amaliy_masalalar_yechimlar_UZ.md',
    yec='IChO2004_nazariy_va_amaliy_masalalar_yechimlar_UZ.md',
    mm=r'^## (\d+)-masala: (.+)$', ym=r'^## (\d+)-masala\. (?:Yechimlar|Javob varaqasi)', qisqa=True, kes=True,
    ystop=r'^# 36-Xalqaro kimyo olimpiadasi \(IChO\): amaliy',
    mp=r'^### (\d+\.\d+(?:\s*[a-z]\))?)', yp=r'^### (\d+\.\d+(?:\s*[a-z]\))?)',
    mtol=lambda n, x, t: re.sub(r'\s*([a-z])\)', r'\1', x.group(1)), ytol=lambda n, x, t: re.sub(r'\s*([a-z])\)', r'\1', x.group(1)),
    shart=_ball24, javobjoy=True,
    ym2=r'^## (\d+)-masala\. Javob varaqasi',
    malumot=(r'^## Doimiylar va foydali formulalar', r'^## 1-masala'),
    ulush={1: 24, 2: 23, 3: 20, 4: 20, 5: 18, 6: 20, 7: 21, 8: 22})

_N02 = {('I', 1): 1, ('I', 2): 2, ('II', 1): 3, ('II', 2): 4, ('II', 3): 5,
        ('III', 1): 6, ('III', 2): 7, ('IV', 1): 8, ('IV', 2): 9, ('IV', 3): 10}
_NOM02 = {1: 'Hayotingizdagi kislorod', 2: 'Tabiatda azotning aylanishi', 3: 'Inulin', 4: 'Metanol ishlab chiqarish',
          5: 'Aramidlar', 6: 'Membranalardagi fosfolipidlar', 7: 'Glutation', 8: 'Yoritish lampalari',
          9: 'Qizil yoqut', 10: 'Tortuv akkumulyatorlari'}

def _tuz02(M, Y):
    g = list(re.finditer(r'^## I mavzu', M, re.M))
    i = g[1].start()
    q, y = M[:i], (Y or M)[i:]
    def f(x):
        k = _N02.get((x.group(1), int(x.group(2))))
        return f'## {k}-masala. {_NOM02[k]}' if k else x.group(0)
    rx = r'^## (?:Masala )?([IVX]+)-(\d+)[ -]masala?\.?.*$|^## Masala ([IVX]+)-(\d+)\..*$'
    def f2(x):
        a = x.group(1) or x.group(3); b = x.group(2) or x.group(4)
        k = _N02.get((a, int(b)))
        return f'## {k}-masala. {_NOM02[k]}' if k else x.group(0)
    q = re.sub(rx, f2, q, flags=re.M); y = re.sub(rx, f2, y, flags=re.M)
    return q, y

YIL['02n'] = dict(tuzat=_tuz02, mas='IChO2002_nazariy_va_amaliy_masalalar_yechimlar_UZ.md',
    yec='IChO2002_nazariy_va_amaliy_masalalar_yechimlar_UZ.md',
    mm=r'^## (\d+)-masala\. (.+)$', ym=r'^## (\d+)-masala\. (.+)$', qisqa=True, kes=True,
    ystop=r'^## 34-Xalqaro kimyo olimpiadasi laboratoriya|^## AMALIY TUR',
    mp=r'^(?:### [IVX]+-\d+-(\d+)\s*$|\*\*[IVX]+-\d+-(\d+)(?:\s*\([a-z]\))?\*\*)', yp=r'^(?:### [IVX]+-\d+-(\d+)\s*$|\*\*[IVX]+-\d+-(\d+)(?:\s*\([a-z]\))?\*\*)',
    mtol=lambda n, x, t: f'{n}.{x.group(1) or x.group(2)}', ytol=lambda n, x, t: f'{n}.{x.group(1) or x.group(2)}',
    shart=_ball24, javobjoy=True,
    ulush={k: 6 for k in range(1, 11)})

def _tuz01(M, Y):
    g = list(re.finditer(r'^\*\*1\.4\*\*', M, re.M))
    if len(g) > 1:
        i = g[1].start(); M = M[:i] + '**1.5**' + M[i + 7:]
    return M, Y

YIL['01n'] = dict(tuzat=_tuz01, mas='IChO2001_nazariy_va_amaliy_masalalar_yechimlar_UZ.md', yec=None,
    mm=r'^## (?:33-IChO, )?(\d+)-masala\.?\s*(.*)$', ym=r'^## (?:33-IChO, )?(\d+)-masala\.?\s*(.*)$',
    bir=_bir13, kes=False, mstop=r'^## 33-Xalqaro kimyo olimpiadasi — Amaliy tur',
    mp=r'^\*\*(\d+\.\d+)\*\*\s*', mtol=lambda n, x, t: x.group(1), shart=_ball24,
    nom={4: "Keraladagi plyaj qumi minerali"},
    malumot=(r"^## Ba'zi foydali ma'lumotlar", r'^## 1-masala'),
    ulush={1: 7, 2: 7, 3: 8, 4: 9, 5: 11, 6: 10, 7: 9})

def _tuz05(M, Y):
    Y = re.sub(r'^\*\*(8)-(\d+)\*\*', lambda x: f'### {x.group(1)}-{x.group(2)}', Y, flags=re.M)
    Y = re.sub(r'^### (\d+)([A-Z]?)-1\b', lambda x: (f'## {x.group(1)}-masala\n\n' if (x.group(2) in ('', 'A')) else '') + f'### {x.group(1)}{x.group(2)}-1', Y, flags=re.M)
    return M, Y

YIL['05n'] = dict(tuzat=_tuz05, mas='IChO2005_ilova1_UZ.md', yec='IChO2005_ilova3_UZ.md',
    mm=r'^## (\d+)-masala[:.] (.+)$', ym=r'^## (\d+)-masala$', bolaknom=None, qisqa=True, kes=True,
    mp=r'^\*\*(\d+)([A-Z]?)-(\d+)\.?\*\*\s*', yp=r'^### (\d+)([A-Z]?)-(\d+)\b',
    mtol=lambda n, x, t: f'{x.group(1)}{x.group(2)}.{x.group(3)}', ytol=lambda n, x, t: f'{x.group(1)}{x.group(2)}.{x.group(3)}',
    shart=_ball24, javobjoy=True,
    malumot=(r"^## Fundamental doimiylar", r'^## 1-masala'),
    ulush={1: 38, 2: 48, 3: 40, 4: 40, 5: 25, 6: 40, 7: 40, 8: 40})
