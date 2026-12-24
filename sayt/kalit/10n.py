MANBA = "Masalalar va yechimlar bitta manbadan — 42-IChO (Tokio) rasmiy to'plamining o'zbekcha tarjimasidan."
P('1.a', s('V', 2, 1.940e-3, 'm^3', 1), "Avval azot mollarini massadan toping.", "Keyin ideal gaz qonunini qo'llang.", None, 'gaz qonunlari')
P('1.b', s('Argon massa ulushi', 4, 1.14, '%', 2),
 "Ikki namunaning massalari farqi argon hisobiga.", "Aralashmaning o'rtacha molyar massasi orqali tenglama tuzing.", ("Argon azotdan og'irroqmi?", ["Ha (39.95 va 28.02)", "Yo'q", "Teng"]), 'stexiometriya')
P('1.c', s('E', 2, 3.380e-19, 'J', 1), "D~3~ chizig'ining to'lqin uzunligi 587.7 nm.", "$E = hc/\\lambda$.", None, 'spektroskopiya')
P('1.d', t("O'tish", 1, '[A]|[B]|[C]|[D]|[E]', '[E]'),
 "Hisoblangan energiyani diagrammadagi o'tishlar bilan solishtiring.", "3.382×10^−19^ J — 2p va 3d orbitallar orasidagi o'tish.", None, 'spektroskopiya')
P('1.e', t('Tenglama', 1, '[A]|[B]|[C]|[D]', '[A]'),
 "Geliy minerallarda alfa-yemirilish mahsuloti sifatida to'planadi.", "Uran qatoridagi α-yemirilish reaksiyasini tanlang.", ("Geliy yadrosi qaysi yemirilishda chiqadi?", ["α-yemirilish", "β-yemirilish", "γ-nurlanish"]), 'yadro kimyosi')
P('1.f', t('Tenglama', 1, '[A]|[B]|[C]|[D]', '[C]'),
 "Argon jinslarda qanday paydo bo'ladi?", "^40^K ning elektron qamrab olishi ^40^Ar beradi.", ("Jinslardagi ⁴⁰Ar qaysi izotopdan hosil bo'ladi?", ["⁴⁰K", "⁴⁰Ca", "³⁸Ar"]), 'yadro kimyosi')
P('1.g', s('M', 3, 2.01e-2, 'kg mol^-1', 2), "Zichlik 0.850 kg·m^−3^.", "$M = \\rho RT/p$.", None, 'gaz qonunlari')
P('1.h', s('γ', 2, 1.40, '', 2), "Tovush tezligi $f\\lambda$ ga teng.", "$\\gamma = \\dfrac{M}{RT}(f\\lambda)^2$.", None, 'termodinamika')
P('1.i', t('Gaz', 1, '[A] HCl|[B] HF|[C] Ne|[D] Ar', '[B] HF'),
 "M = 20.1 g/mol — HF yoki Ne.", "γ = 1.40 bir atomli gazga (1.67) mos kelmaydi.", ("γ = 1.40 qanday molekulaga xos?", ["Ikki atomli", "Bir atomli", "Uch atomli"]), 'termodinamika')
P('2.a', [s('Yacheykadagi Na^+^ soni', 2, 4, ''), s("Na^+^ ning koordinatsion soni", 2, 6, '')],
 "Yoqlari markazlashgan kubik panjarada tugunlar sonini sanang.", "Cl^−^ uchun ham xuddi shu qiymatlar (4 va 6) chiqadi.", ("YMK panjarada yacheykaga nechta tugun to'g'ri keladi?", ["4", "2", "8"]), 'kristallokimyo')
P('2.b', s('Zichlik', 2, 2.14e3, 'kg m^-3', 2),
 "Yacheyka qirrasi $a = 2(r_+ + r_-)$.", "$\\rho = \\dfrac{4M}{a^3N_A}$.", None, 'kristallokimyo')
P('2.c', m('A va F bosqichlari', 4, "A: Na(q) + ½Cl~2~(g) → NaCl(q) — NaCl ning oddiy moddalardan hosil bo'lishi.\n\nF: NaCl(q) → Na^+^(g) + Cl^−^(g) — NaCl kristalining ionlarga dissotsilanishi."),
 "Sikldagi boshlang'ich va oxirgi holatlarga qarang.", "F — panjara energiyasiga mos bosqich.", None, 'termokimyo', taklif=False)
P('2.d', s("NaCl panjarasining hosil bo'lish entalpiyasi", 3, -788, 'kJ mol^-1', 1),
 "Gess qonuni: sikl bo'ylab yig'indi nolga teng.", "−A + B + C + D/2 = F − E.", ("Panjara hosil bo'lish entalpiyasining ishorasi qanday?", ["Manfiy", "Musbat", "Nol"]), 'termokimyo')
P('2.e', m('A–E', 5, "A: **CaO**, B: **CO~2~**, C: **NaHCO~3~**, D: **NH~4~Cl**, E: **Ca(OH)~2~**"),
 "Solvay jarayonida ohaktosh parchalanadi.", "Natriy gidrokarbonat kam eriydi va cho'kadi.", ("Solvay jarayonida qaysi modda cho'kadi?", ["NaHCO₃", "NaCl", "NH₄Cl"]), 'elementlar kimyosi', taklif=False)
P('3.a', m('Tenglama', 2, "2KMnO~4~ + 5Na~2~C~2~O~4~ + 8H~2~SO~4~ → 2MnSO~4~ + 5Na~2~SO~4~ + K~2~SO~4~ + 10CO~2~ + 8H~2~O\n\n(ionli shakl: 2MnO~4~^−^ + 5C~2~O~4~^2−^ + 16H^+^ → 2Mn^2+^ + 10CO~2~ + 8H~2~O)"),
 "Kislotali muhitda permanganat Mn^2+^ gacha qaytariladi.", "Oksalat CO~2~ gacha oksidlanadi.", ("Kislotali muhitda MnO₄⁻ nimagacha qaytariladi?", ["Mn²⁺", "MnO₂", "MnO₄²⁻"]), 'analitik kimyo', taklif=False)
P('3.b', s('Ekvivalent kislorod massasi', 3, 2.00e-1, 'mg', 2),
 "Permanganat 5 elektron, O~2~ esa 4 elektron qabul qiladi.", "Elektronlar soni bo'yicha tenglashtiring.", ("1 mol O₂ nechta elektron qabul qiladi?", ["4", "2", "5"]), 'analitik kimyo')
P('3.c', t('Sabab', 1, '[A]|[B]|[C]|[D]', '[A]'),
 "Xlorid ionlari ham permanganat bilan oksidlanadi.", "Bu KKS ni sun'iy ravishda oshiradi.", None, 'analitik kimyo')
P('3.d', s('KKS', 3, 6.00, 'mg L^-1', 1),
 "Titrlash hajmlari farqidan sarflangan permanganatni toping.", "b) bandidagi ekvivalentni namuna hajmiga keltiring.", None, 'analitik kimyo')
P('4.a', [m('Umumiy reaksiya', 1, "CoO~2~ + LiC~6~ → LiCoO~2~ + 6C"), s('ΔG°', 1, -357, 'kJ mol^-1', 2)],
 "Katod va anod yarim reaksiyalarini qo'shing.", "$\\Delta G^\\circ = -nFE^\\circ$, n = 1.", None, 'elektrokimyo')
P('4.b', [s("To'liq zaryadlangan anod massasi", 1, 10.71, 'g', 1), s('Razryadlangan anod massasi', 1, 10.00, 'g', 1)],
 "Cheklovchi reagentni aniqlang: LiCoO~2~ mi yoki grafitmi?", "LiC~6~ hosil bo'lishi uchun 6 ta uglerod kerak.", ("LiC₆ da Li : C nisbati qanday?", ["1 : 6", "1 : 1", "6 : 1"]), 'elektrokimyo, stexiometriya')
P('4.c', s('Maksimal solishtirma energiya', 2, 1050, 'kJ kg^-1', 2),
 "Elektrod materiallari elementning massasining 50 % ini tashkil qiladi.", "Umumiy energiyani element massasiga bo'ling.", None, 'elektrokimyo')
P('4.d', m('Mahsulot', 1, "Suvli eritma ishlatilsa, litiy suv bilan reaksiyaga kirishib **H~2~** (yoki elektroliz sharoitida H~2~ va O~2~) hosil bo'ladi."),
 "Litiyning standart potensiali suvning parchalanish potensialidan past.", "Suv qaytarilganda qanday gaz chiqadi?", ("Litiy suv bilan reaksiyada qanday gaz beradi?", ["H₂", "O₂", "CO₂"]), 'elektrokimyo', taklif=False)
P('5.b', s('$E_B$', 2, 13.6, 'eV', 1),
 "Lyman α o'tishining energiyasi 10.2 eV.", "Ionlanish energiyasi undan 4/3 marta katta.", ("Vodorod atomining ionlanish energiyasi?", ["13.6 eV", "10.2 eV", "27.2 eV"]), 'kvant kimyosi')
P('5.c', s('$E_C$', 2, 4.5, 'eV', 3),
 "24.9 eV — ikkita qo'zg'algan atom hosil bo'lish chegarasi.", "Undan ikkita 10.2 eV ni ayiring.", None, 'kvant kimyosi, termokimyo')
P('5.d', s('$E_D$', 3, 2.7, 'eV', 5),
 "Energetik sikl tuzing.", "$E_D = E_B + E_C - \\Delta E_{A1}$ = 13.6 + 4.5 − 15.4.", None, 'termokimyo')
P('5.e', s('$E_E$', 4, 28.3, 'eV', 2),
 "Dissotsiativ ionlanish chegarasi uchta hadni o'z ichiga oladi.", "$E_B + E_C + 10.2$ eV.", None, 'termokimyo')
P('5.f', s('u', 5, 4.0e4, 'm s^-1', 10),
 "Ortiqcha energiya ikki zarracha orasida kinetik energiya sifatida taqsimlanadi.", "Protonning massasi 1.67×10^−27^ kg.", ("Ortiqcha energiya qayerga ketadi?", ["Parchalarning kinetik energiyasiga", "Nurlanishga", "Issiqlikka"]), 'kvant kimyosi')
P('6.a', m('Efirlar', 5, "Benzol halqasi saqlagan C~8~H~10~O efirlari: **dimetil fenil efir yo'q** — to'g'ri javoblar: etil fenil efir, 2-metilanizol (1-metoksi-2-metilbenzol), 3-metilanizol, 4-metilanizol va benzil metil efir.\n\n*(Noto'g'ri izomer uchun har biriga −1 ball; jami ball manfiy bo'lmaydi.)*"),
 "Efirlarda kislorod ikki uglerod orasida bo'ladi.", "Metoksi guruh benzol halqasiga, metil guruh esa turli holatlarga bog'lanishi mumkin.", ("C₈H₁₀O da nechta to'yinmaganlik darajasi bor?", ["4 (benzol halqasi)", "2", "6"]), 'organik kimyo', taklif=False)
P('6.b', m('Stereogen uglerod saqlaganlari', 3, "**(R)-** va **(S)-1-feniletanol** (ikkala enantiomer); shuningdek 2-feniletanol va benzil metil efir ro'yxatda keltirilgan (javob varaqasiga ko'ra)."),
 "Stereogen uglerodda to'rtta turli o'rinbosar bo'lishi kerak.", "1-feniletanolning C-1 atomiga qarang.", None, 'stereokimyo', taklif=False)
P('6.c', m('Izomerlar', 6, "2-metilbenzil spirt, 3-metilbenzil spirt, 2-etilfenol, 3-etilfenol, 2-metilanizol, 3-metilanizol."),
 "O'rinbosarlarning orto- va meta-holatlarini ko'rib chiqing.", "Para-izomerlar bu ro'yxatga kirmaydi.", None, 'organik kimyo', taklif=False)
P('6.d', m('A, B, C, D', 8, "A, B, C — spirt va fenollar (har biri 2 ball; noto'g'ri spirt/fenol uchun −1 ball, efir uchun −2 ball).\n\n**D** — **2,6-dimetilfenol** va **3,5-dimetilfenol** (ikkalasi ham qabul qilinadi).\n\nTuzilishlar rasmiy yechim rasmida."),
 "Har bir birikmaning tavsifidagi signallar sonini hisobga oling.", "Simmetriya signallar sonini kamaytiradi.", None, 'organik kimyo, YaMR', taklif=False)
P('7.a', m('Rezonans tuzilishlar', 4, "Guanidiniy ionining musbat zaryadi navbatma-navbat **uchta azot atomida** joylashadi — shuning uchun u juda barqaror va guanidin guruhi kuchli asos bo'ladi (A, B, C tuzilishlari rasmiy yechim rasmida)."),
 "Protonlangan guanidinning zaryadi qayerda delokallashadi?", "Uchta azot ham ekvivalent bo'lib qoladi.", ("Guanidiniy ionida musbat zaryad nechta azot bo'ylab delokallashadi?", ["3", "1", "2"]), 'organik kimyo', taklif=False)
P('7.b', m('Hosilalar', 6, "Tetrodotoksinning hosila hosil qilish reaksiyalari mahsulotlari (E — suv chiqib ketgan mahsulot va bipolyar ion (zwitter-ion) shakli ham qabul qilinadi; guanidin qismining barcha tautomerlari va enol shakli qabul qilinadi). Tuzilishlar rasmiy yechim rasmida."),
 "Tetrodotoksinda ko'p gidroksil guruh bor.", "Dehidratatsiya va tautomeriya imkoniyatlarini hisobga oling.", None, 'organik kimyo', taklif=False)
P('7.c', m('L-arginindan kelgan uglerodlar', 6, "Tetrodotoksin skeletida **6 ta** uglerod L-arginindan keladi — guanidin qismi va unga tutashgan uglerodlar (rasmiy yechim rasmida doira ichiga olingan).\n\n*(6 tadan ortiq uglerod belgilansa, har biri uchun 1 ball ayiriladi; hammasi belgilansa — 0 ball.)*"),
 "L-argininning o'zida nechta uglerod bor?", "Guanidin qismi arginindan kelgani aniq.", ("L-argininda nechta uglerod atomi bor?", ["6", "5", "4"]), 'biokimyo', taklif=False)
P('7.d', m('G', 5, "**G** — siklik guanidin qismi (olti a'zoli geksagidropirimidin halqasi) saqlagan oraliq mahsulot; yon zanjirda –CH(OH)–CH~2~OH guruhi bor (C4 stereokimyosi ko'rsatiladi)."),
 "2-dezoksi qand bilan guanidin kondensatlanadi.", "Halqa azot-uglerod bog'i orqali yopiladi.", None, 'biokimyo, organik sintez', taklif=False)
P('8.a', s('p', 3, 0.97938, '', 0.1),
 "Carothers tenglamasidan foydalaning.", "$\\overline{X}_n = \\dfrac{1}{1-p}$ (r = 1 bo'lganda).", ("Polimerlanish darajasi X̄ = 50 bo'lsa, p qanchaga yaqin?", ["0.98", "0.50", "0.90"]), 'polimerlar kimyosi')
P('8.b', s('W', 7, 27.0, 'g', 1),
 "Oligoefir uchun oxirgi guruhlar balansini yozing.", "Ikki usuldan biri bilan ham bir xil natija chiqadi.", None, 'polimerlar kimyosi', taklif=False)
P('9.a', [t('C-2 konfiguratsiyasi', 1, 'R|S', 'R'), t('C-5 konfiguratsiyasi', 1, 'R|S', 'R')],
 "D-glyukozaning ochiq zanjirli shaklini Fisher proyeksiyasida chizing.", "C-5 ning konfiguratsiyasi D-qatorga tegishlilikni belgilaydi.", ("D-qand nimasi bilan belgilanadi?", ["Eng uzoq stereomarkaz (C-5) konfiguratsiyasi bilan", "C-1 bilan", "C-2 bilan"]), 'stereokimyo, biokimyo', taklif=False)
P('9.b', m('Konformatsiya', 2, "α-D-glyukopiranoza **^4^C~1~** kreslo konformatsiyasida bo'ladi: barcha katta o'rinbosarlar ekvatorial holatda, anomer –OH esa aksial (α) joylashadi (rasmiy yechim rasmida)."),
 "Kreslo konformatsiyasida o'rinbosarlar ekvatorial bo'lishga intiladi.", "α-anomerda C-1 dagi OH aksial.", ("Glyukopiranozaning barqaror konformatsiyasi?", ["⁴C₁ kreslo", "¹C₄ kreslo", "Vanna"]), 'stereokimyo', taklif=False)
P('9.c', s('K', 8, 7.0e2, 'L mol^-1', 10),
 "5.06 ppm — erkin αCyD, 5.14 ppm — kompleksdagi αCyD.", "Cho'qqilar nisbiy yuzalari mol ulushlarini beradi.", ("YaMR cho'qqisining yuzasi nimaga proporsional?", ["Zarrachalar soniga", "Siljishga", "Kenglikka"]), 'muvozanat, YaMR', taklif=False)
P('9.d', t("To'g'ri tasdiq", 4, 'a|b|c|d', 'a'),
 "HTAB signali bitta triplet — almashinish tez boradi.", "Tez almashinish YaMR vaqt shkalasida o'rtachalashgan signalni beradi.", ("Bitta o'rtachalashgan signal nimani bildiradi?", ["Tez almashinishni", "Sekin almashinishni", "Kompleks yo'qligini"]), 'YaMR, muvozanat')
P('9.e', s('K', 8, 4.4e2, 'L mol^-1', 10),
 "Kimyoviy siljishdan kompleksdagi ulushni (f = 0.625) toping.", "$K = \\dfrac{[\\mathrm{HTAB}]_0f}{([\\mathrm{HTAB}]_0(1-f))^2}$.", None, 'muvozanat, YaMR', taklif=False)
P('9.f', [s('ΔS°', 4, -7.5, 'J K^-1 mol^-1', 10), s('ΔH°', 4, -17, 'kJ mol^-1', 10)],
 "Ikki haroratdagi K dan $\\Delta G^\\circ$ larni hisoblang.", "$\\Delta G^\\circ = \\Delta H^\\circ - T\\Delta S^\\circ$ sistemasini yeching.", None, 'termodinamika')

# --- audit tuzatmalari ---
TUZ('1.b', [s("Argonning mol ulushi x", 4, 1.14, '%', 2)])
TUZ('1.d', i2="Diagrammada har bir o'tishning boshlang'ich va oxirgi sathi energiyasini o'qib, farqini oling.")
TUZ('1.e', i2="Reaksiya kleveit tarkibidagi elementda, tabiiy sharoitda bora oladimi va geliy beradimi — tekshiring.")
TUZ('1.f', i2="Barqaror birikmasi yo'q gaz faqat uzoq yashovchi tabiiy radioizotopdan to'planadi; massa soni saqlanishini ham tekshiring.")
TUZ('1.e', [t('Tenglama', 1, ['[A] ^238^U → ^234^Th + α', '[B] UHe~2~ → U + 2He', '[C] ^240^U → ^240^Np + β^−^', '[D] ^235^U + n → ^95^Y + ^139^I + 2n'], ['[A] ^238^U → ^234^Th + α'])])
TUZ('1.f', [t('Tenglama', 1, ['[A] ArF~2~ → Ar + F~2~', '[B] ArXe → Ar + Xe', '[C] ^40^K → ^40^Ar + ε/β^+^ (elektron qamrab olish / pozitron chiqarish)', '[D] ^126^I → ^126^Ar + β^−^'], ['[C] ^40^K → ^40^Ar + ε/β^+^ (elektron qamrab olish / pozitron chiqarish)'])])
TUZ('2.a', [s('Yacheykadagi Na^+^ soni', 1, 4, ''), s('Yacheykadagi Cl^−^ soni', 1, 4, ''), s("Na^+^ ning koordinatsion soni", 1, 6, ''), s("Cl^−^ ning koordinatsion soni", 1, 6, '')],
    i2="Koordinatsion son — ionga eng yaqin turgan qarama-qarshi ishorali ionlar soni.")
TUZ('2.b', [s('Zichlik', 4, 2.14e3, 'kg m^-3', 2)])
TUZ('2.c', [m('A bosqich tenglamasi', 2, "Na(q) + ½Cl~2~(g) → NaCl(q)"), m('F bosqich tenglamasi', 2, "NaCl(q) → Na^+^(g) + Cl^−^(g)")])
TUZ('2.e', [m('A', 1, "CaO"), m('B', 1, "CO~2~"), m('C', 1, "NaHCO~3~"), m('D', 1, "NH~4~Cl"), m('E', 1, "Ca(OH)~2~")])
_A = '[A] Xlorid ionlarining bir qismi kaliy permanganat bilan reaksiyaga kirishib, KKS da xatolikka olib keladi.'
TUZ('3.c', [t('Sabab', 1, [_A, '[B] Xlorid ionlarining bir qismi dinatriy oksalat bilan reaksiyaga kirishib, KKS da xatolikka olib keladi.', '[C] Xlorid ionlarining bir qismi namunaviy eritmadagi organik birikmalar bilan reaksiyaga kirishib, KKS da xatolikka olib keladi.', "[D] Titrlash vaqtida rang paydo bo'lib, KKS da xatolikka olib keladi."], [_A])])
TUZ('4.b', [s("To'liq zaryadlangan anod massasi", 2, 10.71, 'g', 1), s('Razryadlangan anod massasi', 1, 10.00, 'g', 1)])
TUZ('4.d', [m('Gaz formulasi', 1, "H~2~ (yoki H~2~ va O~2~)")])
P('5.a', [s('ΔE~A1~', 1, 15.4, 'eV', 1), s('ΔE~A2~', 1, 0.8, 'eV', 15)],
 "Eng katta kinetik energiyali fotoelektron qaysi tebranish holatiga mos kelishini o'ylang.", "$h\\nu = IE + E_\\mathrm{kin}$; spektrdagi qo'shni cho'qqilar ketma-ket tebranish sathlariga mos.", None, 'spektroskopiya')
TUZ('5.d', i2="H~2~ dan H + H^+^ + e^−^ ga ikki yo'l bilan boring va energiyalarni tenglang.")
TUZ('5.e', i2="Avval bog'ni uzing, so'ng bitta atomni ionlang, ikkinchisini qo'zg'ating.")
TUZ('6.a', [m('Izomerlar', 5, "Benzil metil efir, etil fenil efir, 2-metilanizol, 3-metilanizol, 4-metilanizol (har biri 1 ball; noto'g'ri izomer uchun −1 ball).\n\n‹m8 b21›")])
TUZ('6.b', [m('Izomerlar', 4, "2-feniletanol, (R)-1-feniletanol, (S)-1-feniletanol, benzil metil efir (har biri 1 ball; noto'g'ri izomer uchun −1 ball).\n\n‹m9 b22›")],
    i1="KMnO~4~ halqaga bog'langan qaysi yon zanjirlarni –COOH gacha oksidlaydi?", i2="Halqada bitta yon zanjirli izomerlarni ko'rib chiqing; stereoizomerlarni unutmang.")
TUZ('6.c', [m('Izomerlar', 6, "2-metilbenzil spirt, 3-metilbenzil spirt, 2-etilfenol, 3-etilfenol, 2-metilanizol, 3-metilanizol (har biri 1 ball).\n\n‹m10 b22›")])
TUZ('6.d', [m('A', 1, "Benzil metil efir: {{smi:COCc1ccccc1|benzil metil efir}}"),
    m('B (barcha izomerlar)', 2, "2-metilanizol va 3-metilanizol: {{smi:COc1ccccc1C|2-metilanizol}} {{smi:COc1cccc(C)c1|3-metilanizol}}"),
    m('C (barcha izomerlar)', 4, "2-feniletanol va 4-metilbenzil spirt: {{smi:OCCc1ccccc1|2-feniletanol}} {{smi:Cc1ccc(CO)cc1|4-metilbenzil spirt}}"),
    m('D (barcha izomerlar)', 4, "2,6-dimetilfenol va 3,5-dimetilfenol: {{smi:Cc1cccc(C)c1O|2,6-dimetilfenol}} {{smi:Cc1cc(C)cc(O)c1|3,5-dimetilfenol}}")],
    i1="Natriy va FeCl~3~ sinamalari yordamida efir, spirt va fenolni ajrating.", i2="Monoxlor hosilalari soni halqadagi o'rinbosarlarning joylashuvini beradi.")
TUZ('7.a', [m('B tuzilish', 2, "Musbat zaryad NHR^1^ azotida (C=N^+^HR^1^), H~2~N va NHR^2^ oddiy bog' bilan.\n\n‹m13 b23›"), m('C tuzilish', 2, "Musbat zaryad NHR^2^ azotida (C=N^+^HR^2^), H~2~N va NHR^1^ oddiy bog' bilan.")])
TUZ('7.b', [m('D', 3, "3 dan ramkadagi OH chiqib ketib hosil bo'lgan keton (yon zanjirda –CH(OH)–COO^−^ saqlanadi):\n\n‹m108 b24›"),
    m('E', 3, "D ning retro-aldol parchalanishidan qolgan siklik keton:\n\n‹m109 b24›"), m('F', 3, "Glioksilat, OHC–COO^−^:\n\n‹m110 b24›")],
    i1="Eliminirlanishdan hosil bo'lgan enol ketonga tautomerlanadi.", i2="Retro-aldolda karbonilga nisbatan α va β uglerodlar orasidagi bog' uziladi.")
TUZ('7.c', [m('L-arginindan kelgan uglerodlar', 6, "6 ta uglerod: guanidin uglerodi; ortoefir (O^−^ tutgan) uglerod; unga bog'langan CH(OH); azot bilan bog'langan to'rtlamchi C; unga qo'shni CH; azot va OH tutgan CH.\n\n‹m16 b24›")],
    i2="Izopentenil difosfat 5 uglerodli bo'lak beradi; guanidinli uglerod zanjirini toping.", kalit=("Tetrodotoksinning qaysi qismi argininda tayyor holda bor?", ["Guanidin guruhi", "Gidroksimetil guruhi", "Ortoefir kislorodlari"]))
TUZ('7.d', [m('G (stereokimyosi bilan)', 5, "‹m18 b25›")])
TUZ('8.a', [m('a-1: nylon-6,6 tuzilishi', 2, "HO–[CO(CH~2~)~4~CO–NH(CH~2~)~6~NH]~n~–H"), s('a-2: X', 4, 48.50, '', 0.2), s('a-3: p', 3, 0.97938, '', 0.005)],
    i1="Zveno massasini va oxirgi guruhlar (suv) massasini hisobga oling.", i2="Ekvimolyar aralashmada r = 1; Carothers tenglamasini qo'llang.")
TUZ('8.b', [m('b-1: oligoefir tuzilishi', 4, "HO(CH~2~)~4~O–[CO(CH~2~)~4~CO–O(CH~2~)~4~O]~5.00~–H"), s('b-2: W', 7, 27.0, 'g', 1)])
TUZ('9.a', [t('C-2 konfiguratsiyasi', 1, 'R|S', 'R'), t('C-5 konfiguratsiyasi', 1, 'R|S', 'R'), m('Ochiq zanjirli shakl', 2, "‹m21 b29›")])
TUZ('9.b', [m('Konformatsiya va to\'liq formula', 2, "^4^C~1~ kreslo; C-1 dagi OH aksial (α), qolgan OH guruhlari va CH~2~OH ekvatorial.\n\n‹m107 b30›")],
    i2="α-anomerda C-1 dagi OH va C-5 dagi CH~2~OH halqaning qarama-qarshi tomonlarida turadi.")
SV('9.d', 1)
TUZ('9.e', i1="Kuzatilgan siljish erkin va bog'langan holatlarning o'rtacha tortilgan qiymati.")
# birliklar ko'rinishi
import re
for _o in K.values():
    for _f in _o['maydonlar']:
        if _f['tur'] == 'son': _f['birlik'] = re.sub(r'\^(−|-)?(\d)\b', lambda z: '^' + ('−' if z[1] else '') + z[2] + '^', _f['birlik'].replace('^−1^', '^-1'))
