# data/index.json ni yangilash (bir vaqtda bir nechta agent ishlasa ham buzilmaydi).
import fcntl, json, os
def indeks_yoz(chiqish, d):
    ff = f'{chiqish}/data/index.json'
    with open('/tmp/icho_indeks.lock', 'w') as L:
        fcntl.flock(L, fcntl.LOCK_EX)
        ind = json.load(open(ff)) if os.path.exists(ff) else []
        ind = [x for x in ind if x['kod'] != d['kod']] + [{'kod': d['kod'], 'yil': d['yil'], 'tur': d['tur'], 'masala': len(d['masalalar']),
            **({'t': 1} if d.get('tekshirilmoqda') else {}),
            'punkt': sum(len(m['punktlar']) for m in d['masalalar']),
            'nomlar': [[m['n'], m['nom'], len(m['punktlar'])] for m in d['masalalar']],
            'punktlar': [[p['kod'], p['teglar'], m['n']] for m in d['masalalar'] for p in m['punktlar']]}]
        json.dump(sorted(ind, key=lambda x: (-x['yil'], x['tur'])), open(ff + '.y', 'w'), ensure_ascii=False, separators=(',', ':')); os.replace(ff + '.y', ff)
