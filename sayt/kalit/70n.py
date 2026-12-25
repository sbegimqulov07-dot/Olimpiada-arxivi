MANBA = "Yechimlar — 3-IChO (Budapesht, 1970) rasmiy yechimlarining o'zbekcha tarjimasi."
BALL_RASMIY = False

P('1.1', m("Gazning tuzilish formulasi", 1, "Dimetil efir: {{smi:COC|dimetil efir}}"),
  "Zichlikdan molyar massani, yonish mahsulotlaridan esa element tarkibini toping.",
  "C va H massalari yig'indisini namuna massasi bilan solishtiring; chiqqan formulaga ikki izomer mos keladi — qaysi biri gaz?",
  ("Birikmada kislorod bor-yo'qligi qanday aniqlanadi?", ["C va H massalari yig'indisini namuna massasi bilan solishtirib", "Sarflangan suv massasidan", "Zichlikning o'zidan"]), "stexiometriya, tuzilish va bog'lanish")

P('2.1', s("Na~2~CO~3~ ga to'g'ri keladigan suv molekulalari soni (A)", 1, 10, ""),
  "Ajralgan gaz miqdori soda miqdorini beradi.",
  "Kristallogidratning molyar massasini toping va undan suvsiz tuz massasini ayiring.",
  ("1 mol Na~2~CO~3~ ortiqcha kislota bilan necha mol CO~2~ beradi?", ["1 mol", "2 mol", "0.5 mol"]), "stexiometriya, gazlar")
P('2.2', [t("Ikkala namunaning tarkibi bir xilmi?", 1, ["Ha, bir xil", "Yo'q, har xil"], "Ha, bir xil", oz=True),
          s("B namunada bir Na~2~CO~3~ ga to'g'ri keladigan suv molekulalari soni", 1, 10, "")],
  "Teskari titrlash: kislotaning ortiqchasini ayirib tashlang.",
  "Normallikni mol miqdoriga o'tkazishda sulfat kislota ikki asosli ekanini hisobga oling.",
  ("Soda bilan reaksiyaga kirishgan H~2~SO~4~ qanday topiladi?", ["Umumiy kislotadan NaOH neytrallagan qismini ayirib", "NaOH miqdoriga teng deb", "Umumiy kislota miqdorining o'zi"]), "analitik kimyo, stexiometriya")

P('3.1', [s("CO, hajm %", 1, 8, "%", foiz=1), s("H~2~O, hajm %", 1, 28, "%", foiz=1), s("CO~2~, hajm %", 1, 32, "%", foiz=1), s("H~2~, hajm %", 1, 32, "%", foiz=1),
          s("CO, massa %", 1, 10.2, "%", foiz=1), s("H~2~O, massa %", 1, 22.9, "%", foiz=1), s("CO~2~, massa %", 1, 64.0, "%", foiz=1), s("H~2~, massa %", 1, 2.9, "%", foiz=2)],
  "Qulaylik uchun 1 mol CO oling.",
  "Muvozanatdagi har bir moddaning mol miqdorini yozing; hajm ulushi mol ulushiga teng, massa uchun molyar massaga ko'paytiring.",
  ("Reaksiyada gazlarning umumiy mol soni qanday o'zgaradi?", ["O'zgarmaydi", "Ortadi", "Kamayadi"]), "muvozanat, gazlar")

P('4.1', t("Ikkinchi ishqoriy metall qaysi?", 1, ["Litiy", "Natriy", "Kaliy", "Seziy"], "Litiy", oz=True),
  "Vodorod hajmidan metallarning umumiy mol miqdorini toping.",
  "O'rtacha molyar massa ikki metallning molyar massalari orasida yotadi.",
  ("Ikki metall aralashmasining o'rtacha molyar massasi qayerda bo'ladi?", ["Ikkala metall molyar massalari orasida", "Har doim kichigidan kichik", "Ikkalasining yig'indisiga teng"]), "elementlar kimyosi, stexiometriya")
P('4.2', [s("Rb, massa %", 1, 76, "%", foiz=1), s("Ikkinchi metall, massa %", 1, 24, "%", foiz=2.5)],
  "Ikki noma'lum mol miqdori uchun ikkita tenglama tuzing.",
  "Biri umumiy mol miqdori, ikkinchisi umumiy massa bo'yicha.",
  ("Qaysi ikki tenglama kerak?", ["Mollar yig'indisi va massalar yig'indisi", "Faqat massalar yig'indisi", "Mollar nisbati 1 : 1"]), "stexiometriya")

P('5.1', s("Kristallanib tushadigan CuSO~4~·5H~2~O massasi", 1, 32.9, "g", foiz=1),
  "CuSO~4~ bo'yicha massa balansini tuzing: boshlang'ich eritma = kristallar + to'yingan eritma.",
  "Uchta massa ulushini hisoblang: issiq eritma, 20 °C dagi to'yingan eritma va kristallogidrat.",
  ("100 g suvda 20.9 g eriydigan tuzning to'yingan eritmadagi massa ulushi nimaga teng?", ["20.9 / 120.9", "20.9 / 100", "20.9 / 79.1"]), "eritmalar, stexiometriya")

P('6.1', s("Metallning nisbiy atom massasi", 1, 54.95, "", foiz=0.5),
  "Ikkala oksid uchun metall va kislorod atomlari nisbatini yozing.",
  "Ikki nisbatni bir-biriga bo'ling: noma'lum atom massasi qisqarib ketadi.",
  ("Ikki tenglamani bo'lganda nima qisqaradi?", ["Metallning atom massasi", "Kislorodning massa ulushi", "Oksidlanish darajalari"]), "stexiometriya, elementlar kimyosi")
