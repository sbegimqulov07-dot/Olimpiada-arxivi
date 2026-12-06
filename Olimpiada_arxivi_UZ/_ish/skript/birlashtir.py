# muammolar/*.md va atamalar/*.md ni MUAMMOLAR.md va ATAMALAR_LUGATI.md ga birlashtiradi.
import json, os, glob, re
U='/mnt/project-files/Olimpiada_arxivi_UZ'
q=json.load(open(U+'/_ish/navbat.json'))
files={f['stem']:f for f in json.load(open(U+'/_ish/fayllar.json'))}
out=[open(U+'/_ish/muammolar_umumiy.md').read().rstrip()+'\n','## B. Fayllar bo\'yicha aniq muammolar\n']
cur=None; n=0
for cid,stem,*_ in q:
    p=f'{U}/_ish/muammolar/{cid}.md'
    if not os.path.exists(p): continue
    t=open(p,encoding='utf-8').read().strip()
    if not t: continue
    org,year=files[stem]['rel'].split('/')[:2]
    if (org,year)!=cur: out.append(f'\n### {org} {year}\n'); cur=(org,year)
    t=re.sub(r'^### ','#### ',t,flags=re.M); n+=t.count('#### ')
    out.append(t+'\n')
open(U+'/MUAMMOLAR.md','w',encoding='utf-8').write('\n'.join(out))
# atamalar
rows={}
for p in sorted(glob.glob(U+'/_ish/atamalar/*.md')):
    for ln in open(p,encoding='utf-8'):
        c=[x.strip() for x in ln.strip().strip('|').split('|')]
        if len(c)<2 or not c[0] or set(c[0])<=set('-: ') or c[0].lower() in ('asl','asl atama','en','ru'): continue
        k=c[0].lower()
        rows.setdefault(k,[c[0],c[1],c[2] if len(c)>2 else '',set()])[3].add(c[1])
base=open(U+'/_ish/lugat_asos.md',encoding='utf-8').read().rstrip()
lines=['\n| Asl | O\'zbekcha | Izoh |','|---|---|---|']
for k in sorted(rows):
    a,uz,iz,vs=rows[k]
    if len(vs)>1: iz=(iz+'; ' if iz else '')+'boshqa variantlar: '+', '.join(sorted(vs-{uz}))
    lines.append(f'| {a} | {uz} | {iz} |')
open(U+'/ATAMALAR_LUGATI.md','w',encoding='utf-8').write(base+'\n'+'\n'.join(lines)+'\n')
print('muammolar',n,'atamalar',len(rows))
