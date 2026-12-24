MANBA = "Yechimlar — 38-IChO (Gyeongsan, 2006) rasmiy yechimlarining o'zbekcha tarjimasi (A. Sirota, IUVENTA to'plami). Ballar javob varaqasidagi rasmiy ulushlardan hisoblangan."

# 1-masala (25 : 75)
P('1-1', s("O'rtacha kinetik energiya", 1.25, 6.9e-21, "J", 6),
  "Kinetik energiya uchun tomchining massasi kerak.", "Radiusdan hajmni, zichlikdan massani toping; hamma kattaliklarni SI birliklariga o'tkazing.",
  ("Birinchi qadam qaysi?", ["Tomchi massasini hajm va zichlikdan topish", "3RT/2 formulasini qo'llash", "Argonning molyar massasidan foydalanish"]),
  'gazlar', taklif=False)
P('1-2', s("Avogadro soni $N_A$", 3.75, 5.6e23, "mol^−1^", 4),
  "Muvozanatda argon atomining o'rtacha kinetik energiyasi tomchiniki bilan bir xil. Grafikdagi chiziqli bog'lanish qaysi haroratda nolga aylanishini o'ylang.", "$E_k = aT$ dan bitta atomga to'g'ri keladigan $a$ ni toping va uni argonning solishtirma issiqlik sig'imi bilan solishtiring.",
  ("Qaysi kattaliklar nisbati 1 g argondagi atomlar sonini beradi?", ["Solishtirma issiqlik sig'imi / bitta atom energiyasining bir gradusga ortishi", "Gaz doimiysi / Boltzmann doimiysi", "Tomchi massasi / argon atomining massasi"]),
  'gazlar, termodinamika', taklif=False)

# 2-masala (30 : 30 : 10 : 20 : 10)
P('2-1', s("Koinotdagi yulduz protonlari soni (bitta ma'noli raqam)", 1.5, 1e80, "", 10),
  "Bitta yulduz massasidan undagi protonlar sonini toping.", "Vodorodning butun massasi protonlardan; geliyda esa massaning yarmi protonlarga to'g'ri keladi.",
  ("Geliy massasining qancha qismi protonlarga to'g'ri keladi?", ["Yarmi", "Hammasi", "To'rtdan biri"]), 'yadro kimyosi, stexiometriya', taklif=False)
P('2-2', s("To'lqin uzunligi λ(1→2)", 1.5, 121.5, "nm"),
  "Foton to'lqin uzunligi o'tish energiyasiga teskari proporsional.", "Ikkala o'tish energiyasini C orqali yozing va nisbatini oling — C qisqaradi.",
  ("λ(1→2)/λ(2→3) nimaga teng?", ["ΔE(2→3)/ΔE(1→2)", "ΔE(1→2)/ΔE(2→3)", "1/4 ga"]), 'spektroskopiya, kvant kimyosi', taklif=False)
P('2-3', s("Harorat T", 0.5, 2.4e4, "K", 2),
  "Vin qonunidan foydalaning.", "Oldingi punktdagi to'lqin uzunligini metrga o'tkazib, $\\lambda T$ tenglamasiga qo'ying.",
  None, 'spektroskopiya', taklif=False)
P('2-4', s("Harorat T", 1, 0.014, "K", 3),
  "Chastotadan to'lqin uzunligiga o'ting.", "$\\lambda = c/\\nu$, so'ng Vin qonuni.",
  ("1420 MHz uchun avval nima topiladi?", ["λ = c/ν", "E = mc²", "T = hν/R"]), 'spektroskopiya', taklif=False)
P('2-5', t("Bo'sh joydagi nuklid", 0.5, "^16^O|^17^O|^17^F|^18^F", "^17^O", oz=True),
  "Yadro reaksiyasida massa soni va zaryad saqlanadi.", "Chap va o'ng tomondagi massa sonlari va atom raqamlarini alohida tenglang.",
  None, 'yadro kimyosi', taklif=False)

# 3-masala (30 : 30 : 25 : 15)
P('3-1', s("Sirtda bo'lish o'rtacha vaqti", 1.5, 2e19, "s", 12),
  "Birinchi tartibli jarayonda o'rtacha yashash vaqti tezlik konstantasiga teskari.", "Arrhenius formulasidan $k_{des}$ ni 20 K uchun hisoblang; E ni J/mol da oling.",
  ("Birinchi tartibli jarayonda o'rtacha yashash vaqti qanday topiladi?", ["τ = 1/k", "τ = k", "τ = 1/(k·[CH])"]), 'kinetika, yuza va nanokimyo', taklif=False,
  yechim=None)
P('3-2', [m("Hisob", 1.0, "Eng qisqa yo'l — shar sirtida yarim aylana: $x = \\pi r \\approx 300$ nm.\n\n$k_{mig} \\approx 2\\times10^{-4}$ s^−1^, bitta sakrash vaqti $\\approx 5\\times10^3$ s.\n\nJami: (300 / 0.3) sakrash × $5\\times10^3$ s $= 5\\times10^6$ s.\n\nTasodifiy sayr modeli ($t = 5\\times10^9$ s ≈ 160 yil) bilan hisoblashga ham to'liq ball beriladi."),
          t("Javob", 0.5, ["(a) t ≤ 1 kun", "(b) 10 kun ≤ t ≤ 10^2^ yil", "(c) 10^3^ yil ≤ t ≤ 10^6^ yil", "(d) 10^7^ yil ≤ t ≤ 10^10^ yil", "(e) t ≥ 10^11^ yil"], "(b) 10 kun ≤ t ≤ 10^2^ yil")],
  "Sharning qarama-qarshi nuqtasigacha sirt bo'ylab eng qisqa masofani toping.", "Sakrashlar soni × bitta sakrashning o'rtacha vaqti ($1/k_{mig}$).",
  ("Eng qisqa yo'l uzunligi qanday?", ["πr", "2r", "2πr"]), 'kinetika, yuza va nanokimyo')
P('3-3', t("Tezlik tartibi, molekula/(markaz·yil)", 1.25, "10^−56^|10^−49^|10^−42^ – 10^−41^|10^−20^", "10^−42^ – 10^−41^", oz=True),
  "Ikki haroratdagi tezlik konstantalari nisbatini Arrhenius tenglamasidan oling.", "$k(20)/k(300)$ ni toping, 300 K dagi tezlikka ko'paytiring va soniyadan yilga o'ting.",
  ("Nisbatda qaysi kattalik qisqarib ketadi?", ["Chastota ko'paytuvchisi A", "Aktivlanish energiyasi E", "Harorat T"]), 'kinetika, kataliz', taklif=False)
P('3-4', t("To'g'ri tasdiqlar to'plami", 0.75, ["(a)", "(b)", "(c)", "(a, b)", "(a, c)", "(b, c)", "(a, b, c)"], "(b, c)"),
  "3-1, 3-2 va 3-3 natijalarini solishtiring.", "20 K da desorbsiya va migratsiya vaqtlarini taqqoslang: qaysi biri ancha tez?",
  None, 'kinetika', taklif=False)

# 4-masala (20 : 20 : 20 : 20)
P('4-1', [s("Bitta P atomiga to'g'ri keladigan H atomlari soni", 0.625, 11.3, "", 1), s("H ning massa ulushi", 0.625, 3.43, "%", 1)],
  "Rasmdagi to'rtta nukleotid qoldig'ining har birida H atomlarini sanang.", "Bo'lakda 4 ta P bor; massa ulushi uchun jami H massasini formula massasiga bo'ling.",
  ("Bo'lakda nechta fosfor atomi bor?", ["4", "1", "8"]), 'biokimyo, stexiometriya')
P('4-2', m("Komplementar juftlar (A–T va G–C)", 1.25, "Guanin–sitozin: 3 ta vodorod bog'; adenin–timin: 2 ta vodorod bog'.\n\n‹y1›"),
  "Chargaff nisbatlaridan qaysi asos qaysi biri bilan juftlashishini aniqlang.", "Purin bilan pirimidinni N–H donor va O/N akseptor guruhlari ro'para keladigan qilib joylashtiring.",
  ("Qaysi asoslar juftlashadi?", ["A–T va G–C", "A–G va T–C", "A–C va G–T"]), 'biokimyo, tuzilish va bog\'lanish', taklif=False)
P('4-3', m("Uchta muqobil asos jufti", 1.25, "Quyidagilardan istalgan uchtasi qabul qilinadi:\n\n‹y2›"),
  "Kamida ikkita vodorod bog' hosil qila oladigan boshqa asos juftlarini izlang.", "Har bir asosdagi donor (N–H) va akseptor (C=O, halqa N) markazlarini belgilab chiqing.",
  None, 'biokimyo, tuzilish va bog\'lanish', taklif=False)
P('4-4', [t("Adenin", 0.31, "5 HCN, 0 H~2~O|5 HCN, 1 H~2~O|4 HCN, 1 H~2~O|4 HCN, 2 H~2~O", "5 HCN, 0 H~2~O", oz=True),
          t("Guanin", 0.31, "5 HCN, 0 H~2~O|5 HCN, 1 H~2~O|4 HCN, 1 H~2~O|4 HCN, 2 H~2~O", "5 HCN, 1 H~2~O", oz=True),
          t("Uratsil", 0.31, "5 HCN, 0 H~2~O|5 HCN, 1 H~2~O|4 HCN, 1 H~2~O|4 HCN, 2 H~2~O", "4 HCN, 2 H~2~O", oz=True),
          t("Sitozin", 0.32, "5 HCN, 0 H~2~O|5 HCN, 1 H~2~O|4 HCN, 1 H~2~O|4 HCN, 2 H~2~O", "4 HCN, 1 H~2~O", oz=True)],
  "Har bir asosning molekulyar formulasini yozing.", "HCN soni uglerod atomlari soniga, suv soni kislorod atomlari soniga qarab tanlanadi.",
  ("Qaysi atom HCN sonini belgilaydi?", ["Uglerod", "Vodorod", "Kislorod"]), 'biokimyo, stexiometriya')

# 5-masala (20 : 20 : 20)
P('5-1', [s("[H^+^]", 0.5, 2.4e-7, "M", 3), s("[OH^−^]", 0.39, 4.1e-8, "M", 3), s("[HSO~4~^−^]", 0.39, 2.0e-12, "M", 4), s("[SO~4~^2−^]", 0.39, 1.0e-7, "M", 2)],
  "Juda suyultirilgan eritmada ikkinchi bosqich deyarli to'liq boradi, suvning ionlanishini esa hisobga olish shart.", "Zaryad balansida $[H^+] = 2c + K_w/[H^+]$ tenglamasiga keling.",
  ("Nimani e'tiborsiz qoldirib bo'lmaydi?", ["Suvning avtoprotolizini", "Molekulyar H₂SO₄ konsentratsiyasini", "Ion kuchini"]), 'kislota-asos muvozanati, eritmalar')
P('5-2', s("0.80 M NaOH ning umumiy hajmi", 1.67, 103, "mL", 1),
  "pH 7.4 p$K_2$ ga yaqin: fosfatning qaysi ikki shakli bor?", "Avval H~3~PO~4~ miqdorini toping; uni to'liq H~2~PO~4~^−^ ga o'tkazing, so'ng Henderson–Hasselbalch tenglamasini qo'llang.",
  ("pH 7.4 da asosiy juftlik qaysi?", ["H₂PO₄⁻ / HPO₄²⁻", "H₃PO₄ / H₂PO₄⁻", "HPO₄²⁻ / PO₄³⁻"]), 'kislota-asos muvozanati, eritmalar', taklif=False)
P('5-3', s("Umumiy aspirin: qon / oshqozon", 1.66, 7400, "", 2),
  "Ikkala tomonda [HA] bir xil; faqat [A^−^]/[HA] nisbati pH ga bog'liq. pH qiymatlari rasmda.", "Har bir tomon uchun $[A^-]/[HA] = 10^{pH - pK_a}$, umumiy miqdor esa $1 +$ shu nisbat.",
  ("Umumiy konsentratsiya [HA] orqali qanday yoziladi?", ["[HA](1 + 10^(pH−pK))", "[HA]·10^(pH−pK)", "[HA](1 − 10^(pH−pK))"]), 'kislota-asos muvozanati', taklif=False)

# 6-masala (5 : 5 : 5 : 20 : 15 : 15 : 10 : 10)
P('6-1', m("Suvning qaytarilish yarim reaksiyasi", 0.29, "4 H~2~O + 4 e^−^ → 2 H~2~(g) + 4 OH^−^ (yoki 2 H~2~O + 2 e^−^ → H~2~(g) + 2 OH^−^)"),
  "Qaytarilish — elektron qabul qilish; eritma asosli bo'lib qoladi.", "Mahsulotlar: H~2~ va OH^−^; zaryad va atomlarni tenglang.", None, 'elektrokimyo', taklif=False)
P('6-2', m("Suvning oksidlanish yarim reaksiyasi", 0.29, "2 H~2~O → O~2~ + 4 H^+^ + 4 e^−^ (yoki H~2~O → ½ O~2~ + 2 H^+^ + 2 e^−^)"),
  "Oksidlanishda elektron ajraladi.", "Mahsulot O~2~; kislorodni, so'ng vodorod va zaryadni tenglang.", None, 'elektrokimyo', taklif=False)
P('6-3', m("Gaz ajralmaydigan elektroddagi yarim reaksiya", 0.29, "Cu → Cu^2+^ + 2 e^−^"),
  "Mis elektrod inert emas.", "Anodda suvdan ko'ra osonroq oksidlanadigan narsa bor.",
  ("Qaysi elektrodda gaz ajralmaydi?", ["Anodda (musbat)", "Katodda (manfiy)", "Ikkalasida ham ajraladi"]), 'elektrokimyo', taklif=False)
V = "+0.340|+1.230|0.000|−0.830|−2.710"
P('6-4', [t("Mis ionining (Cu^2+^) qaytarilishi", 0.24, V, "+0.340"), t("Kislorodning qaytarilishi", 0.24, V, "+1.230"),
          t("Suvning qaytarilishi", 0.24, V, "−0.830"), t("Natriy ionining (Na^+^) qaytarilishi", 0.24, V, "−2.710"), t("Vodorod ionining qaytarilishi", 0.23, V, "0.000")],
  "Qaytarilish qanchalik qiyin bo'lsa, potensial shunchalik manfiy.", "Ta'rif bo'yicha nolga teng potensialdan boshlang.",
  ("Ta'rif bo'yicha qaysi potensial nolga teng?", ["Vodorod ionining qaytarilishi", "Suvning qaytarilishi", "Kislorodning qaytarilishi"]), 'elektrokimyo')
P('6-5', s("$K_{sp}$[Cu(OH)~2~]", 0.88, 4.79e-20, "", 2),
  "Cho'kish boshlanganda ionlar ko'paytmasi eruvchanlik ko'paytmasiga teng.", "pH dan [OH^−^] ni toping; [Cu^2+^] = 0.100 M.",
  ("Kₛₚ ifodasi qaysi?", ["[Cu²⁺][OH⁻]²", "[Cu²⁺][OH⁻]", "[Cu²⁺]²[OH⁻]"]), 'muvozanat, eritmalar', taklif=False)
P('6-6', s("$E^\\circ$[Cu(OH)~2~/Cu]", 0.88, -0.232, "V", 2),
  "Standart holatda [OH^−^] = 1 M; bunda [Cu^2+^] ni nima belgilaydi?", "Cu^2+^/Cu uchun Nernst tenglamasiga $[Cu^{2+}] = K_{sp}/[OH^-]^2$ ni qo'ying.",
  None, 'elektrokimyo', taklif=False)
P('6-7', s("pH = 1.00 dagi elektrod potensiali", 0.59, 0.31, "V", 2),
  "Shu pH da Cu(OH)~2~ cho'kmasi bormi?", "Cu^2+^/Cu uchun Nernst tenglamasini 0.100 M bilan qo'llang.",
  ("pH = 1.00 da Cu(OH)₂ cho'kadimi?", ["Yo'q, pH 4.84 dan past", "Ha, to'liq", "Faqat qisman"]), 'elektrokimyo', taklif=False)
P('6-8', s("Nazariy zaryad sig'imi", 0.59, 372, "mAh/g", 1),
  "6 mol uglerodga 1 mol Li (1 mol elektron) to'g'ri keladi.", "1 g grafitdagi Li mollarini toping, Faradey doimiysiga ko'paytiring va C ni mAh ga o'tkazing.",
  ("1 mAh necha kulon?", ["3.6 C", "3600 C", "1000 C"]), 'elektrokimyo, stexiometriya', taklif=False)

# 7-masala (10 : 20 : 50)
P('7-1', s("Vodorod zichligi", 0.5, 64, "kg/m^3^", 2),
  "Ideal gaz qonunidan molyar konsentratsiyani toping.", "$n/V = p/RT$, so'ng molyar massaga ko'paytiring.",
  None, 'gazlar', taklif=False)
P('7-2', s("Issiqliklar nisbati (vodorod : uglerod, teng massada)", 1, 4.3, "", 2),
  "Molyar entalpiyalarni 1 g moddaga qayta hisoblang.", "Har birining yonish entalpiyasini o'z molyar massasiga bo'ling.",
  ("Taqqoslash nimaga nisbatan qilinadi?", ["Teng massaga", "Teng mol miqdoriga", "Teng hajmga"]), 'termodinamika', taklif=False,
  tipik=[('a', 0.23, "Bu teskari nisbat (uglerod : vodorod). Rasmiy yechim uni ham keltiradi, lekin savolda vodorodning uglerodga nisbati so'ralgan.")])
P('7-3', [s("(a) Yoqilg'i elementi: maksimal ish (kattaligi)", 0.75, 1.2e5, "kJ", 2),
          s("(b) Issiqlik mashinasi: maksimal ish (kattaligi)", 0.75, 6.9e4, "kJ", 2),
          s("1 W quvvatda ishlash vaqti", 0.5, 1.2e8, "s", 3),
          s("Tok kuchi", 0.5, 0.81, "A", 2)],
  "Yoqilg'i elementining maksimal ishi ΔG bilan, issiqlik mashinasiniki FIK·ΔH bilan aniqlanadi.", "ΔS dan ΔG ni toping; tok kuchi uchun $E = -\\Delta G/nF$ va $I = W/E$.",
  ("Yoqilg'i elementining maksimal ishi nimaga teng?", ["ΔG ga", "ΔH ga", "TΔS ga"]), 'termodinamika, elektrokimyo')

# 8-masala (15 : 25 : 20 : 20 : 20)
Q = "C|O~2~|CO|CO~2~|Fe~2~O~3~"
P('8-1-1', [t("① reaksiyadagi qaytaruvchi", 0.25, Q, "C", oz=True), t("② reaksiyadagi qaytaruvchi", 0.25, Q, "C", oz=True), t("③ reaksiyadagi qaytaruvchi", 0.25, Q, "CO", oz=True)],
  "Qaytaruvchi elektron beradi — uning oksidlanish darajasi ortadi.", "Har bir reaksiyada qaysi elementning oksidlanish darajasi ko'tarilishini toping.",
  None, 'elementlar kimyosi')
P('8-1-2', [m("Tenglashtirilgan ③ reaksiya", 0.4, "Fe~2~O~3~(s) + 3 CO(g) → 2 Fe(s) + 3 CO~2~(g)"), s("Muvozanat konstantasi K (1200 °C)", 0.85, 48, "", 4)],
  "CO ning hosil bo'lish entalpiyasi ① va ② reaksiyalardan topiladi.", "ΔH° va ΔS° ni hisoblab, $\\Delta G^\\circ = \\Delta H^\\circ - T\\Delta S^\\circ$, so'ng $K = e^{-\\Delta G^\\circ/RT}$.",
  ("ΔH_f°(CO) qanday topiladi?", ["(ΔH₁ + ΔH₂)/2", "ΔH₂ − ΔH₁", "ΔH₂/2"]), 'termodinamika, muvozanat')
P('8-2-1', s("Bitta AB~2~O~4~ birligidagi oktaedrik o'rinlar soni", 1, 4, ""),
  "Yoqlari markazlashgan kubik panjarada oktaedrik bo'shliqlar qayerda joylashadi?", "Markazdagi va qirralardagi o'rinlarni, ularning qo'shni kataklar bilan bo'linishini hisobga olib sanang.",
  ("Qirradagi o'rin katakka qanday ulush bilan kiradi?", ["1/4", "1/2", "1/8"]), 'kristallar va qattiq jism', taklif=False)
P('8-2-2', s("Band tetraedrik o'rinlar ulushi", 1, 12.5, "%"),
  "Bitta kubik katakda nechta tetraedrik bo'shliq borligini eslang.", "Bitta Fe~3~O~4~ birligida nechta temir ioni tetraedrik o'rinda turadi?",
  ("fcc katakda nechta tetraedrik o'rin bor?", ["8", "4", "12"]), 'kristallar va qattiq jism', taklif=False)
P('8-2-3', m("Fe^2+^ uchun ajralish sxemasi", 1, "Oktaedrik maydonda yuqori spinli Fe^2+^ (d^6^): $t_{2g}^4 e_g^2$, 4 ta toq elektron.\n\n‹y3›"),
  "Teskari shpinelda Fe^2+^ qaysi o'rinni egallaydi?", "Juftlashish energiyasi ajralish energiyasidan katta bo'lsa, spin holati qanday bo'ladi?",
  ("Bu yerda Fe²⁺ qanday holatda?", ["Oktaedrik, yuqori spinli", "Oktaedrik, quyi spinli", "Tetraedrik, quyi spinli"]), 'koordinatsion kimyo, kristallar va qattiq jism', taklif=False)

# 9-masala (15 : 10 : 20 : 15 : 10 : 40 : 10)
P('9-1-1', m("CH~3~N~3~ ning ikkita Lewis tuzilishi", 0.63, "H~3~C–N=N^+^=N^−^ va H~3~C–N^−^–N^+^≡N\n\n‹y4›"),
  "Azid guruhida manfiy va musbat formal zaryadlar bo'ladi.", "Valent elektronlarni sanang va oktetni saqlagan holda qo'sh/uch bog'ni ko'chiring.", None, 'tuzilish va bog\'lanish', taklif=False)
P('9-1-2', m("Nitrenning Lewis tuzilishi", 0.42, "‹y5›"),
  "Nitren azid N~2~ ni yo'qotganda hosil bo'ladi.", "Qolgan azot atomida nechta valent elektron bog'da qatnashmaydi?", None, 'tuzilish va bog\'lanish, mexanizm', taklif=False)
P('9-1-3', m("Ikkita mumkin bo'lgan mahsulot", 0.83, "N-metilaziridin va N-metil-N-vinilamin.\n\n‹y6›"),
  "Nitren karbenga o'xshash: qo'sh bog'ga birikadi yoki C–H bog'iga kiradi.", "Etilen bilan ikki xil yo'lni chizing: halqa hosil bo'lishi va C–H bog'iga kirish.", None, 'mexanizm, fotokimyo', taklif=False)
P('9-2-1', m("Diazoatsetaldegidning uchta Lewis tuzilishi", 0.62, "‹y7›"),
  "Diazo guruhi va qo'shni karbonil o'rtasida qo'shmalanish bor.", "Manfiy zaryad azotda, uglerodda va kislorodda turadigan tuzilishlarni yozing.", None, 'tuzilish va bog\'lanish', taklif=False)
P('9-2-2', m("A oraliq zarrachaning Lewis tuzilishi", 0.42, "A — keten, O=C=CH~2~.\n\n‹y8›"),
  "N~2~ ketgach karben hosil bo'ladi, so'ng qayta guruhlanadi.", "Vodorod ko'chib, barcha atomlar oktetga ega bo'ladigan neytral molekulani toping; suv bilan sirka kislota berishi kerak.",
  ("Qaysi birikmalar sinfi suv bilan karbon kislota beradi?", ["Ketenlar", "Epoksidlar", "Aldegidlar"]), 'mexanizm, fotokimyo', taklif=False)
P('9-3-1', m("Oraliq va yakuniy mahsulotlar (B, C, D, E)", 1.66, "B — 2-metilpropen (izobutilen), C — CO~2~, D — *t*-butil kationi, E — fenil karbonat anioni.\n\n‹y9›"),
  "Sxemadagi ikki yo'l: olti a'zoli halqali o'tish holati yoki C–O bog'ining ionli uzilishi.", "Geterolitik uzilishda barqaror karbokation hosil bo'ladi; ikkala yo'lda ham oxirida gaz va alken chiqadi.", None, 'mexanizm, organik sintez', taklif=False)
P('9-3-2', m("F oraliq mahsulot", 0.42, "F — karbonil kislorodi protonlangan *t*-BOC bilan himoyalangan polimer.\n\n‹y10›"),
  "Kislota katalizi birinchi navbatda qayerga proton beradi?", "Karbonat guruhidagi eng asosli kislorodni toping.",
  ("Kislota ishtirokida birinchi bosqich qaysi?", ["Karbonil kislorodining protonlanishi", "Benzol halqasining protonlanishi", "Asosiy zanjirning uzilishi"]), 'mexanizm, polimerlar, kataliz', taklif=False)

# 10-masala (30 : 20 : 20 : 10 : 30 : 20)
P('10-1', m("L, M va N tuzilishlari", 2.08, "‹y11›"),
  "N ning tuzilishi D-(−)-vino kislotasidan sintez sxemasi orqali berilgan.", "N dan orqaga yuring: M — N ga qaytariladigan dialdegid; L dagi diol parchalanib M va 2 HCHO beradi.",
  ("Qayerdan boshlash qulay?", ["Vino kislotasidan olingan N dan", "Glitsirrizindan", "J dan"]), 'stereokimyo, organik sintez', taklif=False)
P('10-2', [s("C uchun mumkin bo'lgan tuzilishlar soni", 0.38, 2, ""), m("C ning mumkin bo'lgan tuzilishlari", 1, "1- va 2-tuzilishlar (anomerlar aralashmasi):\n\n‹y12›")],
  "C ning qaytarilishi L ga olib boradi; L simmetriyasiz.", "L dagi stereomarkazlarni halqali shaklga qaytaring: erkin OH (diol) qayerda bo'lishi mumkinligini tekshiring.",
  None, 'stereokimyo, organik sintez')
P('10-3', m("G va I tuzilishlari", 1.38, "I — optik faol bo'lmagan mezo-birikma.\n\n‹y13›"),
  "I optik faol emas — unda simmetriya tekisligi bor.", "J → E → F → G → H → I ketma-ketligida NaIO~4~ bitta uglerodni (HCHO) kesib oladi.",
  ("I ning optik faol emasligi nimani bildiradi?", ["U mezo-birikma", "U ratsemat", "Unda stereomarkaz yo'q"]), 'stereokimyo', taklif=False)
P('10-4', m("C ning to'g'ri tuzilishi", 0.69, "1-tuzilish — 10-2 yechim rasmidagi birinchi (chapdagi) tuzilish:\n\n‹y12›"),
  "10-3 dagi mezo-birikma sharti bitta variantni tanlashga yordam beradi.", "Har ikki variantdan I gacha yo'lni bajaring va qaysi biri optik faol bo'lmagan mahsulot berishini tekshiring.",
  None, 'stereokimyo', taklif=False)
P('10-5', m("B, D va J tuzilishlari", 2.08, "B — glyukuron kislota; D — uning metil efiri va uchta O-metil guruhli hosilasi (1-OH erkin); J — to'liq metillangan hosila (metil glikozid aralashmasi).\n\n‹y14›\n\n‹y15›"),
  "C va D metillanganda bir xil J beradi — demak ular bir xil qand skeletiga ega.", "B — C~6~H~10~O~7~: qandning bir uchi karboksil guruhga oksidlangan shakli.",
  ("B qaysi sinfga kiradi?", ["Uron kislota", "Aldon kislota", "Aminoqand"]), 'stereokimyo, biokimyo', taklif=False)
P('10-6', m("Glitsirrizinning tuzilishi", 1.39, "Aglikon A ga glikozid bog' orqali ulangan, ikkita glyukuron kislota qoldig'idan iborat disaxarid.\n\n‹y16›"),
  "A va B 1 : 2 nisbatda chiqadi; metillash natijasi qaysi OH lar band bo'lganini ko'rsatadi.", "D da erkin qolgan OH faqat anomer uglerodda, C da esa yana bittasi bor — shu o'rin ikki qand orasidagi bog'.",
  None, 'biokimyo, stereokimyo', taklif=False)

# 11-masala (10 : 30 : 10 : 20 : 30)
P('11-1', t("Yo'qotiladigan gidroksil guruhi (rasmdagi raqam)", 0.7, "1|2|3", "3"),
  "Shikim va xorizm kislotalari tuzilishini solishtiring.", "Xorizm kislotasida qaysi OH saqlanib qolgan va qaysi biriga pirouzum kislota qoldig'i ulanganini kuzating.",
  None, 'biokimyo', taklif=False)
P('11-2', m("Prefen kislotasining tuzilishi", 2.1, "‹y17›"),
  "Claisen qayta guruhlanishida allil vinil efir uzilib, yangi C–C bog' va karbonil guruh hosil bo'ladi.", "Xorizm kislotasida [3,3]-siljishni bajaring va natijani $^{13}$C signallari (203, 178, 173) bilan tekshiring.",
  ("δ 203 signali nimaga mos?", ["Keton karboniliga", "Karboksil guruhiga", "Aromatik uglerodga"]), 'spektroskopiya, mexanizm', taklif=False)
P('11-3', t("To'g'ri mulohazalar", 0.7, ["(a) Gidroksil guruhining konfiguratsiyasi o'tish holatida va ingibitor loyihalashda muhim rol o'ynaydi.", "(b) O'tish holatida va ingibitor loyihalashda ikkala karboksil guruhining mavjudligi muhim.", "(c) Reaksiyaning o'tish holatida ikkita olti a'zoli halqa bor: biri kreslo, ikkinchisi tvist-vanna konformatsiyasida.", "(d) **7** va **8** ni H~a~ ning ^1^H-YaMR signali asosida farqlash mumkin."],
    ["(a) Gidroksil guruhining konfiguratsiyasi o'tish holatida va ingibitor loyihalashda muhim rol o'ynaydi.", "(c) Reaksiyaning o'tish holatida ikkita olti a'zoli halqa bor: biri kreslo, ikkinchisi tvist-vanna konformatsiyasida.", "(d) **7** va **8** ni H~a~ ning ^1^H-YaMR signali asosida farqlash mumkin."]),
  "Faqat bitta belgisi bilan farq qiladigan ingibitor juftlarini solishtiring.", "IC~50~ kamida 5 marta o'zgarganmi — shuni har bir mulohaza uchun tekshiring.",
  None, 'biokimyo, stereokimyo', taklif=False, javob="(a), (c), (d)")
P('11-4', m("O'tish holati", 1.4, "‹y18›"),
  "Eng kuchli ingibitorlar o'tish holatiga eng o'xshaydi.", "Uzilayotgan C–O va hosil bo'layotgan C–C bog'larni punktir bilan, ikki halqali konformatsiyada chizing.", None, 'mexanizm, biokimyo', taklif=False)
P('11-5', [s("Aktivlanish energiyasining kamayishi", 0.9, 34.3, "kJ/mol", 1), s("Katalizlanmagan reaksiya harorati", 1.2, 491, "K", 1)],
  "Tezlik konstantalari nisbati eksponentadagi energiyalar farqiga bog'liq.", "Avval $\\Delta E_a = RT\\ln 10^6$; so'ng $\\ln 10^6 = (\\Delta H^{\\ne}/R)(1/298 - 1/T)$.",
  ("Ikkinchi qismda qaysi shart yoziladi?", ["k_uncat(T) = k_cat(298 K)", "k_uncat(T) = k_uncat(298 K)", "E_a,cat = E_a,uncat"]), 'kinetika, kataliz')
