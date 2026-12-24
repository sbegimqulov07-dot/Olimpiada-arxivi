# Qismlarni yig'ib, har bir manba fayl uchun <stem>_UZ.md va <stem>_UZ.docx yaratadi.
import json, os, re, subprocess, sys, glob, shutil
U='/mnt/project-files/Olimpiada_arxivi_UZ'
q=json.load(open(U+'/_ish/navbat.json'))
files={f['stem']:f for f in json.load(open(U+'/_ish/fayllar.json'))}
only=set(sys.argv[1:])
by={}
for cid,stem,src,a,b,_ in q: by.setdefault(stem,[]).append((cid,a,b,src))
RX=re.compile(r'^\s*\[\[RASM:(\d+)(?::(\d+)\s*-\s*(\d+))?\]\]\s*$')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kesim  # rasmlar asl PDF dan aniq chegarasi bo'yicha kesiladi (kesim.py)
KBY=kesim.navbat()
def rasmlar_tayyor(stem):
    """Hamma rasm shu havolalar bo'yicha allaqachon kesilgan bo'lsa True (qayta kesilmaydi)."""
    s=kesim.soz_yukla(stem)
    return all(str(n) in s and s[str(n)].get('hint')==[bet,y0,y1] and os.path.exists(kesim.nomi(stem,n,bet)) for n,bet,y0,y1,_ in kesim.havolalar(stem,KBY))
done=[]
for stem,parts in by.items():
    if only and stem not in only: continue
    if not all(os.path.exists(f'{U}/_ish/holat/{c}.done') and os.path.exists(f'{U}/_ish/qismlar/{c}.md') for c,*_ in parts): continue
    f=files[stem]; org,year=f['rel'].split('/')[:2]
    outdir=f'{U}/{org}/{year}'; os.makedirs(outdir,exist_ok=True)
    imgdir=f'{outdir}/{stem}_UZ_rasmlar'; os.makedirs(imgdir,exist_ok=True)
    if not rasmlar_tayyor(stem): print(stem, 'rasmlar kesildi:', *kesim.buyruq_avto(stem, KBY))
    kerak=set()
    lines=[]; n=0; ni=0
    for c,a,b,src in parts:
        for ln in open(f'{U}/_ish/qismlar/{c}.md',encoding='utf-8').read().splitlines():
            m=RX.match(ln)
            if m:
                p=int(m.group(1)); y0=int(m.group(2) or 0); y1=int(m.group(3) or 100)
                n+=1; name=f'r{n:03d}_b{p}.png'
                kerak.add(name)
                lines.append(f'![Asl manba, {p}-bet]({stem}_UZ_rasmlar/{name})' if os.path.exists(f'{imgdir}/{name}') else f'*[Rasm: asl manbaning {p}-beti]*')
            else:
                def ich(m):
                    global ni
                    ni+=1; name=f'r{200+ni:03d}_b{int(m.group(1))}.png'; kerak.add(name)
                    return f'![Asl manba, {int(m.group(1))}-bet]({stem}_UZ_rasmlar/{name})' if os.path.exists(f'{imgdir}/{name}') else ''
                lines.append(kesim.RXI.sub(ich,ln))
    md='\n'.join(lines)+'\n'
    mdp=f'{outdir}/{stem}_UZ.md'; open(mdp,'w',encoding='utf-8').write(md)
    if n+ni==0: shutil.rmtree(imgdir,ignore_errors=True)
    else: [os.remove(f'{imgdir}/{x}') for x in os.listdir(imgdir) if x not in kerak and re.fullmatch(r'r\d+_b\d+\.png',x) and int(x[1:].split('_')[0])<=n]  # n dan katta raqamlar — qo'lda qo'shilgan rasmlar
    r=subprocess.run(['pandoc',mdp,'-f','markdown+tex_math_dollars+subscript+superscript+pipe_tables-yaml_metadata_block-smart-implicit_figures','-o',f'{outdir}/{stem}_UZ.docx','--resource-path',outdir],capture_output=True,text=True)
    done.append((stem, r.returncode, r.stderr.strip()[:300]))
for d in done: print(*d)
