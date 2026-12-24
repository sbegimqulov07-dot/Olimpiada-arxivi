# Hamma hujjat rasmlarini yangi usulda kesadi (2 jarayon). Tartib: saytdagi nazariy → boshqa nazariy → amaliy → tayyorlov.
import sys, re, os, time, traceback
sys.path.insert(0, '/home/claude/olimpiada-arxivi/Olimpiada_arxivi_UZ/_ish/skript')
import kesim
from multiprocessing import Pool
by = kesim.navbat()
def ustun(s):
    y = int(re.search(r'ChO(\d{4})', s).group(1)); im = s.startswith('IMChO')
    k = 0 if 'nazariy' in s and 'prep' not in s or 'ilova' in s else 1 if 'amaliy' in s and 'prep' not in s else 2
    return (im, k, -y)
def ish(s):
    t = time.time()
    try: n, b = kesim.buyruq_avto(s, by)
    except Exception as e: open('/home/claude/kesim.log', 'a').write(f'XATO {s} {e!r}\n{traceback.format_exc()[-600:]}\n'); return
    open('/home/claude/kesim.log', 'a').write(f'{s} {n} {round(time.time()-t)}s {b}\n')
if __name__ == '__main__':
    flt = sys.argv[1] if len(sys.argv) > 1 else '.'
    st = sorted([s for s in by if re.search(flt, s) and kesim.havolalar(s, by)], key=ustun)
    BITGAN = {q.split()[0] for q in open('/home/claude/kesim.log') if not q.startswith(('XATO','TUGADI','Trace',' '))} if os.path.exists('/home/claude/kesim.log') else set()
    st = [x for x in st if x not in BITGAN]
    print(len(st))
    with Pool(int(os.environ.get("JARAYON", "1"))) as p: p.map(ish, st, chunksize=1)
    open('/home/claude/kesim.log', 'a').write('TUGADI ' + flt + '\n')
