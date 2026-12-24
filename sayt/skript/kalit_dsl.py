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
