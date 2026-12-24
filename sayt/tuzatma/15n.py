ulush({1: 8, 2: 7, 3: 7, 4: 6, 5: 8, 6: 8, 7: 8, 8: 8})   # rasmiy "(N ball)" sarlavhalari, jami 60

# ---------- 1-masala ----------
kontekst('1.1.2', '')
shart('1.1.2', "Adiabatik siqish bosqichida qaysi kattalik(lar) o'zgarmas qoladi? Aylana ichiga oling.\n\nU     H     S     G     V")
almash('1.1.1', 'yechim', "4.1 va 4.3 dan tashqari", "1.4.1 va 1.4.3 dan tashqari")
yechim('1.1.2', "Aylanaga olinadigan kattalik: **S** (entropiya), chunki qaytar adiabatik jarayonda entropiya o'zgarmaydi.\n\nTo'g'ri javob uchun 2 ball. Har bir noto'g'ri variant uchun minus 1 ball, jami 0 dan kam emas.")
yechim('1.2.1', "**Javob: c** (foydalanuvchi xavfsizligi nuqtai nazaridan) — 1 ball")
yechim('1.2.2', "**Javob: d** (C–Cl bog'i nurlanish ta'sirida oson uziladi, erkin radikallar hosil bo'ladi) — 1 ball")
yechim('1.2.3', "**Javob: a** (u reaksiyaga ko'proq kirishadi va oson parchalanadi) — 1 ball")
yechim('1.3', r"""CF~3~CH~2~F: COP = ΔH~vap~ / (C~V~(gaz)(T~2~ − T~1~)) = 2.80 — 1 ball; samaradorlik yaxshilandimi: **Yo'q** (2.80 < 4.10) — 0.5 ball

CF~3~CF=CH~2~: COP = 1.59 — 1 ball; samaradorlik yaxshilandimi: **Yo'q** (1.59 < 4.10) — 0.5 ball""")
kes('1.4.1', 'kontekst', "CF~3~CF=CH~2~", "Maishiy texnikadan farqli")
almash('1.4.2', 'shart', "Agar 4.1 da", "Agar 1.4.1 da")
almash('1.4.4', 'yechim', "x (4.3 ga qarang)", "x (1.4.3 ga qarang)")
almash('1.4.4', 'yechim', "- a) Ortadi\n- b) O'zgarmaydi\n- c) Kamayadi", "")

# ---------- 2-masala ----------
almash('2.1.2', 'yechim', "6 ball (grafik uchun 2 ball + kvazistatsionar tenglamalar uchun 4 ball)",
  r"""6 ball (grafik uchun 2 ball + kvazistatsionar tenglamalar uchun 4 ball)

[Tarjimon izohi: rasmiy yechimda tezliklar nisbati yozilgan. (3a) da bitta R hosil bo'lishiga β ta In sarflanishini hisobga olsak, $I = \dfrac{k(3c)[\mathrm{Ac}]}{\beta\,(k(3c)[\mathrm{Ac}] + k(3b))}$; u ham [In]~0~ ga bog'liq emas.]""")
kes('2.1.3', 'kontekst', "Grafik", "Shilov mexanizmi noto'g'ri")
kes('2.1.3', 'yechim', "**(II) «Kinetik qo'shilish»**")

# ---------- 3-masala ----------
almash('3.2.3', 'shart', "2.1-savoldagi", "3.2.1-savoldagi")
almash('3.2.4', 'shart', "2.1-savoldagi", "3.2.1-savoldagi")
kontekst('3.2.3', '')
qosh('3.2.2', 'shart', "‹m5›")
yechim('3.2.2', "‹y6›\n\nYuqoridan pastga: H > HG~a~ > HG~b~ > HG~2~.\n\n1 ball — eng yuqori ΔG°(H) uchun,\n\n1 ball — eng past ΔG°(HG~2~) uchun,\n\n1 ball — ΔG°(HG~a~) > ΔG°(HG~b~) uchun.\n\nJami 3 ball")

# ---------- 4-masala ----------
kontekst('4.3', '')
yechim('4.3', "Fosfor sulfidi P~4~S~3~ — molekulyar qafas.\n\n‹y7›\n\n3 ball\n\n(Oltingugurt va fosforning valentliklari to'g'ri bo'lgan har qanday mantiqiy tuzilish ham qabul qilinadi. Ikkala elementning ham ekvivalent bo'lmagan atomlari bor tuzilish uchun 1 ball.)")
ochir('4.4', 'yechim', "Reaksiya tenglamalarini yozing.")
qosh('4.2', 'yechim', "[Tarjimon izohi: rasmiy yechimda qatorlar bo'yicha ballar yig'indisi 9 chiqadi, jami esa 8 ball deb berilgan.]")

# ---------- 5-masala ----------
ochir('5.1.4', 'yechim', "[Tarjimon izohi: manbaning matn qatlamida bu tenglama buzilgan; u tasvirdan emas, tenglashtirish asosida tiklandi.]")
qosh('5.1.5', 'yechim', "[Tarjimon izohi: rasmiy jadval bo'yicha bu savol jami 6 ball; yechimdagi «6 ball» belgisi jami ballga mos keladi.]")
shart('5.2.1', "Turli ftor izotoplarini hosil qiluvchi yadro reaksiyalarini to'ldiring.\n\na) ^18^O + ^1^~1~H → … + ^18^F\n\nb) … + ^2^~1~D → ^18^F + α\n\nc) ^19^F + ^2^~1~D → ^20^F + …\n\nd) ^16^O + … → ^18^F + ^1^~1~H + n")
yechim('5.2.1', "a) ^18^O + ^1^~1~H → **n** + ^18^F — 0.5 ball\n\nb) **^20^Ne** + ^2^~1~D → ^18^F + α — 0.5 ball\n\nc) ^19^F + ^2^~1~D → ^20^F + **^1^~1~H** — 0.5 ball\n\nd) ^16^O + **α** → ^18^F + ^1^~1~H + n — 0.5 ball")
kontekst('5.2.2', '')
qosh('5.2.2', 'shart', "Jadvaldagi yadrolar uchun yemirilish turini aniqlang: ^11^C, ^20^F, ^17^F, ^14^C.")
yechim('5.2.2', "| Yadro | ^11^C | ^20^F | ^17^F | ^14^C |\n|---|---|---|---|---|\n| Yemirilish turi | β^+^ | β^−^ | β^+^ | β^−^ |\n\nHar biri 0.5 ball.")
kes('5.2.3', 'kontekst', "Jadvaldagi yadrolar", "Ftor-18 ni olish uchun")
almash('5.2.3', 'shart', "Yadro reaksiyalari unumlarining nisbati …/… = 144.7.", r"Yadro reaksiyalari unumlarining nisbati $\eta(^{18}\mathrm{O}\to{}^{18}\mathrm{F})/\eta(^{16}\mathrm{O}\to{}^{17}\mathrm{F}) = 144.7$.")
kontekst('5.2.4', '')

# ---------- 6-masala ----------
yechim('6.1', "‹y10›\n\n*Baholash: A, B, C, D, E, X, Y — har biri 4 ball. A, B, C uchun: har qanday mantiqiy izomer 1 ball; (C~5~H~9~N)~n~ formulali, lekin 3-tartibli simmetriya o'qi bo'lmagan boshqa mantiqiy tuzilishlar (B, C) — 2 ball. D va E: har qanday mantiqiy izomer 1 ball. X va Y: boshqa tuzilishlar faqat ikkala sxemaga ham mos kelsa baholanadi; X va Y o'rni almashsa — 3 ball.*")

# ---------- 7-masala ----------
kontekst('7.2', "Tabiiy pelletierin (XS) sintezi yaqinda nortropanol A ni o'zgartirishga asoslanib tasvirlangan.\n\n‹m10›")
kontekst('7.4', "XS ning enantiomeri xiral tert-butansulfinamid (H) yordamida sintez qilingan:\n\n‹m12›")

# ---------- 8-masala ----------
# 8.1a–e savollari kirishda qolib ketgan edi: ular alohida punktlarga chiqarildi.
_Y1 = "| n(C) > n(O) | n(C) < n(O) | n(C) = n(O) | Ma'lumot yetarli emas |\n|---|---|---|---|\n| ☒ | ☐ | ☐ | ☐ |\n\n— 1 ball"
def _p(raq, kontekst_md, shart_md, yechim_md, b1, b2):
    return {'kod': '15n' + raq, 'raqam': raq, 'ball': 0, 'asl_ball': [], 'kontekst_md': kontekst_md, 'shart_md': shart_md, 'yechim_md': yechim_md, 'asl_bet': {'masala': b1, 'yechim': b2}}
_new = [
 _p('8.1.1', '', "X~1~ dagi uglerod va kislorod atomlari sonlari orasidagi munosabatni aniqlang (to'g'ri variantni belgilang).\n\n- n(C) > n(O)\n- n(C) < n(O)\n- n(C) = n(O)\n- Ma'lumot yetarli emas",
    "**n(C) > n(O)** — 1 ball. Bu keyingi yechimdan ham ko'rinadi: X~1~ ning eng oddiy formulasi C~2~H~4~O.", 35, 35),
 _p('8.1.2', '', "X~1~ ning eng oddiy (empirik) formulasini toping. Javobingizni hisob-kitoblar bilan isbotlang.",
    r"""1a savolga ko'ra uch variant mumkin (q — progressiya maxraji):

| Tengsizlik | Formula | Ildizlar q |
|---|---|---|
| n(H) > n(C) > n(O) | C~qn~H~q²n~O~n~ | 2.00 va 7.93 |
| n(C) > n(H) > n(O) | C~q²n~H~qn~O~n~ | −1.21 va 1.32 |
| n(C) > n(O) > n(H) | C~q²n~H~n~O~qn~ | −0.06 va 1.66 |

Masalan, birinchi holda $\dfrac{12.01qn}{12.01qn + 1.008q^2n + 16.00n} = 0.5453$. Faqat bitta musbat butun ildiz bor (q = 2), shuning uchun eng oddiy formula **C~2~H~4~O**.

Masalaning qo'yilishi — 1 ball; keltirib chiqarish — 1 ball; natija — 2 ball. Jami 4 ball (boshqa yondashuvlar ham mumkin).""", 35, 36),
 _p('8.1.3', "X ning X~1~ ga biotransformatsiyasi fermentlar katalizlaydigan ikki bosqichda quyidagi tenglashtirilgan reaksiya tenglamalari bo'yicha sodir bo'ladi (NAD^+^ va NADH — nikotinamid adenin dinukleotidning oksidlangan va qaytarilgan shakllari):\n\nX + NAD^+^ → X~0~ + NADH + H^+^  (1)\n\nX~0~ + NAD^+^ + H~2~O → X~1~ + NADH + H^+^  (2)",
    "X ning molekulyar formulasini toping.",
    r"""Ikki reaksiya tenglamasidan X ning formulasi: C~2n~H~4n~O~n~ + 2H − O = C~2n~H~4n+2~O~n−1~.

$$\dfrac{1.008(4n+2)}{12.01\cdot 2n + 1.008(4n+2) + 16.00(n-1)} = 0.1194$$

n = 3, X ning molekulyar formulasi **C~6~H~14~O~2~**.

Keltirib chiqarish — 2 ball; natija — 2 ball. Jami 4 ball""", 36, 36),
 _p('8.1.4', "X ning kichik (ikkilamchi) metabolik o'zgarishi sitoxrom P450 ga bog'liq monooksigenaza bilan katalizlanadi. Bu reaksiyada ikki birikma — X~2~ (massa bo'yicha 51.56% kislorod va 9.74% vodorod) va X~3~ hosil bo'ladi.",
    "X~2~ ning molekulyar formulasini toping va uning tuzilishini chizing.",
    r"""$$n(\mathrm{C}) : n(\mathrm{H}) : n(\mathrm{O}) = \dfrac{100-51.56-9.74}{12} : \dfrac{9.74}{1.008} : \dfrac{51.56}{16.00} = 1 : 3 : 1$$

— 1 ball

Vodorod atomlari soni juft bo'lishi kerak, shuning uchun molekulyar formula **C~2~H~6~O~2~** (1 ball). Shu formulali yagona barqaror modda — etilenglikol **HO–CH~2~–CH~2~–OH** (1 ball).""", 37, 37),
 _p('8.1.5', "X tarkibida faqat birlamchi va ikkilamchi uglerod atomlari bor. X~0~ va X~3~ umumiy funksional guruhga ega.",
    "X, X~1~ va X~3~ ning tuzilish formulalarini chizing.",
    "‹y19›\n\n*Baholash: X, X~1~, X~3~ — har biri 4 ball. Noto'g'ri bo'lsa: X uchun — to'yingan bo'lsa 0.5, tarmoqlanmagan bo'lsa 0.5, spirt va efir guruhlari bo'lsa 0.5 ball; X~1~ uchun — molekulyar formulasi to'g'ri bo'lsa 0.5, karboksil guruh uchun 1 ball; X~3~ uchun — molekulyar formulasi to'g'ri bo'lsa 0.5, aldegid uchun 1 ball.*", 37, 37),
]
for _q in _new:
    for _k in ('shart_md', 'yechim_md', 'kontekst_md'):
        _t = _q[_k]; _q[_k] = ''
        PT[_q['raqam']] = _q
        qosh(_q['raqam'], _k[:-3], _t)
    _q['kontekst_md'] = _q['kontekst_md'].strip(); _q['shart_md'] = _q['shart_md'].strip(); _q['yechim_md'] = _q['yechim_md'].strip()
MS[8]['punktlar'][:0] = _new
kes(8, 'kirish', "1a. X~1~ dagi")
kontekst('8.2', "Tibbiy tadqiqotda tegishli himoyasiz X asosidagi erituvchilar bilan doimiy ishlaydigan xodimlarning qonida X ning turg'un (statsionar) konsentratsiyasi kuzatilgan.")
qosh('8.2', 'shart', "‹m13›")
yechim('8.2', "Grafik raqami: **1** (5 ball); agar 5 deb javob berilsa — 2.5 ball.\n\n‹m13›")
kontekst('8.3', "Uglevodorodli (hatto aromatik) ifloslantiruvchilarni dengiz suvi va tuproqdan yo'qotish uchun turli bakteriyalardan foydalanish ham istiqbolli usul hisoblanadi. Aerob sharoitda benzol (yuqori sxema) va monotsiklik aromatik uglevodorod P (massa bo'yicha 91.25% uglerod; pastki sxema) quyidagicha biologik parchalanadi (dastlabki uch bosqich tenglashtirilgan):\n\n‹m15›\n\nP~3~ yodoform sinamasida musbat natija beradi. P~3~ ning 100 mg namunasini to'liq neytrallash uchun 0.100 M KOH eritmasidan 6.41 mL talab qilinadi.")
ochir('8.3', 'yechim', "Sizning ishingiz", "[Tarjimon izohi: ballar taqsimoti matn qatlamida aniq ustunlarga bog'lanmagan; yuqoridagi ro'yxat qiymatlar ketma-ketligi bo'yicha berildi.]")
almash('8.3', 'yechim', "P~1~ — 2 ball (izomer uchun 1 ball); P~2~ — 3 ball (izomer uchun 1 ball); P~3~ — 3 ball (tautomer uchun 1 ball).", "P~1~ — 3 ball (izomer uchun 1 ball); P~2~ — 3 ball (izomer uchun 1 ball); P~3~ — 2 ball (tautomer uchun 1 ball). Hisob-kitob va mulohazalar — 4 ball.")
kontekst('8.4', "Alicycliphilus mikroorganizmlari hatto tuproqda ham aromatik uglevodorodlarni biologik parchalashga qodir. Bu jarayon uchun mos elektron akseptori, masalan, Y~1~ noorganik anioni kerak (dastlabki uch bosqich tenglashtirilgan).\n\n‹m16›\n\nY~2~ oraliq anion fermentlar ta'sirida quyidagi tenglashtirilgan reaksiya tenglamasi bo'yicha parchalanadi:\n\nY~2~(aq) → Y~3~(aq) + Y~4~(g),\n\nbunda Y~3~ va Y~4~ ning har biri faqat bitta element atomlaridan tuzilgan. T~2~ tarkibida ikkita bir xil kislorodli funksional guruh yo'q. T~2~ Ag~2~O ning ammiakli eritmasi bilan ishlov berilganda cho'kma beradi, Y~3~ esa bermaydi.")
yechim('8.4', "‹y201›\n\n*Y~1~ = ClO~3~^−^, Y~2~ = ClO~2~^−^, Y~3~ = Cl^−^, Y~4~ = O~2~ (har biri 1.5 ball; markaziy atom yoki element noto'g'ri bo'lsa — 0.5 ball). T~1~ — fenol, 2 ball (noto'g'ri, lekin molekulyar formulasi to'g'ri yoki aldegid bo'lsa — 1 ball). T~2~ — 5 ball (noto'g'ri bo'lsa: molekulyar formula 1, aldegid 1, ikkita bir xil kislorodli guruh bo'lmasa 0.5 ball; yarim atsetal 5 ball, boshqa tautomerlar 3 ball).*")
