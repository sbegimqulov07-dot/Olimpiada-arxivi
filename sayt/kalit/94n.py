MANBA = "Yechimlar — 26-IChO (Oslo, 1994) rasmiy yechimlarining o'zbekcha tarjimasi (A. Sirota tahririda, IChO to'plami)."
BALL_RASMIY = False   # manbada faqat masala ballari bor, punktlar bo'yicha taqsimot yo'q

# 1-masala
P('1.a', s("pH", 1, 3.24, "", 0.5),
  "Sut kislota kuchsiz, lekin bu konsentratsiyada dissotsilanish darajasi kichik emas.", "K ifodasida x ni c~0~ oldida tashlab yubormang: kvadrat tenglama yeching.",
  ("Muvozanat ifodasi qanday yoziladi?", ["x^2^/(c~0~ − x) = K", "x^2^/c~0~ = K", "x/(c~0~ − x) = K"]), "kislota-asos muvozanati")
P('1.b', s("Muvozanat konstantasi", 1, 311, "", 1),
  "Umumiy reaksiyani ikkita ma'lum muvozanatning yig'indisi sifatida yozing.", "Reaksiyalar qo'shilganda konstantalar ko'paytiriladi; teskari reaksiyada konstanta teskarilanadi.",
  ("Qaysi ifoda to'g'ri?", ["K = K~HL~/K~a1~", "K = K~HL~·K~a1~", "K = K~a1~/K~HL~"]), "kislota-asos muvozanati, muvozanat")
P('1.c', [s("HL qo'shilishidan oldingi pH", 1, 8.34, "", 0.5), s("HL qo'shilgandan keyingi pH", 1, 7.20, "", 0.5)],
  "Birinchi holatda eritmada amfolit, ikkinchisida bufer bor.", "Neytrallanishdan keyin HCO~3~^−^ va H~2~CO~3~ miqdorlarini toping.",
  ("Amfolit eritmasining pH qiymati qanday baholanadi?", ["(pK~a1~ + pK~a2~)/2", "pK~a1~", "14 − pK~a2~"]), "kislota-asos muvozanati")
P('1.d', s("Qo'shilgan sut kislota miqdori", 1, 2.4e-3, "mol", 2),
  "Karbonat zarrachalarining umumiy miqdori o'zgarmaydi.", "Ikkala pH da [HCO~3~^−^]/[H~2~CO~3~] nisbatini K~a1~ dan toping.",
  ("Qo'shilgan HL miqdori nimaga teng?", ["H~2~CO~3~ miqdorining ortishiga", "HCO~3~^−^ ning oxirgi miqdoriga", "H~3~O^+^ miqdorining ortishiga"]), "kislota-asos muvozanati, stexiometriya")
P('1.e', [s("CaCO~3~ eruvchanligi", 1, 1.3e-4, "mol dm^−3^", 3),
          m("K~sp~ ≈ 5×10^−9^ ekanini ko'rsatish", 1, "K~sp~ = [Ca^2+^][CO~3~^2−^] = 1.3×10^−4^ × 3.8×10^−5^ = 4.9×10^−9^ ≈ 5×10^−9^")],
  "Erigan karbonat ionlarining bir qismi gidrolizlanadi.", "pH dan [OH^−^] ni, undan [HCO~3~^−^] va [CO~3~^2−^] ni toping.",
  ("[Ca^2+^] nimaga teng?", ["[CO~3~^2−^] + [HCO~3~^−^]", "faqat [CO~3~^2−^]", "[OH^−^]"]), "eritmalar, kislota-asos muvozanati")
P('1.f', s("Erkin Ca^2+^ ning maksimal konsentratsiyasi", 1, 1.9e-4, "mol dm^−3^", 2),
  "Cho'kma tushmaydigan chegara eruvchanlik ko'paytmasi bilan belgilanadi.", "Avval K~a2~ dan shu pH dagi [CO~3~^2−^] ni toping.",
  ("Chegara sharti qaysi?", ["[Ca^2+^][CO~3~^2−^] = K~sp~", "[Ca^2+^] = [CO~3~^2−^]", "[Ca^2+^][HCO~3~^−^] = K~sp~"]), "eritmalar, muvozanat")

# 2-masala
P('2.a', s("Azotning massa ulushi", 1, 16.84, "%", 0.5),
  "Ammiak yutgan HCl miqdori qo'shilgan va ortib qolgan kislota farqiga teng.", "n(N) = n(HCl) − n(NaOH).",
  ("n(NH~3~) qanday topiladi?", ["n(HCl) − n(NaOH)", "n(HCl) + n(NaOH)", "n(NaOH)"]), "analitik kimyo, stexiometriya")
P('2.b', [s("pH (0 mL)", 1, 1.39, "", 1), s("pH (9.65 mL)", 1, 1.77, "", 1), s("pH (19.30 mL)", 1, 5.30, "", 1), s("pH (28.95 mL)", 1, 8.94, "", 0.7)],
  "Har nuqtada eritmada nima qolganini aniqlang: kuchli kislota, ammoniy tuzi yoki bufer.", "Ekvivalentlik nuqtasigacha ortiqcha HCl, nuqtada NH~4~^+^, undan keyin NH~3~/NH~4~^+^ buferi.",
  ("19.30 mL da pH nima bilan belgilanadi?", ["NH~4~^+^ ning kislotaligi bilan", "NaCl bilan, pH = 7", "Ortiqcha NaOH bilan"]), "analitik kimyo, kislota-asos muvozanati")
P('2.c', m("Titrlash egri chizig'i", 1, "‹y1›"),
  "Oldingi punktdagi to'rt nuqtani grafikka qo'ying.", "Ekvivalentlik nuqtasi atrofida pH keskin o'zgaradi.",
  ("Gorizontal o'qda nima qo'yiladi?", ["Qo'shilgan NaOH (yoki titrlanish darajasi)", "HCl konsentratsiyasi", "Namuna massasi"]), "analitik kimyo")
P('2.d', m("Indikatorning rang o'zgarish oralig'i", 1, "pH 5.3 ± 1"),
  "Indikator ekvivalentlik nuqtasida rang o'zgartirishi kerak.", "Oraliq odatda markazdan taxminan bir pH birligiga kengayadi.",
  ("Oraliq qaysi qiymat atrofida tanlanadi?", ["Ekvivalentlik nuqtasining pH qiymati", "pH 7", "NH~4~^+^ ning pK~a~ qiymati"]), "analitik kimyo")
P('2.e', [s("M~r~ (bitta azotli guruh)", 1, 73.01, "", 0.5), s("M~r~ (ikkita azotli guruh)", 1, 146.02, "", 0.5)],
  "Avval azotning massa ulushini yoki miqdorini toping.", "Bir mol kislotaga to'g'ri keladigan azot atomlari soni molyar massani belgilaydi.",
  ("Ikkita N bo'lsa, n(kislota) qanday?", ["n(N)/2", "2·n(N)", "n(N)"]), "analitik kimyo, stexiometriya")

# 3-masala
P('3.a', m("Lyuis tuzilishlari", 1, "‹y2›\n\nChap ustun — Lyuis tuzilishlari."),
  "Har molekulaning valent elektronlarini sanang.", "Oltingugurt markazda; SF~4~ va SBrF~5~ da oktetdan ortiq elektron bo'ladi.",
  ("SF~4~ da S atrofida nechta elektron jufti bor?", ["5", "4", "6"]), "tuzilish va bog'lanish")
P('3.b', m("Molekulalar geometriyasi", 1, "‹y2›\n\nO'ng ustun: SCl~2~ — burchakli; SO~3~ — tekis uchburchak; SO~2~ClF — tetraedrik; SF~4~ — bir uchi bo'sh trigonal bipiramida; SBrF~5~ — oktaedrik."),
  "VSEPR: bog'lar va bo'linmagan juftlarni birga sanang.", "Bo'linmagan juft ham fazoda joy egallaydi, lekin shakl nomida ko'rsatilmaydi.",
  ("SCl~2~ da S atomida nechta bo'linmagan juft bor?", ["2", "1", "0"]), "tuzilish va bog'lanish")
P('3.c', [m("Tekshirilayotgan ionlar (i-sinov)", 1, "Cl^−^, Br^−^, I^−^"), m("Tekshirilayotgan ion (ii-sinov)", 1, "SO~4~^2−^"), m("Tekshirilayotgan ion (iii-sinov)", 1, "F^−^"),
          m("Reaksiya tenglamalari (iv-sinov)", 1, "2 MnO~4~^−^ + 5 HSO~3~^−^ + H^+^ → 5 SO~4~^2−^ + 2 Mn^2+^ + 3 H~2~O\n\nBa^2+^ + SO~4~^2−^ → BaSO~4~(s)"),
          m("Reaksiya tenglamasi (v-sinov)", 1, "2 Cu^2+^ + 4 I^−^ → 2 CuI(s) + I~2~")],
  "Har reaktiv qaysi anion bilan cho'kma yoki rangli mahsulot berishini eslang.", "Gidrolizda oltingugurtning oksidlanish darajasi saqlanadi; u qaytaruvchi bo'lishi ham mumkin.",
  ("Ca^2+^ qaysi galogenid bilan kam eriydigan tuz beradi?", ["F^−^", "Cl^−^", "I^−^"]), "analitik kimyo, elementlar kimyosi")
P('3.d', m("Ehtimoliy birikmalar", 1, "SOClBr va SOBr~2~"),
  "Har bir sinov qaysi elementni istisno qilishini aniqlang.", "Permanganatning rangsizlanishi oltingugurtning oksidlanish darajasi haqida ma'lumot beradi.",
  ("Sarg'ish cho'kma nimani ko'rsatadi?", ["Bromid borligini", "Ftorid borligini", "Sulfat borligini"]), "analitik kimyo, elementlar kimyosi")
P('3.e', m("Birikma formulasi", 1, "SOClBr"),
  "Har bir nomzod uchun kutilgan cho'kma massasini hisoblang.", "Eritmaning faqat o'ndan bir qismi olinganini unutmang.",
  ("25.00 cm^3^ da necha gramm modda bor?", ["0.7190 g", "7.190 g", "0.07190 g"]), "stexiometriya, analitik kimyo")
P('3.f', m("Suv bilan reaksiya tenglamasi", 1, "SOClBr + 2 H~2~O → HSO~3~^−^ + Cl^−^ + Br^−^ + 3 H^+^\n\nAgar SOClF olingan bo'lsa: SOClF + 2 H~2~O → HSO~3~^−^ + Cl^−^ + HF + 2 H^+^"),
  "Gidrolizda oksidlanish-qaytarilish bo'lmaydi.", "S(IV) suvda qaysi zarrachani beradi? Galogenlar anion holida ajraladi.",
  ("Oltingugurt qaysi mahsulotga o'tadi?", ["S(IV) zarrachasiga", "Sulfatga", "Elementar oltingugurtga"]), "elementlar kimyosi")

# 4-masala
P('4.a', t("Eng ehtimolli sharoit", 1, ["[ 1 ] p~O2~ = 1 atm, t = 650 °C", "[ 2 ] p~O2~ < 1 atm, t < 650 °C", "[ 3 ] p~O2~ > 1 atm, t < 650 °C", "[ 4 ] p~O2~ < 1 atm, t > 650 °C", "[ 5 ] p~O2~ > 1 atm, t > 650 °C"], "[ 4 ] p~O2~ < 1 atm, t > 650 °C"),
  "Tabiatda PtO~2~ uchramaydi: minerallar hosil bo'lganda u beqaror bo'lgan.", "Le Shatelye prinsipi: bosim va harorat oksidning parchalanishiga qanday ta'sir qiladi?",
  ("PtO~2~ ning parchalanishi qanday jarayon (issiqlik bo'yicha)?", ["Endotermik", "Ekzotermik", "Issiqlik effektisiz"]), "termodinamika, muvozanat")
P('4.b', [s("ΔG", 1, 0, "kJ"), s("K~p~", 1, 1)],
  "Berilgan sharoitda uchala modda bir vaqtda mavjud.", "Muvozanatda ΔG qanday bo'ladi? Gaz bosimi standart qiymatda.",
  ("Muvozanatda qaysi shart bajariladi?", ["ΔG = 0", "ΔH = 0", "ΔS = 0"]), "termodinamika, muvozanat")
P('4.c', [m("PtO~2~·nH~2~O ni cho'ktirish tenglamalari", 1, "CO~3~^2−^(aq) + H~2~O(l) ⇌ HCO~3~^−^(aq) + OH^−^(aq)\n\nPtCl~6~^2−^(aq) + 4 OH^−^(aq) + 2 H~2~O(l) → Pt(OH)~4~·2H~2~O(s) + 6 Cl^−^(aq)"),
          m("Termik ishlov tenglamasi", 1, "PtO~2~·4H~2~O(s) → PtO~2~(s) + 4 H~2~O(g)")],
  "Soda eritmasi asosli muhit beradi.", "Avval karbonatning gidrolizi, keyin ligand almashinishi, oxirida suvsizlanish.",
  ("Na~2~CO~3~ ning vazifasi nima?", ["OH^−^ manbai", "Qaytaruvchi", "Katalizator"]), "koordinatsion kimyo, elementlar kimyosi")
P('4.d', [m("Xlorid kislotada erish", 1, "PtO~2~·4H~2~O(s) + 4 H^+^(aq) + 6 Cl^−^(aq) → PtCl~6~^2−^(aq) + 6 H~2~O"),
          m("Natriy gidroksidda erish", 1, "PtO~2~·4H~2~O(s) + 2 OH^−^(aq) → Pt(OH)~6~^2−^(aq) + 2 H~2~O")],
  "Gidratlangan oksid amfoter.", "Ikkala holatda ham platina(IV) olti koordinatsiyali kompleks anion hosil qiladi.",
  ("Ishqorda qaysi zarracha hosil bo'ladi?", ["Geksagidroksoplatinat(IV)", "Platina(II) gidroksid", "Metall platina"]), "koordinatsion kimyo")
P('4.e', [m("Zar suvining hosil bo'lishi", 1, "3 HCl + HNO~3~ → NOCl + 2 Cl + 2 H~2~O"),
          m("Platina bilan reaksiya", 1, "Pt(s) + 4 Cl + 2 HCl → PtCl~6~^2−^ + 2 H^+^")],
  "Matnda zar suvida qaysi zarrachalar hosil bo'lishi aytilgan.", "Faol erituvchi — atomar xlor; yetishmagan xlorid ionlarini HCl beradi.",
  ("Pt ning oksidlanish darajasi oxirida qanday?", ["+4", "+2", "+6"]), "elementlar kimyosi, koordinatsion kimyo")
P('4.f', m("Parchalanish tenglamasi", 1, "(NH~4~)~2~PtCl~6~(s) → Pt(s) + 2 NH~3~(g) + 2 HCl(g) + 2 Cl~2~(g)\n\nAmalda qabul qilinadigan tenglama ham to'g'ri: 3 (NH~4~)~2~PtCl~6~ → 3 Pt + 2 N~2~ + 2 NH~4~Cl + 16 HCl"),
  "Mahsulotlar: platina va faqat gazsimon moddalar.", "Platina qaytariladi; atomlar va elektronlar balansini tekshiring.",
  ("Qattiq qoldiq nima?", ["Metall platina", "PtCl~2~", "PtO~2~"]), "koordinatsion kimyo")
P('4.g', t("Pt(NH~3~)~2~Cl~2~ geometriyasi", 1, ["[ 1 ] chiziqli", "[ 2 ] tekis", "[ 3 ] tetraedrik", "[ 4 ] oktaedrik"], "[ 2 ] tekis"),
  "Sis va trans izomerlar qaysi shaklda bo'lishi mumkin?", "Markaziy atom atrofida to'rtta ligand bor.",
  ("Tetraedrik MA~2~B~2~ da nechta geometrik izomer bor?", ["1", "2", "3"]), "koordinatsion kimyo, stereokimyo")
P('4.h', t("Termodinamik barqarorroq shakl", 1, ["[ 1 ] sis", "[ 2 ] trans"], "[ 1 ] sis"),
  "Barqarorlik qaysi termodinamik kattalik bilan baholanadi?", "Ikkala izomerning ΔG°~f~ qiymatlarini solishtiring.",
  ("Qaysi kattalik hal qiladi?", ["ΔG°~f~", "Faqat ΔH°~f~", "Molyar massa"]), "termodinamika, koordinatsion kimyo")
P('4.i', [t("Reaksiya 25 °C da o'z-o'zidan boradimi?", 1, ["ha", "yo'q"], "ha"),
          t("Reaksiya endo- yoki ekzotermikmi?", 1, ["endotermik", "ekzotermik"], "ekzotermik", oz=True),
          s("ΔS°", 1, -0.0869, "kJ K^−1^", 1),
          t("Sistema entropiyasi", 1, ["ortadi", "kamayadi"], "kamayadi")],
  "Hosil bo'lish qiymatlaridan reaksiyaning ΔH° va ΔG° ini toping.", "ΔS° ni ΔG° = ΔH° − TΔS° dan hisoblang; tenglamani 1 mol CO uchun yozing.",
  ("ΔS° qaysi ifodadan topiladi?", ["(ΔH° − ΔG°)/T", "(ΔG° − ΔH°)/T", "ΔH°/T"]), "termodinamika")
P('4.j', m("K~p~ ning haroratga bog'liqligi", 1, r"$\ln K_\mathrm{p} = \dfrac{34037}{T} - 10.45$"),
  "ΔG° ni ikki xil yo'l bilan ifodalang.", "−RT ln K = ΔH° − TΔS°.",
  ("Qaysi ifoda to'g'ri?", ["ln K = −ΔH°/(RT) + ΔS°/R", "ln K = ΔH°/(RT) − ΔS°/R", "ln K = −ΔG°·RT"]), "termodinamika, muvozanat")
P('4.k', t("To'g'ri energetik diagramma", 1, ["[ 1 ]", "[ 2 ]", "[ 3 ]", "[ 4 ]"], "[ 2 ]"),
  "Bosqichlar ketma-ketligi: adsorbsiya, aktivlanish, reaksiya va desorbsiya.", "Boshlang'ich va oxirgi sathlar farqi reaksiyaning umumiy entalpiyasiga teng bo'lishi kerak.",
  ("Birinchi bosqich energetik diagrammada qanday ko'rinadi?", ["Pasayish", "Ko'tarilish", "O'zgarishsiz"]), "kataliz, termodinamika")

# 5-masala
P('5.a', t("To'g'ri sistematik nom", 1, ["1: 3-Izopropilgeksan", "2: 2-Metil-3-propilpentan", "3: Etil izopropil propil metan", "4: 3-Geksilpropan", "5: 3-Etil-2-metilgeksan"], "5: 3-Etil-2-metilgeksan"),
  "Eng uzun uglerod zanjirini toping.", "Uzunligi teng zanjirlar bo'lsa, o'rinbosari ko'pi tanlanadi.",
  ("Asosiy zanjirda nechta uglerod bor?", ["6", "5", "7"]), "tuzilish va bog'lanish")
P('5.b', t("C~5~H~10~ izomerlari soni", 1, ["1: 4 ta izomer", "2: 5 ta izomer", "3: 6 ta izomer", "4: 7 ta izomer", "5: 8 ta izomer"], "4: 7 ta izomer"),
  "Faqat to'yingan uglerod — demak halqali tuzilishlar.", "Uch, to'rt va besh a'zoli halqalarni sanang; sis, trans va enantiomerlarni unutmang.",
  ("trans-1,2-Dimetilsiklopropan nechta stereoizomer?", ["2 ta enantiomer", "1 ta", "4 ta"]), "stereokimyo")
P('5.c', t("Dipol momenti noldan farqli birikma", 1, ["1", "2", "3", "4", "5"], "1"),
  "Simmetriya elementlari bog' dipollarini yo'qotishi mumkin.", "Har bir molekulada inversiya markazi yoki yuqori tartibli simmetriya borligini tekshiring.",
  ("Inversiya markazi bor molekulaning dipol momenti qanday?", ["Nol", "Maksimal", "Har doim 1 D"]), "tuzilish va bog'lanish, stereokimyo")
P('5.d', t("Struktura izomerlari juftligi", 1, ["1", "2", "3", "4", "5"], "3"),
  "Struktura izomerlarida molekulyar formula bir xil, atomlar bog'lanishi boshqa.", "Avval formulalarni solishtiring, keyin bir xil modda yoki stereoizomer emasligini tekshiring.",
  ("Sis va trans shakllar qanday izomer?", ["Stereoizomer", "Struktura izomeri", "Tautomer"]), "stereokimyo")
P('5.e', t("Kationlar barqarorligi tartibi", 1, ["1: a>b>c", "2: b>c>a", "3: c>a>b", "4: a>c>b", "5: b>a>c"], "1: a>b>c"),
  "Har bir kationda musbat zaryad qaysi turdagi uglerodda?", "Rezonans, ikkilamchi va birlamchi karbokationlarni solishtiring.",
  ("Qaysi omil eng kuchli barqarorlashtiradi?", ["Benzol halqasi bilan rezonans", "Izolyatsiyalangan qo'sh bog'", "Birlamchi uglerod"]), "mexanizm, tuzilish va bog'lanish")
P('5.f', t("Stereokimyoviy tavsif", 1, ["1: 1R,3R,4R", "2: 1R,3R,4S", "3: 1R3S,4R", "4: 1S,3S,4R", "5: 1S,3S,4S"], "5: 1S,3S,4S"),
  "Har bir xiral markazda o'rinbosarlarni alohida tartiblang.", "Eng kichik o'rinbosar H; kreslo shaklida u qayoqqa qaraganini aniqlang.",
  ("C1 da eng katta o'rinbosar qaysi?", ["Br", "Halqa CH~2~", "H"]), "stereokimyo")
P('5.g', t("Formal zaryadsiz molekula", 1, ["1: (CH~3~)~3~N-B(CH~3~)~3~", "2: (CH~3~)~2~N-O-CH~3~", "3: CH~2~=N=N", "4: (CH~3~)~3~N-O", "5: F~3~B-O(CH~3~)~2~"], "2: (CH~3~)~2~N-O-CH~3~"),
  "Har bir atomning bog'lari sonini odatiy valentligi bilan solishtiring.", "To'rt bog'li azot yoki uch bog'li kislorod formal zaryad beradi.",
  ("To'rt bog'li azotning formal zaryadi?", ["+1", "0", "−1"]), "tuzilish va bog'lanish")
P('5.h', m("Benzaldegid spektri (o'zingiz baholang)", 1, "Manbada spektrlar ham, javob ham berilmagan."),
  "Benzaldegidning xarakterli funksional guruhlarini eslang.", "C=O, aldegid C–H va aromatik halqa yutilish sohalarini o'ylang.",
  ("Aldegid C=O yutilishi qaysi sohada?", ["Taxminan 1700 cm^−1^", "Taxminan 3400 cm^−1^", "Taxminan 1000 cm^−1^"]), "spektroskopiya")

# 6-masala
P('6.a', m("A–F tuzilishlari va reaksiya sxemasi", 1, "‹y3›\n\nA — 4-(4-metilfenil)pent-3-en-2-ol; B — 4-metilatsetofenon; C — 2-gidroksipropanal; D — 1-(4-metil-3-nitrofenil)etanon; E — 1-(4-metil-2-nitrofenil)etanon; F — laktid (3,6-dimetil-1,4-dioksan-2,5-dion)."),
  "IQ yutilishlari va sinov reaksiyalaridan A dagi funksional guruhlarni aniqlang.", "Ozonoliz mahsulotlaridan boshlang: C ham aldegid, ham F ni beradigan gidroksikislotaning manbai.",
  ("Musbat yodoform reaksiyasi (keton emas) nimani ko'rsatadi?", ["CH~3~CH(OH)− bo'lagi", "Fenol guruhi", "Uchlamchi spirt"]), "organik sintez, spektroskopiya")
P('6.b', m("(R)-C va uning Fischer proyeksiyasi", 1, "‹y4›\n\nD-konfiguratsiya."),
  "O'rinbosarlarni ustuvorlik bo'yicha tartiblang.", "Fischer proyeksiyasida eng oksidlangan uglerod yuqorida turadi.",
  ("D yoki L nimaga qarab belgilanadi?", ["Fischer proyeksiyasida OH ning tomoniga", "Burish yo'nalishiga", "R yoki S harfiga bevosita"]), "stereokimyo")

# 7-masala
P('7.a', s("w", 1, -7.47, "kJ", 0.5),
  "Izotermik qaytar jarayonda bosim hajmga bog'liq.", "P = nRT/V ni integralga qo'ying.",
  ("Integral natijasi qanday?", ["−nRT ln(V~2~/V~1~)", "−P(V~2~ − V~1~)", "−nR(T~2~ − T~1~)"]), "termodinamika, gazlar")
P('7.b', s("q", 1, 7.47, "kJ", 0.5),
  "Ideal gazning ichki energiyasi faqat haroratga bog'liq.", "Termodinamikaning birinchi qonunini yozing.",
  ("Izotermik jarayonda ΔU?", ["0", "q", "w"]), "termodinamika")
P('7.c', t("Sabab", 1, ["1: Gazning hajmi o'zgarmas", "2: Kengayish har doim qaytmas", "3: Gazga issiqlik berilmaydi"], "3: Gazga issiqlik berilmaydi"),
  "Adiabatik so'zining ta'rifini eslang.", "Ish bajarish uchun energiya qayerdan olinishini o'ylang.",
  ("Adiabatik kengayishda harorat qanday o'zgaradi?", ["Pasayadi", "O'zgarmaydi", "Ortadi"]), "termodinamika")
P('7.d', [t("1-2 bosqich", 1, ["adiabatik", "izotermik"], "izotermik"), t("2-3 bosqich", 1, ["adiabatik", "izotermik"], "adiabatik"),
          t("3-4 bosqich", 1, ["adiabatik", "izotermik"], "izotermik"), t("4-1 bosqich", 1, ["adiabatik", "izotermik"], "adiabatik")],
  "Rasmda T~H~ va T~C~ bilan belgilangan egri chiziqlarga qarang.", "Harorati o'zgarmaydigan bosqich bitta harorat chizig'i bo'ylab boradi.",
  ("Qaysi bosqichda harorat o'zgaradi?", ["Adiabatik", "Izotermik", "Hech qaysi"]), "termodinamika, gazlar")

# 8-masala
P('8.a', [s("α-yemirilishlar soni", 1, 8), s("β^−^-yemirilishlar soni", 1, 6),
          t("Qatorda hosil bo'ladigan nuklid", 1, ["^235^U", "^234^U", "^228^Ac", "^224^Ra", "^224^Rn", "^220^Rn", "^215^Po", "^212^Po", "^212^Pb", "^211^Pb"], "^234^U")],
  "Massa soni faqat α-yemirilishda o'zgaradi.", "Qatordagi barcha nuklidlarning massa soni 238 dan 4 ga karrali songa farq qiladi.",
  ("Birinchi qadam qaysi?", ["Massa soni farqidan α sonini topish", "Zaryad farqidan α sonini topish", "Yarim yemirilish davrini topish"]), "yadro kimyosi")
P('8.b', m("X bo'lak", 1, "^97^Zr"),
  "Yadro reaksiyasida massa soni va zaryad saqlanadi.", "Chap va o'ng tomonda nuklonlar va protonlar sonini tenglang.",
  ("Neytronning zaryad soni?", ["0", "1", "−1"]), "yadro kimyosi")
P('8.c', [m("Yemirilish tezliklari nisbati (i)", 1, "D(^238^U)/D(^235^U) = **21.4** (teskari nisbat 0.047 ham to'g'ri)."),
          s("^238^U ning yemirilish tezligi (ii)", 1, 6.1e6, "Bq", 1.5)],
  "Yemirilish tezligi D = λN.", "λ = ln 2 / T~1/2~; T ni sekundga o'tkazishni unutmang.",
  ("Tezliklar nisbati nimaga proporsional?", ["N/T~1/2~", "N·T~1/2~", "T~1/2~/N"]), "yadro kimyosi, kinetika")
P('8.d', [s("t = 6.0 kundagi umumiy tezlik", 1, 2.1e8, "Bq", 3), s("t = 6000 yildagi umumiy tezlik", 1, 2.9, "Bq", 3)],
  "Ikki yarim yemirilish davri bir-biridan juda katta farq qiladi.", "Qisqa vaqtda ^97^Ru, juda uzoq vaqtdan keyin esa ^97^Tc hissasi hal qiluvchi.",
  ("6000 yildan keyin ^97^Ru haqida nima deyish mumkin?", ["Deyarli butunlay yemirilgan", "Yarmi qolgan", "Deyarli o'zgarmagan"]), "yadro kimyosi, kinetika")
