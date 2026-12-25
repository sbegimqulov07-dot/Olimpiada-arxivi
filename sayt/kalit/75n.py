MANBA = "Yechimlar — 7-IChO (Vesprem, 1975) rasmiy yechimlarining o'zbekcha tarjimasi."
BALL_RASMIY = False

# 1-masala
P('1.1', s("Kristallanadigan achchiqtosh massasi", 1, 18.0, "g", foiz=1),
  "Suvsiz tuz bo'yicha massa balansi tuzing: tuz eritmadan faqat kristallogidrat tarkibida chiqib ketadi.", "Kristallogidratdagi suvsiz tuzning massa ulushini toping; qolgan eritma yana to'yingan bo'ladi.",
  ("Bug'latish va kristallanishdan keyin qolgan eritma qanday bo'ladi?", ["20 °C da to'yingan, ya'ni tarkibi avvalgidek", "To'yinmagan", "Kristallogidrat bilan bir xil tarkibli"]), "eritmalar, stexiometriya")

# 2-masala
P('2.1', [s("w(Al)", 1, 61.82, "%", foiz=1), s("w(Zn)", 1, 21.18, "%", foiz=2), s("w(Si)", 1, 11.97, "%", foiz=2), s("w(Cu)", 1, 5.03, "%", foiz=3)],
  "Har bir metall (va kremniy) kislotada va ishqorda qanday o'zini tutadi?", "Ikki tajribada ajralgan H~2~ ni bir xil massaga keltirib solishtiring; farq faqat bitta elementga tegishli. So'ng qoldiq massasidan foydalaning.",
  ("Qaysi element NaOH da eriydi, lekin HCl da erimaydi?", ["Si", "Cu", "Zn"]), "analitik kimyo, stexiometriya")

# 3-masala
P('3.1', [m("Cr^3+^ ni oksidlash tenglamasi", 1, "10 OH^−^ + 2 Cr^3+^ + 3 H~2~O~2~ → 2 CrO~4~^2−^ + 8 H~2~O"),
          m("Xromatni qaytarish tenglamasi", 1, "8 H^+^ + 3 Fe^2+^ + CrO~4~^2−^ → 3 Fe^3+^ + Cr^3+^ + 4 H~2~O"),
          m("Permanganat tenglamasi", 1, "8 H^+^ + 5 Fe^2+^ + MnO~4~^−^ → 5 Fe^3+^ + Mn^2+^ + 4 H~2~O"),
          s("w(Cr)", 1, 9.01, "%", foiz=1), s("w(Cu)", 1, 60.4, "%", foiz=1), s("w(Ag)", 1, 30.6, "%", foiz=1.5)],
  "Xrom miqdori qayta titrlashdan, mis bilan kumush miqdori elektroliz zaryadidan topiladi.", "Alikvotlar butun namunaning qanday qismi ekanini hisobga oling; zaryadning bir qismi xromga ketadi, qolgani uchun massa va zaryad tenglamalarini tuzing.",
  ("Elektrolizda uch metall uchun bir moliga necha mol elektron kerak (Ag, Cu, Cr)?", ["1, 2, 3", "1, 2, 6", "2, 2, 3"]), "analitik kimyo, elektrokimyo")

# 4-masala
P('4.1', s("Suyultirish necha marta (c~1~/c~2~)", 1, 117.6, "", foiz=0.5),
  "Ionlanish konstantasi suyultirishda o'zgarmaydi.", "Massa ulushi va zichlikdan c~1~ ni, pH dan α~1~ ni toping; so'ng α va 10α uchun Ostvald ifodalarini tenglang.",
  ("Kuchsiz kislota uchun Ostvaldning suyultirish qonuni (aniq shakli) qaysi?", ["K = α^2^c / (1 − α)", "K = αc / (1 − c)", "K = α^2^ / c"]), "kislota-asos muvozanati")

# 5-masala
P('5.1', [m("Aldegidlarni hisoblash bilan aniqlash", 1, "n(Ag) = 4.35 / 107.87 = 0.04033 mol; n(A) + n(B) = 0.02017 mol (manbada har ikki aldegid 1 molidan 2 mol Ag beradi deb olingan). 2 g eritmada m(A) = 0.39 g, m(B) = 0.32 g; M(A) = 30 g mol^−1^, M(B) = 44 g mol^−1^. A — formaldegid (metanal), B — atsetaldegid (etanal).\n\n[Tarjimon izohi: aslida formaldegid 4 mol Ag beradi, lekin shartdagi son 2 mol Ag farazi bilan tuzilgan. Buni payqab, A — metanal, B — etanal degan bo'lsangiz yoki ziddiyatni ko'rsatgan bo'lsangiz, o'zingizni jazolamang.]")],
  "Gomologik qatorda qo'shni aldegidlarning molyar massalari qanchaga farq qiladi?", "Masala muallifi har bir aldegid uchun 2 mol Ag olgan; 2 g aralashmadagi har bir aldegid massasini toping va bitta noma'lumli tenglama tuzing.",
  ("2 g eritmadagi A aldegid massasi qanday topiladi?", ["2 g ni umumiy eritmadagi A ning massa ulushiga (23/119) ko'paytirib", "2 g ni 0.23 ga ko'paytirib", "2 g ni 23/100 + 19/100 ga ko'paytirib"]), "organik sintez, stexiometriya")
P('5.2', m("A va B ning tuzilish formulalari", 1, "A — formaldegid HCHO, B — atsetaldegid CH~3~CHO:\n\n‹m1›"),
  "Oldingi banddagi molyar massalarga qaysi aldegidlar mos keladi?", "Aldegid guruhini to'liq (C=O va C–H bog'lari bilan) yozing.",
  ("Aldegid guruhi qanday tuzilgan?", ["Uglerod O bilan qo'sh bog', H bilan oddiy bog' hosil qiladi", "Uglerod OH guruhi bilan oddiy bog' hosil qiladi", "Kislorod ikki uglerod orasida turadi"]), "organik sintez, tuzilish va bog'lanish")

# 6-masala
P('6.1', [s("a) Yodning o'zgargan qismi (1 : 1)", 1, 80.7, "%", foiz=0.5), s("b) Yodning o'zgargan qismi (2 : 1)", 1, 95.1, "%", foiz=0.5)],
  "Reaksiyada gaz mollari soni o'zgarmaydi, shuning uchun hajm qisqarib ketadi.", "Yodning o'zgargan ulushini α deb, muvozanat miqdorlarini yozing va K ifodasiga qo'ying.",
  ("1 : 1 aralashma uchun K ifodasi qaysi?", ["4α^2^ / (1 − α)^2^", "α^2^ / (1 − α)^2^", "2α / (1 − α)^2^"]), "muvozanat")
P('6.2', s("Bir mol yodga kerakli H~2~", 1, 6.59, "mol", foiz=1),
  "Endi ulush ma'lum, noma'lum — vodorodning boshlang'ich miqdori.", "Har bir moddaning muvozanat miqdorini vodorodning boshlang'ich miqdori orqali yozib, K ga qo'ying.",
  ("Bir mol yodning 99 % i reaksiyaga kirishsa, necha mol HI hosil bo'ladi?", ["1.98 mol", "0.99 mol", "0.495 mol"]), "muvozanat")

# 7-masala
P('7.1', [m("A, B va C", 1, "A — siklogeksan, B — siklogeksanol, C — siklogeksanon:\n\n‹m4›"),
          m("D", 1, "Adipin kislota HOOC–(CH~2~)~4~–COOH:\n\n‹m2›"),
          m("E", 1, "Siklopentanon: {{smi:O=C1CCCC1|siklopentanon}}")],
  "D polikondensatsion tola xomashyosi va C~6~H~10~O~4~ tarkibli: qanday modda?", "D dan orqaga qarab keton C ni, undan uglevodorod A ni toping; E da C ga nisbatan bitta CH~2~ kam.",
  ("Halqali keton nitrat kislota bilan oksidlanganda odatda nima hosil bo'ladi?", ["Halqa uzilib, dikarbon kislota", "Halqali efir", "Aromatik birikma"]), "organik sintez, polimerlar")

# 8-masala
V = ["C~2~H~4~", "N~2~H~4~", "H~2~O~2~", "H~2~F~2~"]
P('8.a', [t("Ikkita bir xil atom orasida kovalent bog' bor", 1, V, V[0:3], kop=True), t("Molekulada qo'sh bog' bor", 1, V, [V[0]], kop=True),
          t("Molekula yassi", 1, V, [V[0], V[3]], kop=True), t("Molekula qutbli", 1, V, V[1:4], kop=True),
          t("Molekulada vodorod bog' ham bor", 1, V, [V[3]], kop=True), t("Suvga nisbatan asos xossalariga ega", 1, V, [V[1]], kop=True)],
  "Har bir molekulaning Lyuis tuzilishini va fazoviy shaklini chizing.", "N va O dagi taqsimlanmagan elektron juftlari shaklga, qutblilikka va asoslikka qanday ta'sir qilishini o'ylang.",
  ("Molekulaning qutbliligi nimaga bog'liq?", ["Bog' dipollarining vektor yig'indisi noldan farqli bo'lishiga", "Faqat qutbli bog' borligiga", "Molekula massasiga"]), "tuzilish va bog'lanish")
P('8.b', [m("Yetishmayotgan so'z", 1, "izoelektron"), m("CO~3~^2−^ dan keyingi (yuqori qator) formula", 1, "CO~2~"), m("CO~3~^2−^ ostidagi formula", 1, "NO~3~^−^"),
          m("C~2~O~4~^2−^ ostidagi formula", 1, "N~2~O~4~"), m("N~2~ ustidagi formula", 1, "C~2~^2−^")],
  "Ustma-ust turgan zarrachalarning elektronlari sonini solishtiring.", "Yuqori qatorda uglerodli, pastkisida azotli zarracha; uglerodni azotga almashtirganda zaryadni moslang.",
  ("Uglerod atomini N^+^ bilan almashtirsak, elektronlar soni qanday o'zgaradi?", ["O'zgarmaydi", "Bittaga ortadi", "Bittaga kamayadi"]), "tuzilish va bog'lanish")
