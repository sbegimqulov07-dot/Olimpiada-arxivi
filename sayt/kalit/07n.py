MANBA = "Masalalar va yechimlar bitta manbadan — 39-IChO (Moskva, 2007) rasmiy to'plamining o'zbekcha tarjimasidan."
# ---- 1-masala
P('1.1.1', [m('Qisqartirilgan formula', 1, "O=CH–CH~2~–CH=O"),
            m('Muvozanatdagi ikki izomer', 2, "Ikkita yenol shakl (har biri 1 ball):\n\n‹y15›")],
  "Malon aldegidi qanday tautomer o'zgarishga moyil?", "Proton ko'chganda C=C va O–H bog'lari paydo bo'ladi.",
  ("Bu qanday turdagi izomerlanish?", ["Keto–yenol tautomeriyasi", "Optik izomeriya", "Skelet izomeriyasi"]), 'organik sintez, tuzilish va bog\'lanish')
P('1.1.2', [t('Kislotali vodorod', 1, ["CH~2~ guruhidagi vodorod", "Aldegid guruhidagi (CHO) vodorod"], "CH~2~ guruhidagi vodorod", oz=True),
            t('Kislotalilik sababi', 2, ["Karbanion ikki karbonil guruh bilan qo'shmalanish hisobiga barqarorlashadi", "Karbonil kislorodining induktiv ta'siri C–H bog'ini mustahkamlaydi", "Hosil bo'lgan anion aromatik bo'ladi"], "Karbanion ikki karbonil guruh bilan qo'shmalanish hisobiga barqarorlashadi", oz=True)],
  "Deprotonlanishdan keyin hosil bo'ladigan zarrachaning barqarorligiga qarang.", "Manfiy zaryad qayerlarga delokallanishi mumkin?",
  ("Kislota kuchini nima belgilaydi?", ["Qo'shma asosning barqarorligi", "Molyar massa", "Qaynash harorati"]), 'kislota-asos muvozanati, tuzilish va bog\'lanish')
P('1.2.1', m('Ikki minimumga mos tuzilishlar', 2, "Z-yenol shaklining ikki holati (proton bir yoki ikkinchi kislorodda), har biri 1 ball:\n\n‹y17›"),
  "Tunnellanish uchun proton harakatlanadigan ikki holat bir-biriga juda yaqin bo'lishi kerak.", "Qaysi yenol izomerida molekula ichida vodorod bog'i bo'la oladi?",
  ("Egri chiziqdagi ikki minimum orasidagi masofa qancha?", ["Taxminan 0.06 nm", "Taxminan 0.6 nm", "Taxminan 6 nm"]), 'kvant kimyosi, tuzilish va bog\'lanish')
P('1.3.1', [m('(a) t = 0', 1.5, "$\\Psi^2(x,0) = \\Psi_L^2(x)$ — zichlik chap o'rada.\n\n‹y18›"),
            m('(b) t = π/(2ω)', 1.5, "$\\Psi^2 = \\tfrac12[\\Psi_L^2 + \\Psi_R^2]$ — simmetrik, proton ikki o'ra orasida delokallangan.\n\n‹y19›"),
            m('(c) t = π/ω', 1.5, "$\\Psi^2 = \\Psi_R^2(x)$ — zichlik o'ng o'rada.\n\n‹y20›")],
  "Kosinus ko'paytuvchisining qiymatini har bir vaqt uchun hisoblang.", "Har bir qiymatni umumiy ifodaga qo'yib, hadlarni ixchamlang.",
  ("ωt ko'paytma uch holatda nimaga teng?", ["0, π/2, π", "0, π, 2π", "π/2, π, 2π"]), 'kvant kimyosi')
P('1.3.2', s("Chap o'rada topish ehtimolligi", 2, 0.5, '', 1),
  "Hisoblash shart emas: (b) holatdagi grafikning shakliga qarang.", "Ikki o'ra bir xil, zichlik esa ularga nisbatan simmetrik.",
  ("Butun fazo bo'yicha umumiy ehtimollik nechaga teng?", ["1", "0", "2"]), 'kvant kimyosi')
P('1.3.3', [s("O'tish vaqti t", 2, 4.85e-12, 's', 2), s("O'rtacha tezlik", 2, 12, 'm s^−1^', 5)],
  "Zichlik chapdan o'ngga to'liq ko'chadigan eng qisqa vaqtni toping.", "Tezlik = minimumlar orasidagi masofa / vaqt.",
  ("Qaysi vaqt momentida zichlik to'liq o'ng o'raga o'tadi?", ["t = π/ω", "t = 2π/ω", "t = π/(2ω)"]), 'kvant kimyosi')
P('1.3.4', [s('Holat noaniqligi Δx (nm)', 1, 0.03, 'nm', 1),
            s('Tezlikning minimal noaniqligi Δv', 3, 1000, 'm s^−1^', 10),
            t('Xulosa', 2, ["Proton bir o'radan ikkinchisiga aniq tezlik va trayektoriyaga ega klassik zarracha kabi o'tadi", "Tunnellanish sof kvant hodisasi: o'tish davomida proton tezligi tushunchasi ma'nosiz, uni klassik tavsiflab bo'lmaydi", "Proton to'siqdan issiqlik energiyasi hisobiga oshib o'tadi, noaniqlikning ahamiyati yo'q"], "Tunnellanish sof kvant hodisasi: o'tish davomida proton tezligi tushunchasi ma'nosiz, uni klassik tavsiflab bo'lmaydi", oz=True)],
  "Δx ni ikki minimum orasidagi masofaga bog'lab baholang.", "Noaniqlik munosabati: Δx·m·Δv ≥ ħ/2.",
  ("Protonning massasi qanday olinadi?", ["M(H) / N~A~", "M(H) · N~A~", "Elektron massasi"]), 'kvant kimyosi',
  rub=[(1, "Δx ≈ 0.03 nm (minimumlar orasidagi masofaning yarmi; 0.06 nm ham qabul qilinadi)"), (3, "Δv = ħ/(2mΔx) ≈ 1000 m/s"), (2, "12 m/s bilan taqqoslash va to'g'ri xulosa")])
# ---- 2-masala
P('2.1.1', [s('Δ~r~G^0^(1)', 0.5, 20.7, 'kJ mol^−1^', 1), s('K', 0.5, 6.88e-3, '', 3)],
  "Δ~r~G° ni hosil bo'lish Gibbs energiyalaridan toping.", "K = exp(−Δ~r~G°/RT).",
  ("Qaysi ifoda to'g'ri?", ["Δ~r~G = Σ mahsulotlar − Σ reagentlar", "Δ~r~G = Σ reagentlar − Σ mahsulotlar", "Δ~r~G = Σ mahsulotlar + Σ reagentlar"]), 'termodinamika, muvozanat')
P('2.1.2', [s('(a) K, r~a~ = 10^−8^ m', 1, 7.22e-3, '', 3), s('(b) K, r~a~ = 10^−9^ m', 1, 11.4e-3, '', 3)],
  "Sirt energiyasi nanozarrachaning molyar Gibbs energiyasini oshiradi.", "$G(\\mathrm{Co}) = G^\\circ(\\mathrm{Co}) + \\dfrac{2\\sigma}{r_a}V$; reagent energiyasi Δ~r~G dan ayiriladi.",
  ("Zarracha kichraysa, uning molyar Gibbs energiyasi qanday o'zgaradi?", ["Ortadi", "Kamayadi", "O'zgarmaydi"]), 'termodinamika, yuza va nanokimyo')
P('2.2.1', [s('(a) massiv Co uchun H~2~O mol ulushi', 2, 21.8, '%', 2), s('(b) r~a~ = 1 nm nanozarrachalar uchun', 2, 13.2, '%', 2)],
  "Oksidlanish Δ~r~G ≤ 0 bo'lganda boshlanadi.", "Chegarada p(H~2~O)/p(H~2~) = 1/K; p(H~2~) ni mol ulushidan toping.",
  ("p(H~2~) nimaga teng?", ["0.0015 bar", "0.15 bar", "1 bar"]), 'termodinamika, yuza va nanokimyo')
P('2.2.2', t("To'g'ri javob", 2, "a|b|c", "a"),
  "Oksidlanish shartidagi qaysi had r~a~ ga bog'liq?", "r~a~ o'zgarganda tengsizlikning chap tomoni qaysi tomonga siljishini tekshiring.",
  None, 'termodinamika, yuza va nanokimyo')
SV('2.2.2', 1)
P('2.3.1', m('CoO uchun ifoda', 1, "$$G^0_{sph}(\\mathrm{CoO}, r_b) = G^\\circ(\\mathrm{CoO,s}) + \\dfrac{2\\sigma_{\\mathrm{CoO\\text{-}gaz}}}{r_b}V(\\mathrm{CoO})$$"),
  "Egri sirt ostidagi qo'shimcha bosim hadini hisobga oling.", "CoO qatlamining tashqi chegarasi qaysi radiusga ega?", None, 'termodinamika, yuza va nanokimyo')
P('2.3.2', m('Co uchun ifoda', 5, "$$G^0(\\mathrm{Co}, r_a, r_b) = G^\\circ(\\mathrm{Co,s}) + V(\\mathrm{Co})\\left(\\dfrac{2\\sigma_{\\mathrm{CoO\\text{-}gaz}}}{r_b} + \\dfrac{2\\sigma_{\\mathrm{CoO\\text{-}Co}}}{r_a}\\right)$$"),
  "Ichki yadroga ikkita chegara sirtining bosimi ta'sir qiladi.", "Tashqi (CoO–gaz) va ichki (CoO–Co) chegaralarning hadlarini qo'shing.", None, 'termodinamika, yuza va nanokimyo')
P('2.3.3', m('Reaksiya Gibbs energiyasi', 2, "$$\\Delta_rG^0(1, r_a, r_b) = \\Delta_rG^\\circ(1) + \\dfrac{2\\sigma_{\\mathrm{CoO\\text{-}gaz}}}{r_b}\\left(V(\\mathrm{CoO}) - V(\\mathrm{Co})\\right) - \\dfrac{2\\sigma_{\\mathrm{CoO\\text{-}Co}}}{r_a}V(\\mathrm{Co})$$"),
  "Mahsulotlar energiyasidan reagentlar energiyasini ayiring.", "Oldingi ikki bandning ifodalarini qo'ying.", None, 'termodinamika, yuza va nanokimyo')
P('2.3.4', t("To'g'ri grafik", 3, ["(a) 1/r~0~ ga chiziqli bog'liq: r~0~ kamayganda ortadi, katta r~0~ da Δ~r~G^0^(1) ga intiladi", "(b) r~0~ kamayganda kamayadi, katta r~0~ da Δ~r~G^0^(1) ga intiladi", "(c) r~0~ ga to'g'ri chiziqli ravishda ortadi", "(d) r~0~ ga bog'liq emas (gorizontal chiziq)"], "(a) 1/r~0~ ga chiziqli bog'liq: r~0~ kamayganda ortadi, katta r~0~ da Δ~r~G^0^(1) ga intiladi", oz=True),
  "2.3.3 ifodasiga r~a~ = r~b~ = r~0~ va σ munosabatini qo'ying.", "r~0~ oldidagi koeffitsientning ishorasini V = M/ρ orqali tekshiring.", None, 'termodinamika, yuza va nanokimyo')
P('2.3.5', t("To'g'ri javob", 2, "a|b|c", "a"),
  "Oksidlanish Δ~r~G(1, r~0~) ≤ 0 bo'lganda boradi.", "r~0~ ga bog'liq hadning ishorasini va r~0~ o'zgarganda qanday o'zgarishini tekshiring.", None, 'termodinamika, yuza va nanokimyo')
SV('2.3.5', 2)
# ---- 3-masala
P('3.1.1', [m('Umumiy reaksiya tenglamasi', 1, "B + D → P"), m('X uchun tezlik tenglamasi', 1, "$$\\dfrac{d[\\mathrm{X}]}{dt} = k_1[\\mathrm{B}][\\mathrm{X}]^2 - k_2[\\mathrm{D}][\\mathrm{X}]$$")],
  "Oraliq mahsulot umumiy tenglamada qolmaydi.", "Har bir elementar bosqichda X sonining sof o'zgarishini hisoblang.", None, 'kinetika')
P('3.1.2', [m('Tezlik tenglamasi', 3, "$$\\dfrac{d[\\mathrm{P}]}{dt} = \\dfrac{k_2^2[\\mathrm{D}]^2}{k_1[\\mathrm{B}]}$$"),
            s("(i) B bo'yicha tartib", 0.5, -1), s("(ii) D bo'yicha tartib", 0.5, 2), s('(iii) umumiy tartib', 0.5, 1)],
  "X uchun statsionar holat shartini yozing.", "[X] ni topib, P hosil bo'lish tezligiga qo'ying.",
  ("Statsionar holat sharti qaysi?", ["d[X]/dt = 0", "d[P]/dt = 0", "d[B]/dt = d[D]/dt"]), 'kinetika')
P('3.2.1', [m('1) [X]~0~ > k~2~/k~1~', 2, "d[X]/dt > 0 — [X] monoton ortadi:\n\n‹y21›"), m('2) [X]~0~ < k~2~/k~1~', 2, "d[X]/dt < 0 — [X] monoton kamayadi:\n\n‹y22›")],
  "Tezlik ifodasining ishorasi boshlang'ich konsentratsiyaga qanday bog'liq?", "[B] = [D] ekanidan foydalanib ifodani ko'paytuvchilarga ajrating.", None, 'kinetika')
P('3.2.2', m('Kinetik egri chiziq', 3, "[X] avval maksimumga chiqadi, so'ng asimptotik ravishda boshlang'ich qiymatiga qaytadi:\n\n‹y23›"),
  "Boshlang'ich momentda d[X]/dt ning ishorasini aniqlang.", "Yopiq idishda reagentlar tugaydi — vaqt o'tgach nima bo'ladi?", None, 'kinetika',
  rub=[(2, "Maksimum ko'rsatilgan"), (1, "Asimptotik qiymat (boshlang'ich [X]) ko'rsatilgan")])
P('3.3.1', [m('X', 0.5, "C~2~H~6~O~2~"), m('Y', 0.5, "C~2~H~4~O"), m('P', 0.5, "C~2~H~6~O"),
            m("1-bosqichdagi bo'sh joy", 0.5, "O~2~"), m("2-bosqichdagi bo'sh joy", 0.5, "H~2~O"), m("3-bosqichdagi bo'sh joy", 0.5, "H~2~O")],
  "Har bir bosqich avtokatalitik yoki yo'qoluvchi zarrachaga mosligini tekshiring.", "Atomlar balansidan foydalaning.",
  ("Birinchi bosqichda X soni qanday o'zgaradi?", ["Bittadan ikkitaga ko'payadi", "O'zgarmaydi", "Kamayadi"]), 'kinetika')
P('3.4.1', s('Maksimal harorat', 3, 354, 'K', 1),
  "Chegaraviy haroratda ikki tezlik konstantasi qanday munosabatda bo'ladi?", "Ikkala Arrhenius ifodasini tenglab, T ni toping.", None, 'kinetika')
# ---- 4-masala
P('4.1', m('Tenglama', 1, "I~2~ + SO~2~ + 2H~2~O + 4Py = 2PyHI + (PyH)~2~SO~4~"),
  "Metanol bo'lmasa oltingugurt qaysi kislota tuzini beradi?", "Piridin hosil bo'lgan barcha kislotalarni bog'laydi.", None, 'analitik kimyo')
P('4.2.1', s('T', 1.25, 17.36, 'mg mL^−1^', 1),
  "Natriy tartrat digidratidagi kristallizatsion suv massasini hisoblang.", "T = m(H~2~O) / V.",
  ("Bir mol digidratda necha mol suv bor?", ["2", "1", "4"]), 'analitik kimyo, stexiometriya')
P('4.2.2', s('T', 1.75, 9.86, 'mg mL^−1^', 1),
  "Metanolning o'zidagi suv (bo'sh sinov) ni ayirish kerak.", "Kolbadagi 10.00 mL eritmada metanol 10 mL dan biroz kam.",
  ("Nega bo'sh sinov ayiriladi?", ["Metanolning o'zida suv bor", "Titrant buziladi", "Harorat o'zgaradi"]), 'analitik kimyo')
P('4.2.3', s('T', 2.25, 10.09, 'mg mL^−1^', 2),
  "Ikki titrlash uchun ikki noma'lumli (T va metanoldagi suv) tenglamalar tuzing.", "A eritmaning 1 mL ida suv metanoldan ham, qo'shilgan suvdan ham keladi.", None, 'analitik kimyo')
P('4.3', m('Tenglama(lar)', 1, "Istalgan to'g'ri tenglama:\n\nCaO + SO~2~ = CaSO~3~\n\n2CaO + 2I~2~ = CaI~2~ + Ca(OI)~2~\n\n6CaO + 6I~2~ = 5CaI~2~ + Ca(IO~3~)~2~"),
  "CaO — asosli oksid; reaktivning qaysi komponentlari bilan reaksiyaga kirishadi?", "Yod ishqoriy muhitda disproporsiyalanadi.", None, 'analitik kimyo, elementlar kimyosi')
P('4.4.1', [m('1-jarayon', 1, "Fe~2~(SO~4~)~3~ + 2HI = 2FeSO~4~ + I~2~ + H~2~SO~4~"), m('2-jarayon', 1, "Fe~2~(SO~4~)~3~ + H~2~O + SO~2~ + CH~3~OH = 2FeSO~4~ + CH~3~OHSO~3~ + H~2~SO~4~")],
  "Fe^3+^ oksidlovchi: aralashmada qaysi qaytaruvchilar bor?", "Reaksiyada hosil bo'ladigan HI va reaktivdagi SO~2~ ni ko'rib chiqing.", None, 'analitik kimyo')
P('4.4.2', m('Umumiy tenglama', 1, "Fe~2~(SO~4~)~3~·xH~2~O + (x − 1)I~2~ + xSO~2~ + xCH~3~OH = 2FeSO~4~ + xCH~3~OHSO~3~ + H~2~SO~4~ + 2(x − 1)HI"),
  "Suvni titrlash reaksiyasini Fe(III) ning qaytarilishi bilan birlashtiring.", "Fe(III) qaytarilishi I~2~ sarfini kamaytiradi.", None, 'analitik kimyo, stexiometriya')
P('4.4.3', s('x', 2.25, 9),
  "Titrant ko'rsatgan suv miqdori haqiqiysidan qancha farq qiladi?", "Umumiy tenglamadagi H~2~O : I~2~ nisbati x/(x − 1) tuzatmasini beradi.",
  ("1 mol gidratga necha mol I~2~ sarflanadi?", ["x − 1", "x", "x + 1"]), 'analitik kimyo, stexiometriya')
# ---- 5-masala
P('5.1.1', m('D ning tuzilishi', 5, "Etilatsetat (etiletanoat), CH~3~COOC~2~H~5~\n\n{{smi:CCOC(C)=O|D — etilatsetat}}"),
  "Aralashmada gidrolizdan keyin qaysi ikki modda bor?", "Kislota katalizatori ishtirokida ular o'zaro nima beradi?", None, 'organik sintez')
P('5.1.2', t('D ning sinfi', 5, "ketonlar|oddiy efirlar|atsetallar|murakkab efirlar|spirtlar|aldegidlar|glikollar", "murakkab efirlar"),
  "D dagi funksional guruhga qarang.", "Kislota va spirtdan suv ajralib hosil bo'ladigan birikmalar sinfini eslang.", None, 'organik sintez')
P('5.1.3', s('D ning unumi', 10, 67, '%', 1.5),
  "Reaksiya muvozanatda: berilgan unumdan muvozanat konstantasini toping.", "Dastlabki etanol : kislota nisbati 2 : 1 edi; konstantani toping va 1 : 1 uchun qayta hisoblang.",
  ("Qaynatishni uzaytirish unumni oshirmasligi nimani bildiradi?", ["Muvozanat o'rnatilgan", "Katalizator tugagan", "Reaksiya qaytmas"]), 'muvozanat, organik sintez')
P('5.2.1', [m('A', 10, "CH~3~C(OEt)~3~ — trietil ortoatsetat (1,1,1-trietoksietan)"),
            m('B', 10, "HC≡COEt — etoksiatsetilen (etinil etil efiri)"),
            m('C', 10, "CH~2~(COOEt)~2~ — dietil malonat\n\n‹y25›")],
  "Gidroliz faqat sirka kislota va etanol beradi: har uchala birikmada etoksi guruhlari bor.", "Ishqorga chidamli, gidrogenlanadigan va dekarboksillanadigan mahsulot beradigan komponentlarni alohida aniqlang.",
  None, 'organik sintez, spektroskopiya')
P('5.2.2', [m('a) C ning kislotali gidrolizidagi oraliq birikma', 5, "Malon kislota:\n\n‹y26›"),
            m('b) B ning asosli gidrolizidagi oraliq birikma', 5, "Etilatsetatning yenol (yoki keto) shakli:\n\n‹y27›")],
  "Har bir gidroliz oxirida sirka kislota qoldig'i hosil bo'ladigan yo'lni kuzating.", "Uch bog'ga gidroksid ionining birikishi qanday beqaror shakl beradi?", None, 'mexanizm, organik sintez')
P('5.3.1', [m('Senetsio kislota', 4, "3-Metilbut-2-en kislota, (CH~3~)~2~C=CH–COOH"),
            m('Atsetondan SA natriyli tuzigacha sxema', 6, "Aldol kondensatsiya → degidratlanish → yodoform reaksiyasi:\n\n‹y28›")],
  "Molekulyar formulasi C~5~H~8~O~2~ (2-sxema).", "Ikki atseton molekulasi kislotali muhitda nima beradi va metil keton yod bilan qanday oksidlanadi?", None, 'organik sintez, mexanizm')
P('5.3.2', m('E', 5, "Yodoform (triyodmetan), CHI~3~"),
  "Metil keton yod va ishqor bilan reaksiyaga kirishadi.", "Og'ir sariq cho'kma qaysi galogen hosilasi?", None, 'organik sintez')
# ---- 6-masala
P('6.1.1', m('Qisqartirilgan ionli tenglama', 3, "SiO~3~^2−^ + CO~2~ + H~2~O = \"H~2~SiO~3~\"↓ + CO~3~^2−^\n\n(yoki SiO~3~^2−^ + 2CO~2~ + 2H~2~O = \"H~2~SiO~3~\"↓ + 2HCO~3~^−^)"),
  "Havodagi qaysi gaz kislotali xossaga ega?", "Kuchliroq kislota kuchsizroq kislotani tuzidan siqib chiqaradi.", None, 'elementlar kimyosi')
P('6.1.2', [m('a) tenglama', 2, "SiO~4~^4−^ + H~2~O = SiO~3~(OH)^3−^ + OH^−^ (yoki SiO~4~^4−^ + H^+^ = SiO~3~(OH)^3−^)"),
            t('a) pH o\'zgaradimi?', 1, "Ha|Yo'q", "Ha"),
            m('b) tenglama', 2, "SiO~4~^4−^ + 2H~2~O = [SiO~4~(H~2~O)~2~]^4−^"),
            t('b) pH o\'zgaradimi?', 1, "Ha|Yo'q", "Yo'q"),
            m('c) tenglama', 2, "2SiO~4~^4−^ + H~2~O = [O~3~Si–O–SiO~3~]^6−^ + 2OH^−^ (yoki boshqa to'g'ri shakl)"),
            t('c) pH o\'zgaradimi?', 1, "Ha|Yo'q", "Ha")],
  "Har bir jarayonda H^+^ yoki OH^−^ sarflanadimi (hosil bo'ladimi)?", "Gidratlanish, protonlanish va kondensatsiyani alohida yozib, zaryad balansini tekshiring.", None, 'elementlar kimyosi, kislota-asos muvozanati')
P('6.2.1', s('n', 2, 6),
  "Kremniy +4, kislorod −2.", "Zaryadlar yig'indisini hisoblang.", None, 'kristallar va qattiq jism, stexiometriya')
P('6.2.2', s("Ko'prik kislorodlar soni", 2, 3),
  "Uchta alohida tetraedrda nechta kislorod bo'lardi?", "Har bir umumiy uch bitta kislorod atomini tejaydi.", None, 'kristallar va qattiq jism, tuzilish va bog\'lanish')
P('6.2.3', m('Tuzilish', 3, "Uchta tetraedr uchlari orqali birlashgan halqa:\n\n‹y29›"),
  "Ion tarkibida nechta tetraedr bor?", "Har bir tetraedr ikkita qo'shnisi bilan bittadan uchni bo'lishadi.", None, 'tuzilish va bog\'lanish')
P('6.2.4', [s('m ([Si~4~O~10~]^m−^ zaryadi)', 2, 4),
            s("Qatlamda bir tetraedrning nechta kislorodi qo'shnilar bilan umumiy", 3, 3),
            m('16 ta tetraedrdan iborat fragment', 5, "Asoslarining uchlari orqali tekislikda birlashgan qatlam:\n\n‹y30›")],
  "Si~4~O~10~ ni to'rtta SiO~4~ bilan taqqoslab, umumiy uchlar sonini toping.", "Tetraedrlar tekislikda joylashib, halqalardan iborat to'r hosil qiladi.", None, 'kristallar va qattiq jism, tuzilish va bog\'lanish')
P('6.3.1', s('pH', 5, 4, '', 3),
  "Akvakompleks kuchsiz kislota sifatida dissotsilanadi.", "[H^+^] ≈ (c·K~a~)^1/2^.", None, 'kislota-asos muvozanati, koordinatsion kimyo')
P('6.3.2', m('Reaksiya tenglamasi', 3, "CuSO~4~ + Na~2~SiO~3~ + 2H~2~O = Cu(OH)~2~↓ + \"H~2~SiO~3~\"↓ + Na~2~SO~4~\n\n(yoki 2CuSO~4~ + Na~2~SiO~3~ + 2H~2~O = (CuOH)~2~SO~4~↓ + \"H~2~SiO~3~\"↓ + Na~2~SO~4~)"),
  "Bir eritma ishqoriy, ikkinchisi kislotali muhitga ega.", "Ikki tuzning gidrolizi bir-birini kuchaytiradi.", None, 'eritmalar, kislota-asos muvozanati')
# ---- 7-masala
_R = ["Degidratlanish", "Dekarboksillanish", "Oksidlanish", "CoA ning gidrolizsiz ajralishi", "4 elektronli qaytarilish", "Monofosforillanish", "Gidroliz"]
P('7.1.1', [t('E1 (ikki tur)', 9, _R, "CoA ning gidrolizsiz ajralishi|4 elektronli qaytarilish", oz=True),
            t('E3', 3, _R, "Monofosforillanish", oz=True)],
  "X — faqat C, H, O dan iborat optik faol kislota; bu nimalarni istisno qiladi?", "E2–E4 uchalasi bir xil ishni bajaradi: oxirgi mahsulot IPP tarkibiga qarang.", None, 'biokimyo, mexanizm')
P('7.1.2', [m('X ning tuzilishi', 8, "Mevalon kislota:\n\n‹y31›"), t('Stereomarkaz konfiguratsiyasi', 4, "R|S", "R")],
  "HMG-CoA da qaysi guruh o'zgaradi?", "Tioefir guruhi spirtgacha qaytariladi; o'rinbosarlar ustuvorligini qaytadan aniqlang.", None, 'biokimyo, stereokimyo')
P('7.2.1', m('Reaksiya tenglamasi', 5, "DAP + O~3~ + (CH~3~)~2~S → atseton + OHC–CH~2~–O–PP + (CH~3~)~2~SO\n\n‹y33›"),
  "Ozonolizda C=C bog' uziladi.", "Dimetil sulfid qaytaruvchi: u nimaga aylanadi?", None, 'organik sintez, biokimyo',
  rub=[(4.5, "Uchta to'g'ri mahsulot (har biri 1.5)"), (0.5, "To'g'ri koeffitsientlar")])
P('7.2.2', [s('Uglerod atomlari soni', 4, 30), s('Vodorod atomlari soni', 4, 50), m('Molekulyar formula', 4, "C~30~H~50~")],
  "Ozonoliz mahsulotlaridan qaysi biri DAP qoldig'idan kelishini aniqlang.", "Asiklik molekulaning uchlari soni va qo'sh bog'lar sonidan foydalaning.",
  ("Y~1~ qaysi modda?", ["Atseton", "Formaldegid", "Atsetaldegid"]), 'biokimyo, stexiometriya')
P('7.2.3', [s('IPP va DAP ning umumiy soni', 3.5, 6), s('DAP molekulalari soni', 1.75, 2), s('IPP molekulalari soni', 1.75, 4)],
  "IPP va DAP da nechtadan uglerod bor?", "DAP fragmentlari molekulaning uchlarida turadi.", None, 'biokimyo, stexiometriya')
P('7.2.4', m('Birikish mahsuloti', 8.5, "Geranil pirofosfat (stereoizomeri ham qabul qilinadi):\n\n‹y35›"),
  "Yulduzchali uglerodlar orasida C–C bog' hosil qiling.", "Mahsulot ozonolizi atseton va 5 uglerodli birikma berishi kerak — qo'sh bog' o'rnini shundan toping.", None, 'biokimyo, mexanizm')
P('7.2.5', [m('Y (stereokimyosi bilan)', 7, "Skvalen (barcha qo'sh bog'lar E):\n\n‹y37›"), m('Y4 (stereokimyosi bilan)', 9, "Farnezil pirofosfat (E,E):\n\n‹y36›")],
  "Y4 nechta C~5~ birlikdan iborat?", "Y4 ning ikki uglevodorod qoldig'i \"dum-dumga\" birikadi.", None, 'biokimyo, stereokimyo')
# ---- 8-masala
P('8.1.1', [m('v~act~', 2, "$v_{act} = k_{act}[\\mathrm{RHal}][\\mathrm{CuHal(Ligand)}_k]$"),
            m('v~deact~', 2, "$v_{deact} = k_{deact}[\\mathrm{R^\\bullet}][\\mathrm{CuHal_2(Ligand)}_k]$"),
            m('v~p~', 2, "$v_p = k_p[\\mathrm{R^\\bullet}][\\mathrm{M}]$"),
            m('v~t~', 2, "$v_t = 2k_t[\\mathrm{R^\\bullet}]^2$ (2 yozilmasa ham qabul qilinadi)")],
  "Elementar bosqich tezligi reagentlar konsentratsiyalari ko'paytmasiga teng.", "Uzilishda ikkita radikal qatnashadi.", None, 'kinetika, polimerlar')
P('8.1.2', [m('v~deact~ va v~act~', 3, "v~deact~ >> v~act~"), m('v~deact~ va v~p~', 3, "v~deact~ >> v~p~"), m('v~deact~ va v~t~', 3, "v~deact~ >> v~t~")],
  "Barcha zanjirlar bir xil uzunlikda va soni o'zgarmas — bu radikallar konsentratsiyasi haqida nimani bildiradi?", "Dezaktivlanishni qolgan uch bosqichning har biri bilan alohida solishtiring.", None, 'kinetika, polimerlar')
P('8.2.1', s('m', 5, 1.03, 'g', 2),
  "Berilgan tenglamadan qolgan monomer miqdorini toping.", "Sarflangan monomer massasi polimer massasiga teng.", None, 'kinetika, polimerlar')
P('8.2.2', s('DP', 11, 182.5, '', 0.6),
  "DP = sarflangan monomerlarning umumiy miqdori / zanjirlar soni.", "Ikkinchi bosqich boshida qolgan MMA va qo'shilgan HEMA-TMS miqdorini toping.",
  ("Zanjirlar soni nimaga teng?", ["TsCl molekulalari soniga", "CuCl miqdoriga", "Monomer molekulalari soniga"]), 'kinetika, polimerlar')
P('8.2.3', [m('Sopolimer turi', 4, "A bloki va A, B dan iborat ikkinchi blok — blok-sopolimer"),
            m('Ikkinchi blokning tuzilishi', 4, "Statistik (stat) sopolimer"),
            m('Ikkinchi blokda A : B', 1, "1 : 1"),
            s('1-blokning DP si', 2, 61, '', 1),
            s('2-blokning DP si (A + B)', 2, 122, '', 1),
            m('Oxirgi guruhlar va yakuniy yozuv', 1, "Ts– va –Cl: Ts-A~61~-block-(A~61~-stat-B~61~)-Cl")],
  "Polimerlanish \"tirik\": monomerlar ketma-ket qo'shiladi.", "Ikkinchi bosqich boshidagi A va B miqdorlarini solishtiring.", None, 'polimerlar, tuzilish va bog\'lanish')
_S = "a|b|c|d|e|f|g"
P('8.3.1', [t('–O–CH~2~–CH~2~– fragmenti', 4.5, _S, "a|b|g", oz=True),
            t('Monoalmashingan benzol halqasi (C~6~H~5~)', 2, _S, "c", oz=True),
            t('para-Almashingan benzol halqasi (C~6~H~4~)', 2, _S, "d", oz=True),
            t('CH–Cl fragmenti', 4, _S, "e", oz=True),
            t('CH~2~–Cl fragmenti', 4, _S, "f", oz=True)],
  "Aromatik protonlar 6.5–7.5 m.u. sohasida chiqadi.", "Uchala spektrda ham uchraydigan signallar umumiy blokka tegishli.", None, 'spektroskopiya, polimerlar')
P('8.3.2', [s('C ning mol ulushi', 5, 20.5, '%', 2), s('D ning mol ulushi', 3, 20.5, '%', 2),
            s('M(P1)', 2, 4240, 'g mol^−1^', 0.5), s('M(P2)', 2, 4967, 'g mol^−1^', 0.5)],
  "PEO signalidan bitta protonga to'g'ri keladigan intensivlikni toping.", "Aromatik protonlar sonidan har bir blokning DP sini hisoblang; oxirgi guruhlarni unutmang.", None, 'spektroskopiya, polimerlar')
P('8.3.3', [m('P1 sintezidagi aktivlanish reaksiyalari', 3.5, "‹y40›\n\nR — bir yoki bir necha stirol zvenosi birikkan makroinitsiator fragmenti."),
            m('P2 sintezidagi aktivlanish reaksiyalari', 6.5, "‹y41›\n\nR — bir yoki bir necha p-xlormetilstirol zvenosi birikkan makroinitsiator fragmenti.")],
  "Har qaysi C–Cl bog'i aktivlanishi mumkinligini tekshiring.", "D monomerining o'zida ham C–Cl bog'i bor.", None, 'mexanizm, polimerlar')
P('8.3.4', [m('P1 tuzilishi', 2, "PEO va 15 zvenoli polistirol bloki:\n\n‹y42›"),
            s("P2 dagi tarmoqlanishlar soni", 4, 7),
            m("P2 ning mumkin bo'lgan tuzilishi", 7.5, "7 ta tarmoqlanishli, har bir zveno ko'pi bilan 3 ta boshqa zveno bilan bog'langan istalgan tuzilish, masalan:\n\n‹y43›")],
  "f signalidan qolgan xlormetil guruhlari sonini toping.", "Tarmoqlanmagan zanjirdagi guruhlar soni bilan solishtiring: har bir tarmoq bittasini sarflaydi.", None, 'polimerlar, tuzilish va bog\'lanish')
