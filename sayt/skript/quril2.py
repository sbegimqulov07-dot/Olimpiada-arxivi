# asos + kalit → sayt ma'lumoti. Foydalanish: python3 quril2.py 25n /home/claude/kimyo-mock/icho
import glob, json, os, re, shutil, subprocess, sys, hashlib, html as H
kod, chiqish = sys.argv[1], sys.argv[2]
B = '/home/claude/icho'
sys.path.insert(0, B + '/skript')
from kalit_dsl import javob_yasa
from bezak import bezak, teg_uz, variantsiz
asos = json.load(open(f'{B}/out/asos_{kod}.json', encoding='utf-8')); yil = asos['yil']; tur = asos['tur']
kf = f'{B}/kalit/{kod}.py'
KG = {'KOD': kod}; exec(compile(open(B + '/skript/kalit_dsl.py').read() + '\n' + open(kf, encoding='utf-8').read(), kf, 'exec'), KG); K = KG['K']
MANBA = KG.get('MANBA', '')
ROOT = f'/root/olimpiada/Olimpiada_arxivi_UZ/IChO/{yil}'
img_dir = f'{chiqish}/img/{kod}'; shutil.rmtree(img_dir, ignore_errors=True); os.makedirs(img_dir)
muammo = []
EXT = 'markdown-footnotes-inline_notes+tex_math_dollars+subscript+superscript+pipe_tables+hard_line_breaks-yaml_metadata_block-smart-implicit_figures'
MASP = asos.get('mas', '').replace('.md', '_rasmlar'); YECP = asos.get('yec', '').replace('.md', '_rasmlar')
def rasm(x):
    alt, yol = x.group(1), x.group(2)
    f = f'{ROOT}/{yol}'
    if not os.path.exists(f): muammo.append('rasm yo\'q: ' + yol); return f'*[Rasm: {alt}]*'
    pap = yol.split('/')[0]; pre = 'y_' if pap == YECP and YECP != MASP else 'm_' if pap == MASP else 'd_'
    nom = pre + os.path.basename(yol)
    if not os.path.exists(f'{img_dir}/{nom}'): shutil.copy(f, f'{img_dir}/{nom}'); os.utime(f'{img_dir}/{nom}')
    return f'![{alt}](img/{kod}/{nom})'
def rasm_raqam(x):
    """{{rasm:y23}} — yechimlar faylidagi 23-rasm, {{rasm:m5}} — masalalar faylidagi 5-rasm; {{rasm:y23|izoh}}"""
    pap = YECP if x.group(1) == 'y' else MASP; g = glob.glob(f'{ROOT}/{pap}/r{int(x.group(2)):03d}_b*.png')
    if not g: muammo.append('rasm raqami topilmadi: ' + x.group(0)); return ''
    return f'\n\n![{(x.group(3) or "Rasm").strip("|")}]({pap}/{os.path.basename(g[0])})\n\n'
def smi(x):
    from rdkit import Chem
    from rdkit.Chem.Draw import rdMolDraw2D
    q = x.group(1).split('|'); mol = Chem.MolFromSmiles(q[0]); lab = q[1] if len(q) > 1 else ''
    if mol is None: raise SystemExit('SMILES xato: ' + q[0])
    n = mol.GetNumHeavyAtoms(); w = min(520, 150 + 14 * n); h = min(330, 120 + 7 * n)
    d = rdMolDraw2D.MolDraw2DSVG(w, h); o = d.drawOptions(); o.addStereoAnnotation = False; o.fixedBondLength = 26; o.padding = 0.06
    rdMolDraw2D.PrepareAndDrawMolecule(d, mol, legend=''); d.FinishDrawing()
    nom = 's_' + hashlib.md5(q[0].encode()).hexdigest()[:10] + '.svg'
    open(f'{img_dir}/{nom}', 'w').write(d.GetDrawingText())
    return f'\n\n![{lab or "Tuzilish"}](img/{kod}/{nom})\n\n'
KESH = {}
# pandoc natijalari diskda saqlanadi — qayta qurish tez bo'lishi uchun
KF = f'/home/claude/icho/kesh/{kod}.json'; os.makedirs(os.path.dirname(KF), exist_ok=True)
try: PK = json.load(open(KF, encoding='utf-8'))
except Exception: PK = {}
PY = {}
def kodsiz(x):
    """Tarjimada chekinish bilan yozilgan oddiy matn "kod" bo'lib qolmasin (ro'yxat ichidagi chekinishga tegilmaydi)."""
    out = []; royxat = fens = False
    for q in x.split('\n'):
        if q.lstrip().startswith('```'): fens = not fens
        elif not fens and q.strip() and not q[0].isspace(): royxat = bool(re.match(r'(?:[-*+]|\(?[0-9A-Za-z]{1,4}[.)])\s', q))
        elif not fens and not royxat and re.match(r'(?: {4,}|\t)\S', q): q = q.lstrip()
        out.append(q)
    return '\n'.join(out)
def pandoc(x):
    x = kodsiz(x)
    x = re.sub(r'^(\s*(?:[-*]\s+)?(?:\(?[A-Za-z0-9]{1,3}[).]\s+)?)\[([^\]\n]*)\]:', r'\1\\[\2\\]:', x, flags=re.M)   # «[H+]: …» havola ta'rifi emas
    k = hashlib.md5((EXT + x).encode()).hexdigest()
    if k not in PK:
        r = subprocess.run(['pandoc', '-f', EXT, '-t', 'html5', '--mathml', '--wrap=none'], input=x, capture_output=True, text=True, check=True)
        if r.stderr.strip(): muammo.append('pandoc: ' + r.stderr.strip()[:160])
        PK[k] = r.stdout.strip()
    PY[k] = PK[k]; return PK[k]
def html(md):
    if not md or not md.strip(): return ''
    if md in KESH: return KESH[md]
    x = re.sub(r'<!--.*?-->|\[\[RASM:[^\]]*\]\]|^>\s?', '', md, flags=re.S | re.M)
    x = re.sub(r'‹([my])(\d+)(?: b\d+)?›', r'{{rasm:\1\2}}', x)
    x = re.sub(r'\{\{rasm:([my])(\d+)(\|[^}]*)?\}\}', rasm_raqam, x)
    x = re.sub(r'!\[([^\]]*)\]\(((?!img/)[^)]+)\)', rasm, x)
    x = re.sub(r'\{\{smi:(.*?)\}\}', smi, x)
    x = re.sub(r'([^\n|])\n(\|)', r'\1\n\n\2', x)
    x = re.sub(r'^(\s*[-*•]\s+)(\(?(?:[a-zA-Z]|[ivx]{1,4}|\d{1,2}))([.)])(?=\s)', r'\1\2\\\3', x, flags=re.M)
    h = pandoc(x).replace('<img ', '<img loading="lazy" ')
    h = h.replace('<table', '<div class="jadval"><table').replace('</table>', '</table></div>')
    h = bezak(re.sub(r'<(h\d) id="[^"]*"', r'<\1', h), chiqish)
    KESH[md] = h
    return h
def ichki(md):
    md = re.sub(r'^(\d+)([.)])', r'\1\\\2', md); md = re.sub(r'^\((\w+)\)', r'\\(\1\\)', md); md = re.sub(r'^(\w)\)', r'\1\\)', md)
    return re.sub(r'^<p>|</p>$', '', html(md))
PAST = str.maketrans('0123456789+-−', '₀₁₂₃₄₅₆₇₈₉₊₋₋'); UST = str.maketrans('0123456789+-−', '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻')
def birlik_uz(x):
    x = re.sub(r'\^(-?\d+)\^?', lambda q: q.group(1).translate(UST), x)
    x = re.sub(r'~([^~]+)~', lambda q: q.group(1).translate(PAST), x)
    return x.replace('*', '')
def oddiy(x):
    x = re.sub(r'~([^~]+)~', lambda q: q.group(1).translate(PAST), x); x = re.sub(r'\^([^^]+)\^', lambda q: q.group(1).translate(UST), x)
    return re.sub(r'[*$]', '', x)
def takrormi(y, j):
    """To'liq yechim rasmiy javobning o'zidan iboratmi (rasmlari bir xil, matni qisqa)?"""
    ry = set(re.findall(r'src="([^"]+)"', y)); my = re.sub(r'\s+', ' ', re.sub(r'<annotation.*?</annotation>|<[^>]+>', ' ', y)).strip()
    return ry <= set(re.findall(r'src="([^"]+)"', j)) and len(my) < (170 if ry else 60)
chiqdi = {'yil': yil, 'tur': tur, 'kod': kod, 'malumot': html(asos.get('malumot_md', '')), 'masalalar': []}
ishlatildi = set()
for m in asos['masalalar']:
    pp = []
    for p in m['punktlar']:
        a = K.get(p['raqam'])
        if not a: muammo.append(p['kod'] + ': kalit yo\'q'); continue
        ishlatildi.add(p['raqam'])
        if a.get('shart_q'): p['shart_md'] += '\n\n' + a['shart_q'].replace('RASM(', f'![Javob varaqasidan](').strip()
        p['shart_md'] = variantsiz(p['shart_md'], a['maydonlar'])
        for _k in ('shart_md', 'yechim_md'): p[_k] = re.sub(r'^\s*\*\*\s*' + re.escape(p['raqam']) + r'\.?\s*\*\*\s*', '', p[_k])   # raqam kartochka boshida bor
        p['shart_md'] = re.sub(r'\s*\*{0,2}Javob varaqasidagi variantlar:?\*{0,2}:?\s*$', '', p['shart_md'])   # ro'yxat tugmalarga ko'chgan
        p['shart_md'] = re.sub(r'Javob varaqasidagi variantlar(:?)', r'Variantlar\1', p['shart_md'])
        ball = a.get('ball') or round(sum(f['ball'] for f in a['maydonlar']), 2)
        yech = a.get('yechim') or p['yechim_md']; kes = a.get('yechim_kesish')
        if kes:
            i = yech.find(kes)
            if i > 0: yech = yech[:i]
            else: muammo.append(p['kod'] + ': kesish topilmadi')
        if not yech.strip(): muammo.append(p['kod'] + ': yechim yo\'q')
        jav = a.get('javob_md') or javob_yasa(a['maydonlar'])
        jav_h = a.get('javob_md') or javob_yasa([f for f in a['maydonlar'] if f['tur'] != 'matn'])
        may = []
        for f in a['maydonlar']:
            f = dict(f)
            if f['tur'] == 'matn': f['kutilgan'] = html(f.pop('kutilgan_md'))
            if f['tur'] == 'tanlov':
                f['variantlar_html'] = [ichki(v) for v in f['variantlar']]
                xom = f['variantlar']; V = [oddiy(v) for v in xom]; V = V if len(set(V)) == len(V) else xom   # faqat belgisi bilan farqlansa («3» va «3*») asl yozuvi qoladi
                f['togri'] = [V[xom.index(v)] for v in f['togri']]; f['variantlar'] = V
                if max(len(re.sub(r'<annotation.*?</annotation>|<[^>]+>', '', v)) for v in f['variantlar_html']) > 26: f['uzun'] = True
            if f.get('birlik'): f['birlik'] = birlik_uz(f['birlik'])
            f['nomi_html'] = ichki(f['nomi']); f['nomi'] = oddiy(f['nomi'])
            may.append(f)
        rub = a.get('rubrika') or [{'ball': f['ball'], 'matn': f['nomi']} for f in a['maydonlar']]
        if abs(sum(r['ball'] for r in rub) - ball) > 0.02: muammo.append(f"{p['kod']}: rubrika {sum(r['ball'] for r in rub)} ≠ {ball}")
        kq = a.get('kalit_qadam')
        if kq:
            # to'g'ri javob doim birinchi turmasligi uchun aralashtirish (barqaror)
            v = kq['variantlar']; g = kq['togri']; j = int(hashlib.md5(p['kod'].encode()).hexdigest(), 16) % len(v)
            v = v[:]; tog = v.pop(g); v.insert(j, tog)
            kq = {'savol': html(kq['savol']), 'variantlar': [html(x) for x in v], 'togri': j}
        pp.append({'kod': p['kod'], 'raqam': p['raqam'], 'ball': ball, 'asl_bet': p['asl_bet'], 'kontekst': html(p['kontekst_md']),
            'shart': html(p['shart_md']), 'yechim': html(yech), 'maydonlar': may, 'javob': html(jav_h),
            'rubrika': [{'ball': r['ball'], 'matn': html(r['matn'])} for r in rub], 'rubrika_taklif': bool(a['rubrika_taklif']),
            'ishora': [html(a[x]) for x in ('ishora_1', 'ishora_2') if a.get(x)],
            'tipik': [{'maydon': t['maydon'], 'qiymat': t['qiymat'], 'izoh': html(t['izoh'])} for t in a['tipik_xatolar']],
            **({'yechim_takror': True} if takrormi(html(yech), html(jav_h) + ' '.join(f.get('kutilgan', '') for f in may)) else {}), 'kalit_qadam': kq, 'teglar': teg_uz(a['teglar']), 'shart_md': re.sub(r'!\[[^\]]*\]\([^)]*\)|<!--.*?-->', '', p['shart_md'])[:2500],
            'javob_md': re.sub(r'\{\{smi:([^|}]*)\|?([^}]*)\}\}', r'\2 \1', jav)[:1500]})
    chiqdi['masalalar'].append({'n': m['n'], 'kod': m['kod'], 'nom': oddiy(m['nom']), 'jami_ball': round(sum(p['ball'] for p in pp), 2),
        'ulush': m['ulush'] or None, 'kirish': html(m['kirish_md']), 'punktlar': pp})
for r in K: 
    if r not in ishlatildi: muammo.append('ortiqcha kalit: ' + r)
if MANBA or asos.get('manba'): chiqdi['manba'] = html(MANBA or asos['manba'])
if kod not in open(B + '/tekshirilgan.txt').read().split(): chiqdi['tekshirilmoqda'] = True   # kalit rasmiy yechim bilan hali qayta solishtirilmagan
if KG.get('BALL_RASMIY', True) is False: chiqdi['ball_norasmiy'] = True
yangi = json.dumps(chiqdi, ensure_ascii=False, separators=(',', ':')); open(f'{chiqish}/data/{kod}.json', 'w', encoding='utf-8').write(yangi)
json.dump(PY, open(KF, 'w', encoding='utf-8'), ensure_ascii=False)
np = sum(len(m['punktlar']) for m in chiqdi['masalalar'])
from indeks import indeks_yoz
indeks_yoz(chiqish, chiqdi)
print('tayyor:', kod, len(chiqdi['masalalar']), 'masala', np, 'punkt', len(yangi) // 1024, 'KB,', len(os.listdir(img_dir)), 'rasm')
print('muammolar:', len(muammo)); [print(' -', x) for x in muammo[:40]]
