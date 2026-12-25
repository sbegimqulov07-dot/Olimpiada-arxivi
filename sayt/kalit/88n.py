MANBA = "Yechimlar — 20-IChO (Espoo, 1988) rasmiy yechimlarining o'zbekcha tarjimasi."
BALL_RASMIY = False

# 1-masala
P('1.a', m("Dastlabki to'rt davr va elektron konfiguratsiyalar", 1, "1-davr: 1, 2; 2-davr: 3–8; 3-davr: 9–14; 4-davr: 15–24. ‹m2›"),
  "Har bir n uchun nechta orbital (m~l~ qiymati) borligini sanang.", "Har orbitalga ikkita elektron sig'adi; to'lish tartibini bizning dunyodagi s, p, d ga o'xshatib yozing.",
  ("Ikki o'lchamli dunyoda p pog'onachaga nechta elektron sig'adi?", ["4", "6", "2"]), "kvant kimyosi, elementlar kimyosi")
P('1.b', [m("n = 2 elementlarining gibrid orbitallari", 1, "sp va sp^2^: ‹m3›"),
          t("Flatlandiyada organik kimyo asosi bo'ladigan element", 1, "Z = 4|Z = 5|Z = 6|Z = 7", "Z = 5", oz=True),
          m("Etan, eten va siklogeksanning o'xshashlari", 1, "‹m4›"),
          m("Aromatik halqali birikmalar", 1, "Bo'lishi mumkin emas: sp^2^ holatida qoplanishi mumkin bo'lgan orbital qolmaydi.")],
  "Tekislikda bitta s va nechta p orbital bor? Uglerodga o'xshash element valent orbitallarining yarmini to'ldirgan bo'ladi.", "n = 2 da uchta orbital mavjud; eng ko'p bog' hosil qiladigan atomda nechta toq elektron bo'lishi mumkin?",
  ("n = 2 da nechta valent orbital bor?", ["3 ta", "4 ta", "2 ta"]), "tuzilish va bog'lanish, kvant kimyosi")
P('1.c', [s("Oktet qoidasiga mos qoidadagi elektronlar soni", 1, 6, ""), s("18 elektron qoidasiga mos qoidadagi elektronlar soni", 1, 10, "")],
  "Bu qoidalar qaysi pog'onachalar to'lishiga mos keladi?", "Ikki o'lchamda s, p va d pog'onachalarga nechtadan elektron sig'ishini qo'shing.",
  ("Oktet bizning dunyoda qaysi to'lgan pog'onachalarga mos?", ["ns va np", "faqat np", "ns, np va (n−1)d"]), "tuzilish va bog'lanish")
P('1.d', [m("n = 2 elementlarining birinchi ionlanish energiyalari", 1, "Z = 3 dan 8 gacha: 3 < 4 > 5 < 6 > 7 < 8. Grafik (chapda): ‹m5›"),
          m("Elektrmanfiylikning ortishi", 1, "Jadvalda chapdan o'ngga va pastdan yuqoriga (diagonal bo'yicha, o'ng yuqori burchakka) ortadi.")],
  "Bizning dunyoda 2-davrda ionlanish energiyasi qayerlarda pasayadi va nega?", "To'liq to'lgan s va yarim to'lgan p pog'onachaning barqarorligini hisobga oling.",
  ("Nima uchun Z = 5 ning ionlanish energiyasi Z = 4 nikidan past?", ["Elektron yuqoriroq 2p pog'onachadan uziladi", "Yadro zaryadi kichikroq", "2s pog'onacha to'lmagan"]), "elementlar kimyosi, tuzilish va bog'lanish")
P('1.e', [m("Molekulyar orbitallar diagrammalari", 1, "‹m6›"),
          t("Barqaror molekulalar", 1, "3~2~|4~2~|5~2~|6~2~|7~2~|8~2~", "3~2~|5~2~|6~2~|7~2~")],
  "Har bir atomda 2s va ikkita 2p orbital bor. Nechta molekulyar orbital hosil bo'ladi?", "Bog' tartibi = (bog'lovchi − bo'shashtiruvchi elektronlar)/2.",
  ("Qaysi holda molekula beqaror?", ["Bog' tartibi nol bo'lsa", "Bog' tartibi bir bo'lsa", "Juftlashmagan elektron bo'lsa"]), "kvant kimyosi, tuzilish va bog'lanish")
P('1.f', m("Lyuis tuzilishlari, geometriya va o'xshashlar", 1, "‹m7›"),
  "Har bir n = 2 elementining valentligini aniqlang.", "Tekislikda elektron juftlari bir-biridan imkon qadar uzoqlashadi: ikkita juft — 180°, uchta juft — 120°.",
  ("Uchta elektron juftining tekislikdagi eng qulay joylashuvi?", ["120° burchak bilan", "90° burchak bilan", "Bir to'g'ri chiziqda"]), "tuzilish va bog'lanish")
P('1.g', m("O'xshash elementlar va agregat holatlar", 1, "1 — H, gaz; 2 — He, gaz; 3 — Li, qattiq; 4 — Be, qattiq; 5 — B yoki C, qattiq; 6 — N yoki O, gaz; 7 — F, gaz; 8 — Ne, gaz; 9 — Na, qattiq; 10 — Mg, qattiq; 11 — Al yoki Si, qattiq; 12 — P yoki S, qattiq; 13 — Cl, gaz; 14 — Ar, gaz."),
  "Valent elektronlar soni va pog'onaning to'lish darajasini solishtiring.", "Har davrning oxirgi elementi inert gazga, birinchisi ishqoriy metallga o'xshaydi.",
  ("Z = 8 bizning dunyoda qaysi guruhga o'xshaydi?", ["Inert gazlar", "Xalkogenlar", "Galogenlar"]), "elementlar kimyosi")

# 2-masala
P('2.a', m("Kontur chiziqlari va atomlar", 1, "Maksimumlar: 52 — O, 58 — F, 104 — S, 350 — A. ‹m9›"),
  "Elektron zichligi atomdagi elektronlar soniga taxminan proporsional.", "E tarkibida F, O, S va A bor; maksimum qiymatlarining o'zaro nisbatini atom raqamlari nisbati bilan solishtiring.",
  ("Eng katta maksimum qaysi atomga tegishli?", ["Atom raqami eng katta atomga", "Eng elektrmanfiy atomga", "Eng kichik atomga"]), "kristallar va qattiq jism, elementlar kimyosi")
P('2.b', s("A ning nisbiy atom massasi", 1, 131.3, "", foiz=0.5),
  "Simob C dan ftorni tortib oladi va A gaz holida ajraladi: 1 mol C dan 1 mol A.", "n(A) ni ideal gaz tenglamasidan toping, M(C) = m/n; so'ng ftorning massa ulushidan foydalaning.",
  ("M(A) qanday topiladi?", ["M(C) dan ftor atomlari massasi ayiriladi", "M(C) ga ftor massasi qo'shiladi", "m(C) gaz hajmiga bo'linadi"]), "stexiometriya, gazlar")
P('2.c', [m("A", 1, "Xe — ksenon"), m("B", 1, "XeF~2~"), m("C", 1, "XeF~4~"), m("D", 1, "XeF~6~ (manbada «XeI~6~» — terish xatosi)"), m("E", 1, "XeF(OSO~2~F)")],
  "A ning atom massasi qaysi elementga mos? D dagi ftorning massa ulushidan foydalaning.", "B va HOSO~2~F reaksiyasida bitta HF ajraladi: bitta F atomi qanday guruhga almashadi?",
  ("D dagi n ni qanday topasiz?", ["19n / (M(A) + 19n) = 0.465", "19n / M(A) = 0.465", "n / M(A) = 0.465"]), "elementlar kimyosi, stexiometriya")
P('2.d', [t("B: elektron juftlar geometriyasi", 1, "trigonal bipiramida|oktaedr|tetraedr|tekis uchburchak", "trigonal bipiramida", oz=True),
          t("C: elektron juftlar geometriyasi", 1, "trigonal bipiramida|oktaedr|tetraedr|kvadrat piramida", "oktaedr", oz=True),
          m("E ning molekulyar geometriyasi", 1, "B, C va E tuzilishlari: ‹m10›")],
  "Ksenonning 8 ta valent elektronidan nechtasi bog'da, nechtasi taqsimlanmagan juftlarda?", "Bog'lar va taqsimlanmagan juftlarning umumiy sonini sanang.",
  ("XeF~2~ da Xe atrofida nechta elektron jufti bor?", ["5 ta", "4 ta", "2 ta"]), "tuzilish va bog'lanish")
P('2.e', [m("B ning gidrolizi", 1, "XeF~2~ + H~2~O → Xe + 2 HF + ½ O~2~"),
          m("C ning gidrolizi", 1, "XeF~4~ + 2 H~2~O → ⅔ Xe + 4 HF + ⅓ XeO~3~ + ½ O~2~"),
          m("D ning gidrolizi", 1, "XeF~6~ + 3 H~2~O → XeO~3~ + 6 HF")],
  "Har bir reaksiyaning mahsulotlari matnda sanab o'tilgan.", "C uchun A : O~2~ = 4 : 3 shartidan koeffitsientlarni toping.",
  ("Qaysi gidroliz oksidlanish-qaytarilishsiz boradi?", ["XeF~6~ niki", "XeF~2~ niki", "XeF~4~ niki"]), "elementlar kimyosi, stexiometriya")
P('2.f', [s("XeF~2~ (B)", 1, 23.8, "mol %", foiz=1.5), s("XeF~4~ (C)", 1, 71.4, "mol %", foiz=1), s("XeF~6~ (D)", 1, 4.8, "mol %", foiz=4)],
  "Gaz — Xe va O~2~ aralashmasi; XeO~3~ eritmada qoladi.", "n(B), n(C), n(D) ni noma'lum deb olib, gaz, kislorod va XeO~3~ bo'yicha uchta tenglama tuzing.",
  ("1 mol XeO~3~ uchun necha mol Fe^2+^ sarflanadi?", ["6", "3", "2"]), "stexiometriya, analitik kimyo, gazlar")

# 3-masala
P('3.a', s("Dvigatelning havo sarfi", 1, 0.0396, "m^3^ s^−1^", foiz=1),
  "Bitta silindrning bitta siklidan boshlang: hajmi 400 cm^3^.", "pV = nRT dan gazlarning umumiy miqdorini toping va yoqilg'i miqdorini ayiring.",
  ("Bitta silindr hajmi qancha?", ["400 cm^3^", "1600 cm^3^", "200 cm^3^"]), "gazlar, stexiometriya")
P('3.b', [s("x(N~2~)", 1, 75.0, "%", foiz=0.7), s("x(O~2~)", 1, 7.4, "%", foiz=1.5), s("x(CO)", 1, 0.8, "%", foiz=5),
          s("x(CO~2~)", 1, 7.5, "%", foiz=1.5), s("x(H~2~O)", 1, 9.3, "%", foiz=1.5), s("Yonishdan keyingi harorat", 1, 2060, "K", foiz=1)],
  "Uglerodning 10 % i CO, 90 % i CO~2~ beradi; ortib qolgan O~2~ va N~2~ ham mahsulot tarkibida.", "Reaksiya issiqligi barcha chiqindi gazlarni 373 K dan qizdiradi: −ΔH = Σn~i~C~p,i~·ΔT.",
  ("Haroratni topishda qaysi gazlarning issiqlik sig'imi hisobga olinadi?", ["Barcha chiqindi gazlar, jumladan N~2~ va ortiqcha O~2~", "Faqat CO, CO~2~ va H~2~O", "Faqat yoqilg'i va O~2~"]), "termodinamika, stexiometriya")
P('3.c', s("Chiqayotgan gazlar harorati", 1, 708, "K", foiz=0.7),
  "Kengayishdan keyin hajm maksimal qiymatga qaytadi.", "Bitta silindrdagi chiqindi gazlar miqdorini 3.b dan oling va ideal gaz tenglamasini qo'llang.",
  ("Qaysi hajm olinadi?", ["400 cm^3^", "50 cm^3^", "1600 cm^3^"]), "gazlar")
P('3.d', [s("x(N~2~)", 1, 75.26, "%", foiz=0.5), s("x(O~2~)", 1, 7.12, "%", foiz=0.7), s("x(CO)", 1, 0.15, "%", foiz=7),
          s("x(CO~2~)", 1, 8.14, "%", foiz=0.7), s("x(H~2~O)", 1, 9.33, "%", foiz=0.7)],
  "v — to'rttala silindrdan keladigan umumiy oqim.", "Ishlash funksiyasidan chiqishdagi n(CO)/n(CO~2~) ni toping, so'ng CO + ½ O~2~ → CO~2~ bo'yicha x mol o'zgarishni yozing.",
  ("Katalizatorda x mol CO oksidlansa, qaysi nisbat to'g'ri?", ["(n~CO~ − x) / (n~CO2~ + x)", "(n~CO~ + x) / (n~CO2~ − x)", "x / n~CO2~"]), "kinetika, kataliz, stexiometriya")

# 4-masala
P('4.a', [m("Cho'ktirish", 1, "Ag^+^ + Cl^−^ → AgCl↓"), m("Yorug'likda parchalanish", 1, "2 AgCl → 2 Ag + Cl~2~"),
          m("Xlorning disproporsiyalanishi (Ag^+^ ortiqcha bo'lganda)", 1, "3 Cl~2~ + 5 Ag^+^ + 3 H~2~O → ClO~3~^−^ + 5 AgCl + 6 H^+^")],
  "Uch jarayon: cho'kma hosil bo'lishi, fotoliz va xlorning suvdagi o'zgarishi.", "Disproporsiyalanishda xlor −1 va +5 oksidlanish darajalariga o'tadi.",
  ("Cl~2~ disproporsiyalanganda Cl^−^ va ClO~3~^−^ qanday nisbatda hosil bo'ladi?", ["5 : 1", "1 : 1", "1 : 5"]), "analitik kimyo, fotokimyo")
P('4.b', [s("Nisbiy xatolik kattaligi", 1, 7.03, "%", foiz=1), t("Xatolik yo'nalishi", 1, "natija oshib ketadi|natija kamayib ketadi", "natija oshib ketadi", oz=True)],
  "Cho'kmada parchalanmagan AgCl dan tashqari yana nimalar qoladi?", "100 g AgCl deb oling: qolgan AgCl, ajralgan Ag va yangidan cho'kkan AgCl massalarini qo'shing.",
  ("Ajralgan Cl~2~ ning qismi yana cho'kmaga qaytadimi?", ["Ha, AgCl ko'rinishida", "Yo'q, butunlay uchib ketadi", "Ha, AgClO~3~ ko'rinishida"]), "analitik kimyo, stexiometriya")
P('4.c', s("pH", 1, 2.865, "", foiz=0.5),
  "Ikki kislotaning kuchi 1000 marta farq qiladi.", "Kuchliroq kislotaning dissotsilanishi uchun kvadrat tenglama yeching va soddalashtirishni tekshiring.",
  ("Eritmadagi [H^+^] ni asosan nima belgilaydi?", ["HA ning dissotsilanishi", "HL ning dissotsilanishi", "Suvning dissotsilanishi"]), "kislota-asos muvozanati")
P('4.d', m("K′~1~ ifodasi", 1, r"To'g'ri ifoda: $K'_1=\dfrac{K_1}{1+\dfrac{[\mathrm{H^+}]}{K_{a2}}+\dfrac{[\mathrm{H^+}]^2}{K_{a1}K_{a2}}+K_\mathrm{NHL}[\mathrm{N}][\mathrm{H^+}]}$" "\n\nManbada ikkinchi had [H^+^]/K~a1~ tarzida berilgan — bu xato."),
  "[L′] ga kiradigan barcha zarrachalarni sanang.", "Har bir zarrachani [L] orqali ifodalang va K′~1~ = [ML]/([M][L′]) ga qo'ying.",
  ("[L′] ga qaysi zarrachalar kiradi?", ["L, HL, H~2~L va NHL", "L, HL va H~2~L", "L va ML"]), "koordinatsion kimyo, muvozanat")

# 5-masala
P('5.a', [m("A", 1, "{{smi:OC1CCCCC1|A — siklogeksanol}}"), m("B", 1, "{{smi:O=C1CCCCC1|B — siklogeksanon}}"), m("C", 1, "{{smi:C1=CCCCC1|C — siklogeksen}}"),
          m("D", 1, "{{smi:BrC1CCCCC1|D — bromsiklogeksan}}"), m("E", 1, "{{smi:Br[Mg]C1CCCCC1|E — siklogeksilmagniy bromid}}"),
          m("F", 1, "{{smi:CC=O|F — sirka aldegidi}}"), m("G", 1, "{{smi:CC(O)C1CCCCC1|G — 1-siklogeksiletanol}}")],
  "Fenoldan olinadigan keng tarqalgan birikma — uni qaytarish mahsuloti.", "G = C~8~H~16~O ikkilamchi spirt: E dagi uglerodlar sonini ayirib, F ni toping.",
  ("Grinyar reaktivi bilan qaysi karbonil birikma ikkilamchi spirt beradi?", ["Aldegid (formaldegiddan boshqa)", "Keton", "Formaldegid"]), "organik sintez")
P('5.b', t("Konfiguratsion stereoizomerlar juftiga ega mahsulot", 1, "A|B|C|D|E|F|G", "G"),
  "Xiral markaz — to'rtta turli o'rinbosarli uglerod atomi.", "Halqadagi uglerodda ikki yo'nalish bir xil bo'lsa, u xiral markaz emas.",
  ("Qanday uglerod xiral bo'ladi?", ["To'rtta turli guruh bog'langan", "Qo'sh bog'li", "Ikkita bir xil guruh bog'langan"]), "stereokimyo")
P('5.c', [m("m/e = 83", 1, "Siklogeksil kationi C~6~H~11~^+^ (asosiy cho'qqi)"), m("m/e = 162", 1, "[C~6~H~11~^79^Br]^+^ molekulyar ioni"), m("m/e = 164", 1, "[C~6~H~11~^81^Br]^+^ molekulyar ioni")],
  "162 va 164 cho'qqilarining nisbati deyarli 1 : 1. Qaysi elementda shunday izotoplar bor?", "D ning molekulyar massasini hisoblang va undan galogen atomi ajralganda nima qolishini toping.",
  ("Deyarli teng intensivlikdagi M va M+2 cho'qqilari nimani bildiradi?", ["Bitta brom atomini", "Bitta xlor atomini", "Bitta oltingugurt atomini"]), "spektroskopiya")

# 6-masala
P('6.1', [m("X ning tuzilish formulasi", 1, "‹m13›"), m("X ning nomi", 1, "Geksaxlorbutadiyen (geksaxlorbuta-1,3-diyen), C~4~Cl~6~")],
  "M^+^ guruhidagi cho'qqilar orasi 2 birlik: bu qaysi galogenning izotoplariga xos?", "Sintetik kauchuk monomerining uglerod skeletini oling va vodorodlar o'rnini galogen egallagan deb, M^+^ qiymatini tekshiring.",
  ("Guruhdagi ko'p cho'qqilar nimadan dalolat beradi?", ["Bir nechta xlor atomi borligidan", "Bitta brom atomi borligidan", "Faqat ^13^C borligidan"]), "spektroskopiya, organik sintez")
