ulush({1: 8, 2: 6, 3: 7, 4: 6, 5: 7, 6: 6, 7: 7, 8: 6, 9: 7})

# 1-masala
yechim('1.d', r"""[E]. $E = 3.382\times10^{-19}$ J energiya [E] o'tishiga, ya'ni 2p va 3d orbitallar orasidagi o'tishga mos keladi.

Energiyalar farqi [10^−19^ J]: [A]: 33.9, [B]: 36.9, [C]: 5.1, [D]: 2.8, [E]: 3.4. (1 ball)""")
almash('1.d', 'yechim', "[A]: 33.9", "[A]: 33.6")
kontekst('1.e', "")
for r in ('1.e', '1.f'):
    a, b = PT[r]['yechim_md'].split('\n\n', 1)
    qosh(r, 'shart', a.replace('\n', '\n\n'))
    PT[r]['yechim_md'] = b
kontekst('1.h', "")
kontekst('1.i', "")
qosh('1.h', 'yechim', r"$\dfrac{M}{RT} = \dfrac{\rho}{p}$ dan ham foydalanish mumkin: $\gamma = \dfrac{\rho}{p}(f\lambda)^2 = \dfrac{0.850}{1.013\cdot10^{5}}(3520\times0.116)^2 = 1.40$.")
shart('1.i', """Ushbu gaz quyidagi [A] dan [D] gacha qaysi biri? Bittasini belgilang:

[A] HCl

[B] HF

[C] Ne

[D] Ar""")
yechim('1.i', """[B] M = 20.1 g·mol^−1^ dan bu gaz HF yoki Ne bo'lishi kerak. γ = 1.4 (≠ 5/3 ≈ 1.67) dan bu gaz bir atomli EMAS (ya'ni HCl yoki HF). Demak, bu gaz [B] HF. (1 ball)

Izoh: HF (M = 20.01) va Ne (M = 20.18) ni faqat molyar massa bo'yicha farqlab bo'lmaydi, chunki ρ ning noaniqligini (±0.005 / 0.850 = ±0.6%) hisobga olganda M = 20.10 ± 0.12. Biroq γ = 1.40 ning aniqligi bir atomli gaz (γ = 5/3 ≈ 1.67) imkoniyatini rad etish uchun yetarli.""")

# 2-masala
kontekst('2.c', PT['2.c']['kontekst_md'][PT['2.c']['kontekst_md'].index('### Born'):])
kontekst('2.e', PT['2.e']['kontekst_md'][PT['2.e']['kontekst_md'].index('### Natriy'):])
qosh('2.c', 'shart', '‹m5 b11›')
ochir('2.c', 'yechim', '‹m5 b11›')
_y = PT['2.d']['yechim_md']; _i = _y.index('[Jami')
qosh('2.d', 'shart', _y[:_i]); PT['2.d']['yechim_md'] = _y[_i:]
_y = PT['2.e']['yechim_md']; _i = _y.index('A: CaO')
qosh('2.e', 'shart', _y[:_i]); PT['2.e']['yechim_md'] = _y[_i:]

# 3-masala
_y = PT['3.c']['yechim_md']; _i = _y.index('[D]'); _i = _y.index('\n', _i)
qosh('3.c', 'shart', '\n\n'.join(x.strip() for x in _y[:_i].split('\n') if x.strip()))
yechim('3.c', "[A] Xlorid ionlarining bir qismi kaliy permanganat bilan reaksiyaga kirishadi.\n\n[Jami 1 ball]")

# 5-masala: a) bandi kirish ichida qolib ketgan edi
_k = MS[5]['kirish_md']; _i = _k.index('**a-1)**'); _j = _k.index('**a-1) va a-2)**')
_a = dict(PT['5.b'], raqam='5.a', kod='10n5.a', kontekst_md='', asl_bet={'masala': 17, 'yechim': 17}, asl_ball=[])
_a['shart_md'] = _k[_i:_j].strip(); _a['yechim_md'] = _k[_j:].replace('**a-1) va a-2)**', '').strip()
MS[5]['kirish_md'] = _k[:_i].strip(); MS[5]['punktlar'].insert(0, _a); PT['5.a'] = _a
_y = PT['5.b']['yechim_md']; _i = _y.index('Ionlanish energiyasi n = ∞')
qosh('5.b', 'shart', _y[:_i]); PT['5.b']['yechim_md'] = _y[_i:]
_y = PT['5.e']['yechim_md']; _i = _y.index('‹' if '‹' in _y else '![')
qosh('5.e', 'shart', _y[:_i]); PT['5.e']['yechim_md'] = _y[_i:]
_y = PT['5.e']['yechim_md']; _i = _y.index('Yuqoridagi 3-rasmdan')
qosh('5.d', 'yechim', _y[:_i]); PT['5.e']['yechim_md'] = _y[_i:]
kes('5.e', 'yechim', '42-Xalqaro kimyo olimpiadasi')
_y = PT['5.f']['yechim_md']; _i = _y.index('Ortiqcha energiya 16.7')
qosh('5.f', 'shart', _y[:_i]); PT['5.f']['yechim_md'] = _y[_i:]

# 6-masala
yechim('6.d', "‹m105 b22›\n\nA — benzil metil efir (1 ball; noto'g'ri izomer uchun −1 ball).\n\nB — 2-metilanizol va 3-metilanizol (har biri 1 ball; noto'g'ri izomer uchun −1 ball).\n\nC — 2-feniletanol va 4-metilbenzil spirt (har biri 2 ball; noto'g'ri spirt/fenol uchun −1 ball, efir uchun −2 ball).\n\nD — 2,6-dimetilfenol va 3,5-dimetilfenol (har biri 2 ball; noto'g'ri spirt/fenol uchun −1 ball, efir uchun −2 ball).\n\nHar bir qism bo'yicha ball manfiy bo'lmaydi.")

# 7-masala
qosh('7.a', 'shart', '‹m101 b23›')
yechim('7.a', "‹m13 b23›\n\nMusbat zaryad navbatma-navbat uchta azot atomida joylashadi. B va C uchun har biriga 2 ball.")
qosh('7.b', 'shart', '‹m102 b24›')
_y = PT['7.b']['yechim_md']; _i = _y.index('Har biri 3 ball')
PT['7.b']['yechim_md'] = _y[_i:]
qosh('7.b', 'yechim', '‹m14 b24›\n\nD — ramkadagi OH eliminirlanib hosil bo\'lgan keton (karboksilat guruhli yon zanjir saqlanadi); E — retro-aldoldan keyingi siklik keton; F — glioksilat (OHC–COO^−^).', boshiga=True)
qosh('7.c', 'shart', '‹m103 b24›')
yechim('7.c', "‹m16 b24›\n\n6 ball. To'g'ri uglerod uchun har biriga 1 ball. 6 tadan ortiq har bir uglerod uchun 1 ball ayiriladi. Barcha uglerodlar doira ichiga olinsa — 0 ball.")
_t = PT['7.d']['shart_md']; _i = _t.index('chizing.') + len('chizing.')
shart('7.d', _t[:_i] + "\n\n‹m104 b25›")
yechim('7.d', "‹m18 b25›\n\n5 ball (C4 dagi enantiomer — 3 ball; C4 stereokimyosi noaniq — 3 ball).\n\nQuyidagi tuzilishlar ham qabul qilinadi (har bir bipolyar ionli va protonlangan shakl, guanidin qismining barcha tautomerlari):\n\n‹m106 b25›")

# 8-masala
_y = PT['8.a']['yechim_md']
qosh('8.a', 'shart', r"""**a-1)** Ushbu nylon-6,6 namunasining kimyoviy tuzilishini ko'rsating. [Ehtiyot bo'ling: polikondensatsiya ekvimolyar aralashmadan boshlanganda oxirgi guruhlar qanday bo'ladi?]

**a-2)** Ushbu nylon-6,6 namunasining o'rtacha molekulyar massasi M = 5507.25 (g·mol^−1^) bo'lsa, uning X qiymatini o'nlikning ikkinchi xonasigacha bering. Hisoblash tartibi tegishli tenglama(lar) bilan ko'rsatilishi kerak.

**a-3)** M = 5507.25 (g·mol^−1^) bo'lgan ushbu nylon-6,6 namunasini tayyorlash uchun zarur bo'lgan p qiymatini o'nlikning beshinchi xonasigacha bering. Agar a-2) da son javob olmagan bo'lsangiz, o'rniga 52.50 dan foydalaning.""")
yechim('8.a', r"""**a-1)** HO–[CO(CH~2~)~4~CO–NH(CH~2~)~6~NH]~n~–H yoki unga teng tuzilishlar. Jami 2 ball («n» yo'q bo'lsa −0.5, har bir oxirgi guruh yo'q bo'lsa −0.5 ball).

**a-2)** Zveno molekulyar massasi:

$$M_\mathrm{u} = (12.01\times12 + 1.01\times22 + 14.01\times2 + 16.00\times2)/2 = 226.36/2 = 113.18$$

$$X = (5507.25 - 18.02)/113.18 = 48.50$$

Jami 4 ball; hisoblash xatosi uchun −1 ball.

**a-3)** r = 1 bo'lganda (Carothers tenglamasi) $X = 48.50 = 1/(1-p)$, demak p = 0.97938 (X = 52.50 bo'lganda 0.98095).

[Tarjimon izohi: asl yechimda "eq.(3)" deyilgan, aslida (2) tenglamaning r = 1 bo'lgan holi nazarda tutilgan.]

Jami 3 ball; hisoblash xatosi uchun −1 ball.""")
qosh('8.b', 'shart', r"""**b-1)** X = 11.00 bo'lgan ushbu oligoefirning aniq kimyoviy tuzilishini ko'rsating.

**b-2)** Noma'lum miqdor W (g) ni o'nlikning birinchi xonasigacha hisoblang. Hisoblash tartibi tegishli tenglama(lar) bilan ko'rsatilishi kerak.""")
_y = PT['8.b']['yechim_md']; _i = _y.index("M~w~(adipin"); _b1 = _y.index('[HO(CH')
yechim('8.b', "**b-1)** " + _y[_b1:_y.index('**b-2)**')].strip() + "\n\n**b-2)** " + _y[_i:])

# 9-masala
_t = "ni 2 ta"
qosh('9.b', 'shart', '‹m22 b30›')
yechim('9.b', "‹m107 b30›\n\nYuqoridagi tuzilish (^4^C~1~) — 2 ball (konformatsiya 1 ball, –OH 1 ball); pastdagi tuzilish (^1^C~4~) — 1 ball (konformatsiya 0, –OH 1 ball); boshqalari — 0 ball.")
almash('9.c', 'kontekst', '‹m24 b31›', '‹m111 b31›')
almash('9.d', 'kontekst', '‹m25 b32›', '‹m112 b32›')
_y = PT['9.d']['yechim_md']; _i = _y.index("To'g'ri javob")
qosh('9.d', 'shart', '\n\n'.join(x.strip() for x in _y[:_i].split('\n') if x.strip())); PT['9.d']['yechim_md'] = _y[_i:]

# rasm yozuvlari tarjimasi savol bilan birga tursin
_y = PT['2.c']['yechim_md']; _i = _y.index('*Rasmdagi'); _j = _y.index('A: Na(q)')
qosh('2.c', 'shart', _y[_i:_j].strip()); PT['2.c']['yechim_md'] = _y[_j:]
qosh('7.b', 'shart', '*Rasmdagi yozuvlar: "H2O, base" — H~2~O, asos; "dehydration (−H2O)" — suv chiqib ketishi; "intermediate D / E + F" — D / E va F oraliq mahsulotlari; "retro-aldol reaction" — retro-aldol reaksiya; "dehydration & aromatization" — suv chiqib ketishi va aromatlanish.*')
qosh('7.c', 'shart', '*Rasmdagi yozuvlar: "L-arginine" — L-arginin; "isopentenyl diphosphate" — izopentenil difosfat; "tetrodotoxin (1)" — tetrodotoksin (1).*')
qosh('7.d', 'shart', '*Rasmdagi yozuvlar: "2-deoxy-3-oxo-D-pentose" — 2-dezoksi-3-okso-D-pentoza; "isopentenyl diphosphate" — izopentenil difosfat; "tetrodotoxin (1)" — tetrodotoksin (1).*')
