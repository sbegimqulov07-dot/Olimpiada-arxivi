MANBA = "Masalalar va yechimlar bitta manbadan — 36-IChO (Kil) rasmiy to'plamining o'zbekcha tarjimasidan."
P('1.1', m('Yonish reaksiyalari va termodinamika', 6, "a) CH~4~ + 2O~2~ → CO~2~ + 2H~2~O\n\nb) 2C~2~H~6~ + 7O~2~ → 4CO~2~ + 6H~2~O\n\n**Metan:** ΔH° = −802.5 kJ/mol; ΔS° = −5.3 J/(mol·K); ΔG° = −800.9 kJ/mol\n\n**Etan:** ΔH° = −2856.8 kJ/mol; ΔS° = +93.2 J/(mol·K); ΔG° = −2884.6 kJ/mol"),
 "Barcha mahsulotlar gaz holida deb oling.", "$\\Delta G^\\circ = \\Delta H^\\circ - T\\Delta S^\\circ$ (T = 298.15 K).", ("Suv gaz holida bo'lsa, entropiya o'zgarishi qanday bo'ladi?", ["Metan uchun manfiy, etan uchun musbat", "Har doim musbat", "Har doim manfiy"]), 'termokimyo', taklif=False)
P('1.2', s('Chetlanish', 1, -0.14, '%', 5),
 "1 m^3^ tabiiy gazdagi metan va etan miqdorini hisoblang.", "PUC bergan energiya qiymati bilan solishtiring.", None, 'termokimyo, stexiometriya')
P('1.3', [s('$E_{suv}$', 2, 1880, 'MJ', 5), s('$E_{havo}$', 0.5, 12.05, 'MJ', 2)],
 "Suv hajmi 22.5 m^3^; havo mollarini ideal gaz qonunidan toping.", "$E = nC_p\\Delta T$; havo uchun $C_p$ = 29.16 J/(K·mol).", None, 'termokimyo', taklif=False)
P('1.4', s("$E_{yo'qotish}$", 3, 1556, 'MJ', 2),
 "Issiqlik oqimi: $J = \\lambda\\Delta T/d$.", "Devor yuzasi 288.16 m^2^, qalinligi 0.2 m, vaqt 12 soat.", None, 'termodinamika')
P('1.5', s('Umumiy xarajat', 3, 209.75, '€', 1),
 "1.3 va 1.4 dagi energiyalarni qo'shing.", "Elektr narxi 0.137 €/kWh, uskuna ijarasi 100 €.", None, 'termokimyo', taklif=False)
P('2.1', m('Reaksiya tenglamalari', 3, "2CO + O~2~ → 2CO~2~\n\n2NO + 2CO → N~2~ + 2CO~2~\n\n2C~8~H~18~ + 25O~2~ → 16CO~2~ + 18H~2~O"),
 "Katalizator CO, NO~x~ va uglevodorodlarni zararsizlantiradi.", "Uch yo'nalishli katalizator bir vaqtda oksidlaydi va qaytaradi.", None, 'kataliz, stexiometriya', taklif=False)
P('2.2', m('λ-zondga oid tasdiqlar', 3, "λ > 1.025 bo'lganda (kislorod ortiqcha) CO va uglevodorodlar **oksidlanishi mumkin** — to'g'ri.\n\nλ < 0.975 bo'lganda azot oksidlari **yomon qaytariladi** — noto'g'ri (aksincha, kislorod yetishmaganda qaytarilish yaxshi boradi)."),
 "λ — havo/yoqilg'i nisbati ko'rsatkichi.", "λ > 1 — kislorod ortiqcha, λ < 1 — yoqilg'i ortiqcha.", ("λ > 1 nimani bildiradi?", ["Kislorod ortiqcha", "Yoqilg'i ortiqcha", "Ideal nisbat"]), 'kataliz', taklif=False)
P('2.3a', s('θ', 1, 0.356, '', 2),
 "Lengmyur izotermasi: $\\theta = \\dfrac{Kp}{1 + Kp}$.", "K = 0.85 kPa^−1^, p = 0.65 kPa.", None, 'yuza kimyosi')
P('2.3b', s('p', 2, 0.21, 'kPa', 5),
 "Lengmyur tenglamasini p ga nisbatan yeching.", "$p = \\dfrac{\\theta}{K(1-\\theta)}$, θ = 0.15.", None, 'yuza kimyosi')
P('2.3c', m('Reaksiya tartiblari', 3, "Parchalanish tezligi $r = k\\theta$ bo'lgani uchun:\n\n- past bosimda ($Kp \\ll 1$) $\\theta \\approx Kp$ — reaksiya **birinchi** tartibli;\n- yuqori bosimda ($Kp \\gg 1$) $\\theta \\approx 1$ — reaksiya **nol** tartibli."),
 "Lengmyur izotermasining chegaraviy hollarini ko'rib chiqing.", "Yuza to'yinganda tezlik bosimga bog'liq bo'lmay qoladi.", ("Yuza to'yinganda tartib qanday bo'ladi?", ["Nol", "Birinchi", "Ikkinchi"]), 'yuza kimyosi, kinetika', taklif=False)
P('2.3d', [s('$V_{a,max}$', 1, 0.53, 'cm^3', 3), s('$K\\cdot V_{a,max}$', 1, 1.7e-3, 'Pa^-1 cm^3', 10)],
 "Lengmyur tenglamasini chiziqli shaklga keltiring.", "$\\dfrac{p}{V_a}$ ni p ga nisbatan chizing: qiyalik $1/V_{a,max}$, kesma $1/(KV_{a,max})$.", None, 'yuza kimyosi', taklif=False)
P('2.4', m('Tezlik tenglamasi', 7, "$$r = k\\,\\dfrac{K_{CO}p_{CO}(K_{O_2}p_{O_2})^{1/2}}{(1 + K_{CO_2}p_{CO_2} + K_{CO}p_{CO} + K_{O_2}p_{O_2})^{3/2}}$$"),
 "Kislorod yuzada dissotsiativ adsorbsiyalanadi — shuning uchun kvadrat ildiz paydo bo'ladi.", "Maxrajda barcha adsorbsiyalanuvchi zarrachalar hisobga olinadi.", ("Nega O₂ uchun kvadrat ildiz chiqadi?", ["U atomlarga dissotsilanib adsorbsiyalanadi", "U ikki atomli", "Xatolik"]), 'yuza kimyosi, kinetika', taklif=False)
P('3.1', m('Reaksiya tenglamalari', 3, "(a) CaCl~2~ + Ca → 2CaCl\n\n(b) 2CaCl~2~ + H~2~ → 2CaCl + 2HCl\n\n(c) 4CaCl~2~ + C → 4CaCl + CCl~4~"),
 "CaCl hosil bo'lishi uchun Ca^2+^ qaytarilishi kerak.", "Qaytaruvchi sifatida metall kalsiy, vodorod yoki uglerod bo'lishi mumkin.", None, 'elementlar kimyosi', taklif=False)
P('3.2', m('Moddalar', 2, "Kumushsimon metall zarrachalari — **Ca**; rangsiz kristallar — **CaCl~2~**.\n\n*CaCl ni Ca va CaCl~2~ ning oddiy qattiq fazali reaksiyasi orqali olib bo'lmaydi — u disproporsiyalanadi.*"),
 "Reaksiya teskari yo'nalishda boradi.", "Disproporsiyalanish mahsulotlarini yozing.", None, 'elementlar kimyosi', taklif=False)
P('3.3', m('Empirik formula', 4, "**CaClH** — rentgen difraksiyasi vodorod kabi yengil elementlarning o'rnini aniqlay olmagani uchun bu birikma uzoq vaqt CaCl deb hisoblangan."),
 "Vodorod bilan olib borilgan reaksiyani eslang.", "Rentgen nuri yengil atomlarni \"ko'rmaydi\".", ("Nega CaClH uzoq vaqt CaCl deb hisoblangan?", ["Rentgen vodorodni ko'rmaydi", "Massasi bir xil", "Rangi bir xil"]), 'kristallokimyo', taklif=False)
P('3.4', m('Gaz izomerlari va birikma', 4, "Gidrolizda hosil bo'ladigan gazning ikkita asiklik izomeri — **propin (metilatsetilen, CH~3~–C≡CH)** va **allen (propadien, CH~2~=C=CH~2~)**.\n\nQaytarilish mahsuloti tarkibida C~3~^4−^ anioni bo'lgani uchun (elektroneytrallik uchun ikkita Ca^2+^ kerak) birikma tarkibi **Ca~3~C~3~Cl~2~** bo'ladi."),
 "C~3~^4−^ anioni gidrolizda C~3~H~4~ beradi.", "C~3~H~4~ ning ikkita asiklik izomeri bor.", ("C₃H₄ ning asiklik izomerlari?", ["Propin va allen", "Faqat propin", "Siklopropen"]), 'elementlar kimyosi', taklif=False)
P('3.5a', t('Tuzilish turi', 2, "NaCl|CsCl|ZnS|BN|Xulosa qilib bo'lmaydi", 'NaCl'),
 "Radiuslar nisbatini hisoblang.", "r(Ca^+^)/r(Cl^−^) = 120/167 = 0.719 — bu NaCl tipiga mos.", ("Radiuslar nisbati 0.414–0.732 bo'lsa qaysi tuzilish kutiladi?", ["NaCl (oktaedrik)", "CsCl", "ZnS"]), 'kristallokimyo')
P('3.5b', s('$\\Delta_fH^\\circ(\\mathrm{CaCl})$', 4, -231.9, 'kJ mol^-1', 1),
 "Born–Haber siklini tuzing.", "ΔH = 159.3 + 589.7 + 120 − 349.0 − 751.9.", None, 'termokimyo')
P('3.6', t('CaCl disproporsiyalanadimi?', 3, "Ha|Yo'q", "Ha"),
 "2CaCl → Ca + CaCl~2~ reaksiyasining ΔG sini baholang.", "Hosil bo'lish entalpiyalaridan foydalaning.", ("Nega CaCl ni olish qiyin?", ["U disproporsiyalanadi", "U uchuvchan", "U eriydi"]), 'termodinamika')
P('4.1', m('X', 5, "X ning molyar massasi ≈ 28 g/mol; **X = Si** (kremniy).\n\nMahsulotlar: **silan SiH~4~** (tetraedrik) va **disilan Si~2~H~6~** (etan tipidagi) — 3D tuzilishlar rasmiy yechim rasmida."),
 "Gaz hosil bo'lish reaksiyasining stexiometriyasidan molyar massani toping.", "Hosil bo'lgan gidridlar uglerod analoglariga o'xshash.", None, 'elementlar kimyosi, stexiometriya', taklif=False)
P('4.2', m('Y va argirodit', 8, "Umumiy reaksiya: Ag~a~Y~b~S~0.5a+2b~ + bH~2~ → 0.5a·Ag~2~S + b·YS + b·H~2~S\n\nMassa va stexiometriya tenglamalarini birgalikda yechib Y ning molyar massasi va kimyoviy belgisi aniqlanadi (argirodit — Ag~8~GeS~6~ tipidagi mineral)."),
 "Ikki noma'lumli (a, b) sistemani tuzing.", "Mahsulotlar massasidan ikkinchi tenglamani oling.", None, 'stexiometriya', taklif=False)
P('4.3', [s('M(Z)', 3, 72.68, 'g mol^-1', 2), t('Z', 1, 'Ge|Si|Sn|C', 'Ge')],
 "Guk qonuni: $\\tilde\\nu = \\dfrac{1}{2\\pi c}\\sqrt{\\dfrac{k}{\\mu}}$.", "Avval C–H bog'ining kuch konstantasini toping, so'ng Z–H chastotasidan M(Z) ni.", ("Z uglerodning analogi bo'lsa, u qaysi guruhda?", ["14-guruh", "15-guruh", "13-guruh"]), 'spektroskopiya')
P('5.1', s("ΔG'", 2, -51.8, 'kJ mol^-1', 1),
 "$\\Delta G' = \\Delta G^{\\circ\\prime} + RT\\ln Q$.", "Q ni haqiqiy konsentratsiyalardan hisoblang.", None, 'termodinamika, biokimyo')
P('5.2', s("K'", 1.5, 0.0038, '', 3),
 "$\\Delta G^{\\circ\\prime} = -RT\\ln K'$.", "ΔG°' = +13.8 kJ/mol.", None, 'termodinamika')
P('5.3', [s("ΔG°'", 1, -16.7, 'kJ mol^-1', 2), s("K'", 1.5, 843, '', 2), s('c(glukoza-6-fosfat)/c(glukoza)', 1.5, 7587, '', 2)],
 "(3) reaksiya — (1) va (2) ning yig'indisi.", "Gibbs energiyalari qo'shiladi, konstantalar ko'paytiriladi.", None, 'termodinamika, biokimyo', taklif=False)
P('5.4', [s('Bir kunda hosil bo\'ladigan ATP', 2, 76.9, 'mol', 3), m('Erkin energiyaning qolgan qismi', 1, "U **odam tanasini isitadi** (issiqlik sifatida tarqaladi).")],
 "8000 kJ/kun energiyaning yarmi ATP sinteziga ketadi.", "1 mol ATP uchun 52 kJ kerak.", ("Sarflanmagan energiya qayerga ketadi?", ["Issiqlikka", "Yorug'likka", "Yo'qoladi"]), 'biokimyo', taklif=False)
P('5.5', s('$n(\\mathrm{H^+})_{mit}$', 2, 718, 'proton', 2),
 "Har bir ATP uchun 3 ta proton kerak.", "Hujayradagi protonlar sonini mitoxondriyalar soniga (1000) bo'ling.", None, 'biokimyo')
P('6.1', m('A ning tuzilishi', 2, "**A** — Diels–Alder reaksiyasining dastlabki adduкti (stereokimyosiz); tuzilish rasmiy yechim rasmida."),
 "Dien va dienofilni aniqlang.", "[4+2] sikloqo'shilish olti a'zoli halqa beradi.", None, 'organik sintez', taklif=False)
P('6.2', m('D1 va D2', 2, "**D1** va **D2** — bir-birining **enantiomerlari** bo'lgan ikki mahsulot (rasmiy yechimda muqobil tuzilishlar ham to'g'ri deb qabul qilinadi)."),
 "Xiral bo'lmagan boshlang'ich moddalardan rasemik aralashma hosil bo'ladi.", "Ikki mahsulot ko'zgu aksi bo'ladi.", ("D1 va D2 qanday munosabatda?", ["Enantiomerlar", "Diastereomerlar", "Bir xil"]), 'stereokimyo', taklif=False)
P('6.3', [s('To\'g\'ri stereoizomer raqami', 2, 1, ''), m('Izoh', 0, "Ikkala halqa birikishida ham **ekzo** konfiguratsiya bor. **1** tuzilishda uchta halqa U-shaklli molekula hosil qiladi; u zigzag tuzilishli **2** ga qaraganda fazoviy jihatdan ko'proq qiyinlashgan, lekin reaksiya baribir ekzo-mahsulotni beradi.")],
 "Diels–Alder reaksiyasida endo/ekzo tanlov muhim.", "Ikki ketma-ket sikloqo'shilishning har birida konfiguratsiyani kuzating.", None, 'stereokimyo', taklif=False)
P('6.4', m('Tasdiqlar', 4, "E termodinamik jihatdan F dan **beqarorroq** — to'g'ri.\n\nG — B ning enantiomeri — **noto'g'ri**.\n\nG termodinamik jihatdan F dan barqarorroq — **aniqlab bo'lmaydi**.\n\n(To'liq jadval rasmiy yechimda.)"),
 "Retro-Diels–Alder muvozanatini hisobga oling.", "Barqarorlikni halqa kuchlanishi orqali taqqoslang.", None, 'termodinamika, stereokimyo', taklif=False)
P('6.5', m('I, K, L', 6, "**I**, **K** va **L** — lakton hosil bo'lishi (MeOH ajralishi bilan pereeterifikatsiya) va Michael birikishidan keyin MeOH ajralishi natijasida hosil bo'ladigan tautomer mahsulotlar; tuzilishlar rasmiy yechim rasmida (har biri 2 ball)."),
 "K da faqat bitta halqa bor.", "Michael birikishi va laktonlanish ketma-ket boradi.", None, 'organik sintez', taklif=False)
P('7.1', m('CIP ustuvorligi', 3, "–SCH~3~ **>** –P(CH~3~)~2~\n\n2-metiltetragidropiran-4-il **<** tetragidrofuran-3-il\n\n–CCl~3~ **<** –CH~2~Br"),
 "Avval birinchi atomning tartib raqamini solishtiring.", "Teng bo'lsa, keyingi qavatga o'ting.", ("S (Z=16) va P (Z=15) dan qaysi biri ustun?", ["S", "P", "Teng"]), 'stereokimyo', taklif=False)
P('7.2', m('Stereomarkazlar va ustuvorlik', 4, "Birinchi stereomarkaz uchun ustuvorlik: OH > CH(NHCH~3~)CH~3~ > Ph > H.\n\nIkkinchisi uchun: NHCH~3~ > CH(OH)Ph > CH~3~ > H.\n\n(Har bir noto'g'ri belgilangan stereomarkaz uchun jarima.)"),
 "Molekulada ikkita stereomarkaz bor (efedrin tipidagi tuzilish).", "Har biri uchun to'rtta o'rinbosarni tartiblang.", None, 'stereokimyo', taklif=False)
P('7.3', m('Newman proyeksiyasi', 2, "1 ning Newman yoki \"arra taxtasi\" proyeksiyasi — to'g'ri stereomarkazlarni ko'rsatadigan istalgan proyeksiya qabul qilinadi (har bir stereomarkaz uchun 1 ball)."),
 "Ikki stereomarkaz orasidagi bog' bo'ylab qarang.", "Oldingi va orqadagi uglerodlarning o'rinbosarlarini joylashtiring.", None, 'stereokimyo', taklif=False)
P('7.4', m('2 ning tuzilishi', 3, "**2** — stereokimyoviy jihatdan to'g'ri tuzilish va reaksiya tenglamasi rasmiy yechim rasmida (oksidlanish mahsuloti — keton)."),
 "Ikkilamchi spirt oksidlanganda keton beradi.", "Shu uglerodda stereomarkaz yo'qoladi.", None, 'organik kimyo, stereokimyo', taklif=False)
P('7.5a', m('3 ning tuzilishi', 2, "**3** — 2 ning qaytarilishidan hosil bo'ladigan mahsulot; stereokimyosi bilan rasmiy yechim rasmida (formula 1 ball, stereokimyo 1 ball)."),
 "Qaytarilishda yangi stereomarkaz hosil bo'ladi.", "Hujum qaysi tomondan borishini qo'shni guruh belgilaydi.", None, 'stereokimyo', taklif=False)
P('7.5b', m('Izomerlar', 2, "1 va 3 — **stereoizomerlar**: ha; **enantiomerlar**: yo'q; **diastereomerlar**: ha; **konformatsion izomerlar**: yo'q."),
 "Ikki stereomarkazdan faqat bittasi o'zgargan.", "Bir markaz o'zgarsa — diastereomer.", ("Ikki stereomarkazdan bittasi farq qilsa, ular kim?", ["Diastereomerlar", "Enantiomerlar", "Konformerlar"]), 'stereokimyo', taklif=False)
P('7.5c', m('Strukturaviy model', 1, "Qaytaruvchining karbonil guruhiga **ma'lum bir tomondan** hujumini ko'rsatadigan istalgan tasvir qabul qilinadi (qo'shni stereomarkaz hujum yo'nalishini belgilaydi) — rasmiy yechim rasmida."),
 "Qo'shni stereomarkaz bir tomonni to'sib qo'yadi.", "Felkin–An modelini eslang.", None, 'stereokimyo', taklif=False)
P('8.1', s('pH', 2, 11.2, '', 1),
 "Karbonat ioni suvda gidrolizlanadi.", "$K_{b2} = \\dfrac{x^2}{c_0 - x}$, $x = [\\mathrm{OH^-}] = 1.75\\cdot10^{-3}$ M.", None, 'kislota-asos muvozanati')
P('8.2', m("Cho'kma hosil bo'lishi", 2, "**Ca(OH)~2~** — cho'kmaga tushmaydi (eruvchanlik ko'paytmasi oshmaydi).\n\n**CaCO~3~** — cho'kmaga tushadi."),
 "Har bir tuz uchun ion ko'paytmasini $K_{sp}$ bilan solishtiring.", "CaCO~3~ ning eruvchanligi juda kichik.", ("Qaysi birikma cho'kadi?", ["CaCO₃", "Ca(OH)₂", "Ikkalasi"]), 'muvozanat')
P('8.3', m('Polimer blokining birikishi', 3, "**Akril kislota bloki** kristallga afzalroq birikadi, chunki u kuchliroq qutblangan va qo'shimcha ravishda zaryadlangan (COO^−^). Polimer ionli kristall yuzasida **kalsiy ionlari ortiqcha bo'lgan** joylarga birikadi."),
 "Kristall yuzasi zaryadlangan.", "Manfiy zaryadlangan blok musbat markazlarga tortiladi.", ("Qaysi blok kristallga kuchliroq birikadi?", ["Akril kislota bloki", "Neytral blok", "Ikkalasi teng"]), 'yuza kimyosi, polimerlar kimyosi', taklif=False)
P('8.4', s('Polimer massasi', 2, 2.0, 'g', 5),
 "Bir zarrachadagi COOH guruhlari sonini hisoblang.", "$m = \\dfrac{c_0(\\mathrm{COOH})\\cdot V\\cdot M(\\text{polimer})}{8}$.", None, 'polimerlar kimyosi, stexiometriya', taklif=False)
P('8.5', [s('Zarracha zichligi', 2, 2.54, 'g cm^-3', 2), t('CaCO~3~ modifikatsiyasi', 3, 'Kalsit|Vaterit|Aragonit', 'Vaterit')],
 "Zarracha massasini uning hajmiga bo'ling.", "Hisoblangan zichlikni uch modifikatsiyaning jadval qiymatlari bilan solishtiring.", ("Qaysi modifikatsiyaning zichligi eng kichik?", ["Vaterit", "Kalsit", "Aragonit"]), 'kristallokimyo')
