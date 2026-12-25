MANBA = "Yechimlar — 27-IChO (Pekin, 1995) rasmiy yechimlarining o'zbekcha tarjimasi (A. Sirota tahririda, IChO to'plami)."
BALL_RASMIY = False   # manbada ball taqsimoti yo'q

# 1-masala
P('1.1', [m("(a) reaksiya tenglamasi", 1, "2 CuCl(s) + H~2~O(l) → Cu~2~O(s) + 2 H^+^(aq) + 2 Cl^−^(aq)"),
          m("(b) reaksiya tenglamasi", 1, "Cu~2~O(s) + ½ O~2~(g) + H~2~O(l) + H^+^(aq) + Cl^−^(aq) → Cu~2~(OH)~3~Cl(s)"),
          m("(c) reaksiya tenglamasi", 1, "2 CuCl(s) + ½ O~2~(g) + 2 H~2~O(l) → Cu~2~(OH)~3~Cl(s) + H^+^(aq) + Cl^−^(aq)"),
          s("ΔG^0^ (a)", 1, 69, "kJ mol^−1^", 1), s("ΔG^0^ (b)", 1, -824, "kJ mol^−1^", 0.5), s("ΔG^0^ (c)", 1, -755, "kJ mol^−1^", 0.5),
          s("(a) reaksiyaning berilgan sharoitdagi Δ~r~G qiymati", 1, -22.3, "kJ mol^−1^", 2),
          t("(a) reaksiyaning o'z-o'zidan borish yo'nalishi", 1, ["o'ngga", "chapga", "muvozanatda"], "o'ngga", oz=True)],
  "Tenglamalarda mis, xlor, kislorod va zaryad balansini saqlang; ΔG^0^ Gess qonuni bo'yicha topiladi.",
  "Standart bo'lmagan konsentratsiya uchun Δ~r~G = Δ~r~G^0^ + RT ln Q; Q ga qaysi ionlar va qaysi darajada kirishini tenglamadan oling.",
  ("(a) reaksiya uchun Q qanday yoziladi?", ["[H^+^]^2^[Cl^−^]^2^", "[H^+^][Cl^−^]", "1/([H^+^]^2^[Cl^−^]^2^)"]), "termodinamika, stexiometriya")
P('1.2', [m("Aktivlanish energiyasini hisoblash tenglamasi", 1, r"$\ln\dfrac{k_c(T_2)}{k_c(T_1)} = \dfrac{E_a}{R}\left(\dfrac{1}{T_1} - \dfrac{1}{T_2}\right)$"),
          s("E~a~", 1, 34.2, "kJ mol^−1^", 1), s("Umumiy reaksiya tartibi", 1, 0),
          m("Umumiy tezlik tenglamasi", 1, r"$r = k_c\,\theta = \dfrac{k_c\, b\, p(\mathrm{O_2})}{1 + b\, p(\mathrm{O_2})}$"),
          m("Tartib ii) banddagidek bo'ladigan sharoit", 1, r"$b\,p(\mathrm{O_2}) \gg 1$; bunda $r = k_c$ (nolinchi tartib).")],
  "Arrhenius tenglamasini ikki harorat uchun yozing; tezlik konstantasining birligi tartib haqida ma'lumot beradi.",
  "Tezlik adsorbsiyalangan O~2~ egallagan sirt ulushiga proporsional; bu ulushni Lengmyur izotermasi bilan ifodalang.",
  ("Bir qavatli adsorbsiyada sirt ulushi θ qanday?", ["bp/(1 + bp)", "bp", "1/(1 + bp)"]), "kinetika, yuza va nanokimyo")
P('1.3', [t("E ning qiymati", 1, ["(A) E < 0", "(B) E = 0", "(C) E > 0", "(D) Aniqlab bo'lmaydi"], "(C) E > 0"),
          m("Termodinamik sabab", 1, "Δ~r~G < 0; Δ~r~G = −nFE bo'lgani uchun E > 0."),
          m("Yig'indi element reaksiyasi", 1, "Cu(1) → Cu(2) (manbadagi yozuv: Cu(1) = Cu(2))")],
  "Bolg'alash metallning ichki holatini o'zgartiradi: qaysi namunaning Gibbs energiyasi yuqori bo'ladi?",
  "Qaysi elektrod erishga moyilligini aniqlang, so'ng Δ~r~G va E orasidagi bog'lanishdan foydalaning.",
  ("Bolg'alangan mis haqida qaysi fikr to'g'ri?", ["Uning Gibbs energiyasi yumshoq misnikidan yuqori", "Uning Gibbs energiyasi yumshoq misnikidan past", "Mexanik ishlov Gibbs energiyasiga ta'sir qilmaydi"]), "elektrokimyo, termodinamika")
P('1.4', s("Statistik atom radiusi", 1, 1.30e-10, "m", 1),
  "Qotishmaning o'rtacha atom massasi mol ulushlari bo'yicha topiladi.",
  "Yoqlari markazlashgan kubda yacheykaga nechta atom to'g'ri keladi va qirra bilan radius qanday bog'langan?",
  ("Yoqlari markazlashgan kubda qaysi bog'lanish to'g'ri?", ["a = 2√2 r", "a = 2r", "a = 4r/√3"]), "kristallar va qattiq jism")

# 2-masala
P('2.1', t("Zardobdagi NO~3~^−^ ni shu sharoitda o'lchash mumkinmi?", 1, ["Ha", "Yo'q"], "Ha"),
  "Zardobdagi azot massasidan NO~3~^−^ ning molyar konsentratsiyasini toping.",
  "Topilgan qiymat kalibrlash egri chizig'ining qaysi qismiga tushishini tekshiring.",
  ("Qaysi sohada o'lchash mumkin?", ["Potensial konsentratsiyaga sezilarli bog'liq bo'lgan sohada", "Egri chiziqning gorizontal qismida", "Faqat 1 mol dm^−3^ dan yuqorida"]), "elektrokimyo, analitik kimyo")
P('2.2', [t("Eng mos reagent", 1, ["(a) AgNO~3~", "(b) Ag~2~SO~4~", "(c) AgClO~4~"], "(b) Ag~2~SO~4~"),
          s("1 dm^3^ namunaga qo'shiladigan tuz miqdori", 1, 8.0e-3, "mol", 3)],
  "Qo'shiladigan tuzning anioni ham elektrodga xalaqit berishi mumkinligini hisobga oling.",
  "Selektivlik koeffitsientidan 1 % xatoga mos ruxsat etilgan [Cl^−^] ni toping; ortiqchasini Ag^+^ bilan cho'ktiring.",
  ("Cl^−^ ning ruxsat etilgan konsentratsiyasi qaysi shartdan topiladi?", ["K·[Cl^−^] = 0.01·[NO~3~^−^]", "[Cl^−^] = 0.01·[NO~3~^−^]", "[Cl^−^] = K·[NO~3~^−^]"]), "analitik kimyo, elektrokimyo")
P('2.3', m("Zardobning pNO~3~ qiymati (o'zingiz baholang)", 1, "Manbadagi javob: **pNO~3~ = 2.77** (c~x~ = 1.7×10^−3^ mol dm^−3^). Bu natija standart eritma 0.10 mol dm^−3^ bo'lgandagina chiqadi. Savolda yozilgan 1.00×10^−3^ mol dm^−3^ bilan hisoblansa, c~x~ = 1.7×10^−5^ mol dm^−3^, **pNO~3~ = 4.77** chiqadi; bu ham to'g'ri hisob deb baholanadi."),
  "Standart qo'shish usuli: potensialning o'zgarishi qo'shishdan oldingi va keyingi konsentratsiyalar nisbatiga bog'liq.",
  "ΔE = 0.059 lg(c~2~/c~1~); c~2~ ni yangi hajm orqali c~x~ bilan ifodalang.",
  ("Qo'shishdan keyingi konsentratsiya qanday yoziladi?", ["(c~x~V~x~ + c~s~V~s~)/(V~x~ + V~s~)", "c~x~ + c~s~", "(c~x~V~x~ + c~s~V~s~)/V~x~"]), "elektrokimyo, analitik kimyo")
P('2.4', s("pH ning yuqori chegarasi", 1, 4.4, "", 2.5),
  "1 % xato sharti endi CH~3~COO^−^ ning ruxsat etilgan konsentratsiyasini belgilaydi.",
  "Qo'shilgan atsetatning qolgan qismi CH~3~COOH ga aylanishi kerak; K~a~ ifodasidan [H^+^] ni toping.",
  ("CH~3~COOH konsentratsiyasi qanday topiladi?", ["Qo'shilgan atsetatdan ruxsat etilgan [CH~3~COO^−^] ni ayirib", "Ruxsat etilgan [CH~3~COO^−^] ga teng deb", "K~sp~(AgCH~3~COO) ning ildizidan"]), "kislota-asos muvozanati, analitik kimyo")

# 3-masala
P('3.1', m("Fischer formulalari va D/L belgilari", 1, "‹m4›\n\nD(+)-glitseraldegid va L(−)-glitseraldegid."),
  "1,3-Digidroksiatsetonda xiral markaz yo'q; hosil bo'ladigan aldozada nechta xiral uglerod bor?",
  "Fischer proyeksiyasida CHO yuqorida, CH~2~OH pastda yoziladi; OH ning tomoni D yoki L ni belgilaydi.",
  ("Qaysi mahsulot(lar) hosil bo'ladi?", ["Ikkala enantiomer ham", "Faqat D-shakl", "Mezo-shakl"]), "stereokimyo, biokimyo")
P('3.2', m("Oraliq mahsulot tuzilishi", 1, "‹m5›\n\nEndiol."),
  "Ketozadan aldozaga o'tishda karbonilga qo'shni C–H proton ko'chadi.",
  "Keto-enol tautomeriyasini ikkala uglerodda OH bo'ladigan qilib qo'llang.",
  ("Oraliq mahsulot qaysi sinfga kiradi?", ["Endiol", "Yarimatsetal", "Epoksid"]), "mexanizm, biokimyo")
P('3.3', m("Dimer tuzilishi", 1, "‹m6›"),
  "Aldegid guruhi boshqa molekulaning OH guruhi bilan yarimatsetal hosil qiladi.",
  "IQ spektrda C=O yo'qligi ikkala aldegid ham halqaga kirganini ko'rsatadi; olti a'zoli halqada nechta kislorod bo'lishini o'ylang.",
  ("Dimer halqasi qanday?", ["Ikki kislorodli olti a'zoli halqa (1,4-dioksan)", "Bir kislorodli olti a'zoli halqa (piran)", "Uch kislorodli olti a'zoli halqa"]), "tuzilish va bog'lanish, biokimyo")
P('3.4', m("Dipol momenti nolga teng stereoizomerlar", 1, "‹m7›"),
  "Dipol momenti nol bo'lishi uchun molekula qanday simmetriyaga ega bo'lishi kerak?",
  "Inversiya markazi bo'lsa, qarama-qarshi uglerodlardagi konfiguratsiyalar o'zaro teskari bo'ladi.",
  ("Qarama-qarshi joylashgan xiral markazlar qanday bo'lishi kerak?", ["Biri R, ikkinchisi S", "Ikkalasi R", "Ikkalasi S"]), "stereokimyo")
P('3.5', m("R/S belgilari", 1, "‹m8›"),
  "Har bir markazda o'rinbosarlarni Kan–Ingold–Prelog qoidasi bo'yicha tartiblang.",
  "Halqa kislorodi eng katta; keyin OH yoki ikki kislorodli uglerod qaysi markazda ekaniga qarang.",
  ("Eng kichik o'rinbosar qaysi?", ["H", "CH~2~OH", "OH"]), "stereokimyo")

# 4-masala
P('4.1', [m("Ataktik PHB (R/S bilan)", 1, "‹m10›\n\nZanjirda (R) va (S) bo'g'inlar tasodifiy taqsimlangan, masalan RSRRS, SRSSR, RRSRS. Rasmdagi R/S yozuvlariga oid izoh punkt yechimida."),
          m("Sindiotaktik PHB", 1, "Zanjirda (R) va (S) bo'g'inlar navbatlashadi: RSRSR (yoki SRSRS)."),
          m("Izotaktik PHB", 1, "Barcha xiral markazlar bir xil: RRRRR yoki SSSSS.")],
  "Taktiklik zanjir bo'ylab xiral markazlar konfiguratsiyasining ketma-ketligini bildiradi.",
  "Avval bitta bo'g'inni to'g'ri R qilib chizing, keyin CH~3~ va H o'rnini almashtirib S ni oling.",
  ("Sindiotaktik zanjirda nima kuzatiladi?", ["Konfiguratsiyalar navbatlashadi", "Konfiguratsiyalar bir xil", "Konfiguratsiyalar tasodifiy"]), "polimerlar, stereokimyo")
P('4.2', [m("1-monomer", 1, "‹m11›\n\n3-gidroksibutan kislota."), m("2-monomer", 1, "‹m12›\n\nTo'rt a'zoli lakton (β-butirolakton).")],
  "Poliefir qaysi reaksiyalar bilan olinishi mumkin?",
  "Bir yo'l — polikondensatsiya, ikkinchisi — halqa ochilishi bilan polimerlanish.",
  ("Halqa ochilishi bilan polimerlanishga qaysi modda mos?", ["Lakton", "Laktam", "Diol"]), "polimerlar, organik sintez")
P('4.3', m("Biosintez bosqichlari sxemasi", 1, "‹m13›"),
  "Ikki atsetil qoldig'i Klayzen tipidagi kondensatsiyada birlashadi.",
  "Ketirik guruh reduktaza ta'sirida spirtga aylanadi, so'ng polimeraza monomerlarni ulaydi.",
  ("Atsetatdan keyingi birinchi zarracha qaysi?", ["Atsetil-S-CoA", "Atsetoatsetil-S-CoA", "3-Gidroksibutanoil-S-CoA"]), "biokimyo, polimerlar")
P('4.4', m("Sopolimer hosil bo'lishini asoslash (sxema)", 1, "‹m14›\n\n‹m15›\n\n‹m16›"),
  "Sopolimer uchun ikki xil monomer kerak; propanoatdan ikkinchi monomer qayerdan chiqadi?",
  "Propanoil-CoA ning bir qismi bir uglerodini yo'qotib atsetil-CoA ga aylanishini hisobga oling.",
  ("Besh uglerodli monomer qanday hosil bo'ladi?", ["Propanoil-CoA va atsetil-CoA kondensatsiyasidan", "Ikki propanoil-CoA kondensatsiyasidan", "Ikki atsetil-CoA kondensatsiyasidan"]), "biokimyo, polimerlar")

# 5-masala
P('5.1', [t("NO ning HOMO orbitali", 1, ["π", "σ", "π*", "σ*"], "π*"),
          m("HOMO dagi elektron(lar)", 1, "Bitta toq elektron: ↑"),
          t("NO ning LUMO orbitali", 1, ["π", "σ", "π*", "σ*"], "π*")],
  "NO da nechta valent elektron bor?",
  "Molekulyar orbitallarni energiya tartibida to'ldiring va ikki karra aynigan sathga e'tibor bering.",
  ("NO ning valent elektronlari soni nechta?", ["11", "10", "12"]), "tuzilish va bog'lanish, kvant kimyosi")
P('5.2', t("Kompleksdagi haqiqiy zarracha", 1, ["a) NO", "b) NO^+^", "c) NO^−^"], "b) NO^+^"),
  "Izoelektron zarrachalarda elektronlar soni bir xil bo'ladi.",
  "Uchala zarrachaning elektronlarini CO niki bilan solishtiring.",
  ("CO da nechta elektron bor?", ["14", "15", "16"]), "koordinatsion kimyo, tuzilish va bog'lanish")
P('5.3', t("To'g'ri bog' burchakli tuzilish", 1, ["A", "B", "C", "D"], "B"),
  "Har bir N va O atomida bo'linmagan elektron juftlarini sanang.",
  "VSEPR: bo'linmagan juftli atomda bog'lar chiziqli joylashmaydi.",
  ("N atomi atrofida O=N–O burchagi qanday bo'ladi?", ["Taxminan 120° dan kichikroq, egilgan", "180°", "90°"]), "tuzilish va bog'lanish")
P('5.4', [m("Temir atomlari belgilangan tuzilish", 1, "‹m19›"),
          s("Fe(A): 3d elektronlar soni", 1, 7), s("Fe(B), Fe(C), Fe(D): har birida 3d elektronlar soni", 1, 9)],
  "NO ligandlari va ko'prik S atomlari sonidan temir atomlarining o'rnini toping.",
  "Oksidlanish darajalari yig'indisini zaryaddan toping (NO ni NO^+^ deb oling); Fe(A) va qolgan uchtasining qurshovi farq qiladi.",
  ("To'rtta Fe oksidlanish darajalari yig'indisi nechaga teng?", ["−2", "+2", "−1"]), "koordinatsion kimyo")
P('5.5', [m("[Fe~2~S~2~(NO)~4~]^2−^ tuzilishi", 1, "‹m20›"),
          s("Har bir Fe ning oksidlanish darajasi", 1, -1),
          t("Qo'shiladigan zarracha", 1, ["CH~3~^+^", "•CH~3~", "CH~3~^−^"], "CH~3~^+^"),
          s("n", 1, 0)],
  "Ikki Fe orasida ikkita S ko'prik bo'lib, har bir Fe da ikkitadan NO bor.",
  "Ko'prik sulfid atomining bo'linmagan jufti qaysi zarrachani biriktira oladi?",
  ("Sulfid ioni qanday reagent?", ["Nukleofil", "Elektrofil", "Radikal"]), "koordinatsion kimyo")

# 6-masala
P('6.1', [m("AOT tuzilishi, PH va NT qismlari", 1, "‹m23›\n\nDoira ichida — qutbli bosh (−SO~3~^−^), to'rtburchak ichida — qutbsiz dum."),
          t("Sirt faol modda turi", 1, ["a) Noionogen", "b) Anion-faol", "c) Kation-faol", "d) Boshqalar"], "b) Anion-faol")],
  "Nomdagi «sulfo» guruhi va ikkita efir zanjirini butandiat kislota skeletiga joylashtiring.",
  "Suvda dissotsilanganda sirt faol qism qanday zaryadga ega bo'lishiga qarang.",
  ("Molekulaning qutbli boshi qaysi?", ["Sulfonat guruhi", "Etilgeksil zanjiri", "Metilen guruhi"]), "organik sintez, yuza va nanokimyo")
P('6.2', [m("10 ta AOT molekulasidan iborat mitsella", 1, "‹m24›\n\nTeskari mitsella: qutbli boshlar ichkarida, dumlar tashqarida."),
          m("Ichki bo'shliqdagi zarrachalar (o'zingiz baholang)", 1, "Manbada bu savolning javobi berilmagan.")],
  "Mitsella qaysi fazada turibdi: organikdami yoki suvdami?",
  "Organik erituvchida qutbli boshlar qayerga yig'ilishini o'ylang; ichkariga yana nima kirishi mumkin?",
  ("Izooktanda mitsella qanday tuziladi?", ["Qutbli boshlar ichkarida", "Qutbsiz dumlar ichkarida", "Qatlam-qatlam, yo'nalishsiz"]), "yuza va nanokimyo, eritmalar")
P('6.3', t("Ekstraksiyalanadigan oqsillar", 1, ["A", "B", "C", "D", "E", "F"], "A|B|E"),
  "pH izoelektrik nuqtadan past bo'lsa, oqsilning zaryadi qanday bo'ladi?",
  "Anion-faol mitsella bilan zaryad mos kelishi kerak; molekula o'lchami ham ahamiyatli.",
  ("pH < PI bo'lsa oqsil zaryadi qanday?", ["Musbat", "Manfiy", "Nol"]), "biokimyo, yuza va nanokimyo")
P('6.4', m("Ajratish sxemasi va har bosqich sharoiti", 1, "‹m25›"),
  "Oqsil zaryadini yo'qotsa yoki manfiy zaryadlansa, mitselladan suv fazasiga o'tadi.",
  "pH ni bosqichma-bosqich oshiring va eng past izoelektrik nuqtali oqsildan boshlang.",
  ("Birinchi bo'lib qaysi oqsil suvga qaytadi?", ["Izoelektrik nuqtasi eng past oqsil", "Izoelektrik nuqtasi eng yuqori oqsil", "Molyar massasi eng katta oqsil"]), "biokimyo, analitik kimyo")
