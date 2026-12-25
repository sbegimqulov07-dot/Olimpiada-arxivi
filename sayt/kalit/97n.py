MANBA = "Yechimlar va baholash mezoni — 29-IChO (Monreal, 1997) rasmiy yechimlarining o'zbekcha tarjimasi."

# 1-masala
P('1.1', [m("A", 2, "D-glyukoza (chapdan birinchi Fischer formulasi)\n\n‹m30›"),
          m("B", 2, "D-fruktoza (chapdan ikkinchi formula)"),
          m("C", 2, "D-galaktoza (chapdan uchinchi formula)"),
          m("D", 2, "D-galaktar kislota — optik nofaol (mezo) aldar kislota (to'rtinchi formula)")],
  "Bir xil ozazon qaysi uglerod atomlaridagi konfiguratsiya bir xilligini bildiradi?", "HIO~4~ mahsulotlaridan aldoza va ketozani ajrating, D ning optik nofaolligidan C ni toping.",
  ("Birinchi qadam qaysi?", ["Ozazon ma'lumotidan A va B ning 1 birikma bilan qanday bog'liqligini aniqlash", "X ning molyar massasini hisoblash", "Metillash mahsulotlaridan anomer konfiguratsiyasini topish"]), "stereokimyo, biokimyo",
  rub=[(2, "A (har bir stereomarkaz 0.5 ball)"), (2, "B"), (2, "C"), (2, "D")])
P('1.2', [m("E", 2, "2,3,4-tri-*O*-metil-D-glyukopiranoza (yuqoridagi formula)\n\n‹m19›"),
          m("F", 2, "1,3,4,6-tetra-*O*-metil-D-fruktofuranoza (o'rtadagi formula)"),
          m("G", 2, "2,3,4,6-tetra-*O*-metil-D-galaktopiranoza (pastdagi formula)")],
  "Metillashda qaysi gidroksil guruhlari o'zgarmay qoladi?", "Halqa hosil qilishda va boshqa monosaxarid bilan bog'lanishda qatnashgan kislorodlar metillanmagan bo'ladi.",
  ("Halqa o'lchami qanday aniqlanadi?", ["Metillanmay qolgan gidroksil holatlaridan", "Ozazon tuzilishidan", "Aldar kislotaning optik faolligidan"]), "stereokimyo, biokimyo")
P('1.3', t("X dagi ketma-ketlik", 1, "A~6~-B~6~-C~5~|B~6~-C~6~-A~5~|C~6~-A~6~-B~5~|A~6~-B~5~-C~6~|B~6~-C~5~-A~6~|C~6~-A~5~-B~6~|A~5~-B~6~-C~6~|B~5~-C~6~-A~6~|C~5~-A~6~-B~6~", "C~6~-A~6~-B~5~"),
  "Qaysi metillangan monosaxaridda ikkita bog'lanish joyi bor?", "Markaziy monosaxaridni toping, so'ng har birining halqa o'lchamini metillash mahsulotidan o'qing.",
  ("Markaziy monosaxarid qanday topiladi?", ["Metillash mahsulotida ikkita bog'lanish uchun erkin OH qolgani bo'yicha", "Molyar massasi eng kattasi bo'yicha", "Ozazon hosil qilishi bo'yicha"]), "biokimyo, tuzilish va bog'lanish")

# 2-masala
P('2.1', [s("A taklif uchun reaksiya tartibi", 2, 2, ""), s("B taklif uchun reaksiya tartibi", 2, 3, "")],
  "Oddiy to'qnashuv nazariyasida elementar reaksiyaning tartibi nimaga teng?", "Har bir taklifda to'qnashishi kerak bo'lgan molekulalarni sanang.",
  ("Tezlik qonuni qanday yoziladi?", ["Chap tomondagi molekulalar sonini daraja ko'rsatkichi qilib", "Mahsulotlar konsentratsiyalari bo'yicha", "Muvozanat konstantasi bo'yicha"]), "kinetika")
P('2.2', [s("Ikki bosqichli mexanizm uchun reaksiya tartibi", 1, 3, ""),
          m("Tezlik qonunini keltirib chiqarish", 4, r"$\dfrac{d[\mathrm{H_2SO_4}]}{dt} = \dfrac{k_1k_2[\mathrm{SO_3}][\mathrm{H_2O}]^2}{k_{-1}+k_2} \approx k[\mathrm{SO_3}][\mathrm{H_2O}]^2$")],
  "Oraliq kompleks konsentratsiyasining o'zgarish tezligini nolga tenglang.", "Kompleks bir reaksiyada hosil bo'ladi va ikkita reaksiyada sarflanadi.",
  ("Statsionar holat sharti qaysi?", ["d[SO~3~·2H~2~O]/dt = 0", "d[SO~3~]/dt = 0", "d[H~2~SO~4~]/dt = 0"]), "kinetika, mexanizm",
  rub=[(1, "Reaksiya tartibi"), (1, "Statsionar holat tenglamasi"), (1, "Kompleks konsentratsiyasi ifodasi"), (2, "Tezlik qonuni")])
P('2.3', [m("A taklif: Arrhenius bog'lanishi", 1, r"$k = A\,e^{-80000/RT}$"),
          t("A taklif: tezlik konstantasi", 1, "Harorat ortishi bilan ortadi|Harorat ortishi bilan kamayadi|Haroratga bog'liq emas", "Harorat ortishi bilan ortadi"),
          m("B taklif: Arrhenius bog'lanishi", 1, r"$k = A\,e^{+20000/RT}$"),
          t("B taklif: tezlik konstantasi", 1, "Harorat ortishi bilan ortadi|Harorat ortishi bilan kamayadi|Haroratga bog'liq emas", "Harorat ortishi bilan kamayadi")],
  "Arrhenius tenglamasida aktivlanish energiyasining ishorasi muhim.", "Ko'rsatkich −E/RT: E ni J mol^−1^ da qo'ying va T ortganda ko'rsatkich qanday o'zgarishini kuzating.",
  ("Arrhenius tenglamasi qaysi?", ["k = A·exp(−E/RT)", "k = A·exp(−RT/E)", "k = A·E/(RT)"]), "kinetika")
P('2.4', t("Yuqori atmosferadagi ustun mexanizm", 2, ["A taklif, tezlik konstantasining haroratga bog'liqligi tufayli", "B taklif, chunki k~2~ << k~1~ yoki k~-1~", "A taklif, chunki B taklifda zarur to'qnashuv ehtimoli juda kichik", "B taklif, tezlik konstantasining haroratga bog'liqligi tufayli"], "B taklif, tezlik konstantasining haroratga bog'liqligi tufayli"),
  "Past haroratda qaysi tezlik konstantasi kattalashadi?", "Eksponenta oldi ko'paytuvchilari yaqin deb, ikki yo'lning haroratga bog'liqligini solishtiring.",
  ("Nimani solishtirish kerak?", ["Aktivlanish energiyalarining haroratga ta'sirini", "Faqat reaksiya tartiblarini", "Faqat to'qnashuvchi molekulalar sonini"]), "kinetika")

# 3-masala
P('3.1', [m("B", 2, "{{smi:OCC1(CO)CC1|B}}"),
          m("C", 2, "C~12~H~14~O~3~, monobenzoat:\n\n{{smi:OCC1(COC(=O)c2ccccc2)CC1|C}}"),
          m("D", 2, "C~13~H~13~O~2~N, nitril:\n\n{{smi:N#CCC1(COC(=O)c2ccccc2)CC1|D}}"),
          m("E", 2, "{{smi:COC(=O)CC1(CO)CC1|E}}"),
          m("F", 2, "C~9~H~14~O~3~S, tioatsetat:\n\n{{smi:COC(=O)CC1(CSC(C)=O)CC1|F}}")],
  "Har bir reagent qaysi funksional guruhni qanday o'zgartirishini yozing.", "F ning va G ning tuzilishlaridan orqaga qarab tekshiring; D ning formulasida azot bor.",
  ("LiAlH~4~ dietil efirga nima qiladi?", ["Ikkala efir guruhini birlamchi spirtgacha qaytaradi", "Faqat bitta efirni aldegidgacha qaytaradi", "Halqani ochadi"]), "organik sintez")
P('3.2', m("Mexanizm turi", 1, "S~N~2 — bimolekulyar nukleofil o'rin olish"),
  "Stereomarkazdagi konfiguratsiya reaksiyada saqlanganmi yoki almashganmi?", "Mezilat ketuvchi guruh; tiolat kuchli nukleofil. Bog' yo'nalishini H va mahsulotda solishtiring.",
  ("Konfiguratsiya almashishi nimani ko'rsatadi?", ["Nukleofil orqa tomondan hujum qilganini", "Erkin karbokation hosil bo'lganini", "Radikal mexanizmni"]), "mexanizm, stereokimyo")
P('3.3', [t("Umumiy tezlik", 0.5, "kamayadi|ortadi|o'zgarmaydi", "ortadi"), s("Necha marta", 0.5, 9, "")],
  "Oldingi punktdagi mexanizmning tezlik qonunini yozing.", "Tezlik ikkala reagent konsentratsiyasiga qanday tartibda bog'liqligini hisobga oling.",
  ("Bu mexanizmning tezlik qonuni qaysi?", ["k[substrat][nukleofil]", "k[substrat]", "k[nukleofil]^2^"]), "kinetika, mexanizm")
P('3.4', [m("a) 2 ekvivalent asos bilan", 1, "S-etillangan kislota:\n\n{{smi:CCSCC1(CC(=O)O)CC1|a mahsulot}}\n\n‹m22›"),
          m("b) 1 ekvivalent asos bilan", 1, "Etil efir, tiol guruhi erkin:\n\n{{smi:CCOC(=O)CC1(CS)CC1|b mahsulot}}")],
  "G da ikkita kislotali guruh bor — qaysi biri kuchliroq kislota va qaysi anion kuchliroq nukleofil?", "1 ekvivalent asos bilan nechta va qaysi anion hosil bo'lishini, 2 ekvivalent bilan esa qaysi anion birinchi alkillanishini o'ylang.",
  ("Birinchi ekvivalent asos qaysi protonni oladi?", ["Karboksil guruhi protonini", "Tiol protonini", "Siklopropan protonini"]), "organik sintez, mexanizm")
P('3.5', m("Dimer tuzilishi (bog' hosil qilmagan elektronlar bilan)", 1, "Disulfid:\n\n‹m23›"),
  "Tiollar yumshoq oksidlanganda qanday bog' hosil qiladi?", "Ikki molekula oltingugurt orqali birikadi; har bir S va O dagi taqsimlanmagan juftlarni belgilang.",
  ("Tiol oksidlanganda nima hosil bo'ladi?", ["Disulfid", "Sulfid va suv", "Peroksid"]), "organik sintez")

# 4-masala
P('4.1', [t("a) pH 1.00 da rang sohasi", 1, "400–450 nm (binafsha)|470–520 nm (ko'k–yashil)|530–580 nm (yashil–sariq)|600–650 nm (sariq–to'q sariq)|650–700 nm (qizil)", "600–650 nm (sariq–to'q sariq)", oz=True),
          t("b) pH 13.00 da rang sohasi", 1, "400–450 nm (binafsha)|470–520 nm (ko'k–yashil)|530–580 nm (yashil–sariq)|600–650 nm (sariq–to'q sariq)|650–700 nm (qizil)", "470–520 nm (ko'k–yashil)", oz=True)],
  "Kuzatiladigan rang yutiladigan rangga to'ldiruvchi bo'ladi.", "Jadvaldan har bir pH da yutilish maksimumini toping va ranglar doirasida qarama-qarshi rangni oling.",
  ("Birinchi qadam qaysi?", ["Har bir pH da yutilish maksimumining to'lqin uzunligini topish", "555 nm dagi qiymatlarni solishtirish", "K~a~ dan pH ni hisoblash"]), "spektroskopiya")
P('4.2', t("Mos filtr o'tkazadigan soha", 1, "470–520 nm (ko'k–yashil)|530–580 nm (yashil–sariq)|600–650 nm (sariq–to'q sariq)|650–700 nm (qizil)", "470–520 nm (ko'k–yashil)", oz=True),
  "Filtr namuna eng kuchli yutadigan nurni o'tkazishi kerak.", "Kislotali shaklning yutilish maksimumini jadvaldan toping.",
  ("Filtr rangi nimaga mos bo'lishi kerak?", ["Namuna yutadigan nurga", "Namunaning ko'rinadigan rangiga", "Indikatorning izobestik nuqtasiga"]), "spektroskopiya, analitik kimyo")
P('4.3', t("Mos to'lqin uzunligi oralig'i", 1, "400–450 nm|470–520 nm|530–580 nm|600–650 nm", "600–650 nm", oz=True),
  "Eng yuqori sezgirlik qayerda bo'ladi?", "pH 13.00 ustunida eng katta optik zichlikni toping.",
  ("Sezgirlik qachon eng yuqori?", ["Yutilish maksimumida", "Izobestik nuqtada", "Yutilish minimumida"]), "spektroskopiya, analitik kimyo")
P('4.4', s("Optik zichlik (545 nm)", 3, 0.128, "", foiz=1),
  "Buger–Lambert–Ber qonunidan foydalaning.", "545 nm dagi qiymatni jadvaldagi qo'shni nuqtalar orasida interpolyatsiya qiling, so'ng ε ni toping.",
  ("545 nm dagi optik zichlik qanday topiladi?", ["535 va 555 nm qiymatlari orasida interpolyatsiya qilib", "625 nm qiymatini olib", "pH 1 va pH 13 qiymatlarini qo'shib"]), "spektroskopiya, analitik kimyo",
  rub=[(1, "545 nm dagi A = 0.256"), (1, "ε = 5.12×10^2^"), (1, "A = 0.128")])
P('4.5', [s("A (490 nm)", 7, 1.45, "", foiz=1), s("A (625 nm)", 1, 0.911, "", foiz=1)],
  "Avval 1.80×10^−3^ M eritmada HIn va In^−^ ning muvozanat konsentratsiyalarini toping; optik zichliklar qo'shiladi.", "K~a~ = x^2^/(c − x) kvadrat tenglamasini yeching.",
  ("Birinchi qadam qaysi?", ["Dissotsilanish muvozanatidan [HIn] va [In^−^] ni topish", "Indikatorni to'liq HIn deb olish", "pH = 1 deb olish"]), "kislota-asos muvozanati, spektroskopiya",
  rub=[(1, "[HIn] + [In^−^] = c"), (1, "K~a~ ifodasi"), (1.5, "[In^−^]"), (1.5, "[HIn]"), (2, "A~490~"), (1, "A~625~")])

# 5-masala
P('5.1', [s("a) Fe ning atom radiusi", 4, 1.241e-8, "cm", foiz=0.5), s("b) 1250 K dagi zichlik", 4, 8.572, "g cm^−3^", foiz=0.5)],
  "bcc va fcc yacheykalarida atomlar soni va atomlar qaysi diagonal bo'ylab tegib turishini aniqlang.", "293 K dagi zichlikdan bcc yacheyka qirrasini toping; bcc da fazoviy diagonal 4r ga teng.",
  ("Birinchi qadam qaysi?", ["bcc yacheyka hajmini zichlik va molyar massadan topish", "fcc yacheyka qirrasini taxmin qilish", "γ-temir zichligini 7.874 deb olish"]), "kristallar va qattiq jism",
  rub=[(1, "a) molyar hajm"), (1, "a) V~1~"), (1, "a) d~1~"), (1, "a) r"), (1, "b) d~2~"), (1, "b) V~2~"), (1, "b) 4 atom massasi"), (1, "b) zichlik")])
P('5.2', [s("a) Yacheykadagi C atomlarining o'rtacha soni", 2, 0.42, "", foiz=2), s("b) Martensit zichligi", 5, 8.228, "g cm^−3^", foiz=0.5)],
  "Massa ulushlarini mol nisbatiga o'tkazing.", "bcc yacheykada 2 ta Fe atomi bor; C/Fe nisbatini shunga keltiring. Yacheyka hajmi α-temirnikidek.",
  ("C/Fe mol nisbati qanday topiladi?", ["100 g namunadagi C va Fe massalarini molyar massalarga bo'lib", "Massa ulushlarini bir-biriga bo'lib", "4.3 ni 2 ga ko'paytirib"]), "kristallar va qattiq jism, stexiometriya",
  rub=[(1, "a) C : Fe mol nisbati"), (1, "a) yacheykaga 0.42 C"), (1, "b) Fe massasi"), (1, "b) bitta C atomi massasi"), (2, "b) yacheykaning umumiy massasi"), (1, "b) zichlik")])

# 6-masala
P('6.1', [m("PtCl~6~^2−^", 0.5, "Muntazam oktaedr\n\n‹m25›"), m("PdCl~4~^2−^", 0.5, "Yassi kvadrat (o'ngdagi tuzilish)")],
  "Markaziy ionning koordinatsion soni va d-elektronlar sonini aniqlang.", "Pt(IV) — d^6^, Pd(II) — d^8^; har biriga xos geometriyani eslang.",
  ("Birinchi qadam qaysi?", ["Oksidlanish darajasi va koordinatsion sonni topish", "Ligandning molyar massasini topish", "Kompleksning rangini aniqlash"]), "koordinatsion kimyo")
P('6.2', [m("Stereoizomerlar tuzilishi", 1, "Ikkita yassi kvadrat izomer:\n\n‹m26›"), m("Stereokimyoviy deskriptorlar", 1, "*sis*- (chapda) va *trans*- (o'ngda)")],
  "Pd(II) kompleksining geometriyasini hisobga oling.", "Ikki bir xil ligand kvadratda qo'shni yoki qarama-qarshi burchaklarda turishi mumkin.",
  ("Kompleks geometriyasi qanday?", ["Yassi kvadrat", "Tetraedr", "Oktaedr"]), "koordinatsion kimyo, stereokimyo")
P('6.3', [t("FeSO~4~ ning vazifasi", 0.5, "katalizator|oksidlovchi|qaytaruvchi|erituvchi", "qaytaruvchi"),
          m("Tenglashtirilgan reaksiya", 1, r"HAuCl~4~ + 3 FeSO~4~ → Au + HCl + FeCl~3~ + Fe~2~(SO~4~)~3~")],
  "Sxemada ikkinchi bosqichda qaysi metall cho'kmaga tushadi?", "Fe^2+^ qaysi oksidlanish darajasiga o'tishi va oltin necha elektron olishini yozing.",
  ("Sxemaning bu bosqichida cho'kmaga nima tushadi?", ["Au", "Pt", "Pd"]), "elementlar kimyosi")
P('6.4', [m("Tenglama", 1, "Pd(NH~3~)~2~Cl~2~ + O~2~ → Pd + N~2~ + 2 H~2~O + 2 HCl" + "\n\nManba NO yoki NO~2~ hosil bo'ladigan variantlarni ham keltiradi."),
          m("Nima oksidlanadi?", 0.5, "Ammiak (N^3−^)"), m("Nima qaytariladi?", 1, "Dikislorod va palladiy(II)")],
  "Yakuniy qattiq mahsulot — metall; qolganlari gazsimon.", "Har bir elementning oksidlanish darajasi qanday o'zgarishini tekshiring.",
  ("Pd ning oksidlanish darajasi qanday o'zgaradi?", ["+2 dan 0 ga", "0 dan +2 ga", "+4 dan +2 ga"]), "elementlar kimyosi, stexiometriya")
P('6.5', m("A elementi", 4, "Oltingugurt, S"),
  "Xlorning hammasi NH~4~Cl ga o'tadi — massalar balansidan foydalaning.", "Xloriddagi A massasini toping, so'ng nitriddagi A va N massalarini ajratib, karrali nisbatlarni tekshiring.",
  ("Birinchi qadam qaysi?", ["NH~4~Cl dagi Cl massasidan xloriddagi A massasini topish", "NH~3~ massasini A massasi deb olish", "Nitrid massasini xlorid massasidan ayirish"]), "stexiometriya, elementlar kimyosi",
  rub=[(0.5, "Cl massasi"), (0.5, "A ning umumiy massasi"), (0.5, "Nitriddagi N massasi"), (0.5, "Karrali nisbatlar qonuni"), (1, "1:1 nisbat tahlili"), (1, "1:2 nisbat tahlili")])
P('6.6', m("Tenglashtirilgan tenglama", 2, "3 SCl~2~ + 8 NH~3~ → 6 NH~4~Cl + S + S~2~N~2~" + "\n\nSN zarrachalarining boshqa variantlari ham qabul qilinadi (masalan, S~4~N~4~)."),
  "Xlorid formulasini massalar nisbatidan aniqlang.", "NH~4~Cl, A va nitridning massalaridan koeffitsientlarni toping; NH~3~ miqdori bilan tekshiring.",
  ("Xlorid formulasi nimadan topiladi?", ["Cl va A mol nisbatidan", "Faqat NH~3~ massasidan", "Nitrid rangidan"]), "stexiometriya, elementlar kimyosi")
P('6.7', m("Yarim reaksiyalar", 2, "2S^2+^ − 2e → 2S^3+^\n\nS^2+^ + 2e → S^0^"),
  "Bitta element bir vaqtda ham oksidlanishi, ham qaytarilishi mumkin.", "Xlorid, erkin element va nitriddagi A ning oksidlanish darajalarini yozing.",
  ("Bu reaksiya qaysi turga kiradi?", ["Disproporsiyalanish", "Kislota-asos almashinishi", "Sinproporsiyalanish"]), "elementlar kimyosi")

# 7-masala
P('7.1', [m("MO diagrammasi yoki elektron konfiguratsiya", 2, "(KK)(LL)(σ3s)^2^(σ\\*3s)^2^(π3p)^4^(σ3p)^2^(π\\*3p)^4^\n\n‹m27›"),
          s("Bog' tartibi", 0.5, 1, ""), t("Magnit xossasi", 0.5, "diamagnit|ferromagnit|paramagnit", "diamagnit")],
  "Valent qavatdagi elektronlarni molekulyar orbitallarga joylashtiring.", "Bog' tartibi = (bog'lovchi − bo'shashtiruvchi)/2; juftlashmagan elektron bor-yo'qligini tekshiring.",
  ("Cl~2~ da nechta elektron joylashtiriladi?", ["34", "17", "14 va ichki qavatlarsiz boshqa elektron yo'q"]), "tuzilish va bog'lanish, kvant kimyosi")
P('7.2', [s("ΔE", 3.5, -3.592, "kJ", foiz=1), s("ΔS~sys~", 2.5, 21.35, "J K^−1^", foiz=1)],
  "Jarayonni ikki bosqichga bo'ling: gazning sovishi va kengayishi, so'ng qisman kondensatlanish.", "ΔE~1~ = nC~v~ΔT; kondensatlanishda ΔE = ΔH − PΔV.",
  ("ΔS~1~ qaysi ifoda bilan topiladi?", ["nC~p~ ln(T~2~/T~1~) − nR ln(P~2~/P~1~)", "nC~v~ ln(T~2~/T~1~)", "q/T~1~"]), "termodinamika, gazlar",
  rub=[(1, "ΔE~1~"), (1, "ΔE~2~ ifodasi"), (1, "ΔE~2~ qiymati"), (0.5, "ΔE"), (0.5, "C~p~"), (0.5, "ΔS~1~ ifodasi"), (0.5, "ΔS~1~ qiymati"), (0.5, "ΔS~2~"), (0.5, "ΔS~sys~")])
P('7.3', [s("ΔG°", 2, -15.35, "kJ mol^−1^", foiz=1), s("ΔS°", 2, 39.08, "J K^−1^ mol^−1^", foiz=1), s("K~c~", 2, 490, "", foiz=2.5)],
  "3-reaksiyani 1 va 2 reaksiyalardan hosil qiling.", "Reaksiyalar ayirilganda ΔH° va ΔG° ayiriladi; ΔG° = −RT ln K~c~.",
  ("3-reaksiya qanday hosil bo'ladi?", ["2-reaksiyadan 1-reaksiyani ayirib", "1 va 2 reaksiyalarni qo'shib", "1-reaksiyadan 2-reaksiyani ayirib"]), "termodinamika, koordinatsion kimyo",
  rub=[(1, "3 = 2 − 1"), (0.5, "ΔS va ΔG ayirmalari"), (1, "ΔG°~1~"), (1, "ΔS°~1~"), (1, "ΔG°~2~ va ΔS°~2~"), (0.5, "ΔG°~3~"), (1, "K~c3~")])

# 8-masala
P('8.1', [m("Anoddagi reaksiya", 1, r"$\mathrm{2\,H_2O \rightarrow 4\,H^+ + O_2 + 4\,e^-}$"),
          m("Katoddagi reaksiyalar", 2, r"$\mathrm{2\,H^+ + 2\,e^- \rightarrow H_2}$" + "\n\n" + r"$\mathrm{Cu^{2+} + 2\,e^- \rightarrow Cu}$")],
  "Qaysi elektrodda oksidlanish, qaysisida qaytarilish boradi?", "Shartda katodda ikki jarayon, anodda bitta gaz ajralishi aytilgan.",
  ("Anodda qaysi jarayon boradi?", ["Oksidlanish", "Qaytarilish", "Ikkalasi ham"]), "elektrokimyo")
P('8.2', [s("H~2~ mollari", 1, 8.9230e-6, "mol", foiz=0.5), s("Cu mollari", 3, 1.4412e-6, "mol", foiz=0.5)],
  "Ideal gaz tenglamasi va Faradey qonuni kerak.", "H~2~ uchun sarflangan zaryadni umumiy zaryaddan ayiring.",
  ("Cu uchun zaryad qanday topiladi?", ["Umumiy zaryaddan H~2~ ga ketganini ayirib", "Umumiy zaryadning yarmini olib", "Hammasini Cu ga sarflab"]), "elektrokimyo, gazlar",
  rub=[(1, "n(H~2~)"), (1, "Q~H~"), (1, "Q~Cu~"), (1, "n(Cu)")])
P('8.3', s("Cu monoqavatlari soni", 8, 668, "", foiz=0.5),
  "Epitaksial o'sishda Cu ning sirt atom zichligi Pt(100) nikiga teng.", "fcc kristallning (100) yog'ida a^2^ yuzaga nechta atom to'g'ri kelishini sanang.",
  ("Pt(100) da a^2^ yuzaga nechta atom to'g'ri keladi?", ["2", "1", "4"]), "elektrokimyo, kristallar va qattiq jism",
  rub=[(1, "a^2^ yuza"), (1, "2 atom"), (1, "Pt sirt zichligi"), (1, "Cu sirt zichligi"), (2, "Bir monoqavat zaryadi"), (2, "Monoqavatlar soni")])

# rasmiy baholash mezonidagi taqsimot (3-masala mezonda yo'q)
TUZ('1.2', rub=[(2, "E (har bir stereomarkaz 0.5 ball, anomer markazdan tashqari)"), (2, "F"), (2, "G")])
TUZ('1.3', rub=[(1, "To'g'ri ketma-ketlik")])
TUZ('2.1', rub=[(2, "A taklif tartibi"), (2, "B taklif tartibi")])
TUZ('2.3', rub=[(1, "A: Arrhenius bog'lanishi"), (1, "A: tezlik konstantasi"), (1, "B: Arrhenius bog'lanishi"), (1, "B: tezlik konstantasi")])
TUZ('2.4', rub=[(2, "To'g'ri variant")])
TUZ('4.1', rub=[(1, "pH 1.00 sohasi"), (1, "pH 13.00 sohasi")])
TUZ('4.2', rub=[(1, "Filtr sohasi")])
TUZ('4.3', rub=[(1, "To'lqin uzunligi oralig'i")])
TUZ('6.1', rub=[(0.5, "PtCl~6~^2−^ shakli"), (0.5, "PdCl~4~^2−^ shakli")])
TUZ('6.2', rub=[(1, "Har bir tuzilish 0.5 ball"), (1, "Har bir stereokimyoviy deskriptor 0.5 ball")])
TUZ('6.3', rub=[(0.5, "Qaytaruvchi"), (1, "Tenglashtirilgan reaksiya")])
TUZ('6.4', rub=[(1, "Tenglama"), (0.5, "Oksidlanuvchi"), (1, "Qaytariluvchilar")])
TUZ('6.6', rub=[(2, "Tenglashtirilgan tenglama")])
TUZ('6.7', rub=[(2, "Yarim reaksiyalar")])
TUZ('7.1', rub=[(0.5, "34 ta elektron, 18 ta MO"), (1.5, "MO diagrammasi yoki konfiguratsiya"), (0.5, "Bog' tartibi"), (0.5, "Magnit xossasi (bog' tartibiga mos bo'lishi shart)")])
TUZ('8.1', rub=[(1, "Anod reaksiyasi"), (2, "Katod reaksiyalari")])
