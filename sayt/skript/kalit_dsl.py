# Javob kalitini ixcham yozish uchun yordamchi. kalit/<kod>.py fayli shu funksiyalardan foydalanadi.
K = {}
_joriy = {'rasmiy': True}
def s(nomi, ball, qiymat, birlik='', foiz=None):
    f = {'nomi': nomi, 'tur': 'son', 'ball': ball, 'qiymat': qiymat, 'birlik': birlik}
    if foiz: f['chegara_foiz'] = foiz
    return f
def t(nomi, ball, variantlar, togri, kop=False, oz=False):
    # oz=True — asl savol ochiq bo'lib, variantlarni sayt tuzgan (saytda shunday deb yoziladi)
    if isinstance(variantlar, str): variantlar = variantlar.split('|')
    if isinstance(togri, str): togri = togri.split('|')
    y = [x for x in togri if x not in variantlar]
    assert not y, (nomi, y)
    return {'nomi': nomi, 'tur': 'tanlov', 'ball': ball, 'variantlar': variantlar, 'togri': togri, 'kop': kop or len(togri) > 1, **({'oz': True} if oz else {})}
def m(nomi, ball, kutilgan): return {'nomi': nomi, 'tur': 'matn', 'ball': ball, 'kutilgan_md': kutilgan}
def P(raqam, maydonlar, i1, i2, kalit=None, teg='', javob=None, tipik=(), rub=None, yechim=None, ball=None, kesish=None, taklif=None, shart_q=None):
    if isinstance(maydonlar, dict): maydonlar = [maydonlar]
    for i, f in enumerate(maydonlar): f['id'] = 'abcdefghijklmnopqrstuvwxyz'[i]
    assert raqam not in K, raqam
    K[raqam] = dict(maydonlar=maydonlar, javob_md=javob, ishora_1=i1, ishora_2=i2, kalit_qadam=kalit and
        {'savol': kalit[0], 'variantlar': list(kalit[1]), 'togri': kalit[2] if len(kalit) > 2 else 0},
        teglar=[x.strip() for x in teg.split(',') if x.strip()],
        tipik_xatolar=[{'maydon': a, 'qiymat': b, 'izoh': c} for a, b, c in tipik],
        rubrika=[{'ball': a, 'matn': b} for a, b in rub] if rub else None, rubrika_taklif=(not rub) if taklif is None else taklif,
        yechim=yechim, ball=ball, yechim_kesish=kesish, shart_q=shart_q)
_YOQ = object()
def TUZ(raqam, maydonlar=None, i1=None, i2=None, kalit=_YOQ, rub=None, yechim=_YOQ, ball=None, teg=None, shart_q=None):
    """Yozilgan P(...) ning ayrim qismlarini almashtirish (tekshiruvdagi tuzatmalar uchun)."""
    o = K[raqam]
    if maydonlar is not None:
        if isinstance(maydonlar, dict): maydonlar = [maydonlar]
        for i, f in enumerate(maydonlar): f['id'] = 'abcdefghijklmnopqrstuvwxyz'[i]
        o['maydonlar'] = maydonlar; o['javob_md'] = None; o['rubrika'] = None; o['tipik_xatolar'] = []
    if i1 is not None: o['ishora_1'] = i1
    if i2 is not None: o['ishora_2'] = i2
    if kalit is not _YOQ: o['kalit_qadam'] = kalit and {'savol': kalit[0], 'variantlar': list(kalit[1]), 'togri': kalit[2] if len(kalit) > 2 else 0}
    if rub is not None: o['rubrika'] = [{'ball': a, 'matn': b} for a, b in rub] or None; o['rubrika_taklif'] = not rub
    if yechim is not _YOQ: o['yechim'] = yechim; o['yechim_kesish'] = None
    if ball is not None: o['ball'] = ball
    if teg: o['teglar'] = [x.strip() for x in teg.split(',')]
    if shart_q is not None: o['shart_q'] = shart_q
def SV(raqam, togri, maydon='a', ball=None, nomi=None, qism='shart', dan=1, gacha=None):
    """Maydon variantlarini savoldagi ro'yxatdan AYNAN oladi; togri — to'g'ri variantlar tartib raqami (1 dan): 4 yoki [1, 3].
    dan/gacha — ro'yxatning faqat bir qismi kerak bo'lsa."""
    import json, re, sys
    sys.path.insert(0, '/home/claude/icho/skript')
    from bezak import _elementlar, _yalang
    A = json.load(open(f'/home/claude/icho/out/asos_{KOD}.json', encoding='utf-8')); p = next(p for m in A['masalalar'] for p in m['punktlar'] if p['raqam'] == raqam)
    els = []
    for b in re.split(r'\n\s*\n', (K[raqam].get('shart_q') and p[qism + '_md'] + '\n\n' + K[raqam]['shart_q']) or p[qism + '_md']):
        e = _elementlar(re.sub(r'<!--.*?-->', '', b)) if b.strip() else None
        if e: els += e
        elif els and qism == 'shart' and not b.strip().startswith('!['): pass
    els = [re.sub(r'\s+', ' ', _yalang(x)).strip().rstrip('.;') for x in els][dan - 1:gacha]
    togri = [togri] if isinstance(togri, int) else list(togri)
    assert len(els) >= 2 and max(togri) <= len(els), (raqam, els)
    f = next(f for f in K[raqam]['maydonlar'] if f['id'] == maydon); f.update(tur='tanlov', variantlar=els, togri=[els[i - 1] for i in togri], kop=len(togri) > 1)
    for x in ('oz', 'kutilgan_md', 'qiymat', 'birlik', 'chegara_foiz'): f.pop(x, None)
    if ball is not None: f['ball'] = ball
    if nomi: f['nomi'] = nomi
def OZ(*raqamlar):
    """Shu punktlardagi tanlov variantlarini sayt tuzgan (asl savol ochiq). 'raqam' yoki 'raqam/maydon'."""
    for r in raqamlar:
        r, _, m = r.partition('/')
        for f in K[r]['maydonlar']:
            if f['tur'] == 'tanlov' and (not m or f['id'] == m): f['oz'] = True
def sonmatn(v):
    a = abs(v)
    if a and (a >= 1e5 or a < 1e-3):
        x = f'{v:.4g}' if 'e' in f'{v:.4g}' else f'{v:.3e}'
        q, e = (x.split('e') + ['0'])[:2]
        q = q.rstrip('0').rstrip('.') if '.' in q else q
        return f'{q}×10^{int(e)}^'.replace('-', '−')
    return str(v).replace('-', '−')
def javob_yasa(maydonlar):
    q = []
    for f in maydonlar:
        n = f['nomi']
        if f['tur'] == 'son': q.append(f"{n}: **{sonmatn(f['qiymat'])}** {f['birlik']}".strip())
        elif f['tur'] == 'tanlov': q.append(f"{n}: **{', '.join(f['togri'])}**")
        else: q.append(f"{n}: {f['kutilgan_md']}")
    return '\n\n'.join(q)
