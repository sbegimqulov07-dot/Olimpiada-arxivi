# Bitta masalani ixcham ko'rsatish (tekshirish uchun).  python3 korsat.py <kod> <n> [yechimsiz]
# Rasmlar ‹m16 b28›: m — masalalar fayli, y — yechimlar fayli, 16 — rasm raqami (kesim.py dagi n), b28 — PDF beti.
import json, os, re, sys
sys.path.insert(0, '/home/claude/icho/skript')
kod, n = sys.argv[1], int(sys.argv[2]); yb = 'yechimsiz' in sys.argv
A = json.load(open(f'/home/claude/icho/out/asos_{kod}.json')); K = {}
kf = f'/home/claude/icho/kalit/{kod}.py'
if os.path.exists(kf):
    G = {'KOD': kod}; exec(compile(open('/home/claude/icho/skript/kalit_dsl.py').read() + '\n' + open(kf, encoding='utf-8').read(), kf, 'exec'), G); K = G['K']
YP = A['yec'].replace('.md', '_rasmlar'); MP = A['mas'].replace('.md', '_rasmlar')
def q(x):
    x = re.sub(r'!\[[^\]]*\]\(([^/)]+)/r(\d+)_b(\d+)\.png\)', lambda g: f"‹{'y' if g[1] == YP and YP != MP else 'm'}{int(g[2])} b{g[3]}›", x)
    return re.sub(r'\n{2,}', '\n', re.sub(r'<!--.*?-->', '', x)).strip()
m = next(x for x in A['masalalar'] if x['n'] == n)
print(f"##### {kod}{n} — {m['nom']} | ulush {m['ulush']} | punktlar: {' '.join(p['raqam'] for p in m['punktlar'])}")
print('manba fayllar:', A['mas'], '|', A['yec'])
for b in m.get('ball_jadvallari', []): print('[RASMIY BALL JADVALI]\n' + b)
if m['kirish_md']: print('[KIRISH]', q(m['kirish_md']))
for p in m['punktlar']:
    r = p['raqam']; k = K.get(r)
    print(f"\n===== {r} (savol {p['asl_bet']['masala']}-bet, yechim {p['asl_bet']['yechim']}-bet{', rasmiy ball: ' + '+'.join(p['asl_ball']) if p.get('asl_ball') else ''})")
    if p['kontekst_md']: print('[KONTEKST]', q(p['kontekst_md']))
    print('[SHART]', q(p['shart_md'] + (('\n' + k['shart_q']) if k and k.get('shart_q') else '')))
    if k:
        for f in k['maydonlar']:
            if f['tur'] == 'son': print(f"[MAYDON {f['id']}] son {f['ball']}b «{f['nomi']}» = {f['qiymat']} {f['birlik']}")
            elif f['tur'] == 'tanlov': print(f"[MAYDON {f['id']}] tanlov {f['ball']}b «{f['nomi']}»{' OZ' if f.get('oz') else ''}: {' | '.join(f['variantlar'])}  → {' & '.join(f['togri'])}")
            else: print(f"[MAYDON {f['id']}] matn {f['ball']}b «{f['nomi']}» → {f['kutilgan_md']}")
        print('[ISHORA]', k['ishora_1'], '//', k['ishora_2'])
        if k.get('kalit_qadam'): print('[KALIT]', k['kalit_qadam']['savol'], '|', ' | '.join(('✓' if i == k['kalit_qadam']['togri'] else '') + v for i, v in enumerate(k['kalit_qadam']['variantlar'])))
        for t in k['tipik_xatolar']: print('[TIPIK]', t['maydon'], t['qiymat'], t['izoh'])
    else: print('[KALIT YO\'Q]')
    if not yb: print('[YECHIM]', q((k or {}).get('yechim') or p['yechim_md']) + (f"\n   (kalitdagi yechim_kesish: {k['yechim_kesish']!r})" if k and k.get('yechim_kesish') else ''))
