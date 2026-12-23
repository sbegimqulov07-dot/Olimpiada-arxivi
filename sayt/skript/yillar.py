import re
YIL['25n'] = dict(mas='IChO2025_nazariy_masalalar_UZ.md', yec=None, mm=r'^## (\d+)\. (.+)$', mp=r'^\*\*(\d+\.\d+[a-d]?)\*\*\s*',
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
    M = re.sub(r'^\|\s*\*\*(\d+\.\d+)\*\*\s*\|\s*(.*?)\s*\|\s*([\d.]+ ball)?\s*\|\s*$', lambda x: f"**{x.group(1)}** ({x.group(3) or ''}) {x.group(2)}", M, flags=re.M)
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
    tashla=lambda raq: raq in ('1.5', '3.1', '3.2', '3.4', '4.1', '4.2', '4.3'),
    malumot=(r'^## Fizik doimiylar', r'^## 1-masala'), ulush={1: 11, 2: 11, 3: 11, 4: 11, 5: 11, 6: 11, 7: 11, 8: 11, 9: 12})
