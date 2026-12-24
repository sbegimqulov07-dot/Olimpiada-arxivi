MANBA = "Yechimlar — 35-IChO (Afina, 2003) rasmiy yechimlarining o'zbekcha tarjimasi (A. Sirota, IUVENTA to'plami)."
YN = ['Y', 'N']
def yn(harflar, ball):
    return [t(f"({h}) fikr", b, YN, j) for (h, j), b in zip(harflar, ball)]
ABCD = ['A', 'B', 'C', 'D']
def harf(nomi, ball, variantlar, togri): return t(nomi, ball, variantlar, togri)

P('1.1', t('To\'g\'ri ifoda', 1, ["(a) *s* = (K~sp~/128)^1/4^","(b) *s* = (K~sp~/256)^1/5^","(c) *s* = 256 K~sp~^1/4^","(d) *s* = (128 K~sp~)^1/4^","(e) *s* = (256 K~sp~)^1/5^","(f) *s* = (K~sp~/128)^1/5^ / 2"], "(b) *s* = (K~sp~/256)^1/5^"),
  "Th(IO~3~)~4~ eriganda nechta va qanday ionlar hosil bo'lishini yozing.", r"$K_{sp} = [\mathrm{Th^{4+}}][\mathrm{IO_3^-}]^4$ ifodasini s orqali yozing.",
  ("Th(IO₃)₄ eriganda [IO₃⁻] nimaga teng?", ["4s", "s", "s/4"]), 'muvozanat', taklif=False)
P('1.2', t('Tenglama', 1, ["(a) [H^+^] = c~HCl~","(b) [H^+^] = c~HCl~ + K~w~/[H^+^]","(c) [H^+^] = c~HCl~ + K~w~","(d) [H^+^] = c~HCl~ − K~w~/[H^+^]"], "(b) [H^+^] = c~HCl~ + K~w~/[H^+^]"),
  "Eritmadagi H^+^ ikki manbadan keladi.", "Zaryadlar balansini yozing: musbat ionlar = manfiy ionlar.",
  ("Qaysi tenglamadan boshlanadi?", ["Zaryadlar balansi: [H⁺] = [Cl⁻] + [OH⁻]", "[H⁺] = [OH⁻]", "[H⁺][Cl⁻] = Kw"]), 'kislota-asos muvozanati', taklif=False)
P('1.3', t("Noto'g'ri fikr", 1, ["(a) Glyukozaning 0.5 M suvli eritmasi 90 g glyukozani eritib, 1000 mL eritma hosil qilish yo'li bilan tayyorlanadi.","(b) 1.00 mmol glyukozaning massasi 180 mg.","(c) 0.0100 mol glyukozada 0.0100×24×N~A~ ta atom bor.","(d) 90.0 g glyukozada 3×N~A~ ta uglerod atomi bor.","(e) 100 mL 0.10 M eritmada 18 g glyukoza bor."], "(e) 100 mL 0.10 M eritmada 18 g glyukoza bor."),
  "Har bir fikrni mol = massa / molyar massa bilan tekshiring.", "Molyar konsentratsiya va hajmdan mol sonini toping.",
  ("Eritmadagi modda miqdori qanday topiladi?", ["n = c·V (V litrda)", "n = c/V", "n = c·V (V millilitrda)"]), 'stexiometriya', taklif=False)
P('1.4', t('Ifoda', 1, ["(a) (1000 × ρ) / (M × N~A~)","(b) (1000 × ρ × N~A~) / M","(c) (N~A~ × ρ) / (M × 1000)","(d) (N~A~ × ρ × M) / 1000"], "(b) (1000 × ρ × N~A~) / M"),
  "Avval 1 L suyuqlikning massasini toping.", "Massa → mol → molekulalar soni.",
  ("1 L suyuqlikning massasi (g) qancha?", ["1000ρ", "ρ/1000", "ρ"]), 'stexiometriya', taklif=False)
P('1.5', t('K ifodasi', 1, ["(a) K = K~sp(Ag2CrO4)~ / K~sp(AgCl)~^2^","(b) K = K~sp(Ag2CrO4)~ K~sp(AgCl)~^2^","(c) K = K~sp(AgCl)~ / K~sp(Ag2CrO4)~","(d) K = K~sp(AgCl)~^2^ / K~sp(Ag2CrO4)~","(e) K = K~sp(Ag2CrO4)~ / K~sp(AgCl)~"], "(a) K = K~sp(Ag2CrO4)~ / K~sp(AgCl)~^2^"),
  "Reaksiyani ikkita erish muvozanatidan tuzing.", "Koeffitsient 2 bo'lsa, konstanta darajaga ko'tariladi; teskari reaksiyada teskarisi olinadi.",
  ("K qanday yoziladi?", ["[CrO₄²⁻]/[Cl⁻]²", "[CrO₄²⁻]/[Cl⁻]", "[Cl⁻]²/[CrO₄²⁻]"]), 'muvozanat', taklif=False)
P('1.6', t('NaOH hajmi', 1, ["(a) 5.0 mL","(b) 10.0 mL","(c) 15.0 mL","(d) 20.0 mL"], "(c) 15.0 mL"),
  "pH = pK~2~ bo'lganda qaysi ikki zarracha teng miqdorda bo'ladi?", "H~3~PO~4~ molini toping va bosqichma-bosqich neytrallang.",
  ("pH ≈ 7.2 da qaysi nisbat bajariladi?", ["[H₂PO₄⁻] = [HPO₄²⁻]", "[H₃PO₄] = [H₂PO₄⁻]", "[HPO₄²⁻] = [PO₄³⁻]"]), 'kislota-asos muvozanati', taklif=False)
P('1.7', [t('(a hol) faqat H~3~PO~4~', 0.5, ABCD, 'A'), t('(b hol) 2:1', 0.5, ABCD, 'B'), t('(c hol) 1:1', 0.5, ABCD, 'D')],
  "Ikki ekvivalent nuqtagacha sarflangan hajmlarni solishtiring.", "1-nuqtagacha faqat H~3~PO~4~ titrlanadi, 1- va 2-nuqta orasida esa hamma H~2~PO~4~^−^.",
  ("2-bosqich hajmi nimaga proporsional?", ["Dastlabki H₃PO₄ va NaH₂PO₄ mollari yig'indisiga", "Faqat NaH₂PO₄ moliga", "Faqat H₃PO₄ moliga"]), 'analitik kimyo, kislota-asos muvozanati', taklif=False)
P('1.8', t('Gaz mollari', 1, ['(a) 8','(b) 9','(c) 10','(d) 11','(e) 12'], '(b) 9'),
  "Reaksiyani to'liq tenglashtiring.", "Kislorod faqat N~2~O~4~ dan keladi — C va H sonidan kerakli N~2~O~4~ ni toping.",
  ("1 mol (CH₃)₂NNH₂ ga necha mol N₂O₄ kerak?", ["2", "1", "4"]), 'stexiometriya', taklif=False)
P('1.9', t('Zaryad', 1, ["(a) F","(b) (4/3) F","(c) (3/2) F","(d) 2 F","(e) 3 F"], "(d) 2 F"),
  "Elektrodlardan birida bo'ladigan yarim reaksiyani yozing.", "1 mol suvga necha mol elektron to'g'ri keladi?",
  ("Katodda 1 mol H₂ hosil bo'lishiga necha mol elektron kerak?", ["2", "1", "4"]), 'elektrokimyo', taklif=False)
X = ['alfa', 'beta', 'gamma', 'neytron']
P('1.10', [t('(a hol) X', 0.5, X, 'alfa'), t('(b hol) X', 0.5, X, 'neytron'), t('(c hol) X', 0.5, X, 'beta'), t('(d hol) X', 0.5, X, 'gamma'), t('(e hol) X', 0.5, X, 'gamma')],
  "Massa soni va zaryad saqlanadi.", "Ikki tomondagi yuqori va pastki indekslar yig'indisini tenglang.",
  ("X ning A va Z si qanday topiladi?", ["Chap va o'ng tomon yig'indilari ayirmasidan", "Faqat massa sonidan", "Faqat yadro zaryadidan"]), 'yadro kimyosi', taklif=False)
P('1.11', t("Harorat ko'tarilishi", 1, ["(a) (1/2) × ΔT","(b) (2/3) × ΔT","(c) (3/4) × ΔT","(d) ΔT"], "(b) (2/3) × ΔT"),
  "Ajralgan issiqlik ham, isitiladigan massa ham o'zgaradi.", "ΔT ∝ (hosil bo'lgan suv moli) / (eritmaning umumiy hajmi).",
  ("Ikkinchi tajribada eritmaning umumiy hajmi qancha?", ["15 mL", "20 mL", "10 mL"]), 'termodinamika', taklif=False)
P('1.12', t("Cho'qqilar soni", 1, ['(a) 4','(b) 5','(c) 6','(d) 7','(e) 8','(f) 9'], '(c) 6'),
  "Past ajrata olishda cho'qqilar butun massa soni bo'yicha farqlanadi.", "Barcha izotop kombinatsiyalarining massa sonlarini yozib, takrorlanganlarini birlashtiring.",
  ("Eng kichik massa soni qancha?", ["157", "156", "158"]), 'spektroskopiya', taklif=False)
P('1.13', t('Burchak', 1, ["(a) 22.0 gradus","(b) 22.5 gradus","(c) 23.0 gradus","(d) 23.5 gradus","(e) 24.0 gradus","(f) 24.5 gradus"], "(d) 23.5 gradus"),
  "Bregg tenglamasi: $2d\\sin\\theta = n\\lambda$.", "Eng kichik burchak n = 1 ga mos; keyingi tartib uchun sinusni ko'ring.",
  ("n = 2 uchun qaysi munosabat to'g'ri?", ["sinθ₂ = 2 sinθ₁", "θ₂ = 2θ₁", "sinθ₂ = sinθ₁/2"]), 'kristallar va qattiq jism', taklif=False)
P('1.14', yn([('a','N'),('b','Y'),('c','Y'),('d','N')], [0.25]*4),
  "Taqsimlanish konstantasi va taqsimlanish nisbati — turli kattaliklar.", "K~D~ faqat bir xil zarracha (HA) uchun, D esa barcha shakllar yig'indisi uchun yoziladi.",
  ("Taqsimlanish nisbati D nimaga teng?", ["[HA]org / ([HA]suv + [A⁻]suv)", "[HA]org / [HA]suv", "[A⁻]suv / [HA]org"]), 'muvozanat, analitik kimyo', taklif=False)
P('1.15', yn([('a','Y'),('b','N'),('c','Y'),('d','N'),('e','N')], [0.2]*5),
  "A = εbc va A = −lg T.", "Har bir fikrni shu ikki formuladan keltirib chiqaring.",
  ("T bilan A qanday bog'langan?", ["A = −lg T", "A = 1/T", "T = lg A"]), 'spektroskopiya, analitik kimyo', taklif=False)
NM = ['150 nm', '300 nm', '600 nm', '5000 nm']
P('1.16', [t('(a hol)', 0.25, NM, '300 nm'), t('(b hol)', 0.25, NM, '600 nm'), t('(c hol)', 0.25, NM, '5000 nm'), t('(d hol)', 0.25, NM, '150 nm')],
  "Birliklarni o'tkazing: Å, Hz, sm^−1^, GHz → nm.", r"$\lambda = c/\nu$ va $\lambda = 1/\tilde{\nu}$.",
  ("To'lqin soni (sm⁻¹) dan λ qanday topiladi?", ["λ = 1/ν̃", "λ = c/ν̃", "λ = ν̃/c"]), 'spektroskopiya', taklif=False)
P('1.17', [t('(a hol)', 0.5, ABCD, 'A'), t('(b hol)', 0.5, ABCD, 'B'), t('(c hol)', 0.5, ABCD, 'D'), t('(d hol)', 0.5, ABCD, 'C'), t('(e hol)', 0.5, ABCD, 'C')],
  "Har bir holda yutuvchi zarracha konsentratsiyasi umumiy konsentratsiyaga qanday bog'liq?", "Suyultirilganda kuchsiz kislotaning dissotsilanish darajasi ortadi.",
  ("Toza suvda C ortsa, HX ning dissotsilanmagan ulushi qanday o'zgaradi?", ["Ortadi", "Kamayadi", "O'zgarmaydi"]), 'kislota-asos muvozanati, spektroskopiya', taklif=False)
P('1.18', t('Eng kuchli kislota', 1, ["(a) perxlorat kislota, HClO~4~","(b) xlorat kislota, HClO~3~","(c) xlorit kislota, HClO~2~","(d) gipoxlorit kislota, HClO","(e) Ularning barchasi bir xil kuchli, chunki barchasida xlor bor"], "(a) perxlorat kislota, HClO~4~"),
  "Kislorodli kislota kuchi anion barqarorligiga bog'liq.", "Kislorod atomlari soni ortishi manfiy zaryadni qanday taqsimlaydi?",
  ("Anionni nima barqarorlashtiradi?", ["Zaryadning ko'proq kislorodga delokallanishi", "Kisloroddlar sonining kamligi", "Xlorning oksidlanish darajasi pastligi"]), 'tuzilish va bog\'lanish', taklif=False)
P('1.19', t('Tuzilish', 1, ["(a) oddiy kub","(b) hajmi markazlashgan kub","(c) kub zich joylashuv","(d) geksagonal zich joylashuv","(e) yuqoridagilarning hech biri"], "(b) hajmi markazlashgan kub"),
  "Har bir panjara turi uchun koordinatsion sonni eslang.", "Kub markazidagi atomning nechta eng yaqin qo'shnisi bor?",
  ("Zich joylashuvlarda koordinatsion son qancha?", ["12", "8", "6"]), 'kristallar va qattiq jism', taklif=False)
P('1.20', t('Element', 1, ['(a) B','(b) C','(c) N','(d) Mg','(e) Al'], '(d) Mg'),
  "Uchinchi elektron qaysi qobiqdan olinadi?", "Elektron konfiguratsiyalarini yozib, ikkita elektron olingandan keyingi holatni ko'ring.",
  ("Qachon ionlanish energiyasi keskin katta bo'ladi?", ["Elektron to'lgan ichki qobiqdan olinganda", "Elektron tashqi s-orbitaldan olinganda", "Atom radiusi katta bo'lganda"]), 'tuzilish va bog\'lanish', taklif=False)
P('1.21', t('Element', 1, ['(a) B','(b) C','(c) N','(d) O','(e) F'], '(b) C'),
  "Ketma-ket qiymatlar orasidagi keskin sakrashni toping.", "Sakrashgacha olingan elektronlar soni — valent elektronlar soni.",
  ("Qaysi ionlanishlar orasida eng keskin sakrash bor?", ["IE₄ va IE₅", "IE₂ va IE₃", "IE₅ va IE₆"]), 'tuzilish va bog\'lanish', taklif=False)
P('1.22', [m('(a) fcc elementar yacheyka', 1, "‹y1›\n\nAtomlar kubning 8 ta uchida va 6 ta yog'ining markazida."), s('(b) atomlar soni', 0.5, 4, ''),
   s('(c) qirra uzunligi', 1, 0.409, 'nm', 1), s('(d) atom radiusi', 0.5, 0.145, 'nm', 1)],
  "Uchdagi atom 8 ta, yoqdagi atom 2 ta yacheykaga tegishli.", r"$\rho = \dfrac{Z M}{N_A a^3}$; fcc da atomlar yoq diagonali bo'ylab tegib turadi.",
  ("fcc da a va r qanday bog'langan?", ["4r = a√2", "4r = a√3", "2r = a"]), 'kristallar va qattiq jism', taklif=True)
P('1.23', yn([('a','Y'),('b','Y'),('c','N'),('d','N'),('e','N'),('f','N')], [0.17,0.17,0.17,0.17,0.16,0.16]),
  "Har bir fikrni alohida tekshiring: vodorod bog', dispersion kuchlar, oksidlovchi xossa, bufer ta'rifi.", "Neytrallik [H^+^] = [OH^−^] sharti bilan belgilanadi; katodda qaytarilish boradi.",
  ("Bufer eritma uchun nima kerak?", ["Konjugat juftning ikkalasi ham sezilarli miqdorda", "Juftning faqat bitta a'zosi", "Kuchli asos"]), 'elementlar kimyosi', taklif=False)
P('1.24', t('HNO~3~ moli', 2, ['(a) 2.2','(b) 2.4','(c) 2.6','(d) 2.8','(e) 3.0','(f) 3.2'], '(d) 2.8'),
  "Elektron balansini NO~2~ : NO = 1:3 nisbatda tuzing.", "HNO~3~ ham oksidlovchi, ham Zn(NO~3~)~2~ uchun nitrat manbai.",
  ("1 ta NO₂ va 3 ta NO hosil bo'lishida necha elektron qabul qilinadi?", ["10", "4", "6"]), 'stexiometriya, elementlar kimyosi', taklif=False)

P('2.1', s('Myuon massasi', 3, 1.883e-28, 'kg', 1),
  "Tinch turgan zarrachaning energiyasi mc^2^ ga teng.", "Myuon energiyasi elektronning tinch va kinetik energiyasi hamda neytrinolar energiyasiga bo'linadi.",
  ("Qaysi energiya balansi to'g'ri?", ["m(μ)c² = m(e)c² + T(e) + E(ν)", "m(μ)c² = T(e) + E(ν)", "m(μ)c² = m(e)c² + T(e) − E(ν)"]), 'yadro kimyosi, kvant kimyosi', taklif=False)
P('2.2', s('Myuon massasi', 5, 1.884e-28, 'kg', 1),
  "Bor modeli: energiya keltirilgan massaga proporsional.", "n = 4 → n = 2 o'tishi; keltirilgan massadan m~μ~ ni ajrating.",
  ("Uchinchi va birinchi qo'zg'algan holatlar qaysi n?", ["n = 4 va n = 2", "n = 3 va n = 1", "n = 4 va n = 1"]), 'kvant kimyosi, spektroskopiya', taklif=False)
P('3.1', s('Δν', 1, 115, 'GHz', 2),
  "Spektrdagi qo'shni chiziqlar orasidagi masofani o'lchang.", "Aniqlik uchun bir-biridan uzoqroq ikki chiziqni olib, oraliqlar soniga bo'lish mumkin.",
  ("Δν nima?", ["Qo'shni yutilish chiziqlari orasidagi chastota farqi", "Eng kichik chastota", "Chiziqning kengligi"]), 'spektroskopiya')
P('3.2', s('B', 2, 3.81e-23, 'J', 2),
  "Shartdagi h(Δν) = 2B tenglamasidan foydalaning.", "Δν ni Hz ga o'tkazing (1 GHz = 10^9^ Hz).",
  ("B qanday ifodalanadi?", ["B = hΔν/2", "B = 2hΔν", "B = hΔν"]), 'spektroskopiya, kvant kimyosi')
P('3.3', s('R', 2, 1.13e-10, 'm', 2),
  "Keltirilgan massani kg da hisoblang.", r"$B = h^2/(8\pi^2\mu R^2)$ dan R ni ajrating.",
  ("¹²C¹⁶O uchun μ (atom massa birligida)?", ["12·16/28", "28/(12·16)", "(12+16)/2"]), 'spektroskopiya, tuzilish va bog\'lanish')
P('4.1', [s('r(H~2~)', 0.5, 0.75, 'Å', 4), s('r(H~2~^+^)', 0.5, 1.05, 'Å', 4)],
  "Muvozanat holati egri chiziqning qayeriga to'g'ri keladi?", "Har bir egri chiziqning minimumidan absissani o'qing.",
  ("Muvozanat bog' uzunligi nima?", ["Potensial energiya minimumidagi masofa", "Egri chiziq tekislanadigan masofa", "Energiya nolga teng masofa"]), 'tuzilish va bog\'lanish')
P('4.2', [s('E~bog\'~(H~2~)', 0.5, 460, 'kJ mol^−1^', 4), s('E~bog\'~(H~2~^+^)', 0.5, 270, 'kJ mol^−1^', 6)],
  "Bog'ni uzish — minimumdan cheksiz masofagacha chiqish.", "Har bir egri chiziqning tekis qismi va minimumi ayirmasini oling.",
  ("H₂⁺ uchun bog' uzilganda nima hosil bo'ladi?", ["H + H⁺", "H + H", "H⁺ + H⁺"]), 'tuzilish va bog\'lanish, termodinamika')
P('4.3', s('E~ion~(H~2~)', 1, 1500, 'kJ mol^−1^', 2),
  "H~2~ → H~2~^+^ + e^−^.", "Ikkala egri chiziqning minimumlari orasidagi farqni oling.",
  ("Qaysi ikki nuqta solishtiriladi?", ["H₂ va H₂⁺ egri chiziqlari minimumlari", "H₂ minimumi va H + H asimptotasi", "Ikkala asimptota"]), 'tuzilish va bog\'lanish')
P('4.4', s('E~ion~(H)', 1, 1310, 'kJ mol^−1^', 2),
  "H → H^+^ + e^−^.", "Cheksiz masofadagi (asimptotik) energiyalarni solishtiring.",
  ("Qaysi ikki sathning farqi kerak?", ["(H + H⁺) va (H + H)", "H₂⁺ minimumi va H₂ minimumi", "(H + H) va H₂ minimumi"]), 'tuzilish va bog\'lanish')
P('4.5', s('Elektron tezligi', 2, 4.92e5, 'm s^−1^', 10),
  "Foton energiyasi ionlanishga va elektronning kinetik energiyasiga sarflanadi.", "Ionlanish energiyasini bitta molekulaga o'tkazing (N~A~ ga bo'ling).",
  ("Qaysi balans to'g'ri?", ["hν = E(ion) + mv²/2", "hν = mv²/2", "hν + E(ion) = mv²/2"]), 'fotokimyo, kvant kimyosi')
P('5.1', t('Javob', 1, YN, 'Y'), "Muz va tuz aralashtirilganda amalda nima kuzatiladi?", "Jarayon tashqi ishsiz borsa, ΔG ning ishorasi qanday?",
  ("O'z-o'zidan boradigan jarayon belgisi (T, p doimiy)?", ["ΔG < 0", "ΔH < 0", "ΔG > 0"]), 'termodinamika, eritmalar')
P('5.2', t('Javob', 1, YN, 'N'), "Qattiq kristallardan suyuq eritma hosil bo'ladi.", "Tartiblilik darajasi qanday o'zgarishini o'ylang.",
  ("Qaysi holatda entropiya kattaroq?", ["Suyuq eritmada", "Muz va tuz kristallarida", "Farqi yo'q"]), 'termodinamika')
P('5.3', s('Muzlash nuqtasi', 1, -9, '°C', 12), "Avval eritmadagi NaCl ning massa ulushini toping.", "Ulush umumiy massaga nisbatan hisoblanadi; keyin diagrammadan o'qing.",
  ("NaCl ning massa ulushi qanday topiladi?", ["150/(1000 + 150)", "150/1000", "1000/(1000 + 150)"]), 'eritmalar')
P('5.4', t('Javob', 1, YN, 'Y'), "Muzlash nuqtasining pasayishi zarrachalar soniga bog'liq.", "Teng massadagi ikki tuzdan hosil bo'ladigan ionlar mollarini solishtiring.",
  ("Kolligativ xossa nimaga bog'liq?", ["Erigan zarrachalar soniga", "Erigan modda massasiga", "Ionlar zaryadiga"]), 'eritmalar')
P('6.1', s('Q', 1, 600, 'kJ', 1), "Quvvat — vaqt birligidagi energiya.", "Vaqtni sekundga o'tkazing.", ("Qaysi formula?", ["Q = P·t", "Q = P/t", "Q = t/P"]), 'termodinamika')
S3 = lambda n, x: ["(i) ΔS~%s~ > 0" % n, "(ii) ΔS~%s~ = 0" % n, "(iii) ΔS~%s~ < 0" % n]
P('6.2', t('ΔS~res~', 1, S3('res', 0), "(ii) ΔS~res~ = 0"), "Entropiya — holat funksiyasi.", "Rezistorning holati (harorati, tuzilishi) jarayon davomida o'zgaradimi?",
  ("Statsionar ishlayotgan rezistorda nima o'zgaradi?", ["Holati o'zgarmaydi: elektr ishi issiqlik bo'lib chiqib ketadi", "U tinmay qizib boradi", "U soviydi"]), 'termodinamika')
P('6.3', t('ΔS~pool~', 1, S3('pool', 0), "(i) ΔS~pool~ > 0"), "Suv issiqlik oladi.", r"$dS = \delta Q_{qayt}/T$.",
  ("Issiqlik olgan sistema entropiyasi?", ["Ortadi", "Kamayadi", "O'zgarmaydi"]), 'termodinamika')
P('6.4', t('ΔS~total~', 1, S3('total', 0), "(i) ΔS~total~ > 0"), "Umumiy o'zgarish — qismlar yig'indisi.", "Oldingi ikki javobni qo'shing.",
  ("Umumiy entropiya qanday topiladi?", ["ΔS(res) + ΔS(pool)", "ΔS(pool) − ΔS(res)", "Faqat ΔS(res)"]), 'termodinamika')
P('6.5', t('Javob', 1, YN, 'N'), "Termodinamikaning ikkinchi qonunini qo'llang.", "Izolyatsiyalangan sistema entropiyasi ortsa, jarayon qanday bo'ladi?",
  ("Qaytar jarayonda ΔS(umumiy)?", ["Nolga teng", "Musbat", "Manfiy"]), 'termodinamika')
P('7.1', s("O'rtacha tezlik u", 5, 338, 'm s^−1^', 5),
  "Diagrammadan ikkita kattalik kerak: bug'lanish tezligi va qopqoq yopilgandagi sakrash δm.", r"$\delta m\,g = \tfrac12 u\,\dfrac{dm}{dt}$; dm/dt ni g s^−1^ da oling.",
  ("dm/dt qayerdan topiladi?", ["0–5 min oralig'idagi to'g'ri chiziq qiyaligidan", "t = 5 min dagi sakrashdan", "5 min dan keyingi chiziqdan"]), 'gazlar')

P('8.1', s('M(A)', 2, 234, 'g mol^−1^', 0.5), "Sarflangan NaOH miqdorini orqaga titrlashdan toping.", "A — diefir: 1 mol efirga necha mol NaOH?",
  ("A bilan reaksiyaga kirgan NaOH (mmol)?", ["30 − 6", "30 + 6", "6"]), 'stexiometriya')
P('8.2', [m('A', 1, "{{smi:COC(=O)/C=C/C(=O)OC(C)c1ccccc1|A (stereokimyosiz yozilsa ham bo'ladi)}}\n\nCH~3~OOC–CH=CH–COOCH(CH~3~)C~6~H~5~"), m('B', 1, "HOOC–CH=CH–COOH"), m('C', 1, "C~6~H~5~CH(OH)CH~3~")],
  "I~2~/NaOH bilan sariq cho'kma va C~6~H~5~COONa — qanday fragment belgisi?", "M(A) dan CH~3~OH va C ulushini ayirib, dikislotani toping.",
  ("Yodoform sinovi va C₆H₅COONa qaysi spirtni ko'rsatadi?", ["C₆H₅CH(OH)CH₃", "C₆H₅CH₂CH₂OH", "C₆H₅CH₂OH"]), 'organik sintez')
P('8.3', m('C ning stereoizomerlari', 1, "‹y2›"), "C da nechta stereomarkaz bor?", "Bitta stereomarkaz — nechta fazoviy izomer?",
  ("C dagi stereomarkaz qaysi uglerod?", ["OH bog'langan uglerod", "CH₃ uglerodi", "Halqa uglerodi"]), 'stereokimyo')
P('8.4', m('D (Fischer)', 1.5, "‹y3›"), "Alkenga Br~2~ birikishi qaysi tomondan boradi?", "Mahsulot yagona va optik faol emas — qanday simmetriya?",
  ("Br₂ birikishi qanday boradi?", ["Anti", "Sin", "Ixtiyoriy"]), 'stereokimyo')
P('8.5', m('B', 1, "‹y4›"), "D ning konfiguratsiyasidan alken geometriyasiga qayting.", "Anti-birikish mezo mahsulot bergan bo'lsa, alken qaysi izomer?",
  ("Anti-birikishda mezo mahsulot beradigan simmetrik alken?", ["trans (E)", "cis (Z)", "ikkalasi ham"]), 'stereokimyo')
P('8.6', [m('E', 2.75, "‹y5›"), m('F', 2.75, "‹y6›")], "Alkendagi ikki uglerod endi bir xil emas; spirt qoldig'ida ham stereomarkaz bor.", "A optik faol (bitta enantiomer), Br~2~ anti birikadi — ikki diastereomer hosil bo'ladi.",
  ("E va F o'zaro qanday izomerlar?", ["Diastereomerlar", "Enantiomerlar", "Bir xil modda"]), 'stereokimyo')
P('8.7', m("To'g'ri variant va asoslash", 1, "**Rasmiy javob:** b. Faqat **C**.\n\n[Tarjimon izohi: rasmiy javob xato. Ishqoriy gidrolizda asil–kislorod bog'i uziladi, ^18^O karboksilat guruhiga, ya'ni faqat **B** ga o'tadi (to'g'ri javob — a. Faqat **B**).]"),
  "Ishqoriy gidroliz mexanizmida qaysi bog' uzilishini yozing.", "Gidroksid ioni qaysi atomga hujum qiladi?",
  ("OH⁻ hujum qiladigan atom?", ["Karbonil uglerodi", "Alkil uglerodi", "Efir kislorodi"]), 'mexanizm')
def nmr(h, rasm, izoh): return m(h, 1.5, izoh)
P('9.1', [m('A', 1.5, "C~6~H~5~CH~2~CH~3~ (etilbenzol). A~1~ — C~6~H~5~; A~2~ — CH~2~; A~3~ — CH~3~."), m('B', 1.5, "C~6~H~5~CHBrCH~3~. B~1~ — C~6~H~5~; B~2~ — CHBr; B~3~ — CH~3~."),
   m('C', 1.5, "C~6~H~5~CH=CH~2~ (stirol). C~1~ — C~6~H~5~; C~2~ — CH; C~3~ — CH~2~."), m('D', 1.5, "C~6~H~5~CHO. D~1~ — CHO; D~2~ — C~6~H~5~."),
   m('E', 1.5, "C~6~H~5~CH(OH)CH~3~. E~1~ — C~6~H~5~; E~2~ — CH; E~3~ — CH~3~ (rasmiy belgilash; spektrdagi E3 va E4 haqida yechimdagi izohga qarang)."), m('F', 1.5, "C~6~H~5~COCH~3~. F~1~ — C~6~H~5~; F~2~ — CH~3~.")],
  "C~8~H~10~ aromatik uglevodorod; bromlash qaysi holatga boradi?", "Integral va multipletlikdan foydalaning: etil guruhi kvartet + triplet beradi.",
  ("NBS qaysi vodorodni almashtiradi?", ["Benzil holatidagi", "Halqadagi", "CH₃ dagi"]), 'spektroskopiya, organik sintez', taklif=False,
  rub=[(1,'A tuzilishi'),(0.5,'A signallari'),(1,'B tuzilishi'),(0.5,'B signallari'),(1,'C tuzilishi'),(0.5,'C signallari'),(1,'D tuzilishi'),(0.5,'D signallari'),(1,'E tuzilishi'),(0.5,'E signallari'),(1,'F tuzilishi'),(0.5,'F signallari')])
P('10.1', [m('A (serin): I va II', 2, "‹y10›"), m('B (treonin): I va II', 2, "‹y11›")],
  "Enolyat tekis — protonlanish ikkala tomondan boradi.", "Qaysi uglerodning konfiguratsiyasi o'zgarishi mumkin, qaysinisi o'zgarmaydi?",
  ("α-Enollanishda qaysi stereomarkaz rasemizatsiyalanadi?", ["Faqat α-uglerod", "Faqat β-uglerod", "Ikkalasi"]), 'stereokimyo, biokimyo')
T2 = ['enantiomer', 'diastereomer']
P('10.2', [t('A: I va II', 0.5, T2, 'enantiomer'), t('B: I va II', 0.5, T2, 'diastereomer')], "Har bir molekulada nechta stereomarkaz bor?", "Barcha markazlar teskari bo'lsa bir xil, qisman teskari bo'lsa boshqa munosabat.",
  ("Faqat bitta markazi farq qiladigan ikki markazli izomerlar?", ["Diastereomerlar", "Enantiomerlar", "Konstitutsion izomerlar"]), 'stereokimyo')
P('10.3', m('C oraliq mahsuloti', 2, "‹y12›"), "Azlaktonning α-vodorodi kislotali.", "Proton ajralib, keyin karbonil kislorodiga o'tsa, qanday tekis tuzilish hosil bo'ladi?",
  ("C qanday xossaga ega bo'lishi kerak?", ["Stereomarkazi yo'q (tekis)", "Ikki stereomarkazli", "Ochiq zanjirli ester"]), 'mexanizm, stereokimyo')
P('10.4', [m('A: P~1~ tuzilishi', 2, "2-fenil-1,3-oksazol-5(4H)-on\n\n{{smi:O=C1CN=C(c2ccccc2)O1|P1}}"), m('B: P~1~ + P~2~ reaksiyasi', 2, "‹y13›\n\nMahsulot: N-benzoilglitsil-S-alanin etil efiri; alanin stereomarkazi saqlanadi.")],
  "Sirka angidrid karboksil guruhini faollashtiradi.", "Molekula ichida amid kislorodi hujum qiladi, keyin aminoefir halqani ochadi.",
  ("C₉H₉NO₃ dan C₉H₇NO₂ ga o'tishda nima ajraladi?", ["H₂O", "CO₂", "NH₃"]), 'organik sintez, biokimyo')

P('11.1', m('Beshta tenglama', 5, "$$\\mathrm{Al_2O_3 + 2\\,OH^- + 7\\,H_2O \\rightarrow 2\\,[Al(OH)_4(H_2O)_2]^-}$$\n\n$$\\mathrm{SiO_2 + 2\\,OH^- \\rightarrow SiO_2(OH)_2^{2-}}$$\n\n$$\\mathrm{SiO_2(OH)_2^{2-} + Ca^{2+} \\rightarrow CaSiO_3\\downarrow + H_2O}$$\n\n$$\\mathrm{[Al(OH)_4(H_2O)_2]^- \\rightarrow Al(OH)_3\\downarrow + OH^- + 2\\,H_2O}$$\n\n$$\\mathrm{2\\,Al(OH)_3 \\rightarrow Al_2O_3 + 3\\,H_2O}$$\n\n[Tarjimon izohi: rasmiy yechimda to'rtinchi tenglamada 2 OH^−^ yozilgan; zaryad va atomlar balansi bo'yicha 1 OH^−^ bo'ladi.]"),
  "Har bir tenglamada atomlar va zaryad balansini tekshiring.", "Silikat eritmadan kalsiyli birikma sifatida cho'ktiriladi.",
  ("SiO₂(OH)₂²⁻ ni CaSiO₃ qilib cho'ktirish uchun nima qo'shiladi?", ["Ca²⁺ manbai", "H⁺", "CO₂"]), 'elementlar kimyosi')
P('11.2', [m('Elektroliz reaksiyasi', 1.5, "$$\\mathrm{2\\,Al_2O_3(l) + 3\\,C \\rightarrow 4\\,Al(l) + 3\\,CO_2(g)}$$"), m('Kriolit olish', 1.5, "$$\\mathrm{6\\,HF + Al(OH)_3 + 3\\,NaOH \\rightarrow Na_3AlF_6 + 6\\,H_2O}$$")],
  "Avval kislorod balansidan boshlang.", "Kriolitdagi Na : Al : F nisbatidan reagentlar koeffitsientlarini toping.",
  ("Na₃AlF₆ uchun necha mol HF kerak?", ["6", "3", "4"]), 'elektrokimyo, stexiometriya')
P('11.3', [s('ΔH', 1, 172, 'kJ', 1), s('ΔS', 1, 176, 'J K^−1^', 1), s('ΔG', 1, -41.5, 'kJ', 2)],
  "Gess qonuni: mahsulotlar minus reagentlar.", r"$\Delta G = \Delta H - T\Delta S$, T = 1213 K; ΔS ni kJ ga o'tkazing.",
  ("940 °C necha kelvin?", ["1213 K", "940 K", "667 K"]), 'termodinamika')
P('11.4', [s('ΔH', 1, -740, 'kJ', 1), s('ΔG (rasmiy yechimda yo\'q; tarjimon hisobi)', 1, -587, 'kJ', 2)],
  "940 °C da Al va Al~2~O~3~ suyuq holatda.", "Jadvaldagi suyuqlanish entalpiyalarini ham hisobga oling.",
  ("Δ(fus)H qaysi moddalar uchun qo'shiladi?", ["Al va Al₂O₃", "CO va CO₂", "Faqat Al₂O₃"]), 'termodinamika')
P('11.5', m('To\'rt reaksiya', 4, "$$\\mathrm{2\\,Al + 6\\,H^+ + 12\\,H_2O \\rightarrow 2\\,[Al(H_2O)_6]^{3+} + 3\\,H_2}$$\n\n$$\\mathrm{2\\,Al + 2\\,OH^- + 6\\,H_2O \\rightarrow 2\\,[Al(OH)_4]^- + 3\\,H_2}$$\n\n$$\\mathrm{Al_2O_3 + 6\\,HF \\rightarrow 2\\,AlF_3 + 3\\,H_2O}$$\n\n$$\\mathrm{2\\,Al + 3\\,X_2 \\rightarrow 2\\,AlX_3}$$\n\n[Tarjimon izohi: rasmiy yechimda uchinchi tenglama tenglashtirilmagan (HF oldida 6 bo'lishi kerak).]"),
  "Matndan to'rtta jarayonni ajrating: kislotada, asosda, HF bilan, galogen bilan.", "Kislota va asosda H~2~ ajraladi — elektron balansidan foydalaning.",
  ("Asosli eritmada Al qaysi shaklga o'tadi?", ["[Al(OH)₄]⁻", "Al³⁺", "AlH₃"]), 'elementlar kimyosi')
P('11.6', m('Al~2~Cl~6~ tuzilishi va masofalar', 3, "‹y14›\n\nKo'prik Al–Cl: 221 pm; chetki (terminal) Al–Cl: 206 pm."),
  "Dimerda Al koordinatsion soni 4.", "Ikki tetraedr qanday birlashadi va qaysi bog' uzunroq?",
  ("Qaysi Al–Cl bog'i uzunroq?", ["Ko'prik bog'", "Chetki bog'", "Ikkalasi teng"]), 'tuzilish va bog\'lanish')
P('11.7', [m('Al~2~Cl~6~', 1, "sp^3^ gibridlanish"), m('AlCl~3~', 1, "sp^2^ gibridlanish")], "Al atrofidagi σ-bog'lar sonini sanang.", "Tetraedr va yassi uchburchak qaysi gibridlanishga mos?",
  ("Yassi uchburchak geometriya?", ["sp²", "sp³", "sp"]), 'tuzilish va bog\'lanish')
P('12.1', m("Bo'sh joylar", 2, "Manbada rasmiy javob berilmagan.\n\nTarjimon izohi bo'yicha (rasmiy yechimda yo'q): t = 1.8/[CH~3~COCH~3~] min.\n\n| [CH~3~COCH~3~] (mol L^−1^) | [I~2~] (mol L^−1^) | Vaqt (min) |\n|---|---|---|\n| 0.25 | 0.100 | 7.2 |\n| 1.50 | istalgan (yetarli) | 1.2 |\n| 5.0 | istalgan (yetarli) | 0.36 |"),
  "Jadvalda bitta konsentratsiyani o'zgartirib, vaqt qanday o'zgarishini kuzating.", "Vaqt qaysi konsentratsiyaga teskari proporsional, qaysinisiga bog'liq emas?",
  ("[I₂] ikki marta ortganda vaqt qanday o'zgardi?", ["O'zgarmadi", "Ikki marta kamaydi", "Ikki marta ortdi"]), 'kinetika')
P('12.2', [m('Tezlik qonuni', 1, "v = k[CH~3~COCH~3~] (H^+^ konsentratsiyasi doimiy bo'lganda)"), s('k', 1, 5.56e-3, 'min^−1^', 1)],
  "Tezlik = konsentratsiya o'zgarishi / vaqt.", "0.010 mol L^−1^ ni mos vaqtga bo'ling, keyin atseton konsentratsiyasiga bo'ling.",
  ("I₂ bo'yicha reaksiya tartibi?", ["0", "1", "2"]), 'kinetika')
P('12.3', s('t (75 %)', 2, 250, 'min', 2), "I~2~ ortiqcha — atseton bo'yicha psevdo-birinchi tartib.", "75 % sarflanish necha yarim yemirilish davriga teng?",
  ("Birinchi tartibli reaksiyada t½?", ["ln2/k", "1/(k·c)", "c/(2k)"]), 'kinetika')
P('12.4', m('Ikki grafik', 2, "‹y15›\n\nv~0~ — [CH~3~COCH~3~]: koordinata boshidan chiquvchi to'g'ri chiziq; v~0~ — [I~2~]: gorizontal chiziq."),
  "Tezlik qonunidagi tartiblarni eslang.", "Birinchi va nolinchi tartib grafiklari qanday ko'rinadi?",
  ("Nolinchi tartibli reagent bo'yicha v–c grafigi?", ["Gorizontal chiziq", "Og'ma chiziq", "Parabola"]), 'kinetika')
P('12.5', s('E~a~', 2, 52.9, 'kJ mol^−1^', 1), "Arrenius tenglamasi.", r"$\ln(v_2/v_1) = -\dfrac{E_a}{R}\left(\dfrac1{T_2}-\dfrac1{T_1}\right)$.",
  ("T₁ va T₂ qancha?", ["298 K va 308 K", "298 K va 283 K", "25 K va 35 K"]), 'kinetika')
