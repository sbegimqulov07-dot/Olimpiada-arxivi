MANBA = "Yechimlar — 17-IChO (Bratislava, 1985) rasmiy yechimlarining o'zbekcha tarjimasi."
BALL_RASMIY = False

# 1-masala
P('1.1', m("Reaksiya tenglamasi va mahsulot tuzilishi", 1, "3 C~9~H~7~NO + Al^3+^ → Al(C~9~H~6~NO)~3~ + 3 H^+^\n\n‹m3›"),
  "8-Gidroksixinolinda metall bilan bog'lana oladigan ikkita donor atom bor.", "Al^3+^ ning koordinatsion soni 6; har bir ligand nechta joyni egallaydi va nechta proton beradi?",
  ("Bitta oksin molekulasi Al^3+^ bilan qaysi atomlar orqali bog'lanadi?", ["Fenol kislorodi (proton ajralgach) va halqadagi azot", "Faqat fenol kislorodi", "Faqat halqadagi azot"]), "koordinatsion kimyo, analitik kimyo")
P('1.2', m("Birikma turi", 1, "Xelat (ichki kompleks birikma)"),
  "Ligand metall atrofida qanday shakl hosil qilganiga e'tibor bering.", "Bitta ligand metallga ikki atomi orqali bog'lanib, halqa yopadi.",
  ("Polidentat ligand metall bilan nima hosil qiladi?", ["Metall qatnashgan halqa", "Ko'prikli polimer zanjir", "Ionli juft"]), "koordinatsion kimyo")
P('1.3', m("Reaksiya tenglamasi", 1, "BrO~3~^−^ + 5 Br^−^ + 6 H^+^ → 3 Br~2~ + 3 H~2~O"),
  "Kislotali muhitda bromat va bromid o'zaro oksidlanish-qaytarilish reaksiyasiga kirishadi.", "Brom +5 va −1 holatlardan bitta oraliq holatga o'tadi; elektron balansini tuzing.",
  ("Bu qanday turdagi reaksiya?", ["Sinproporsiyalanish", "Disproporsiyalanish", "Almashinish"]), "analitik kimyo, elementlar kimyosi")
P('1.4', m("Reaksiya tenglamasi", 1, "8-gidroksixinolin + 2 Br~2~ → 5,7-dibrom-8-gidroksixinolin + 2 HBr\n\n‹m4›\n\n[Tarjimon izohi: rasmda brom atomlari 6- va 7-holatlarda chizilgandek; to'g'risi 5- va 7-holatlar (OH ga nisbatan para va orto). Javobingizda 5,7-dibrom hosila bo'lsa, to'g'ri deb baholang.]"),
  "Masala shartida mahsulot nechta brom tutishi aytilgan.", "Fenol halqasida elektrofil almashinish OH guruhiga nisbatan qaysi holatlarga boradi?",
  ("Reaksiya turi qaysi?", ["Aromatik halqada elektrofil almashinish", "Qo'sh bog'ga birikish", "OH guruhining bromga almashinishi"]), "organik sintez, analitik kimyo")
P('1.5', m("n(Al^3+^) : n(BrO~3~^−^)", 1, "1 : 2\n\n(Manba yechimida shu zanjir ekvivalent orqali berilgan: Al ≙ 3 oksin ≙ 12 Br ≙ 12 e.)"),
  "Al dan boshlab zanjir tuzing: Al, oksin, brom, bromat.", "Har bir oksinga ikki molekula Br~2~ sarflanadi; bitta bromatdan nechta Br~2~ chiqishini tenglamadan oling.",
  ("Bitta Al^3+^ ga necha mol Br~2~ to'g'ri keladi?", ["6 mol", "3 mol", "2 mol"]), "stexiometriya, analitik kimyo")
P('1.6', m("Alyuminiyning massa ulushi (%)", 1, "Manbadagi javob: 0.74 %.\n\n[Tarjimon izohi: manba hisobida xato bor; to'g'ri hisob ≈ 0.89 % beradi. Javobingiz taxminan 0.89 % bo'lsa, to'g'ri deb baholang.]"),
  "Sarflangan bromatning miqdorini hajm va konsentratsiyadan toping.", "Bromat miqdoridan 1.5-banddagi nisbat orqali Al ga o'ting, so'ng massani namuna massasiga bo'ling.",
  ("Hisobni nimadan boshlaysiz?", ["n(BrO~3~^−^) = c · V", "n(Al) = m(namuna) / M(Al)", "n(Br^−^) ni KBr massasidan topishdan"]), "stexiometriya, analitik kimyo")

# 2-masala
TUR = "oksidlanish|qaytarilish"
P('2.1', [t("O~2~ → O~2~^−^", 1, TUR, "qaytarilish"), t("O~2~ → O~2~^+^", 1, TUR, "oksidlanish"), t("O~2~ → O~2~^2−^", 1, TUR, "qaytarilish")],
  "Har bir o'tishda zarracha elektron oladimi yoki beradimi?", "Zaryadning o'zgarish yo'nalishiga qarang.",
  ("Oksidlanish nima?", ["Elektron berish", "Elektron olish", "Proton biriktirish"]), "tuzilish va bog'lanish, elementlar kimyosi")
P('2.2', [m("O~2~^−^ tutgan birikma", 1, "Masalan, KO~2~"), m("O~2~^+^ tutgan birikma", 1, "Masalan, O~2~[AsF~6~]"), m("O~2~^2−^ tutgan birikma", 1, "Masalan, Na~2~O~2~")],
  "Ishqoriy metallarning kislorodda yonish mahsulotlarini eslang.", "Kation hosil qilish uchun O~2~ dan elektron tortib oladigan juda kuchli oksidlovchi kerak.",
  ("O~2~^+^ tuzini hosil qilish uchun qanday reagent kerak?", ["Juda kuchli oksidlovchi ftorid", "Kuchli qaytaruvchi metall", "Kuchli asos"]), "elementlar kimyosi")
P('2.3', t("Diamagnit zarracha", 1, "O~2~|O~2~^+^|O~2~^−^|O~2~^2−^", "O~2~^2−^", oz=True),
  "Molekulyar orbitallar diagrammasini chizing.", "Juftlashmagan elektroni yo'q zarrachani toping: π* orbitallar qanday to'ldirilgan?",
  ("Diamagnit zarrachaning belgisi nima?", ["Barcha elektronlari juftlashgan", "Zaryadi nolga teng", "Elektronlari soni toq"]), "tuzilish va bog'lanish, kvant kimyosi")
P('2.4', [s("d(O–O), O~2~", 1, 121, "pm"), s("d(O–O), O~2~^+^", 1, 112, "pm"), s("d(O–O), O~2~^−^", 1, 132, "pm"), s("d(O–O), O~2~^2−^", 1, 149, "pm")],
  "Bog' uzunligi bog' tartibiga teskari bog'liq.", "π* orbitalga elektron qo'shilsa yoki undan olinsa, bog' qanday o'zgaradi?",
  ("Qaysi orbitaldagi elektronlar soni bu to'rt zarrachada farq qiladi?", ["Bo'shashtiruvchi π* orbitallarda", "Bog'lovchi σ orbitalda", "Ichki 1s orbitallarda"]), "tuzilish va bog'lanish")
P('2.5', [s("E(O–O), O~2~", 1, 490, "kJ mol^−1^"), s("E(O–O), O~2~^+^", 1, 625, "kJ mol^−1^"), s("E(O–O), O~2~^2−^", 1, 200, "kJ mol^−1^")],
  "Bog' qancha mustahkam bo'lsa, u shuncha qisqa.", "Atomlararo masofalar tartibi bilan energiyalar tartibini teskari moslang.",
  ("Bog' energiyasi masofa kamayganda qanday o'zgaradi?", ["Ortadi", "Kamayadi", "O'zgarmaydi"]), "tuzilish va bog'lanish")
P('2.6', [s("Bog' tartibi, O~2~", 1, 2), s("Bog' tartibi, O~2~^+^", 1, 2.5), s("Bog' tartibi, O~2~^−^", 1, 1.5), s("Bog' tartibi, O~2~^2−^", 1, 1)],
  "Bog' tartibi = (bog'lovchi elektronlar − bo'shashtiruvchi elektronlar) / 2.", "O~2~ dan boshlang va π* ga qo'shilgan yoki undan olingan har bir elektron tartibni qancha o'zgartirishini aniqlang.",
  ("π* orbitaldan bitta elektron olinsa, bog' tartibi qanday o'zgaradi?", ["0.5 ga ortadi", "0.5 ga kamayadi", "1 ga ortadi"]), "tuzilish va bog'lanish, kvant kimyosi")
P('2.7', [t("F~2~^2−^ tutgan birikma olish mumkinmi?", 1, "Ha|Yo'q", "Yo'q"), m("Asoslash", 1, "Bog'lovchi va bo'shashtiruvchi orbitallardagi elektronlar soni bir xil bo'lib qoladi (bog' tartibi nol), shuning uchun F–F bog'i hosil bo'la olmaydi.")],
  "F~2~^2−^ da nechta valent elektron borligini sanang.", "Shu elektronlarni molekulyar orbitallarga joylab, bog' tartibini hisoblang.",
  ("F~2~^2−^ elektron soni jihatidan qaysi zarrachaga o'xshaydi?", ["Ne~2~ ga", "O~2~ ga", "N~2~ ga"]), "tuzilish va bog'lanish")

# 3-masala
P('3.1', s("[Ca^2+^]", 1, 7.8e-3, "mol dm^−3^", foiz=1),
  "To'yingan eritmada kalsiy va sulfat ionlari konsentratsiyalari o'zaro qanday?", "K~s~ ifodasida ikkala konsentratsiyani bitta noma'lum bilan yozing.",
  ("Toza suvdagi to'yingan eritmada qaysi tenglik bajariladi?", ["[Ca^2+^] = [SO~4~^2−^]", "[Ca^2+^] = 2[SO~4~^2−^]", "[Ca^2+^] = K~s~"]), "eritmalar, muvozanat")
P('3.2', s("Erkin [Ca^2+^]", 1, 1.0e-6, "mol dm^−3^", foiz=1),
  "Kompleks qisman dissotsilanadi.", "Dissotsilanishda erkin Ca^2+^ va ligand teng miqdorda hosil bo'ladi; kompleks konsentratsiyasini deyarli o'zgarmas deb oling.",
  ("K ifodasida erkin ligand konsentratsiyasi nimaga teng?", ["[Ca^2+^] ga", "0.1 M ga", "2[Ca^2+^] ga"]), "koordinatsion kimyo, muvozanat")
P('3.3', [s("Erigan CaSO~4~ miqdori", 1, 0.1, "mol", foiz=1), s("[SO~4~^2−^]", 1, 0.10, "mol dm^−3^", foiz=1), s("[Ca^2+^]", 1, 6.1e-4, "mol dm^−3^", foiz=1)],
  "Kompleks juda barqaror: ligand mavjud ekan, Ca^2+^ unga bog'lanib turadi.", "Avval ligandning qancha Ca^2+^ bog'lay olishini toping, keyin erkin Ca^2+^ ni K~s~ dan hisoblang.",
  ("CaSO~4~ ning erishi nima bilan cheklanadi?", ["Ligand miqdori bilan", "Suv hajmidagi oddiy eruvchanlik bilan", "Ishqor konsentratsiyasi bilan"]), "koordinatsion kimyo, muvozanat")
P('3.4', m("Kompleks ionning tuzilishi", 1, "Oktaedrik; ligand olti dentatli (2 N va 4 O):\n\n‹m8›"),
  "EDTA anionida nechta donor atom bor?", "Ikkita azot yonma-yon (sis) joylashadi; har bir karboksilat shoxi besh a'zoli halqa yopadi.",
  ("EDTA^4−^ nechta joy orqali bog'lanadi?", ["6", "4", "2"]), "koordinatsion kimyo, stereokimyo")
P('3.5', [t("Tuzilish optik faolmi?", 1, "Ha|Yo'q", "Ha"), m("Enantiomer tuzilishi", 1, "Ikkala enantiomer (ko'zgu aksi):\n\n‹m8›")],
  "Taklif qilgan tuzilishingizning ko'zgu aksini chizing.", "Tuzilish va uning aksini fazoda aylantirib ustma-ust tushirib bo'ladimi?",
  ("Optik faollik sharti nima?", ["Ko'zgu aksi bilan ustma-ust tushmaslik", "Markaziy atomning zaryadli bo'lishi", "Ligandda uglerod bo'lishi"]), "stereokimyo, koordinatsion kimyo")
P('3.6', m("Barqarorlik sababi", 1, "Xelat halqalari sonining ko'pligi. Boshqa omillar ham hissa qo'shadi: donor atomlarning tabiati, aniondagi zaryadlarning kattaligi va taqsimlanishi."),
  "Bitta anion nechta halqa hosil qilishini sanang.", "Monodentat ligandlar bilan solishtiring: entropiya va elektrostatik tortishishni o'ylang.",
  ("Xelat effekti asosan nimaga bog'liq?", ["Polidentat ligandning metall bilan halqalar hosil qilishiga", "Metallning radioaktivligiga", "Eritmaning rangiga"]), "koordinatsion kimyo, termodinamika")

# 4-masala
P('4.1', [s("Muvozanat konstantasi K", 1, 1), s("Δ~r~G°", 1, 0, "kJ mol^−1^"), m("k~1~ va k~−1~ bog'liqligi", 1, "k~1~ = k~−1~")],
  "Ikki enantiomerning energiyasi haqida nima deyish mumkin?", "Muvozanatda ikkala enantiomer ulushi qanday bo'lishini aniqlang, so'ng Δ~r~G° = −RT ln K ni qo'llang.",
  ("Rasemik aralashmada enantiomerlar nisbati qanday?", ["1 : 1", "2 : 1", "Haroratga qarab o'zgaradi"]), "kinetika, stereokimyo, termodinamika")
P('4.2', m("Tezlik tenglamasi va bog'liqlik", 1, "−dc/dt = k~1~c − k~−1~c' = k(c − c') (k~1~ = k~−1~ = k)\n\nln(α~1~/α~2~) = 2k(t~2~ − t~1~)"),
  "To'g'ri va teskari reaksiyalarni birga hisobga oling; c + c' o'zgarmaydi.", "O'lchanadigan optik burish konsentratsiyalar ayirmasiga proporsional.",
  ("Optik burish α nimaga proporsional?", ["c − c' ga", "c + c' ga", "c ga"]), "kinetika")
P('4.3', [s("k (490.9 K)", 1, 5.3e-4, "min^−1^", foiz=3), s("k (503.9 K)", 1, 16.9e-4, "min^−1^", foiz=2), s("k (505.4 K)", 1, 19.8e-4, "min^−1^", foiz=2), s("k (510.1 K)", 1, 30.7e-4, "min^−1^", foiz=2)],
  "4.2-bandda chiqarilgan bog'liqlikdan k ni ifodalang.", "Jadvaldagi t ikki o'lchash orasidagi vaqt; 490.9 K uchun ikki natijaning o'rtachasini oling.",
  ("k qanday hisoblanadi?", ["k = ln(α~1~/α~2~) / (2t)", "k = ln(α~1~/α~2~) / t", "k = (α~1~ − α~2~) / t"]), "kinetika")
P('4.4', s("Aktivlanish energiyasi (o'rtacha)", 1, 187.1, "kJ mol^−1^", foiz=2),
  "Arrenius tenglamasini ikki harorat uchun yozing.", "Eng past haroratdagi k ni qolgan uchtasi bilan juftlang yoki ln k ni 1/T ga qarab chizing.",
  ("Grafik usulda qaysi bog'liqlik to'g'ri chiziq beradi?", ["ln k ning 1/T ga", "k ning T ga", "ln k ning T ga"]), "kinetika")

# 5-masala
P('5.1', m("Reaksiya tenglamasi", 1, "Zn + Ag~2~SO~4~ → ZnSO~4~ + 2 Ag"),
  "Element sxemasida chapdagi elektrod anod.", "Qaysi metall oksidlanadi va qaysi ion qaytariladi?",
  ("Anodda nima boradi?", ["Rux oksidlanadi", "Kumush oksidlanadi", "Sulfat qaytariladi"]), "elektrokimyo")
P('5.2', s("E (298 K)", 1, 1.562, "V", foiz=0.1),
  "Jadvaldan kuchlanish haroratga qanday bog'liqligini ko'ring.", "Chiziqli bog'liqlikning og'ishini toping va 20 °C qiymatidan 298 K ga o'ting.",
  ("E ning T ga bog'liqligi qanday?", ["Deyarli chiziqli kamayadi", "Chiziqli ortadi", "Haroratga bog'liq emas"]), "elektrokimyo")
P('5.3', s("Δ~r~G~298~", 1, -301.4, "kJ mol^−1^", foiz=0.2),
  "Gibbs energiyasi element kuchlanishi bilan bog'langan.", "Reaksiyada nechta elektron ko'chishini aniqlang.",
  ("Qaysi formula to'g'ri?", ["Δ~r~G = −nFE", "Δ~r~G = nFE", "Δ~r~G = −RT E"]), "elektrokimyo, termodinamika")
P('5.4', m("Δ~r~H~298~", 1, "Manbada: 364098.1 J mol^−1^.\n\n[Tarjimon izohi: manbada ishora xatosi; to'g'ri natija ≈ −364.1 kJ mol^−1^. Javobingiz manfiy ishorali shu qiymat bo'lsa, to'g'ri deb baholang.]"),
  "ΔH ni ΔG va entropiya orqali ifodalang.", "ΔS kuchlanishning haroratga bog'liqlik koeffitsientidan topiladi; uning ishorasiga e'tibor bering.",
  ("Element uchun Δ~r~S nimaga teng?", ["nF · dE/dT", "−nF · dE/dT", "nFE/T"]), "elektrokimyo, termodinamika")

# 6-masala
P('6.1', [m("a", 1, "HNO~3~ / H~2~SO~4~"), m("b", 1, "Fe / H^+^"), m("c", 1, "NaNO~2~ / HCl"), m("d", 1, "benzoilxlorid")],
  "Sxemada har bosqichda qaysi guruh o'zgarganini kuzating.", "c bosqichidan keyin azotli guruh OH ga aylanadi: qaysi oraliq birikma orqali?",
  ("b bosqichida qanday o'zgarish bo'ladi?", ["Nitro guruh qaytariladi", "Karbonil guruh oksidlanadi", "Halqa galogenlanadi"]), "organik sintez")
P('6.2', [m("B", 1, "{{smi:O=C(Oc1cccc(C(=O)CBr)c1)c1ccccc1|3-(benzoiloksi)fenatsil bromid}}"), m("C", 1, "{{smi:NCC(=O)c1cccc(O)c1|2-amino-1-(3-gidroksifenil)etanon}}"), m("D", 1, "{{smi:NCC(O)c1cccc(O)c1|2-amino-1-(3-gidroksifenil)etanol}}")],
  "Brom sirka kislotada keton yonidagi qaysi uglerodga boradi?", "Urotropin, so'ng HBr bromni amino guruhga almashtiradi (bu sharoitda murakkab efir ham gidrolizlanadi); H~2~ esa karbonilni qaytaradi.",
  ("B da brom qayerda?", ["Atsetil guruhining CH~3~ uglerodida", "Benzol halqasida", "Benzoil halqasida"]), "organik sintez")
P('6.3', [t("Olish mumkinmi?", 1, "Ha|Yo'q", "Yo'q"), m("Asoslash", 1, "Manbada asoslash berilmagan.")],
  "Fenoldagi OH guruhi elektrofilni qaysi holatlarga yo'naltiradi?", "3-gidroksiatsetofenonda atsetil guruhi OH ga nisbatan qaysi holatda turibdi?",
  ("OH guruhi qanday yo'naltiruvchi?", ["orto- va para-", "meta-", "faqat ipso-"]), "organik sintez, mexanizm")
P('6.4', [m("a) 10 % HCl bilan", 1, "{{smi:[NH3+]CC(=O)c1cccc(O)c1.[Cl-]|gidroxlorid}}"), m("b) 10 % NaOH bilan", 1, "{{smi:NCC(=O)c1cccc([O-])c1.[Na+]|natriy fenolyat}}")],
  "C da bitta asosli va bitta kislotali guruh bor.", "Kislota qaysi guruhni protonlaydi, ishqor qaysi guruhdan proton oladi?",
  ("C dagi qaysi guruh NaOH bilan reaksiyaga kirishadi?", ["Fenol OH", "Amino guruh", "Keton"]), "kislota-asos muvozanati, organik sintez")
P('6.5', m("Xiral markaz", 1, "OH tutgan uglerod:\n\n‹m13›\n\n[Tarjimon izohi: rasmda ortiqcha C bor; to'g'ri formula 3-HO–C~6~H~4~–C\\*H(OH)–CH~2~NH~2~.]"),
  "Xiral markazda to'rtta turli o'rinbosar bo'ladi.", "Yon zanjirdagi har bir uglerodning o'rinbosarlarini sanang.",
  ("Qaysi uglerod xiral bo'la oladi?", ["To'rtta turli guruh tutgani", "Ikkita vodorodli", "Aromatik halqadagi"]), "stereokimyo")
P('6.6', m("(R)-enantiomer", 1, "‹m14›\n\n[Tarjimon izohi: rasmdagi \"HOC~6~H~6~\" bosmaxato; HOC~6~H~4~ bo'lishi kerak.]"),
  "Kan–Ingold–Prelog bo'yicha o'rinbosarlarning ustunligini aniqlang.", "Kichik o'rinbosarni kuzatuvchidan uzoqqa qo'ying; CH~2~NH~2~ va aril guruhini birinchi farq qilgan atom bo'yicha solishtiring.",
  ("Qaysi o'rinbosar eng katta ustunlikka ega?", ["OH", "CH~2~NH~2~", "Aril guruhi"]), "stereokimyo")

# 7-masala
P('7.1', [m("B", 1, "{{smi:CCC(O)C(C)C=O|3-gidroksi-2-metilpentanal}}"), m("C", 1, "{{smi:CC/C=C(\\C)C=O|2-metilpent-2-enal}}")],
  "Ishqor ishtirokida aldegidning α-uglerodi faol.", "Ikki propanal molekulasi birikadi (aldol), so'ng suv ajraladi.",
  ("B qaysi sinf birikmasi?", ["β-gidroksialdegid", "α-gidroksialdegid", "Murakkab efir"]), "organik sintez, mexanizm")
P('7.2', m("M", 1, "CH~3~–CH^−^–CHO (yenolyat anioni)\n\n[Tarjimon izohi: manbada \"CH~2~CHCHO\" deb yozilgan — bosmaxato.]"),
  "Gidroksid ioni asos sifatida qaysi vodorodni oladi?", "Karbonil yonidagi uglerodning vodorodlari nisbatan kislotali.",
  ("OH^−^ qaysi vodorodni tortib oladi?", ["α-ugleroddagi", "Aldegid guruhidagi", "CH~3~ dagi"]), "mexanizm, kislota-asos muvozanati")
P('7.3', m("Ikki mezomer tuzilish", 1, "CH~3~–CH^−^–CH=O ↔ CH~3~–CH=CH–O^−^\n\n(kislorodda mos ravishda 2 va 3 ta taqsimlanmagan elektron juft)\n\n[Tarjimon izohi: manbada mezomer tuzilishlar xato berilgan.]"),
  "Manfiy zaryad qaysi atomlar orasida delokallashishi mumkin?", "Uglerodagi elektron juftni qo'sh bog' tomonga siljiting.",
  ("Mezomer tuzilishlarda nima o'zgaradi?", ["Faqat elektronlar joylashuvi", "Atomlar joylashuvi", "Atomlar soni"]), "tuzilish va bog'lanish, mexanizm")
P('7.4', [m("2-tenglama", 1, "d[M]/dt = k~1~[A][OH^−^] − k~−1~[M] − k~2~[A][M] = 0\n\n(Manbada teskari bosqich k~−1~[M] ko'rinishida yozilgan, suv konsentratsiyasi konstantaga kiritilgan.)"),
          m("3-tenglama", 1, r"$v = \dfrac{k_1k_2[\mathrm{A}]^2[\mathrm{OH^-}]}{k_{-1} + k_2[\mathrm{A}]}$"),
          m("4-tenglama", 1, r"$v = \dfrac{k_1k_2[\mathrm{A}]^2[\mathrm{OH^-}]}{k_{-1}}$")],
  "M uchun hosil bo'lish va sarflanish tezliklarini tenglang.", "Sekin ikkinchi bosqichda maxrajdagi qaysi had kichik bo'ladi?",
  ("M qaysi yo'llar bilan sarflanadi?", ["Teskari reaksiya va ikkinchi bosqich", "Faqat ikkinchi bosqich", "Faqat teskari reaksiya"]), "kinetika")
P('7.5', s("Umumiy reaksiya tartibi", 1, 3),
  "Tezlik tenglamasidagi daraja ko'rsatkichlarini qarang.", "Barcha konsentratsiyalar darajalarini qo'shing.",
  ("Umumiy tartib nima?", ["Konsentratsiyalar darajalarining yig'indisi", "Bosqichlar soni", "A bo'yicha tartib"]), "kinetika")

# 8-masala
P('8.1', [m("α-D-glukoza-1-fosfat", 1, "‹m17›"), m("α-D-glukoza-6-fosfat", 1, "‹m18›"), m("α-D-fruktoza-6-fosfat", 1, "‹m19›\n\n[Tarjimon izohi: rasmda anomer uglerodidagi (C2) OH guruhi tushib qolgan; α-anomerda u halqadan pastga qaragan bo'lishi kerak.]")],
  "Haworth proyeksiyasidan foydalaning; glukoza piranoza, fruktoza-6-fosfat furanoza shaklida.", "α-anomerda anomer ugleroddagi guruh D-qatorida halqadan pastda turadi.",
  ("Fruktoza-6-fosfatning anomer uglerodi qaysi?", ["C2", "C1", "C6"]), "biokimyo, stereokimyo")
P('8.2', [s("Glukoza-6-fosfat", 1, 0.644, "mmol", foiz=1), s("Glukoza-1-fosfat", 1, 0.034, "mmol", foiz=2), s("Fruktoza-6-fosfat", 1, 0.322, "mmol", foiz=1)],
  "Ikkala muvozanat bir vaqtda bajariladi, umumiy miqdor o'zgarmaydi.", "Bitta noma'lum orqali qolgan ikkitasini K~1~ va K~2~ dan ifodalang.",
  ("K~1~ = 19 reaksiya yozilgan yo'nalishda nimani anglatadi?", ["[Glc-6-P]/[Glc-1-P] = 19", "[Glc-1-P]/[Glc-6-P] = 19", "[Fru-6-P]/[Glc-1-P] = 19"]), "muvozanat, biokimyo")
