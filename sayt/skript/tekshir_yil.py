# Yilni avtomatik tekshirish: python3 tekshir_yil.py <kod> [n]
# Har qator: punkt | TUR | izoh.  Asosli istisnolarni tuzatma/<kod>_ruxsat.txt ga yozing:  <punkt> <TUR> <sabab>
import json, os, re, sys, html as H
sys.path.insert(0, '/home/claude/icho/skript')
from bezak import norm, _yalang, _elementlar
kod = sys.argv[1]; fn = int(sys.argv[2]) if len(sys.argv) > 2 else None
A = json.load(open(f'/home/claude/icho/out/asos_{kod}.json')); G = {'KOD': kod}; kf = f'/home/claude/icho/kalit/{kod}.py'
exec(compile(open('/home/claude/icho/skript/kalit_dsl.py').read() + '\n' + open(kf, encoding='utf-8').read(), kf, 'exec'), G); K = G['K']
S = json.load(open(f'/home/claude/kimyo-mock/icho/data/{kod}.json')) if os.path.exists(f'/home/claude/kimyo-mock/icho/data/{kod}.json') else {'masalalar': []}
SP = {p['raqam']: p for m in S['masalalar'] for p in m['punktlar']}; SM = {m['n']: m for m in S['masalalar']}
RX = set(); rf = f'/home/claude/icho/tuzatma/{kod}_ruxsat.txt'
if os.path.exists(rf):
    for q in open(rf, encoding='utf-8'):
        q = q.split(None, 2)
        if len(q) >= 2: RX.add((q[0], q[1]))
out = []
def x(p, tur, izoh):
    if (p, tur) not in RX: out.append((p, tur, izoh))
UST = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺₀₁₂₃₄₅₆₇₈₉', '0123456789-+0123456789')
def sonlar(t):
    t = re.sub(r'\\(?:mathrm|text|,|;|!|left|right|dfrac|frac)', ' ', t).translate(UST).replace('−', '-').replace('–', '-').replace('\\times', 'x').replace('\\cdot', 'x').replace('·', 'x').replace('×', 'x').replace('⋅', 'x')
    t = re.sub(r'(?<=\d),(?=\d{1,2}\b)', '.', t); t = re.sub(r'(?<=\d)[ \u202f\u00a0](?=\d{3}\b)', '', t); t = re.sub(r'[{}\\]', '', t); r = set()
    for g in re.finditer(r'(\d+(?:\.\d+)?)\s*(?:x\s*10\s*\^?\s*\(?\s*(-?\s*\d+)\)?\^?|[eE](-?\d+))?', t):
        v = float(g[1]); r.add(v); e = g[2] or g[3]
        if e and abs(int(e.replace(' ', ''))) < 60: r.add(v * 10.0 ** int(e.replace(' ', '')))
    for g in re.finditer(r'10\s*\^\s*\(?\s*(-?\d+)', t):
        if abs(int(g[1])) < 60: r.add(10.0 ** int(g[1]))
    return r
def bormi(v, r): return any(abs(abs(v) - a) <= 0.006 * abs(v) + 1e-15 for a in r)
UMUMIY = {norm(z) for z in "Ha|Yo'q|to'g'ri|noto'g'ri|ortadi|kamayadi|o'zgarmaydi|teng|katta|kichik|musbat|manfiy|nol|+|-|0|>|<|=|yuqori|past|oksidlanish|qaytarilish|hech biri".split('|')}
INGL = re.compile(r"\b(?:the|and|with|from|which|are|is|was|calculate|draw|write|solution|answer|points?|marks?|page|student|code|following|structure|of the|in the)\b", re.I)
QOLDIQ = re.compile(r"javob varaqa|\bKod:|\bIsm:|_{4,}|\.{6,}|…{2,}|Kolontitul|rasmiy inglizcha|\bIChO[- ]?\d{4}\b.*versiya|\[Javob uchun|\[Hisob|(?<![a-z])Ishingiz\b|\bXXX-", re.I)
for m in A['masalalar']:
    if fn and m['n'] != fn: continue
    for p in m['punktlar']:
        r = p['raqam']; k = K.get(r); sh = p['shart_md'] + '\n' + ((k or {}).get('shart_q') or ''); barcha = m['kirish_md'] + '\n' + p['kontekst_md'] + '\n' + sh; nb = norm(re.sub(r'!\[[^\]]*\]\([^)]*\)', '', barcha)); yech = (k or {}).get('yechim') or p['yechim_md']
        if not k: x(r, 'KALIT', "kalit yozilmagan"); continue
        sl = sonlar(yech)
        for f in k['maydonlar']:
            if f['tur'] == 'tanlov':
                if not f.get('oz'):
                    yq = [v for v in f['variantlar'] if len(norm(_yalang(v))) > 3 and norm(_yalang(v)) not in UMUMIY and norm(_yalang(v)) not in nb and norm(v) not in nb]
                    if yq: x(r, 'VARIANT', f"«{f['nomi']}»: savolda aynan yo'q: {yq[:4]} — savoldagi matnni aynan yozing yoki oz=True qo'ying")
                if len(set(f['variantlar'])) != len(f['variantlar']): x(r, 'VARIANT', 'takror variant')
                if len(f['togri']) == len(f['variantlar']) and len(f['togri']) > 1: x(r, 'VARIANT', 'hamma variant to\'g\'ri — tekshiring')
            if f['tur'] == 'son' and not bormi(f['qiymat'], sl): x(r, 'SON', f"«{f['nomi']}» = {f['qiymat']} rasmiy yechim matnida topilmadi")
            if f['tur'] == 'matn':
                km = f['kutilgan_md']
                if re.search(r'rasm|chizma|sxema', km, re.I) and not re.search(r'\{\{rasm:|!\[|\{\{smi|‹[my]\d', km): x(r, 'RASM', f"«{f['nomi']}» javobi rasmga ishora qiladi, lekin rasm qo'yilmagan (‹yN› yozing)")
                if len(re.sub(r'\{\{.*?\}\}', '', km)) < 3 and '{{' not in km and '‹' not in km: x(r, 'JAVOB', f"«{f['nomi']}» kutilgan javob bo'sh")
        jb = round(sum(f['ball'] for f in k['maydonlar']), 2)
        ab = [float(z.replace(',', '.')) for z in p.get('asl_ball', [])]
        if ab and not any(abs(jb - z) < 0.02 for z in ab + [sum(ab)]): x(r, 'BALL', f"maydonlar yig'indisi {jb}, savolda {ab} ball")
        els = []
        for b in re.split(r'\n\s*\n', p['shart_md']):
            e = _elementlar(b)
            if e: els += e
        tn = [f for f in k['maydonlar'] if f['tur'] == 'tanlov' and not f.get('oz')]
        if len(els) >= 3 and tn and all(len(f['variantlar']) != len(els) for f in tn) and re.search(r'tanlang|belgilang|qaysi|to\'g\'ri', p['shart_md'], re.I): x(r, 'VARIANT', f"savolda {len(els)} ta variant, tugmalarda {[len(f['variantlar']) for f in tn]}")
        for nom, t in (('shart', p['shart_md']), ('kontekst', p['kontekst_md'])):
            g = QOLDIQ.search(re.sub(r'<!--.*?-->', '', t))
            if g: x(r, 'QOLDIQ', f"{nom}: …{t[max(0, g.start() - 30):g.end() + 30]!r}…")
        if p.get('varaqa'): x(r, 'VARAQA', "asl savol javob varaqasiga ishora qiladi: u yerdagi jadval, rasm yoki variantlar saytda ham bormi?")
        if re.search(r'\d\s*ball\b', p['shart_md']): x(r, 'YECHIM_SHARTDA', "savol matnida «ball» bor — ichiga yechim yoki baholash tushib qolgan bo'lishi mumkin")
        if len(p['shart_md']) > 1900: x(r, 'UZUN', f"savol {len(p['shart_md'])} belgi — keyingi punktning konteksti qo'shilib qolmaganmi?")
        if not p['shart_md'].strip(): x(r, 'SHART', "savol bo'sh")
        if len(re.sub(r'<!--.*?-->|\s', '', yech)) < 12: x(r, 'YECHIM', "rasmiy yechim bo'sh yoki juda qisqa")
        s_ = SP.get(r)
        if s_:
            for nom in ('kontekst', 'shart', 'yechim', 'javob'):
                t = re.sub(r'<annotation.*?</annotation>|<[^>]+>', ' ', s_[nom], flags=re.S)
                g = re.search(r'~\w{1,6}~|\^[^\s^]{1,8}\^|\*\*|\$[^$]{2,40}\$|\{\{|\]\]|\\[a-z]{3,}', t)
                if g: x(r, 'XOM', f"{nom}: formatlanmagan belgi: {t[max(0, g.start() - 20):g.end() + 20]!r}")
                e = INGL.findall(H.unescape(re.sub(r'["“”«].*?["“”»]', '', t)))
                if len(e) >= 3: x(r, 'INGLIZCHA', f"{nom}: tarjima qilinmagan matn bo'lishi mumkin: {e[:6]}")
        h = (k['ishora_1'] or '') + ' ' + (k['ishora_2'] or '')
        hs = sonlar(h)
        hn = norm(re.sub(r'!\[[^\]]*\]\([^)]*\)', '', h))
        for f in k['maydonlar']:
            if f['tur'] == 'tanlov':
                L = [v for v in f['togri'] if len(norm(_yalang(v))) > 6 and norm(_yalang(v)) in hn]; bosh_ = [v for v in f['variantlar'] if v not in f['togri'] and len(norm(_yalang(v))) > 6 and norm(_yalang(v)) in hn]
                if L and not bosh_: x(r, 'ISHORA', f"ishorada to'g'ri variant matni bor: {L[:2]}")
        for f in k['maydonlar']:
            if f['tur'] == 'son' and abs(f['qiymat']) not in (0, 1, 2, 3, 4) and bormi(f['qiymat'], hs) and not bormi(f['qiymat'], sonlar(barcha)): x(r, 'ISHORA', f"ishorada yakuniy javob ({f['qiymat']}) bor")
# keyingi punkt kontekstining boshida turgan ma'lumot aslida oldingi savolga tegishli bo'lishi mumkin
for m in A['masalalar']:
    if fn and m['n'] != fn: continue
    for p, q in zip(m['punktlar'], m['punktlar'][1:]):
        bl = [b for b in re.split(r'\n\s*\n', re.sub(r'<!--.*?-->', '', q['kontekst_md'])) if b.strip()]; bosh_ = []
        for b in bl:
            t = re.sub(r'[*$]', '', b).strip()
            if re.search(r"hisoblay olma|topa olma|aniqlay olma|javob topma|qolgan qismi", t, re.I): break
            if (len(t) < 170 and re.search(r'[=:≈]\s*[-−–+]?\s*\d', t)) or re.match(r"(?:Ko'rsatma|Maslahat|Berilgan|Eslatma|Hint|Quyidagi (?:qiymat|ma'lumot)|Agar siz|Zarur bo'lsa|Izoh)", t, re.I): bosh_.append(t)
            else: break
        if bosh_: x(p['raqam'], 'MALUMOT', f"{q['raqam']} konteksti boshidagi ma'lumot shu savolniki bo'lishi mumkin: {bosh_[0][:90]!r}")
for m in A['masalalar']:
    for r in [r for r in K if r not in {p['raqam'] for q in A['masalalar'] for p in q['punktlar']}]: x(r, 'ORTIQCHA', 'bunday punkt yo\'q')
    break
# shu yil ishlatadigan rasmlardagi shubhali kesmalar
def rs(stem, belgi):
    f = f'/home/claude/olimpiada-arxivi/Olimpiada_arxivi_UZ/_ish/kesim/{stem}.json'
    if not os.path.exists(f): return
    d = json.load(open(f)); ish = json.dumps(A['masalalar'], ensure_ascii=False); L = []
    for n, v in sorted(d.items(), key=lambda z: int(z[0])):
        if v.get('belgi') and not v.get('qol') and f'{stem}_UZ_rasmlar/r{int(n):03d}_' in ish: L.append(f"{belgi}{n}({v['belgi']})")
    if L and not fn: x(stem, 'KESMA', "ko'zdan kechiring: " + ' '.join(L))
sm, sy = A['mas'].replace('_UZ.md', ''), A['yec'].replace('_UZ.md', '')
rs(sm, 'm'); 
if sy != sm: rs(sy, 'y')
from collections import Counter
for o in out: print(' | '.join(map(str, o)))
print('JAMI:', len(out), dict(Counter(o[1] for o in out)))
