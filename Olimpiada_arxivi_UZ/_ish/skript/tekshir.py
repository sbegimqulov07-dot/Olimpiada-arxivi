# Tarjima qismini manba bilan solishtiradi: bet belgilari, uzunlik nisbati, yo'qolgan sonlar, RASM oraliqlari.
# Foydalanish: python3 tekshir.py <id> [<id> ...]   (id'siz — hamma .done qismlar)
import json, os, re, sys
U='/mnt/project-files/Olimpiada_arxivi_UZ/_ish'
q={e[0]:e for e in json.load(open(U+'/navbat.json'))}
SUB=str.maketrans('₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹','01234567890123456789')
def sonlar(t):
    t=t.translate(SUB).replace('\u2212','-')
    t=re.sub(r'(?<=\d)[\s\u202f\u00a0,](?=\d{3}\b)','',t)
    return re.findall(r'\d+[.,]\d+|\d{2,}',t)
ids=sys.argv[1:] or [i for i in q if os.path.exists(f'{U}/holat/{i}.done')]
xato=0
for i in ids:
    _,stem,pdf,a,b,mp=q[i]; f=f'{U}/qismlar/{i}.md'
    if not os.path.exists(f): print(i,'FAYL YO\'Q'); xato+=1; continue
    t=open(f,encoding='utf-8').read(); m=[]
    bet=[int(x) for x in re.findall(r'<!--\s*sahifa\s+(\d+)\s*-->',t)]
    yoq=[p for p in range(a,b+1) if p not in bet]
    if yoq: m.append(f'bet yo\'q: {yoq}')
    src=''
    for p in range(a,b+1):
        pf=f'{mp}/p{p:04d}.txt'
        if os.path.exists(pf): src+=open(pf,errors='replace').read()+'\n'
    s1=len(re.sub(r'\s+',' ',src)); t1=len(re.sub(r'\s+',' ',t))
    if s1>1500 and t1/s1<0.75: m.append(f'qisqa: {t1/s1:.2f}')
    # yo'qolgan o'nli sonlar
    tn=set(x.replace(',','.') for x in sonlar(t)); sn=[x.replace(',','.') for x in sonlar(src) if re.search(r'[.,]',x)]
    y=[x for x in dict.fromkeys(sn) if x not in tn]
    if sn and len(y)/len(set(sn))>0.12: m.append(f'sonlar yo\'q {len(y)}/{len(set(sn))}: {y[:12]}')
    if '\\ce{' in t: m.append('\\ce bor')
    for r in re.findall(r'\[\[RASM:(\d+)',t):
        if not a<=int(r)<=b: m.append(f'RASM bet {r} doiradan tashqari')
    if m: xato+=1; print(i,'|',' ; '.join(m))
print('tekshirildi:',len(ids),'muammoli:',xato)
