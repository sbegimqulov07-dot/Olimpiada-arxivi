MANBA = "Yechimlar — 15-IChO (Timisoara, 1983) rasmiy yechimlarining o'zbekcha tarjimasi."
BALL_RASMIY = False

# 1-masala
P('1.A', [m("a) NH~4~ClO~4~", 1, "4 NH~4~ClO~4~ → 4 HCl + 6 H~2~O + 2 N~2~ + 5 O~2~"),
          m("b) (NH~4~)~2~SO~4~", 1, "3 (NH~4~)~2~SO~4~ → 3 SO~2~ + N~2~ + 4 NH~3~ + 6 H~2~O\n\n[Tarjimon izohi: manbada SO~2~ oldidagi 3 koeffitsienti tushib qolgan.]"),
          m("c) (NH~4~)~2~S~2~O~8~", 1, "2 (NH~4~)~2~S~2~O~8~ → 4 SO~2~ + 2 N~2~ + 8 H~2~O"),
          m("d) NH~4~NO~2~", 1, "NH~4~NO~2~ → N~2~ + 2 H~2~O")],
  "Har bir tuzda anion oksidlovchi xossaga ega yoki ega emasligini aniqlang.", "Oksidlovchi anion ammoniy azotini N~2~ gacha oksidlaydi; elektron balansini tuzing.",
  ("Ammoniy azoti N~2~ ga o'tganda nima bo'ladi?", ["Oksidlanadi", "Qaytariladi", "Oksidlanish darajasi o'zgarmaydi"]), "elementlar kimyosi, stexiometriya")
P('1.Ba', m("To'g'ri variant(lar)", 1, "Manbadagi javob: 1, 2, 3, 4.\n\n[Tarjimon izohi: mazmunan to'g'ri javob — 2-variant. Javobingiz \"2\" bo'lsa, to'g'ri deb baholang.]"),
  "Molyar massa M = ρRT/p formulasi qanday farazga tayanadi?", "Gaz fazasida zarrachalar soni o'zgaradigan jarayonlarni eslang.",
  ("Zichlikdan hisoblangan M nimani aks ettiradi?", ["Gazdagi zarrachalarning o'rtacha molyar massasini", "Faqat bitta atomning massasini", "Suyuqlikning molyar massasini"]), "gazlar")
P('1.Bb', m("To'g'ri variant(lar)", 1, "Manbadagi javob: 1, 2.\n\n[Tarjimon izohi: azeotrop toza modda emas, shuning uchun mazmunan to'g'ri javob — 1-variant. Javobingiz \"1\" bo'lsa, to'g'ri deb baholang.]"),
  "O'zgarmas haroratda qaynash faqat toza moddalarga xosmi?", "Azeotrop aralashmaning tarkibi va qaynash haroratini eslang.",
  ("Azeotrop nima?", ["O'zgarmas haroratda qaynaydigan aralashma", "Toza modda", "Aralashmaydigan ikki qattiq modda"]), "eritmalar")
P('1.C', m("Tenglama", 1, "K~2~Cr~2~O~7~ + 3 SnCl~2~ + 14 HCl → 2 CrCl~3~ + 3 SnCl~4~ + 2 KCl + 7 H~2~O"),
  "Qalay(II) qaytaruvchi; muhit kislotali bo'lishi kerak.", "Cr(+6) → Cr(+3) va Sn(+2) → Sn(+4) elektron balansini tuzing, so'ng xlorni tenglang.",
  ("Qaysi kislota qo'shiladi?", ["HCl", "HNO~3~", "H~2~SO~4~"]), "stexiometriya, elementlar kimyosi")
P('1.Da', s("K~s~", 1, 1.0e-18, "", foiz=3),
  "Hg(I) ioni dimer holida mavjud.", "Eruvchanlikni mol dm^−3^ ga o'tkazing va ionlar konsentratsiyalarini u orqali ifodalang.",
  ("Hg~2~Cl~2~ qanday dissotsilanadi?", ["Hg~2~^2+^ + 2 Cl^−^", "2 Hg^+^ + 2 Cl^−^", "Hg^2+^ + Hg + 2 Cl^−^"]), "eritmalar, muvozanat")
P('1.Db', s("Eruvchanlik (0.01 M NaCl da)", 1, 1.0e-14, "mol dm^−3^", foiz=3),
  "Umumiy ion ta'sirini hisobga oling.", "[Cl^−^] ni NaCl belgilaydi; K~s~ dan [Hg~2~^2+^] ni toping.",
  ("[Cl^−^] nimaga teng deb olinadi?", ["0.01 M", "2s", "s"]), "eritmalar, muvozanat")
P('1.Dc', s("Eritma hajmi", 1, 6.3e7, "dm^3^", foiz=2),
  "1 L toza suvda necha mol tuz erishini 1.D.a dan oling.", "Shu miqdorni NaCl eritmasidagi eruvchanlikka bo'ling.",
  ("Hajm qanday topiladi?", ["V = n / s", "V = s / n", "V = n · s"]), "eritmalar")
P('1.E', t("10 °C da qattiq birikmalar guruhi", 1, "a|b|c|d", "c"),
  "Har bir guruhdagi moddalarning xona haroratiga yaqin agregat holatini eslang.", "Guruhda bitta gaz yoki suyuqlik bo'lsa ham u mos kelmaydi.",
  ("Molekulyar gazlarning suyuqlanish harorati odatda qanday?", ["Juda past", "Juda yuqori", "Xona haroratiga teng"]), "tuzilish va bog'lanish")
P('1.F', t("Kislotali eritma beradigan tuz", 1, "a|b|c|d|e", "b"),
  "Tuz qanday kislota va asosdan hosil bo'lganiga qarang.", "Kation gidrolizlanib H^+^ beradigan tuzni toping.",
  ("Qaysi tuz kationi kislota xossasiga ega?", ["Kuchsiz asos kationi", "Kuchli asos kationi", "Ikkalasi ham"]), "kislota-asos muvozanati")
P('1.G', m("Elektron formulalar", 1, "‹m2›"),
  "Har bir atomning valent elektronlarini sanang.", "Avval ionli va kovalent birikmalarni ajrating; taqsimlanmagan juftlarni ham ko'rsating.",
  ("Qaysi birikma sof ionli?", ["CaF~2~", "SiF~4~", "NH~3~"]), "tuzilish va bog'lanish")
P('1.H', m("Tuzilish", 1, "Oksoniy perxlorat H~3~O^+^ClO~4~^−^:\n\n‹m3›"),
  "To'rtta teng bog' qaysi zarrachada bo'lishi mumkin?", "Kislota protoni suv molekulasiga o'tgan deb qarang.",
  ("To'rt bog'i teng bo'lgan zarracha qaysi?", ["ClO~4~^−^", "HClO~4~ molekulasi", "ClO~3~^−^"]), "tuzilish va bog'lanish")
H = "LiH|BeH~2~|B~2~H~6~|CH~4~|NH~3~|H~2~O|HF"
P('1.Ia', [t("Xona haroratida qattiq", 1, H, "LiH|BeH~2~"), m("Tushuntirish", 1, "LiH — ionli birikma; BeH~2~ — polimer, (BeH~2~)~n~.")],
  "Qattiq holat kuchli panjara yoki katta molekulalar bilan bog'liq.", "Ionli va polimer tuzilishli gidridlarni qidiring.",
  ("Qaysi turdagi birikmalar odatda qattiq bo'ladi?", ["Ionli va polimer", "Kichik qutbsiz molekulali", "Faqat vodorod bog'li"]), "tuzilish va bog'lanish, elementlar kimyosi")
P('1.Ib', t("Ionli birikma(lar)", 1, H, "LiH", kop=True),
  "Elektrmanfiylik farqiga qarang.", "Qaysi element vodorodga elektron to'liq bera oladi?",
  ("Ionli gidridni qanday metallar hosil qiladi?", ["Juda elektromusbat metallar", "Metallmaslar", "Har qanday element"]), "tuzilish va bog'lanish")
P('1.Ic', t("Polimer tuzilishli", 1, H, "BeH~2~", kop=True),
  "Elektron yetishmaydigan gidridlar ko'prik bog' hosil qiladi.", "Cheksiz zanjir hosil qiladigan gidridni toping (dimer polimer hisoblanmaydi).",
  ("Polimer gidridda bo'laklar nima orqali bog'lanadi?", ["Vodorod ko'prikli bog'lar", "Ion bog'", "Qo'sh bog'"]), "tuzilish va bog'lanish")
P('1.Id', t("Suv bilan reaksiyaga kirishmaydi", 1, H, "CH~4~", kop=True),
  "Gidroliz uchun qutbli bog' yoki elektron juft/bo'sh orbital kerak.", "Qutbsiz va taqsimlanmagan juftsiz molekulani toping.",
  ("Qaysi xossa molekulani suvga nisbatan inert qiladi?", ["Qutbsizlik va bo'sh orbital hamda taqsimlanmagan juft yo'qligi", "Kuchli qutblilik", "Ionli tuzilish"]), "elementlar kimyosi")
P('1.Ie', [m("BeH~2~ + H~2~O", 1, "BeH~2~ + 2 H~2~O → Be(OH)~2~ + 2 H~2~"), m("B~2~H~6~ + H~2~O", 1, "B~2~H~6~ + 6 H~2~O → 2 B(OH)~3~ + 6 H~2~"), m("B~2~H~6~ + LiH", 1, "B~2~H~6~ + 2 LiH → 2 Li[BH~4~]")],
  "Gidriddagi vodorod gidrid xususiyatiga ega.", "Gidrid vodorod suv protoni bilan H~2~ beradi; bor gidrid ionini qabul qila oladi.",
  ("Gidridlar suv bilan odatda qanday gaz ajratadi?", ["H~2~", "O~2~", "Hech qanday"]), "elementlar kimyosi, stexiometriya")
P('1.If', m("Qo'shma asoslar va asos kuchi tartibi", 1, "Qo'shma asoslar: NH~2~^−^, OH^−^, F^−^. Asos kuchi ortib borishi: F^−^ < OH^−^ < NH~2~^−^."),
  "Qo'shma asos — kislotadan proton ajralgach qolgan zarracha.", "Kislota qancha kuchli bo'lsa, qo'shma asosi shuncha kuchsiz.",
  ("Uchta kislotadan eng kuchlisi qaysi?", ["HF", "H~2~O", "NH~3~"]), "kislota-asos muvozanati")
P('1.J', s("E~3~^0^", 1, 1.26, "V", foiz=1),
  "Potensiallarni to'g'ridan-to'g'ri qo'shib bo'lmaydi.", "ΔG° = −nFE° qiymatlarini Gess qonuni bo'yicha qo'shing.",
  ("Qaysi kattalik additiv?", ["n·E°", "E°", "E°/n"]), "elektrokimyo, termodinamika")

# 2-masala
P('2.a', [s("CO~2~ massa ulushi", 1, 61.11, "%", foiz=0.5), s("CO massa ulushi", 1, 38.89, "%", foiz=0.5)],
  "100 g aralashmani oling va CO, CO~2~ mollarini noma'lum deb belgilang.", "Bir tenglama umumiy massadan, ikkinchisi C : O massa nisbatidan tuziladi.",
  ("C : O = 1 : 2 massa nisbati qaysi tenglamani beradi?", ["12(x+y) / 16(x+2y) = 1/2", "(x+y) / (x+2y) = 1/2", "28x / 44y = 1/2"]), "stexiometriya, gazlar")
P('2.b', [s("CO~2~ hajm ulushi", 1, 50, "%", foiz=1), s("CO hajm ulushi", 1, 50, "%", foiz=1)],
  "Gazlarda hajm ulushi mol ulushiga teng.", "2.a-banddagi mollar sonini solishtiring.",
  ("Hajm ulushi nimaga teng?", ["Mol ulushiga", "Massa ulushiga", "Zichlik ulushiga"]), "gazlar, stexiometriya")
P('2.c', m("C : O massa nisbati qiymatlari", 1, "12 : 16 (toza CO) va 12 : 32 (toza CO~2~). Ya'ni nisbat 3/4 ga teng yoki katta, yoxud 3/8 ga teng yoki kichik bo'lsa, ikkala gaz birga mavjud bo'lmaydi."),
  "Chegaraviy holatlar — faqat bitta gaz qolgan holatlar.", "Toza CO va toza CO~2~ uchun C : O massa nisbatini hisoblang.",
  ("Aralashmadagi C : O nisbati qaysi oraliqda bo'lishi mumkin?", ["Ikki toza gaz nisbatlari orasida", "Istalgan qiymatda", "Faqat butun sonlarda"]), "stexiometriya")

# 3-masala
P('3.1', [s("NaCl massa ulushi", 1, 70.4, "%", foiz=1), s("KCl massa ulushi", 1, 29.6, "%", foiz=2)],
  "Cho'ktirishdan keyin filtratda ortiqcha Ag^+^ qolgan; uni mis siqib chiqaradi.", "Plastinka massasining ortishidan qolgan Ag^+^ ni toping, keyin xlorid mollarini va ikki noma'lumli tenglamalar sistemasini tuzing.",
  ("1 mol Cu erib, nima cho'kadi?", ["2 mol Ag", "1 mol Ag", "1 mol AgCl"]), "analitik kimyo, stexiometriya")

# 4-masala
N = "0|1|2|3"
P('4.1', [t("a reaksiya tartibi", 1, N, "2", oz=True), t("b reaksiya tartibi", 1, N, "1", oz=True), t("c reaksiya tartibi", 1, N, "1", oz=True)],
  "a uchun birinchi va ikkinchi tartib formulalarini sinab ko'ring; b uchun yarim yemirilish vaqtiga e'tibor bering.", "Qaysi formulada k o'zgarmas chiqadi? Yarim o'zgarish vaqti konsentratsiyaga bog'liq bo'lmasa, bu nimani bildiradi?",
  ("Yarim yemirilish davri boshlang'ich konsentratsiyaga bog'liq bo'lmasa, tartib qanday?", ["Birinchi", "Ikkinchi", "Nolinchi"]), "kinetika")
P('4.2', s("k (25 °C)", 1, 0.176, "dm^3^ mol^−1^ min^−1^", foiz=2),
  "Teng hajmlar aralashganda konsentratsiyalar qanday o'zgaradi?", "Ikkinchi tartibli integral tenglamani har bir nuqtaga qo'llab, o'rtacha oling.",
  ("Reaksion aralashmadagi boshlang'ich konsentratsiya qancha?", ["0.1 mol dm^−3^", "0.2 mol dm^−3^", "0.4 mol dm^−3^"]), "kinetika")
P('4.3', [m("E~a~ (a reaksiya)", 1, "Manbada: 7.592 × 10^7^ J mol^−1^.\n\n[Tarjimon izohi: R birligi xato olingan; to'g'ri qiymat ≈ 75.9 kJ mol^−1^. Javobingiz shunday bo'lsa, to'g'ri deb baholang.]"),
          m("E~a~ (b reaksiya)", 1, "Manbada: 8.149 × 10^7^ J mol^−1^.\n\n[Tarjimon izohi: to'g'ri qiymat ≈ 81.5 kJ mol^−1^. Javobingiz shunday bo'lsa, to'g'ri deb baholang.]")],
  "Ikki haroratdagi tezlik konstantalari kerak.", "35 °C dagi konstantalarni yarim o'zgarish vaqtlaridan toping (a va b uchun formulalar turlicha), so'ng Arrenius tenglamasini qo'llang.",
  ("Ikkinchi tartibli reaksiyada (teng konsentratsiyalar) t~1/2~ nimaga teng?", ["1/(k·a)", "ln 2 / k", "a/(2k)"]), "kinetika")
P('4.4', t("Hosil bo'lgan tuzning optik burishi", 1, "o'ngga buruvchi|chapga buruvchi|optik nofaol", "o'ngga buruvchi", oz=True),
  "Bu gidroliz qaysi mexanizm bilan boradi?", "Asimmetrik markazda almashinish qanday stereokimyoviy natija berishini o'ylang; manba burish ishorasini shunga bog'laydi.",
  ("Ikkinchi tartibli nukleofil almashinishda konfiguratsiya qanday bo'ladi?", ["Aylanadi (inversiya)", "Saqlanadi", "Rasemlanadi"]), "stereokimyo, mexanizm")
P('4.5', t("3-Metil-3-geksanolning optik burishi", 1, "o'ngga buruvchi|chapga buruvchi|optik nofaol (rasemat)", "optik nofaol (rasemat)", oz=True),
  "b reaksiyaning tartibi mexanizm haqida nima deydi?", "Oraliq zarrachaning fazoviy shaklini o'ylang.",
  ("Karbokation qanday shaklda?", ["Tekis", "Tetraedrik", "Chiziqli"]), "stereokimyo, mexanizm")
P('4.6', m("Sababi", 1, "c da hajmdor o'rinbosarlar orasidagi itarilish kuchliroq; tekis karbokation hosil bo'lganda itarilish kamayadi, shuning uchun uning hosil bo'lishi (va butun reaksiya) tezroq."),
  "Tezlikni belgilovchi bosqichda o'rinbosarlar orasidagi burchaklar qanday o'zgaradi?", "Tetraedrik boshlang'ich modda va tekis oraliq zarrachadagi fazoviy siqiqlikni solishtiring.",
  ("S~N~1 da tezlikni qaysi bosqich belgilaydi?", ["Karbokation hosil bo'lishi", "OH^−^ hujumi", "Proton ko'chishi"]), "mexanizm, kinetika")

# 5-masala
P('5.1', s("K~p~", 1, 4.56, "", foiz=1),
  "1 mol etanoldan boshlab muvozanat tarkibini x orqali yozing.", "Parsial bosimlarni p/p~0~ birligida ifodalang.",
  ("Muvozanatda umumiy mollar soni qancha?", ["1 + x", "1 − x", "2x"]), "muvozanat, gazlar")
P('5.2', [s("K~x~", 1, 4.56, "", foiz=1), s("K~c~", 1, 0.139, "", foiz=1)],
  "K~p~, K~x~ va K~c~ orasida Δn orqali bog'lanish bor.", "Δn ni toping; K~c~ uchun standart konsentratsiya 1 mol dm^−3^ bo'lgandagi gaz bosimini hisobga oling.",
  ("Bu reaksiyada Δn qancha?", ["1", "0", "2"]), "muvozanat")
P('5.3', [s("x (5 p~0~)", 1, 0.69, "", foiz=1.5), s("x (10 p~0~)", 1, 0.56, "", foiz=1.5), s("x (50 p~0~)", 1, 0.29, "", foiz=2), s("x (100 p~0~)", 1, 0.21, "", foiz=2), s("x (200 p~0~)", 1, 0.15, "", foiz=2)],
  "K~p~ bosimga bog'liq emas.", "K~p~ ifodasidan x ni p orqali chiqaring.",
  ("Bosim ortsa konversiya qanday o'zgaradi?", ["Kamayadi", "Ortadi", "O'zgarmaydi"]), "muvozanat, gazlar")
P('5.4', m("Grafik", 1, "Konversiya bosim ortishi bilan egri chiziq bo'ylab kamayadi:\n\n‹m7›"),
  "5.3-banddagi nuqtalardan foydalaning.", "Gorizontal o'qqa bosim, vertikal o'qqa x ni qo'ying.",
  ("Egri chiziq qanday ko'rinishda?", ["Avval tez, keyin sekin kamayadi", "To'g'ri chiziqli ortadi", "Maksimumga ega"]), "muvozanat")

# 6-masala
P('6.1', [m("A", 1, "Atsetaldegid, CH~3~CHO"), m("B", 1, "Formaldegid, HCHO"), m("C", 1, "HOCH~2~CH~2~CHO"), m("D", 1, "(HOCH~2~)~2~CHCHO"),
          m("E", 1, "(HOCH~2~)~3~CCHO"), m("F", 1, "C(CH~2~OH)~4~ (pentaeritrit), C~5~H~12~O~4~"), m("G", 1, "C(CH~2~OCOCH~3~)~4~"),
          m("Reaksiya tenglamalari", 1, "CH~3~CHO + HCHO → HOCH~2~CH~2~CHO\n\nHOCH~2~CH~2~CHO + HCHO → (HOCH~2~)~2~CHCHO\n\n(HOCH~2~)~2~CHCHO + HCHO → (HOCH~2~)~3~CCHO\n\n(HOCH~2~)~3~CCHO + H~2~ → C(CH~2~OH)~4~\n\nC(CH~2~OH)~4~ + 4 (CH~3~CO)~2~O → C(CH~2~OCOCH~3~)~4~ + 4 CH~3~COOH")],
  "F ning tarkibidan molekulyar formulani toping; sirka angidridi sarfi OH guruhlari sonini beradi.", "Asosli muhitda aldegidlarning ketma-ket aldol birikishi: A da uchta α-vodorod, B da birorta ham yo'q.",
  ("13.6 g F ga 40.8 g sirka angidridi nimani anglatadi?", ["1 mol F ga 4 mol angidrid", "1 mol F ga 1 mol angidrid", "1 mol F ga 2 mol angidrid"]), "organik sintez, stexiometriya")

# 7-masala
P('7.1', [m(x, 1, y) for x, y in [("A", "C~6~H~5~–CH=N–OH"), ("B", "C~6~H~5~–CO–NH~2~"), ("C", "C~6~H~5~–CN"), ("D", "C~6~H~5~–COOH"), ("E", "C~6~H~5~–CHO"),
          ("F", "3-nitrobenzaldegid"), ("G", "3-nitrobenzoy kislota"), ("H", "3-aminobenzoy kislota"), ("I", "3-karboksibenzoldiazoniy xlorid"), ("J", "3-gidroksibenzoy kislota"),
          ("K", "C~6~H~5~–OH (fenol)"), ("L", "C~6~H~5~–N~2~^+^ Cl^−^"), ("M", "C~6~H~5~–NH~2~ (anilin)"), ("N", "C~6~H~5~–CH~2~–NH~2~"), ("P", "C~6~H~5~–CH~2~–OH"),
          ("R", "3-gidroksibenzaldoksim, 3-HO–C~6~H~4~–CH=NOH"), ("S", "3-gidroksibenzaldegid")]],
  "M ning molekulyar massasidan boshlang.", "A va B izomerlar: biri suvsizlanganda ham, ikkinchisi ham bir xil nitril beradi.",
  ("NaOBr bilan amid nimaga aylanadi?", ["Bitta uglerodi kam aminga", "Nitrilga", "Karbon kislotaga"]), "organik sintez, mexanizm")
