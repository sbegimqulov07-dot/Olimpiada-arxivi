MANBA = "Yechimlar — 49-IChO (Nakxon Patom, Tailand, 2017) nazariy masalalarining rasmiy baholash sxemasi o'zbekcha tarjimasi."

# ───────── 1-masala ─────────
P('1-A1', s("ΔH koeffitsienti (ΔH~bog'~(C–C) oldida)", 4, 0.360, "ΔH~bog'~(C–C)", 1),
  "Reaksiyada qaysi bog'lar uziladi va qaysilari hosil bo'ladi? Uzilgan bog'lar entalpiyasi qo'shiladi, hosil bo'lganlariniki ayriladi.",
  "Propan C~3~H~8~ → propen C~3~H~6~ + H~2~: bitta C–C bog' C=C ga aylanadi, ikkita C–H uziladi, bitta H–H hosil bo'ladi. Hammasini ΔH~bog'~(C–C) orqali yozing.",
  teg='termodinamika, stexiometriya',
  rub=[(2, "ΔH ifodasi bog'lar yig'indisi sifatida to'g'ri yozilgan"), (2, "Koeffitsient hisoblangan")])
P('1-A2', t("Qonun yoki tamoyil", 1, "Boyl qonuni|Sharl qonuni|Dalton qonuni|Raul qonuni|Le Shatelye tamoyili", "Le Shatelye tamoyili"),
  "Reaksiyada gaz molyar miqdori qanday o'zgaradi (propan → propen + vodorod)?",
  "Bosim ortganda muvozanat gaz mollari kamayadigan tomonga siljiydi.", teg='muvozanat, gazlar')
P('1-A3', t("Belgilar to'plami", 2, "ΔH −, ΔS +, ΔG +, T† past|ΔH −, ΔS +, ΔG −, T† yuqori|ΔH −, ΔS −, ΔG +, T† past|ΔH −, ΔS −, ΔG −, T† yuqori|ΔH +, ΔS +, ΔG +, T† past|ΔH +, ΔS +, ΔG −, T† yuqori|ΔH +, ΔS −, ΔG +, T† past|ΔH +, ΔS −, ΔG −, T† yuqori|Yuqoridagilarning hech biri to'g'ri emas",
    "ΔH +, ΔS +, ΔG +, T† past|ΔH +, ΔS +, ΔG −, T† yuqori"),
  "1-A1 dagi ΔH ishorasini qo'llang. Gaz mollari soni ko'payganda ΔS qanday?",
  "ΔG = ΔH − TΔS: muvozanatdagi (ΔG = 0) tizimda harorat o'zgarsa, ΔG ishorasi qaysi haroratda qanday bo'ladi?", teg='termodinamika, muvozanat')
P('1-B', [s("k~red~", 4, 0.062, "mol s^−1^", 1), s("k~ox~", 3, 690, "mol s^−1^", 1)],
  "Oksidlanish propanning qaytarilishidan 10^5^ marta tez bo'lsa, umumiy tezlik ifodasidagi ikki qo'shiluvchidan qaysi biri hukmron?",
  "Hukmron qo'shiluvchi qoldirilsa, r nimaga teng bo'lishini k~obs~ bilan solishtiring. k~ox~ uchun shartdagi tezliklar nisbatidan va parsial bosimlardan foydalaning (p~O2~ = 1 − p~C3H8~).",
  teg='kataliz, kinetika',
  rub=[(1, "Hukmron qo'shiluvchi to'g'ri tanlangan"), (2, "r = k~red~ p~C3H8~"), (1, "k~red~ = k~obs~"), (1, "k~ox~ p~O2~ = 100 000 k~red~ p~C3H8~"), (2, "k~ox~ hisoblangan (birlik bilan)")])
P('1-C', m("θ ifodasi", 6, r"$\theta = \dfrac{k_1 p_{\mathrm{C_3H_8}} + 9\,k_2 p_{\mathrm{C_3H_6}}}{k_1 p_{\mathrm{C_3H_8}} + 9\,k_2 p_{\mathrm{C_3H_6}} + 2\,k_3 p_{\mathrm{O_2}}}$"),
  "Turg'un holat: sirtdagi O(s) atomlari miqdori o'zgarmaydi. Ular qaysi bosqichlarda sarflanadi va qaysida hosil bo'ladi?",
  "O(s) sarfi 1-bosqichda 1 ta, 2-bosqichda 9 ta atom (har akt uchun); hosil bo'lishi 3-bosqichda 2 ta atom. Tezliklarni stexiometrik koeffitsientlarga ko'paytirib tenglang.",
  teg='kataliz, kinetika',
  rub=[(3, "r~1~ + 9r~2~ = 2r~3~"), (1, "Tezlik qonunlari qo'yilgan"), (2, "θ ifodasi")])

# ───────── 2-masala ─────────
P('2-A1', [s("μ~CH~", 1, 0.9299, "amu", 1.5), s("μ~CD~", 1, 1.726, "amu", 1.5)],
  "Keltirilgan massa formulasi: μ = m~1~m~2~/(m~1~ + m~2~).", "C ning massasi 12.01, H ning massasi 1.008; D ni vodoroddan ikki marta og'ir deb oling.",
  teg='spektroskopiya, kvant kimyosi', rub=[(1, "μ~CH~ (formula 0.5 + natija 0.5)"), (1, "μ~CD~ (formula 0.5 + natija 0.5)")])
P('2-A2', s("ν~CD~", 2, 2129, "cm^−1^", 4),
  "k bir xil bo'lsa, chastota keltirilgan massaning kvadrat ildiziga teskari proporsional.", "ν~CH~/ν~CD~ = (μ~CD~/μ~CH~)^1/2^ ni hisoblab, 2900 ni shunga bo'ling.",
  teg='spektroskopiya', rub=[(1, "ν~CH~/ν~CD~ nisbati"), (1, "ν~CD~")])
P('2-A3', [s("ZPE~CH~", 4, 17.35, "kJ mol^−1^", 0.5), s("ZPE~CD~", 3, 12.73, "kJ mol^−1^", 4)],
  "ZPE = E~0~ ni E~n~ formulasida n = 0 deb toping. Chastota cm^−1^ da berilgan: uni Hz ga o'tkazish kerak.",
  "ν (Hz) = c·(to'lqin soni cm^−1^); keyin ½hν ni N~A~ ga ko'paytirib, J dan kJ ga o'ting. O'tkazish ko'paytuvchilarini unutmang.",
  teg='kvant kimyosi, spektroskopiya', rub=[(1, "ZPE = ½hν"), (3, "ZPE~CH~"), (3, "ZPE~CD~")])
P('2-A4', s("BDE~CD~ − BDE~CH~", 3, 4.62, "kJ mol^−1^", 10.5),
  "O'tish holati energiyasi ikkalasida bir xil, farq asosiy holatdagi ZPE farqidan keladi.", "Qaysi bog' asosiy holatda pastroq energiyaga ega: og'ir izotopli bog'mi yoki yengilmi? Uzish uchun qaysi biriga ko'proq energiya kerak?",
  teg='kinetika, kvant kimyosi', rub=[(1.5, "BDE farqi = ZPE~CH~ − ZPE~CD~"), (1.5, "Son qiymat")])
P('2-A5', s("k~CH~/k~CD~", 3, 6.45, "", 21),
  "Arrenius ko'paytuvchilari bir xil bo'lsa, tezlik konstantalari nisbati faqat E~a~ farqiga bog'liq.", "k~CH~/k~CD~ = exp[(E~a,CD~ − E~a,CH~)/RT]; E~a~ farqi 2-A4 dagi BDE farqiga teng. T = 298.15 K, energiyani J mol^−1^ da oling.",
  teg='kinetika', rub=[(1, "Formula"), (1, "Qiymatlar qo'yilgan"), (1, "Natija")])
P('2-A6', [t("Deyteriylanmagan difenilmetanolning oksidlanishi", 0.5, "2a-rasm|2b-rasm", "2b-rasm"),
           t("Deyteriylangan difenilmetanolning oksidlanishi", 0.5, "2a-rasm|2b-rasm", "2a-rasm")],
  "Grafik qiyaligi birinchi tartibli tezlik konstantasiga teng. Qaysi bog' uzilishi qiyinroq?", "Qiyalik kattaroq bo'lgan grafik tezroq reaksiyaga mos keladi. Eksa shkalalarini (vaqt oralig'ini) solishtiring.",
  teg='kinetika, mexanizm')
P('2-A7', [s("k~CH~", 2.5, 0.012, "min^−1^", 8), s("k~CD~", 1.5, 0.0018, "min^−1^", 8), s("k~CH~/k~CD~", 1, 6.7, "", 10)],
  "ln(C~0~/C~t~) = kt ekanidan: grafik to'g'ri chiziq, qiyalik = k.", "Har bir grafikdan ikkita nuqta tanlab, Δy/Δx ni toping. Qaysi grafik qaysi izotopga tegishli ekani 2-A6 da aniqlangan.",
  teg='kinetika', rub=[(1, "ln(C~0~/C~t~) = kt"), (1.5, "k~CH~ (to'g'ri grafikdan)"), (1.5, "k~CD~ (to'g'ri grafikdan)"), (1, "k~CH~/k~CD~")])
P('2-A8', t("Tezlikni belgilovchi bosqich", 1, "(1)-bosqich|(2)-bosqich|(3)-bosqich", "(3)-bosqich"),
  "KIE ≈ 6–7 bo'lishi qaysi bog'ning uzilishi tezlikni belgilashini ko'rsatadi?", "Mexanizmdagi qaysi bosqichda C–H (C–D) bog'i uziladi?", teg='mexanizm, kinetika')

# ───────── 3-masala ─────────
P('3-A1', [s("ΔH°", 1.5, -90, "kJ", 1), s("ΔS°", 1.5, -220, "J K^−1^", 1), s("ΔG°", 2, -24, "kJ", 3), s("K~p~", 2, 1.6e4, "", 5)],
  "Reaksiya funksiyalari = mahsulotlar − reagentlar (stexiometrik koeffitsientlar bilan). Oddiy modda (H~2~) ΔH~f~° = 0.",
  "ΔG° = ΔH° − TΔS° (ΔS° ni kJ ga aylantiring); K~p~ = exp(−ΔG°/RT).", teg='termodinamika, muvozanat',
  rub=[(1.5, "ΔH° (formula 1 + natija 0.5)"), (1.5, "ΔS° (formula 1 + natija 0.5)"), (2, "ΔG° (formula 1.5 + natija 0.5)"), (2, "K~p~ (formula 1.5 + natija 0.5)")])
P('3-A2', s("K~p~ (600 K)", 3, 1.8e-4, "", 5),
  "ΔH° haroratga bog'liq emas deb olingan: van't-Goff tenglamasining integral shaklidan foydalaning.", "ln(K~2~/K~1~) = (ΔH°/R)(1/T~1~ − 1/T~2~). ΔH° ni J mol^−1^ da qo'ying.", teg='termodinamika, muvozanat',
  rub=[(2, "van't-Goff tenglamasi qo'yilgan"), (1, "K~p~(600 K)")])
P('3-A3', s("Umumiy bosim", 8, 111, "bar", 2),
  "Boshlang'ich 1 mol CO va 2 mol H~2~; muvozanatdagi miqdorlarni y orqali yozing.", "Metanol mol ulushi 0.18 dan y ni toping, so'ng barcha mol ulushlari va parsial bosimlarni p~umum~ orqali yozib, K~p~ ifodasiga qo'ying (K~p~ — 3-A2 dagi qiymat).",
  teg='muvozanat, gazlar',
  rub=[(1, "Mollar jadvali"), (1, "y = 0.40"), (1.5, "Mol ulushlari"), (1.5, "Parsial bosimlar"), (1, "K~p~ ifodasi"), (1, "Qiymatlar qo'yilgan"), (1, "p~umum~")])
P('3-B', s("ΔG", 6, -477, "J", 0.5),
  "Ideal gazlarning aralashishida ΔH = 0 va ΔU = 0; ΔG ni entropiya o'zgarishidan toping.", "Har bir gaz o'zining hajmidan umumiy hajmgacha izotermik kengayadi: ΔS = nR ln(V~oxirgi~/V~boshlang'ich~). Bir xil P va T da V ~ n.",
  teg='termodinamika, gazlar',
  rub=[(0.5, "ΔU = ΔH = 0"), (0.5, "q~qayt~ ifodasi"), (0.5, "ΔS = nR ln(V~2~/V~1~)"), (1, "Ikkala gaz uchun yig'indi"), (1, "Qiymatlar qo'yilgan"), (1, "ΔS son qiymati"), (0.5, "ΔG = −TΔS"), (1, "ΔG natijasi")])

# ───────── 4-masala ─────────
P('4-A1', [s("M ning standart qaytarilish potensiali", 3, 0.340, "V", 0.3), t("Metall M", 1, "Cu|Ge|Tc|Pb|Ni", "Cu", oz=True)],
  "Element EYuK ni Nernst tenglamasi bilan E° ga bog'lang. Vodorod yarim elementining E° = 0.", "E = E° − (RT/nF) ln Q; n = 2, T = 303.15 K. Topilgan E°~element~ ni 1-jadvaldagi qiymatlar bilan solishtiring.",
  teg='elektrokimyo', rub=[(1, "Nernst tenglamasi qo'yilgan"), (0.5, "RT/nF ln Q hisoblangan"), (0.5, "E°~element~"), (1, "E°(M) 3 xona bilan"), (1, "Metall aniqlangan")])
P('4-A2', m("Tenglashtirilgan tenglama", 1, "H~2~(g) + Cu^2+^(aq) → 2H^+^(aq) + Cu(q)"),
  "Vodorod yarim elementi anod yoki katod? Qaysi zarracha oksidlanadi?", "Anodda H~2~ oksidlanadi, katodda M^2+^ qaytariladi; elektronlarni tenglang.", teg='elektrokimyo')
P('4-A3', [m("Titrlashdagi reaksiyalar", 2, "2Cu^2+^(aq) + 4I^−^(aq) → 2CuI(q) + I~2~(aq)\n\nI~2~(aq) + 2S~2~O~3~^2−^(aq) → 2I^−^(aq) + S~4~O~6~^2−^(aq)"),
           s("M^2+^ konsentratsiyasi", 3, 0.802, "mol dm^−3^", 0.5)],
  "Cu^2+^ yodidni yodgacha oksidlaydi, ajralgan yod tiosulfat bilan titrlanadi.", "Reaksiya tenglamalaridan n(Cu^2+^) bilan n(S~2~O~3~^2−^) ning mol nisbatini toping.",
  teg='analitik kimyo, stexiometriya', rub=[(1, "Cu^2+^ + I^−^ reaksiyasi"), (1, "Tiosulfat bilan titrlash reaksiyasi"), (1, "n(Cu^2+^) = n(S~2~O~3~^2−^)"), (1, "Konsentratsiya formulasi"), (1, "Natija 3 xona bilan")])
P('4-A4', [s("Bufer eritmaning pH i", 3, 3.50, "", 0.3), s("Sut kislotaning K~a~", 3, 1.58e-4, "", 3)],
  "Yarim element potensiali pH ga bog'liq: [H^+^] ni Nernst tenglamasidan toping.", "Element reaksiyasi 4-A2 dagidek; Q = [H^+^]^2^/(P~H2~·[Cu^2+^]). So'ng bufer uchun Henderson–Xasselbalx tenglamasidan foydalaning (konsentratsiyalar: mol/hajm).",
  teg='elektrokimyo, kislota-asos muvozanati', rub=[(1, "Nernst tenglamasi qo'yilgan"), (1, "ln([H^+^]^2^/…) dan [H^+^]"), (0.5, "[H^+^]"), (0.5, "pH"), (0.5, "Konsentratsiyalar"), (1, "Henderson–Xasselbalx"), (0.5, "pK~a~"), (1, "K~a~")])

# ───────── 5-masala ─────────
P('5-A1', s("PO~4~^3−^ massasi 1 g tuproqda", 1, 0.158, "mg", 1),
  "Konsentratsiya fosfor (P) bo'yicha berilgan: P ni fosfatga o'tkazing.", "M(PO~4~) / M(P) nisbatini qo'llang, so'ng 50.0 cm^3^ ekstraktdagi massani 5.00 g tuproqqa bo'ling.", teg='analitik kimyo, stexiometriya')
P('5-A2', s("SiO~4~^4−^ massasi 1 g tuproqda", 1, 0.175, "mg", 1),
  "Kremniy (Si) bo'yicha berilgan konsentratsiyani silikatga o'tkazing.", "M(SiO~4~)/M(Si) nisbati; ekstrakt hajmi 50.0 cm^3^, tuproq 5.00 g.", teg='analitik kimyo, stexiometriya')
P('5-B1', s("Fosfat konsentratsiyasi", 3, 1.14e-4, "mol dm^−3^", 1),
  "Nol yutilish qiyoslash eritmasi bo'yicha sozlangan: namuna yutilishi qiyoslash yutilishiga qo'shiladi.", "Qiyoslash eritmasining yutilishini Lambert–Ber qonunidan toping; o'lchangan T dan A ni hisoblab, ikkalasini qo'shing, so'ng C = A/(εb).",
  teg='analitik kimyo, spektroskopiya', rub=[(1, "T~1~ (yoki A~1~) qiyoslash eritmasi uchun"), (1, "Namunaning yutilishi / o'tkazishi"), (1, "Konsentratsiya")])
P('5-C1', [s("PO~4~^3−^ konsentratsiyasi", 0.5, 3.97e-5, "mol dm^−3^", 1), s("P konsentratsiyasi", 0.5, 1.23, "mg dm^−3^", 1)],
  "Vinoq kislota bilan ishlangan namunada silikat yutilishga hissa qo'shmaydi.", "Fosfatning chiziqli tenglamasi y = 6720x~1~ dan foydalaning; so'ng mol ni P massasiga aylantiring.", teg='analitik kimyo, spektroskopiya')
P('5-C2', [s("SiO~4~^4−^ konsentratsiyasi", 1, 2.80e-4, "mol dm^−3^", 1), s("Si konsentratsiyasi", 1, 7.87, "mg dm^−3^", 0.5)],
  "Vinoq kislotasiz namunaning yutilishi fosfat va silikat yutilishlari yig'indisi.", "Fosfat hissasini (5-C1) umumiy yutilishdan ayiring, qolganini silikat tenglamasi y = 868x~2~ ga qo'ying.", teg='analitik kimyo, spektroskopiya')
P('5-D', s("P ning umumiy massasi", 2, 0.031, "mg", 1),
  "Organik fazadagi konsentratsiyani yutilishdan toping, so'ng taqsimlanish koeffitsienti orqali suv fazadagi konsentratsiyani.", "Ikkala fazadagi moddaning mollarini (hajmlarini hisobga olib) qo'shing va fosfor massasiga aylantiring (har molekulada bitta P).",
  teg='analitik kimyo, eritmalar', rub=[(0.5, "c~o~ va n~o~"), (0.5, "c~w~"), (0.5, "Umumiy mol"), (0.5, "P massasi")])

# ───────── 6-masala ─────────
P('6-A1', t("Element X", 3, "Cr|Cu|V|Mn|Zn", "Cr", oz=True),
  "n va l qo'shimcha shartlaridan qaysi orbitallardan elektron ajralayotganini aniqlang (l < n).", "Birinchi elektron s-orbitaldan, ikkinchisi d-orbitaldan ketadi. Atom massasi Fe nikidan kichik bo'lgan elementni tanlang.",
  teg="elementlar kimyosi, tuzilish va bog'lanish", rub=[(3, "To'g'ri element (Cu uchun 1 ball)")])
P('6-A2', [t("To'liq o'rin almashinuvchi qattiq eritma", 0.5, "Ha (R ≤ 15)|Yo'q (R > 15)", "Ha (R ≤ 15)"), s("R~Fe~", 4, 0.124, "nm", 1), s("R~X~", 2.5, 0.127, "nm", 1), s("R", 1, 2.42, "", 6)],
  "Hajmiy markazlashgan kub yacheykada nechta atom bor? Atomlar kub bo'yicha qaysi chiziq bo'ylab tegib turadi?", "Fe: yacheyka ichidagi atomlar hajmi = (atomlar soni)·(4/3)πr^3^. X: a = (V)^1/3^, bcc da 4r = √3·a. R ni formuladan hisoblang.",
  teg='kristallar va qattiq jism', rub=[(0.5, "Ha/Yo'q hisoblangan R ga mos"), (1, "Fe uchun «2» ko'paytuvchisi"), (1, "nm ga o'tkazish"), (2, "r~Fe~"), (1, "a~X~"), (1.5, "r~X~"), (1, "R")])
P('6-B1', [m("Fe^2+^ ning KMnO~4~ bilan oksidlanishi", 3, "3Fe^2+^ + MnO~4~^−^ + 5OH^−^ + 2H~2~O → 3Fe(OH)~3~ + MnO~2~"),
           m("HCO~3~^−^ ning CO~3~^2−^ ga aylanishi", 1, "HCO~3~^−^ + OH^−^ → CO~3~^2−^ + H~2~O")],
  "Mn(+7) → Mn(+4), Fe(+2) → Fe(+3): berilgan va olingan elektronlarni tenglang.", "Ishqoriy muhitda zaryad va atomlarni OH^−^ va H~2~O bilan tenglang.", teg='elementlar kimyosi, stexiometriya')
P('6-B2', [t("Q", 1.5, "F|Cl|Br|I", "Cl", oz=True), m("A birikmaning Lyuis strukturasi", 1.3, "‹y2›"),
           t("A ning molekulyar geometriyasi", 0.7, "chiziqli|burchakli|siklik|tetraedrik|uchburchak tekis (trigonal-planar)|boshqa", "burchakli")],
  "Vodorod galogenidlari ichida qaynash harorati eng past bo'lgani qaysi? (H-bog' roli.)", "Tenglamani x + y + z ≤ 7 shartiga ko'ra tenglang; A — uch atomli juft bo'lmagan elektronli birikma.",
  teg="tuzilish va bog'lanish, elementlar kimyosi")
P('6-B3', [t("G", 2, "N|O|F|Cl", "O", oz=True), t("Z", 2, "Cl|Br|I|At", "I", oz=True), m("D birikmaning molekulyar tuzilishi", 1, "‹y3›")],
  "X — standart sharoitda gaz bo'lgan element, Z uning chap qo'shnisi (proton soni bittaga kam), Z~2~ uchuvchan qattiq. Ular qaysi guruhlarda?", "XG~3~ piramidal: X da yolg'iz juft bor. D: H, Z, G dan iborat; vodorod eng elektrmanfiy elementga bog'langan.",
  teg="elementlar kimyosi, tuzilish va bog'lanish", rub=[(2, "G"), (2, "Z"), (1, "D tuzilishi")])
P('6-C1', t("a va b", 2, "proton|neytron|beta|pozitron|alfa|gamma", "beta|gamma"),
  "Z 26 dan 27 ga ortadi, massa soni o'zgarmaydi: yadro ichida qaysi o'zgarish bo'ladi?", "Yadro zaryadining ortishi β^−^ zarra chiqarishga mos; qo'zg'algan yadro esa energiyani nurlanish bilan chiqaradi.", teg='yadro kimyosi')
P('6-C2', s("^59^Fe ning yarim yemirilish davri", 4, 44.5, "kun", 1),
  "Co:Fe = 15:1 bo'lsa, qolgan Fe ulushi qancha?", "Qolgan ulush 1/2^n^ ko'rinishida bo'lishi kerak: n butun son. 178 kunni n ga bo'ling.", teg='yadro kimyosi, kinetika',
  rub=[(2, "N~t~ = N~0~/16"), (1, "n = 4 yoki k orqali"), (1, "t~1/2~")])

# ───────── 7-masala ─────────
P('7-A1', [m("1-mahsulot (o,o-almashingan)", 1.5, "{{smi:CC(C)(C)c1cccc(CN(C)CCN(C)Cc2cccc(C(C)(C)C)c2O)c1O|1-mahsulot}}"),
           m("2-mahsulot (o,p-almashingan)", 1.5, "{{smi:CC(C)(C)c1cccc(CN(C)CCN(C)Cc2ccc(O)c(C(C)(C)C)c2)c1O|2-mahsulot}}"),
           m("3-mahsulot (p,p-almashingan)", 1.5, "{{smi:CC(C)(C)c1cc(CN(C)CCN(C)Cc2ccc(O)c(C(C)(C)C)c2)ccc1O|3-mahsulot}}")],
  "Bu Mannix tipidagi reaksiya: formaldegid va ikkilamchi amin iminiy ionini hosil qiladi, fenol halqasi uni elektrofil sifatida qabul qiladi.", "OH guruhi halqani orto va para holatlarda faollashtiradi; bitta orto-holat tert-butil bilan band. Diamin ikki uchidagi ikkala fenolning qaysi holatlari mumkin?",
  teg='organik sintez, mexanizm')
P('7-A2', m("X ning tuzilishi", 1.5, "{{smi:CC(C)(C)c1cc(C(C)(C)C)c(O)c(CN(C)CCN(C)Cc2cc(C(C)(C)C)cc(C(C)(C)C)c2O)c1|X}}"),
  "2,4-di-tert-butilfenolda OH ga nisbatan qaysi holatlar band va qaysi biri erkin?", "Erkin faol holat faqat bitta (orto). Diaminning ikkala azoti shu holatga CH~2~ orqali bog'lanadi.", teg='organik sintez')
P('7-A3', [m("X ning mol ulushi (jadval)", 2, "| X ning mol ulushi | Yutilish |\n|---|---|\n| 0.00 | 0.05 |\n| 0.17 | 0.25 |\n| 0.25 | 0.38 |\n| 0.42 | 0.59 |\n| 0.65 | 0.48 |\n| 0.75 | 0.38 |\n| 0.92 | 0.17 |\n| 1.00 | 0.02 |"),
           m("Grafik", 2, "‹y6›"), s("Ti : X mol nisbati (X ning soni 1 Ti ga)", 2, 1, "", 20)],
  "Mol ulush = n(X)/(n(X) + n(Ti)); mollarni V·c dan toping (c = 0.50 mol dm^−3^ barcha eritmalarda).", "Job usuli: ikkita to'g'ri chiziqning kesishgan joyi (yutilish maksimumiga yaqin) kompleks tarkibini beradi.",
  teg='analitik kimyo, koordinatsion kimyo', rub=[(2, "Jadval: har bir to'g'ri qiymat uchun 0.25"), (2, "Grafik: har bir nuqta uchun 0.25"), (2, "Ti:X nisbati (grafiksiz to'g'ri javobga 1 ball)")])
P('7-A4', m("Y ning uchta diastereomeri", 6, "‹y7›\n\nUchala diastereomer: trans(O^i^Pr, O^i^Pr); cis(O^i^Pr, O^i^Pr) trans(O,O); cis(O^i^Pr, O^i^Pr) cis(O,O)."),
  "Y da ikkita fenolyat O, ikkita amin N va ikkita O^i^Pr: olti koordinatsiya. IQ da O–H yo'qligi nimani bildiradi?", "Oktaedrda ikkita monodentat ligand (O^i^Pr) bir-biriga nisbatan trans yoki cis bo'ladi; cis holatda tetradentat ligandning O,O juftligi ham cis yoki trans bo'lishi mumkin.",
  teg='koordinatsion kimyo, stereokimyo', rub=[(2, "1-diastereomer"), (2, "2-diastereomer"), (2, "3-diastereomer")])
P('7-A5', m("Y ning yagona diastereomeri", 2, "‹y8›"),
  "Tert-butil guruhlari to'rtta turli singlet bersa, ligandning ikki yarmi ekvivalent emas.", "Qaysi diastereomerda molekulada simmetriya elementi yo'q (C~2~ o'qi ham)? Boshqalarida ikkita signal chiqardi.",
  teg='spektroskopiya, koordinatsion kimyo, stereokimyo')

# ───────── 8-masala ─────────
P('8-A1', m("Sirtdagi uchta kremniy muhiti", 6, "‹y9›"),
  "Sirtda har bir Si ga to'rtta O bog'langan: hajmdagi siloksan (Si–O–Si) bog'lari soni sirtda kamayadi.", "Uchta tur: Si atomida bitta, ikkita yoki uchta Si–O–Si bog'i bor, qolgan O lar OH guruhlari.",
  teg="yuza va nanokimyo, tuzilish va bog'lanish", rub=[(2, "1-tuzilish"), (2, "2-tuzilish"), (2, "3-tuzilish")])
P('8-A2', [m("d-orbitallar ajralish diagrammasi", 3.5, "‹y10›"),
           m("Ko'rinadigan yutilishga mos o'tish(lar)", 2, "Tetragonal cho'zilishda: d~xz~, d~yz~ → d~x²−y²~ va d~xy~ → d~x²−y²~.\n\nTetragonal siqilishda: d~xy~ → d~z²~ va d~xz~, d~yz~ → d~z²~.")],
  "Cu^2+^ — d^9^. Kompleks II da oktaedr qanday buziladi (Yan–Teller)?", "Oktaedrik e~g~ va t~2g~ yana ajraladi. d^9^ da bitta teshik bor: o'tish elektronning to'liq bo'lgan orbitaldan shu teshikka o'tishi.",
  teg='koordinatsion kimyo, spektroskopiya', rub=[(3.5, "Ajralish diagrammasi (d-orbital belgilari bilan)"), (2, "Mos elektron o'tishlar")])
P('8-A3', t("Cu^2+^ ga o'xshash o'tishli ionlar", 3, "Ti^3+^|V^3+^|Cr^2+^|Mn^3+^|Mn^2+^|Fe^2+^|Co^2+^|Ni^2+^", "Cr^2+^|Mn^3+^", oz=True),
  "Cu^2+^ da tetragonal buzilish elektron konfiguratsiyaning qanday xususiyatidan kelib chiqadi?", "Kuchsiz maydon: yuqori spin. Qaysi d^n^ konfiguratsiyalarda e~g~ yoki t~2g~ to'lmay, assimetrik to'ldirilgan bo'ladi (kuchli Yan–Teller)?",
  teg='koordinatsion kimyo', rub=[(1.5, "Cr^2+^"), (1.5, "Mn^3+^")])
P('8-A4', [m("Tuzilish va bog'lanish o'qlari", 1.5, "Chiziqli R–S–Hg(II)–S–R; bog'lanish o'qi z deb olinadi (rasmda ko'rsatilgan: ‹y11›)."), m("d-orbitallar ajralishi", 2.5, "Chiziqli maydonda (z o'qi bo'ylab): eng pastda d~x²−y²~, d~xy~; o'rtada d~xz~, d~yz~; eng yuqorida d~z²~ (hammasi elektronlar bilan to'la).")],
  "Hg^2+^ ning ikkita S ligandli simmetrik kompleksi qanday shaklga ega?", "Ligandlar z o'qi bo'ylab joylashsa, qaysi d-orbital ligandlarga eng yaqin (eng yuqori energiya)?",
  teg="koordinatsion kimyo, tuzilish va bog'lanish", rub=[(1, "Chiziqli tuzilish"), (0.5, "Bog'lanish o'qlari"), (2.5, "Ajralish diagrammasi")])
P('8-A5', [t("a) d–d o'tish [(Hg(silika–SH)~x~)]^2+^ da kuzatiladi", 0.5, "To'g'ri|Noto'g'ri", "Noto'g'ri"),
           t("b) [Cu(silika–NH~2~)~x~]^2+^ rangi boshqa mis(II) aminkomplekslariga o'xshash", 0.5, "To'g'ri|Noto'g'ri", "To'g'ri"),
           t("c) λ~max~ ([Cu(silika–NH~2~)~x~]^2+^) > λ~max~ ([Cu(silika–OH)~x~]^2+^)", 0.5, "To'g'ri|Noto'g'ri", "Noto'g'ri")],
  "a) Hg^2+^ ning d-konfiguratsiyasi qanday? Elektron o'tishi uchun bo'sh joy bormi?", "c) Ligand maydoni kuchi ortsa, ajralish energiyasi va yutilgan yorug'lik to'lqin uzunligi qanday o'zgaradi (E = hc/λ)?",
  teg='koordinatsion kimyo, spektroskopiya')

# ───────── 9-masala ─────────
P('9-A1', [m("A1", 2, "{{smi:CCC(NC)c1ccccc1|N-metil-1-fenilpropan-1-amin}}"), m("A2", 2, "{{smi:CC(Cc1ccccc1)NC|N-metil-1-fenilpropan-2-amin}}"), m("A3", 2, "{{smi:CNCC(C)c1ccccc1|N-metil-2-fenilpropan-1-amin}}")],
  "MM 149 va faqat C, H, N: toq massa — azot soni toq. Reduktiv aminlash keton/aldegid + CH~3~NH~2~ dan ikkilamchi amin beradi.", "Uchta aromatik proton turi — monoalmashingan benzol; sakkizta uglerod signali: 4 ta aromatik + 4 ta alifatik. C~10~H~15~N skeletiga NHCH~3~ va bitta stereomarkazni joylashtiring.",
  teg='organik sintez, spektroskopiya')
P('9-A2', [m("B", 1, "{{smi:C/C=C/c1ccccc1|B}}"), m("C", 1, "{{smi:c1ccccc1|C (benzol)}}"), m("D", 1, "{{smi:CCC(=O)Cl|D (propanoil xlorid)}}"), m("E", 1, "{{smi:CCC(O)c1ccccc1|E}}"), m("F", 1, "{{smi:CCC(=O)c1ccccc1|F}}"),
           m("A ning o'rin izomeri", 1, "{{smi:CCC(NC)c1ccccc1|A1}}")],
  "F → A: karbonil birikma metilamin bilan iminga aylanib, NaBH~3~CN bilan qaytariladi.", "F ning MM = 134: C~9~H~10~O. Fridel–Krafts atsillanishida benzol atsil xlorid bilan reaksiyaga kirishadi; B ning gidratlanishi spirt beradi, PCC uni ketonga oksidlaydi.",
  teg='organik sintez, mexanizm')
P('9-A3', m("G–N, X, Y va (R)-A tuzilishlari", 11, "‹y14›"),
  "Ikki sintez ham xiral diollardan chiqadi; stereokimyo SN2 inversiyalarining soniga bog'liq.", "Birinchi sintezda birlamchi OH himoyalanadi (pivalat), ikkilamchi OH mezilatga aylanadi va epoksid hosil bo'ladi; ikkinchisida azid orqali aziridin hosil bo'ladi.",
  teg='organik sintez, stereokimyo, mexanizm', rub=[(11, "G–N, X va Y — har biri 1 ball; (R)-A ham 1 ball (jami 11)")])

# ───────── 10-masala ─────────
P('10-A1', [m("A", 3, "{{smi:O=Cc1cc(OCc2ccccc2)c(OC)cc1C|A}}"), m("B", 2, "{{smi:OC(=O)c1cc(OCc2ccccc2)c(OC)cc1C|B}}"), m("C", 1.5, "{{smi:COC(=O)c1cc(OCc2ccccc2)c(OC)cc1C|C}}"),
            m("D", 3, "{{smi:COC(=O)c1cc(OC(C)=O)c(OC)cc1C|D}}"), m("E", 3, "{{smi:COC(=O)c1cc(OC(C)=O)c(OC)c(Br)c1C|E}}"),
            m("F", 3, "{{smi:COC(=O)c1cc(OC(C)=O)c(OC)c(Br)c1CBr|F}}"), m("G", 5, "{{smi:O=C1N(C)Cc2c1cc(O)c(OC)c2Br|G}}")],
  "Har bir bosqich reagentini va spektral ma'lumotni (IQ, YaMR, brutto formula) birgalikda tahlil qiling.", "A: fenol O-benzillanadi, so'ng POCl~3~/DMF (Vilsmeyer) bilan CHO kiritiladi. B → C: IQ 1750–1735 cm^−1^ murakkab efirni ko'rsatadi. F → G: aminning SN2 ta'siri, so'ng laktam hosil bo'lishi.",
  teg='organik sintez, spektroskopiya', rub=[(3, "A"), (2, "B"), (1.5, "C"), (3, "D"), (3, "E"), (3, "F"), (5, "G")])
P('10-B1', [m("A", 2, "(E)-alken — Vittig reaksiyasi mahsuloti: {{smi:COc1cc(/C=C/C2CCC=CO2)cc2OCOc12|A}}"), m("B", 2, "Olti a'zoli lakton (δ-lakton), enol efir gidrolizlanib, hosil bo'lgan laktol PCC bilan oksidlangan: {{smi:COc1cc(/C=C/C2CCCC(=O)O2)cc2OCOc12|B}}")],
  "Benzil bromid PPh~3~ bilan fosfoniy tuzi, n-BuLi bilan iliddan, aldegid bilan Vittig reaksiyasi.", "A dagi enol efir H~2~O/H^+^ da gidrolizlanib yarim atsetalga (laktol) o'tadi; PCC uni oksidlaydi.",
  teg='organik sintez, mexanizm')
P('10-B2', [m("E (yodlakton)", 3, "‹y17›\n\nRasmning yuqori o'ng qismidagi tuzilish — E (bisiklik yodlakton)."), m("F", 2, "Rasmning pastki o'ng qismidagi tuzilish — F (bisiklik lakton, qo'sh bog'li); E2 da anti-joylashgan deyteriy asos bilan ajraladi."),
            t("Y", 0.5, "proton (^1^H)|deyteriy (^2^H)", "proton (^1^H)")],
  "KI~3~ va NaHCO~3~ — yodlaktonlanish: karboksilat qo'sh bog'ga yod ioni orqali anti-holda hujum qiladi.", "E2 eliminatsiyasi uchun H (yoki D) va chiquvchi guruh (I) anti-periplanar bo'lishi kerak. Qaysi vodorod izotopi anti-holatda?",
  teg='organik sintez, stereokimyo, mexanizm')

# ───────── 11-masala ─────────
P('11-A1', m("3 birikmaning stereoizomerlari", 10, "‹y18›\n\nIkki stereoizomer mavjud: A va B (CH~2~OH guruhi siklopropanda ekzo yoki endo). C va D — shu tuzilishlarning boshqa shaklda chizilgani."),
  "Siklopropan halqasi cis-kondensatsiyalangan; CH~2~OH siklopropan tekisligida qaysi tomonga yo'nalishi mumkin?", "Ikkita yo'nalish ikkita diastereomerni beradi; boshqa chizma uslubi bir xil molekula bo'lishi mumkin — takrorlamang.",
  teg='stereokimyo', rub=[(5, "1-stereoizomer"), (5, "2-stereoizomer")])
P('11-A2', [s("4 ning stereoizomerlar soni", 1, 2, ""), t("Axiral xromatografiya bilan ajratish", 1, "Ha|Yo'q", "Yo'q")],
  "Cis-sikloktendan trans-siklooktenga o'tganda yangi qanday xiral element paydo bo'ladi?", "Hosil bo'lgan ikki shakl bir-biriga nisbatan qanday munosabatda — diastereomerlarmi yoki enantiomerlarmi? Enantiomerlar axiral muhitda bir xil harakatlanadi.",
  teg='stereokimyo')
