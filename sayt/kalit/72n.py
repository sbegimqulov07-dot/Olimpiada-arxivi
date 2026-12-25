MANBA = "Yechimlar — 4-IChO (Moskva, 1972) rasmiy yechimlarining o'zbekcha tarjimasi."
BALL_RASMIY = False

P('1.1', [m("HCl bilan reaksiya", 1, "Mg + 2 HCl → MgCl~2~ + H~2~ (ekvivalent massa 12 g/mol)"),
          m("NaOH eritmasi bilan reaksiya", 1, "Si + 2 NaOH + H~2~O → Na~2~SiO~3~ + 2 H~2~ (ekvivalent massa 7 g/mol)"),
          m("Qizdirishda hosil bo'ladigan birikma", 1, "2 Mg + Si → Mg~2~Si"),
          m("Silitsidning xlorid kislota bilan reaksiyasi", 1, "Mg~2~Si + 4 HCl → 2 MgCl~2~ + SiH~4~"),
          m("Gazning kislorod bilan reaksiyasi (bosim hisobi bilan)", 1, "SiH~4~ + 2 O~2~ → SiO~2~ + 2 H~2~O; O~2~ 0.0446 mol dan 0.0046 mol qoladi, p~2~ ≈ 0.1 p~1~")],
  "Har bir tajribada reaksiyaga kirishgan massa va ajralgan vodorod hajmidan ekvivalent massani toping.",
  "Qaysi element ishqorda eriydi-yu, kislotada erimaydi? Uchinchi tajribadagi birikma ikkala elementdan tashkil topadi.",
  ("HCl bilan tajribada reaksiyaga kirishgan element massasi qanday topiladi?", ["1.52 g dan erimagan qoldiq massasini ayirib", "Erimagan qoldiq massasining o'zi", "1.52 g ning yarmi"]), "elementlar kimyosi, stexiometriya")

P('2.1', s("7.3 % li HCl hajmi", 1, 68, "cm^3^", foiz=1),
  "Avval uch moddaning har birining miqdorini toping: suv, temir va massaning ortishi uchta tenglama beradi.",
  "Fe~2~O~3~ erishidan hosil bo'lgan Fe^3+^ metall temir bilan ham reaksiyaga kirishishini unutmang.",
  ("CuSO~4~ eritmasida massa ortishi nimaga bog'liq?", ["Faqat metall temir miqdoriga", "FeO miqdoriga", "Barcha temir atomlari miqdoriga"]), "stexiometriya, eritmalar")
P('2.2', s("Gaz hajmi (n. sh.)", 1, 0.448, "dm^3^", foiz=1),
  "Temirning hammasi ham vodorod ajratmaydi.",
  "Fe^3+^ ni qaytarishga sarflangan temirni ayiring.",
  ("Metall temirning bir qismi nimaga sarflanadi?", ["Fe^3+^ ni Fe^2+^ gacha qaytarishga", "FeO ni qaytarishga", "Suv bilan reaksiyaga"]), "stexiometriya, gazlar")

P('3.1', s("Elektrolizdan keyingi NaCl ning massa ulushi", 1, 12.72, "%", foiz=0.5),
  "Elektrodlar misdan: anodda hosil bo'lgan mahsulot keyin nima bilan reaksiyaga kirishadi?",
  "Tuz miqdori o'zgaradimi-yo'qmi aniqlang, so'ng eritmadan qancha suv ketganini katoddagi gazdan hisoblang.",
  ("1 mol H~2~ ajralganda qancha suv sarflanadi?", ["2 mol", "1 mol", "0.5 mol"]), "elektrokimyo, eritmalar")

P('4.1', s("Oxirgi harorat", 1, 24, "°C", foiz=1),
  "Birinchi aralashtirishdan 1 mol suv hosil bo'lishidagi issiqlik effektini toping.",
  "Ikkinchi bosqichni ikkiga bo'ling: avval ikki eritmani aralashtirish, keyin neytrallanish issiqligi.",
  ("Birinchi aralashtirishdan keyin eritmada qaysi reagent ortib qoladi?", ["NaOH", "HCl", "Hech qaysi"]), "termodinamika, eritmalar")
P('4.2', s("Quruq qoldiq massasi", 1, 3.55, "g", foiz=1),
  "Bug'latishda uchuvchan modda chiqib ketishi mumkin.",
  "Ortib qolgan ishqor sulfat kislota bilan nordon tuz beradi; qizdirishda u NaCl bilan ta'sirlashadi.",
  ("NaCl va NaHSO~4~ bug'latilganda qaysi modda uchib ketadi?", ["HCl", "H~2~SO~4~", "Cl~2~"]), "stexiometriya, eritmalar")

P('5.1', m("Uglevodorodning tuzilish formulasi", 1, "2,2-dimetilpropan: ‹y2›"),
  "Havoga nisbatan zichlikdan bromli mahsulotning molyar massasini toping.",
  "Bitta brom atomi kirgan mahsulotni ko'ring; faqat bitta izomer hosil bo'lishi uchun molekuladagi vodorodlar qanday bo'lishi kerak?",
  ("Faqat bitta monobrom hosila bo'lishi nimani anglatadi?", ["Barcha vodorod atomlari ekvivalent", "Molekulada qo'sh bog' bor", "Molekula chiziqli"]), "tuzilish va bog'lanish, stereokimyo")

P('6.1', [m("A", 1, "Malein kislota: {{smi:OC(=O)/C=C\\C(O)=O|malein kislota}}"),
          m("B", 1, "Dietil maleinat: {{smi:CCOC(=O)/C=C\\C(=O)OCC|dietil maleinat}}"),
          m("C", 1, "Bromqahrabo kislota: {{smi:OC(=O)CC(Br)C(O)=O|2-brombutandiy kislota}}"),
          m("D", 1, "Olma kislota: {{smi:OC(=O)CC(O)C(O)=O|2-gidroksibutandiy kislota}}")],
  "Har bir modda uchun massa ulushlaridan eng oddiy formulani chiqaring.",
  "D ning ishqor bilan titrlanishidan molyar massani toping; A qizdirilganda suv ajratishi karboksil guruhlarining joylashuvini ko'rsatadi.",
  ("A qizdirilganda oson suv ajratishi nimani ko'rsatadi?", ["Ikki karboksil guruhi qo'sh bog'ning bir tomonida (sis)", "Ikki karboksil guruhi trans holatda", "Molekulada gidroksil guruhi borligini"]), "organik sintez, stereokimyo")
P('6.2', m("Reaksiya tenglamalari (A → B, A → C → D, D + KOH, A ning qizdirilishi)", 1,
           "HOOC–CH=CH–COOH + 2 C~2~H~5~OH → C~2~H~5~OOC–CH=CH–COOC~2~H~5~ + 2 H~2~O; A + HBr → HOOC–CH~2~–CHBr–COOH; C + H~2~O → HOOC–CH~2~–CH(OH)–COOH + HBr; D + 2 KOH → KOOC–CH~2~–CH(OH)–COOK + 2 H~2~O; A → malein angidrid + H~2~O"),
  "Har bir o'zgarishda qaysi funksional guruh o'zgarishini aniqlang.",
  "Efirlanish, HBr ning birikishi, galogenning gidroksilga almashinishi, neytrallash va degidratlanish.",
  ("C dan D ga o'tish qanday reaksiya?", ["Bromning gidroksil guruhiga almashinishi", "Qaytarilish", "Eliminirlanish"]), "organik sintez, mexanizm")
