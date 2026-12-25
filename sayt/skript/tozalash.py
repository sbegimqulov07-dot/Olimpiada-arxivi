# Matnni o'qishga tayyorlash: javob varaqasi qoldiqlari, ball jadvallari, kolontitul va bo'sh jadvallarni olib tashlaydi.
import re
RX_IZOH = re.compile(r'<!--.*?-->', re.S)
def bloklar(x): return [b for b in re.split(r'\n[ \t]*\n', x) if b.strip()]
def yig(bs): return '\n\n'.join(b.strip('\n') for b in bs).strip()
def sof(b): return re.sub(r'\s+', ' ', re.sub(r'[*_~^$\\{}]|<!--.*?-->', '', b, flags=re.S)).strip()
KOLON = re.compile(r"^(?:\*|_|#|\s)*(?:"
    r"(?:Ism|Kod|Familiya|Mamlakat|Davlat|Til|Talaba(?:ning)?(?: ismi| kodi)?|Ishtirokchi(?: kodi)?|ID)\s*:?(?:\s*(?:Ism|Kod|Familiya|Mamlakat|Davlat|Til|Talaba kodi)\s*:?)*[\s_.]*"
    r"|\d+-(?:IChO|Xalqaro kimyo olimpiadasi)[^\n]{0,90}(?:versiya|bet|tur|varaqa\w*)\s*[-–—,]?\s*\d*(?:-bet)?"
    r"|(?:IChO|ICHO)[- ]?\d{0,4}[^\n]{0,60}(?:rasmiy|versiya)[^\n]{0,40}"
    r"|Rasmiy (?:variant|inglizcha versiya)[^\n]{0,30}"
    r"|[QA]\d+-\d+"
    r"|XALQARO KIMYO OLIMPIADASI[^\n]{0,60}|SLOVAKIYA va CHEXIYA,? ?\d{0,4}"
    r"|Xalqaro kimyo olimpiadasi ?/ ?[^\n]{0,80}\d{4}[^\n]{0,20}"
    r"|Kolontitul[^\n]*"
    r"|\(?Betning (?:pastki|yuqori) qismi[^\n]*"
    r"|\d+ ?[-/] ?\d+-bet|\d+-bet|Bet \d+(?: / \d+)?"
    r"|Javob varaqa\w*(?:\s*[-–—:]?\s*\d*)?|\d+-masala\.? ?[—–-]? ?[Jj]avob varaqa\w*"
    r"|\[?(?:Javob|Hisob-kitob|Yechim|Chizma|Rasm)(?: uchun)? (?:bo'sh )?joy[^\n\]]{0,60}\]?"
    r")(?:\*|_|\s)*$")
SARL = r"(?:Batafsil |Sizning |Qisqa )?(?:Hisob(?:-kitob)?(?:lash)?(?:lar)?(?:i|ingiz)?|Hisoblash(?:lar)?|Isbot(?:lash)?|Javob(?:lar)?(?:ingiz)?|Yechim(?:ingiz)?|Tenglama(?:lar)?|Reaksiya(?:lar)?(?: tenglamasi)?|Tuzilish(?:i|lar)?|Struktura|Tushuntirish|Asoslash|Ish(?:ingiz)?|Formula(?:si)?|Sxema)"
YORLIQ = re.compile(rf"^(?:\*|_|-|•|\s)*(?:{SARL})(?:\*|_|\s)*[:.]?(?:\*|_|\s)*$", re.I)
def joy_qatori(q):
    """Javob yoziladigan bo'sh qator: «Platina massasi:», «K = ____», «A:   B:», «i.»"""
    s = re.sub(r"\s*\((?:javob|natija)\w*[^()]{0,90}(?:yozing|bering|yaxlitlang)[^()]{0,20}\)", '', sof(q), flags=re.I).strip('-•| ')
    if not s: return True
    if '?' in s or len(s) > 90: return False
    if re.search(r"quyidag|yuqoridag|tanlang|chiqay|saqlaydi|holatlar|berilgan|ma'lum|ko'ra\b|bo'lsin|faraz|hisoblang|aniqlang|yozing|chizing", s, re.I): return False
    if re.fullmatch(r'[(\[]?(?:[ivx]{1,4}|[a-zA-Z]|\d{1,2})[)\].:]{0,2}', s): return True
    if '____' in s or re.search(r'\.{6,}|…{2,}', s): return True
    if re.fullmatch(r"(?:[^:=]{1,42}[:=]\s*[%°A-Za-z/·⁻−\d⁻¹²³ ]{0,14}\s*)+", s) and re.search(r'[:=]\s*(?:[%°A-Za-z/·⁻−⁻¹²³ ]{0,14})$', s) and not re.search(r'[=:]\s*[-−]?\d', s): return True
    return False
def jadval(b): return all(q.strip().startswith('|') for q in b.strip().split('\n') if q.strip()) and b.count('|') > 3
def katak(b): return [[c.strip() for c in q.strip().strip('|').split('|')] for q in b.strip().split('\n') if q.strip() and not re.fullmatch(r'\s*\|?[\s:|-]+\|?\s*', q)]
BALLSOZ = re.compile(r"^(?:Savol(?:lar)?|Punkt(?:lar)?|Topshiriq(?:lar)?|Ball(?:lar)?(?:i)?|Jami(?: ball)?|Umumiy(?: ball)?|Maks(?:imal)?\.?(?: ball)?|Natija|Olingan(?: ball)?|Masala|Kod|Baho|Ulush|To'plangan ball|Bet|Σ|Foiz)$", re.I)
def ball_jadvali(b):
    if not jadval(b): return False
    k = [sof(c) for r in katak(b) for c in r]; to = [c for c in k if c]
    if not to: return True
    # oxirgi qatorda qo'shiluvchilar yig'indisi oxirgi katakka teng bo'lsa — ball jadvali
    r0 = [c for c in katak(b)[0]]; rr = [[float(sof(c).replace(',', '.')) if re.fullmatch(r'\d+(?:[.,]\d+)?', sof(c)) else None for c in r] for r in katak(b)[1:]]
    if len(katak(b)) == 2 and len(r0) >= 4 and re.search(r'masala|topshiriq|jami|%', sof(r0[-1]) + sof(r0[-2]), re.I) and sum(v is not None for v in rr[0]) >= len(r0) - 1: return True
    bs = sum(1 for c in to if BALLSOZ.match(c)); oz = sum(1 for c in to if BALLSOZ.match(c) or re.fullmatch(r"[\dA-Za-z]{0,3}[.\-]?[\da-z]{0,3}(?:[.\-][\da-z]{1,3})?\)?|\d+(?:[.,]\d+)?(?: ?%| ball)?|\d+-masala|[ivx]+", c))
    return bs >= 1 and oz >= 0.93 * len(to) and (bs >= 2 or len(to) <= 12)
BIRLIK = re.compile(r"(?:(?:[kmμnpcdG]?(?:J|g|L|m|s|mol|V|A|K|Pa|W|C|eV|M|bar|atm|min|h|yil)(?:[−\-⁻]?\d)?|%|°C)[·/× ]*)+")
def bosh_katak(c): return not sof(c) or bool(BIRLIK.fullmatch(sof(c)))
def bosh_jadval(b):
    """Faqat sarlavhasi (va qisqa tartib belgisi) bor, qolgan kataklari bo'sh jadval."""
    if not jadval(b): return False
    k = katak(b)
    if not k: return True
    ich = [c for r in k[1:] for c in r[1:]] or [c for r in k for c in r[1:]]
    return len(ich) > 0 and all(bosh_katak(c) for c in ich) and all(len(sof(r[0])) <= 4 for r in k[1:]) and (len(k) > 1 or not any(sof(c) for c in k[0][1:]))
shaffof = lambda b: bool(re.match(r'\s*(?:!\[|\*?\[?Tarjimon izohi|\*Rasm)', RX_IZOH.sub('', b)))
def oxir_tozala(bs):
    """Savol oxiridagi javob varaqasi qoldig'ini oladi (birinchi blok — savolning o'zi — saqlanadi)."""
    i = len(bs) - 1
    while i >= 1:
        b = RX_IZOH.sub('', bs[i])
        if shaffof(b): i -= 1; continue
        qs = [q for q in b.split('\n') if q.strip()]
        if YORLIQ.match(b.strip()) or bosh_jadval(b) or (qs and all(joy_qatori(q) or YORLIQ.match(q) for q in qs) and not b.strip().startswith('$$')): del bs[i]; i -= 1; continue
        break
    return bs
def bosh_tozala(bs):
    """Kontekst boshidagi — oldingi punkt javob varaqasidan qolgan — bo'laklarni oladi."""
    while bs:
        b = RX_IZOH.sub('', bs[0]).strip(); qs = [q for q in b.split('\n') if q.strip()]
        joy = lambda b: YORLIQ.match(b) or bosh_jadval(b) or (b and not b.startswith('$$') and not shaffof(b) and all(joy_qatori(q) or YORLIQ.match(q) for q in b.split('\n') if q.strip()))
        if not b or joy(b): del bs[0]; continue
        if len(bs) > 1 and len(sof(b)) < 45 and not re.search(r'[.?!:]$', sof(b)) and not b.startswith(('#', '!', '|', '**', '$$')) and joy(RX_IZOH.sub('', bs[1]).strip()): del bs[:2]; continue
        break
    return bs
def umumiy(x):
    x = x.replace('[Javob uchun joy]', '')
    out = []
    for b in bloklar(x):
        s = RX_IZOH.sub('', b).strip()
        if not s: out.append(b); continue
        if ball_jadvali(s): continue
        qs = [q for q in b.split('\n') if not KOLON.match(RX_IZOH.sub('', q)) or not RX_IZOH.sub('', q).strip()]
        b = '\n'.join(qs)
        if not b.strip(): continue
        if re.match(r"^[^\n]{0,60}[Uu]mumiy ballning \d+(?:[.,]\d+)? ?% ?i[^\n]*$", s): continue
        if re.fullmatch(r"\**\s*(?:Umumiy|Jami|Nazariy tur) ball(?:dan|ning|i)?\s*:?\s*\d+(?:[.,]\d+)? ?%(?: ?i)?\.?\s*\**", s): continue
        out.append(b)
    return yig(out)
def tozala(x, qism=''):
    x = umumiy(x)
    x = re.sub(r'^\s*(-{3,}|\*{3,})\s*$', '', x, flags=re.M)
    x = re.sub(r'(\s*(?:<!--[^>]*-->|^#+ [^\n]*$))+\s*\Z', '', x, flags=re.M)
    bs = bloklar(x)
    if qism == 'shart': bs = oxir_tozala(bs)
    if qism == 'kontekst': bs = bosh_tozala(bs)
    if qism == 'kontekst':
        # javob varaqasidan qolgan harflar qatori (G V S H p) yoki yakka yorliq
        while bs and re.fullmatch(r"(?:\S{1,3}\s+){1,}\S{1,3}|Ha\s+Yo'q", sof(bs[0])) and not re.search(r'[=→⇌]', bs[0]): bs = bs[1:]
        if bs and not any(shaffof(b) or jadval(b) for b in bs):
            y = sof(yig(bs))
            if (len(y) < 45 and not re.search(r'[.?!:;=→⇌]', y) and not yig(bs).lstrip().startswith('#')) or re.fullmatch(r"(?:\S{1,3}\s+){1,}\S{1,3}", y): bs = []
    if qism == 'kirish' and bs and re.fullmatch(r"\(?\d+(?:[.,]\d+)? ball\)?\.?", sof(bs[0])): bs = bs[1:]
    x = yig(bs)
    return re.sub(r'\n{3,}', '\n\n', x).strip()

# «Javob varaqasida …» iboralari: saytda javob varaqasi yo'q
_YAD = r"[Jj]avob(?:lar)? (?:varaqa(?:si|ngiz|lari)?|varag'i|varaqlari)(?:dagi|dan|da|ga|ning|ni)?"
_VAR = rf"(?:\*\*{_YAD}\*\*|\*{_YAD}\*|{_YAD})"
RX_VJ = re.compile(rf"^(?:Javob(?:ingiz|laringiz|lar)?(?:ni|ning)?\s+)?(?:to'g'ri\s+(?:javob(?:lar|\(lar\))?(?:ni)?\s+)?)?{_YAD}\s*(?:\(\S+\)\s*)?(?:(?:tegishli|to'g'ri|mos|berilgan|kerakli|ajratilgan)\s+)?(?:(?:katak|joy|jadval|bo'sh joy|qator|quti)\S*\s+)?(?:(?:tegishli|to'g'ri|mos)\s+)?(?:\S+\s+)?(?:yozing|belgilang|kiriting|keltiring|ko'rsating|tanlang|qo'ying|bering)\.?$", re.I)
def varaqasiz(x):
    """(matn, varaqa_bormi)"""
    if not re.search(_YAD, x): return x, False
    out = []
    for b in re.split(r'(\n+)', x):
        if not re.search(_YAD, b) or b.strip().startswith('|'): out.append(b); continue
        g = re.split(r'(?<=[.?!:])(\*{0,2}\s+)', b); r = []
        for i in range(0, len(g), 2):
            q = g[i]; ay = g[i + 1] if i + 1 < len(g) else ''
            if re.search(_YAD, q):
                s = re.sub(r'\s+', ' ', re.sub(r'[*_]', '', q)).strip()
                if RX_VJ.match(s) and (len(g) > 1 or len(out) > 1):
                    if '*' in ay: r.append(ay)
                    continue
                katta = bool(re.match(rf"[\s*_-]*{_VAR}", q)) and q.lstrip('*_ -')[:1].isupper()
                y = re.sub(rf"\s*\((?:{_VAR})\s*\)", '', q); y = re.sub(rf"{_VAR}\s*(?:berilgan\s+)?", '', y)
                if katta: y = re.sub(r"^([\s*_-]*)([a-z])", lambda z: z[1] + z[2].upper(), y)
                q = y
            r.append(q + ay)
        out.append(''.join(r).rstrip() if b.strip() else b)
    return re.sub(r'\n{3,}', '\n\n', ''.join(out)).strip(), True
