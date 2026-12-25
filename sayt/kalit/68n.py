MANBA = "Yechimlar — 1-IChO (Praga, 1968) rasmiy yechimlarining o'zbekcha tarjimasi."
BALL_RASMIY = False

P('1.1', [s("Boshlang'ich aralashmadagi Cl~2~, hajm %", 1, 75, "%"), s("Boshlang'ich aralashmadagi H~2~, hajm %", 1, 25, "%")],
  "H~2~ + Cl~2~ reaksiyasida gazlarning umumiy hajmi o'zgaradimi?",
  "30 hajm HCl hosil bo'lishi uchun har bir reagentdan qancha sarflanganini toping va uni qolgan miqdorga qo'shing.",
  ("30 hajm HCl uchun necha hajm H~2~ sarflanadi?", ["15", "30", "60"]), "stexiometriya, gazlar")
P('1.2', m("Xlor, vodorod va vodorod xloridning olinishi", 1, "Cl~2~ va H~2~: NaCl ning suvli eritmasini elektroliz qilib (anodda 2 Cl^−^ − 2 e^−^ → Cl~2~; katodda H~2~, eritmada NaOH). HCl: H~2~ + Cl~2~ → 2 HCl."),
  "Sanoatda ikkita gaz bir vaqtda bitta arzon xomashyodan olinadi.",
  "Osh tuzi eritmasiga elektr toki ta'sirini o'ylang; uchinchi modda shu ikkisidan hosil bo'ladi.",
  ("NaCl eritmasi elektrolizida anodda nima ajraladi?", ["Cl~2~", "H~2~", "Na"]), "elektrokimyo, elementlar kimyosi")

P('2.1', m("Reaksiya tenglamasi", 1, "2 CrCl~3~ + 3 Br~2~ + 16 KOH → 2 K~2~CrO~4~ + 6 KBr + 6 KCl + 8 H~2~O"),
  "Ishqoriy muhitda xrom eng yuqori oksidlanish darajasida qanday ion holida bo'ladi?",
  "Elektron balansi: Cr uch elektron beradi, Br~2~ molekulasi ikkita oladi.",
  ("Ishqoriy muhitda Cr(VI) qaysi shaklda bo'ladi?", ["CrO~4~^2−^", "Cr~2~O~7~^2−^", "Cr^3+^"]), "elementlar kimyosi, stexiometriya")
P('2.2', m("Reaksiya tenglamasi", 1, "5 KNO~2~ + 2 KMnO~4~ + 3 H~2~SO~4~ → 2 MnSO~4~ + K~2~SO~4~ + 5 KNO~3~ + 3 H~2~O"),
  "Kislotali muhitda permanganat nimagacha qaytariladi?",
  "N(III) ikki elektron beradi, Mn(VII) besh elektron oladi.",
  ("Kislotali muhitda MnO~4~^−^ ning qaytarilish mahsuloti qaysi?", ["Mn^2+^", "MnO~2~", "MnO~4~^2−^"]), "elementlar kimyosi, stexiometriya")
P('2.3', m("Reaksiya tenglamasi", 1, "Cl~2~ + Ca(OH)~2~ → CaOCl~2~ + H~2~O (ekvivalent yozuv: 2 Cl~2~ + 2 Ca(OH)~2~ → CaCl~2~ + Ca(ClO)~2~ + 2 H~2~O ham qabul qilinadi)"),
  "Sovuqda xlor disproporsiyalanadi.",
  "Mahsulot — xlorli ohak: unda xlor ikki xil oksidlanish darajasida.",
  ("Sovuq ishqoriy muhitda Cl~2~ qaysi ionlarni beradi?", ["Cl^−^ va ClO^−^", "Cl^−^ va ClO~3~^−^", "Faqat Cl^−^"]), "elementlar kimyosi")

P('3.1', s("Nazariy havo sarfi", 1, 173, "m^3^", foiz=1),
  "Yonadigan har bir komponent uchun kislorod sarfini alohida hisoblang.",
  "100 hajm gazga kerak O~2~ ni jamlang, so'ng havodagi 20 % ulushdan foydalaning.",
  ("Qaysi komponentlar kislorod talab qilmaydi?", ["CO~2~ va N~2~", "CO va H~2~", "CH~4~ va C~2~H~4~"]), "gazlar, stexiometriya")
P('3.2', [s("CO~2~, hajm %", 1, 21.77, "%", foiz=1), s("H~2~O, hajm %", 1, 2.44, "%", foiz=1), s("N~2~, hajm %", 1, 73.95, "%", foiz=1), s("O~2~, hajm %", 1, 1.84, "%", foiz=2)],
  "Mahsulotlar orasida ortiqcha kislorod va havodagi azot ham bor.",
  "100 hajm gaz uchun balans jadvali tuzing: dastlabki CO~2~ va N~2~ ni ham qo'shing.",
  ("Ortib qolgan O~2~ qanday topiladi?", ["Berilgan O~2~ dan sarflanganini ayirib", "Havodagi barcha O~2~ ni olib", "Azot hajmining to'rtdan biri sifatida"]), "gazlar, stexiometriya")

P('4.1', [m("Kislotaning nomi", 1, "Sirka (etan) kislota"), m("Tuzilish formulasi", 1, "{{smi:CC(=O)O|sirka kislota}}")],
  "Bug' zichligi molyar massani beradi.",
  "Ishqor miqdoridan molyar massa asoslilikka bog'liq holda chiqadi; ikkalasini solishtiring.",
  ("Vodorodga nisbatan zichlik 30 bo'lsa, molyar massa qanday topiladi?", ["30 × M(H~2~)", "30 × A(H)", "30 + M(H~2~)"]), "stexiometriya, gazlar")
