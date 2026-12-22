# Bank (asos + agent javob kaliti) → sayt ma'lumoti: markdown → HTML (MathML), rasmlar nusxasi.
# Foydalanish: python3 quril.py 26n <sayt_papka>   (masalan /home/claude/kimyo-mock/icho)
import json, os, re, shutil, subprocess, sys, glob

kod, chiqish = sys.argv[1], sys.argv[2]
B = '/home/claude/icho'
asos = json.load(open(f'{B}/out/asos_{kod}.json', encoding='utf-8'))
yil, tur = asos['yil'], asos['tur']
RASM_PAPKALAR = [f'/root/olimpiada/Olimpiada_arxivi_UZ/IChO/{yil}/IChO{yil}_{tur}_{q}_UZ_rasmlar' for q in ('masalalar', 'yechimlar')]
img_dir = f'{chiqish}/img/{kod}'
os.makedirs(img_dir, exist_ok=True)
os.makedirs(f'{chiqish}/data', exist_ok=True)

EXT = 'markdown+tex_math_dollars+subscript+superscript+pipe_tables-yaml_metadata_block-smart-implicit_figures'
RX_IMG = re.compile(r'!\[([^\]]*)\]\(([^)]+)\)')


def rasm(m):
    alt, yol = m.group(1), m.group(2)
    nom = os.path.basename(yol)
    papka = os.path.basename(os.path.dirname(yol))
    for p in RASM_PAPKALAR:
        if os.path.basename(p) == papka and os.path.exists(f'{p}/{nom}'):
            yangi = ('m_' if 'masalalar' in papka else 'y_') + nom
            if not os.path.exists(f'{img_dir}/{yangi}'):
                shutil.copy(f'{p}/{nom}', f'{img_dir}/{yangi}')
            return f'![{alt}](img/{kod}/{yangi})'
    return f'*[Rasm: {alt}]*'


def html(md):
    if not md or not md.strip():
        return ''
    md = re.sub(r'<!--\s*sahifa\s+\d+\s*-->', '', md)
    md = RX_IMG.sub(rasm, md)
    r = subprocess.run(['pandoc', '-f', EXT, '-t', 'html5', '--mathml', '--wrap=none'], input=md,
                       capture_output=True, text=True, check=True)
    h = r.stdout.strip()
    h = h.replace('<img ', '<img loading="lazy" ')
    h = h.replace('<table>', '<div class="jadval"><table>').replace('</table>', '</table></div>')
    return h


def kalit(n):
    f = f'{B}/agent/{kod}{n}.json'
    if not os.path.exists(f):
        return {}
    return {p['kod']: p for p in json.load(open(f, encoding='utf-8'))}


mas_md = open(f'/root/olimpiada/Olimpiada_arxivi_UZ/IChO/{yil}/IChO{yil}_{tur}_masalalar_UZ.md', encoding='utf-8').read()
i0 = mas_md.find('## Fizik doimiylar')
i1 = mas_md.find('\n## T1')
malumot = html(mas_md[i0:i1].replace('## ', '### ')) if i0 >= 0 and i1 > i0 else ''
chiqdi = {'yil': yil, 'tur': tur, 'kod': kod, 'malumot': malumot, 'masalalar': []}
muammo = []
for m in asos['masalalar']:
    k = kalit(m['n'])
    mm = {'n': m['n'], 'kod': m['kod'], 'nom': m['nom'], 'jami_ball': m['jami_ball'], 'ulush': m['ulush'],
          'kirish': html(m['kirish_md']), 'punktlar': []}
    for p in m['punktlar']:
        a = k.get(p['kod'], {})
        if not a:
            muammo.append(p['kod'] + ': javob kaliti yo\'q')
        yech = p['yechim_md']
        y0 = yech.find('**YECHIM:**')
        if y0 > 0:  # yechim boshida takrorlangan shart — kesiladi
            yech = yech[y0:]
        yech = yech.replace('**YECHIM:**', '', 1).strip()
        kes = (a.get('yechim_kesish') or '').strip()
        if kes:
            i = yech.find(kes)
            if i > 0:
                yech = yech[:i]
            else:
                muammo.append(p['kod'] + ': yechim_kesish topilmadi')
        maydonlar = []
        for f in a.get('maydonlar', []):
            f = dict(f)
            if f.get('tur') == 'matn':
                f['kutilgan'] = html(re.sub(r'^(\d+)\.', r'\1\\.', f.pop('kutilgan_md', '') or ''))
            nm = re.sub(r'^(\d+)([.)])', r'\1\\\2', f.get('nomi', ''))
            nm = re.sub(r'^\((\w+)\)', r'\\(\1)', nm)
            nm = re.sub(r'^(\w)\)', r'\1\\)', nm)
            f['nomi_html'] = html(nm).removeprefix('<p>').removesuffix('</p>')
            maydonlar.append(f)
        sb = sum(float(f.get('ball', 0)) for f in maydonlar)
        if maydonlar and abs(sb - p['ball']) > 0.01:
            muammo.append(f"{p['kod']}: maydon ballari {sb} ≠ {p['ball']}")
        kq = a.get('kalit_qadam') or None
        if kq:
            kq = {'savol': html(kq['savol']), 'variantlar': [html(v) for v in kq['variantlar']], 'togri': kq['togri']}
        mm['punktlar'].append({
            'kod': p['kod'], 'raqam': p['raqam'], 'ball': p['ball'], 'asl_bet': p['asl_bet'],
            'kontekst': html(p['kontekst_md']), 'shart': html(p['shart_md']), 'yechim': html(yech),
            'maydonlar': maydonlar, 'javob': html(a.get('javob_md', '')),
            'rubrika': [{'ball': r['ball'], 'matn': html(r['matn'])} for r in a.get('rubrika', [])],
            'rubrika_taklif': bool(a.get('rubrika_taklif')),
            'ishora': [html(a[x]) for x in ('ishora_1', 'ishora_2') if a.get(x)],
            'tipik': [{'maydon': t['maydon'], 'qiymat': t['qiymat'], 'izoh': html(t['izoh'])} for t in a.get('tipik_xatolar', [])],
            'kalit_qadam': kq, 'teglar': a.get('teglar', []),
            # Claude'ga savol uchun oddiy matn (markdown)
            'shart_md': p['shart_md'][:2500], 'javob_md': a.get('javob_md', ''),
        })
    chiqdi['masalalar'].append(mm)

json.dump(chiqdi, open(f'{chiqish}/data/{kod}.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
# Yillar ro'yxati
ind_f = f'{chiqish}/data/index.json'
ind = json.load(open(ind_f)) if os.path.exists(ind_f) else []
ind = [x for x in ind if x['kod'] != kod] + [{'kod': kod, 'yil': yil, 'tur': tur,
        'masala': len(chiqdi['masalalar']), 'punkt': sum(len(m['punktlar']) for m in chiqdi['masalalar']),
        'ulush': sum(m['ulush'] or 0 for m in chiqdi['masalalar'])}]
json.dump(sorted(ind, key=lambda x: (-x['yil'], x['tur'])), open(ind_f, 'w'), ensure_ascii=False, indent=1)
print('tayyor:', kod, sum(len(m['punktlar']) for m in chiqdi['masalalar']), 'punkt;',
      os.path.getsize(f'{chiqish}/data/{kod}.json') // 1024, 'KB;', len(os.listdir(img_dir)), 'rasm')
print('muammolar:', len(muammo)); [print(' -', x) for x in muammo[:40]]
