MANBA = "Yechimlar va baholash mezoni — 30-IChO (Melburn, 1998) rasmiy namunaviy javoblarining o'zbekcha tarjimasi."

TF = "to'g'ri|noto'g'ri"
def tf(harflar, javoblar, ball):
    return [t(f"{h}) fikr", ball, TF, "to'g'ri" if j else "noto'g'ri") for h, j in zip(harflar, javoblar)]

# 1-masala
P('1.1', m("Cho'kkan qo'rg'oshin birikmasi", 1, "**PbCl~2~** (yoki istalgan gidroksozarracha)"),
  "Eritmada qaysi anionlar ko'p va qaysi qo'rg'oshin(II) tuzlari sovuqda yomon eriydi?", "Namuna qaysi kislotalar aralashmasida eritilganini eslang.",
  ("Sovitilganda qaysi turdagi birikma cho'kishi mumkin?", ["Pb(II) ning kislota anioni bilan kam eriydigan tuzi", "Pb(IV) nitrati", "Metall holidagi qo'rg'oshin"]), "elementlar kimyosi, analitik kimyo")
P('1.2', m("Ionli tenglama", 1, r"$\mathrm{PbCl_2(s) + H_2Y^{2-} \rightarrow PbY^{2-} + 2\,H^+ + 2\,Cl^-}$"),
  "EDTA qo'rg'oshin(II) bilan juda barqaror kompleks beradi.", "Qo'shilgan reagentda EDTA qaysi protonlangan shaklda ekanini aniqlang (Na~2~H~2~EDTA) va cho'kmani reagent sifatida yozing.",
  ("EDTA tenglamada qaysi shaklda yoziladi?", ["H~2~Y^2−^", "Y^4−^", "H~4~Y"]), "koordinatsion kimyo, analitik kimyo")
P('1.3', t("Geksaminning vazifasi", 1, ["U qalayni kompleksga bog'laydi", "U pH bufer hosil qiladi", "U azot va xlor oksidlari bilan reaksiyaga kirishadi", "U pH indikatori"], "U pH bufer hosil qiladi"),
  "Geksaminning pK~b~ qiymati berilgan.", "Kislotali eritmaga kuchsiz asos qo'shilsa nima hosil bo'ladi?",
  ("Geksamin qanday modda?", ["Kuchsiz asos", "Kuchli kislota", "Oksidlovchi"]), "kislota-asos muvozanati, analitik kimyo")
P('1.4', t("Ksilenol oranjning vazifasi", 1, ["U qalayni kompleksga bog'laydi", "U pH bufer vazifasini bajaradi", "U metallxrom indikator", "U pH indikatori"], "U metallxrom indikator"),
  "Titrlash davomida pH o'zgarmaydi, rang esa oxirgi nuqtada o'zgaradi.", "Bu molekulada EDTA ga o'xshash kompleks hosil qiluvchi guruhlar borligiga e'tibor bering.",
  ("Rang o'zgarishiga nima sabab bo'ladi?", ["Indikatorning metall ioni bilan kompleks hosil qilishi", "pH ning keskin o'zgarishi", "Oksidlanish-qaytarilish reaksiyasi"]), "analitik kimyo, koordinatsion kimyo")
P('1.5', [m("(i) Titrlash reaksiyasi", 1, r"$\mathrm{Pb^{2+} + H_2Y^{2-} \rightarrow PbY^{2-} + 2\,H^+}$"),
          m("(ii) Oxirgi nuqtadagi reaksiya", 1, r"$\mathrm{Pb^{2+} + XO\,(sariq) \rightarrow PbXO^{2+}\,(qizil)}$")],
  "Bu qayta titrlash: titrant avval nima bilan reaksiyaga kirishadi?", "pH 6 da ortiqcha EDTA ning asosiy shaklini yozing; indikator esa titrantning birinchi ortiqcha ulushini sezadi.",
  ("Pb^2+^ titranti asosan nimani titrlaydi?", ["Ortib qolgan erkin EDTA ni", "Eritmadagi Sn^4+^ ni", "Geksaminni"]), "analitik kimyo, koordinatsion kimyo")
P('1.6', t("NaF ning vazifasi", 1, ["U qalayni kompleksga bog'laydi", "U pH bufer vazifasini bajaradi", "U qo'rg'oshinni kompleksga bog'laydi", "U ksilenol oranj bilan reaksiyaga kirishadi"], "U qalayni kompleksga bog'laydi"),
  "Grafikda ftorid qaysi metallning shartli konstantasini keskin kamaytirishini toping.", "pH 6 dagi qiymatlarni ftoridli va ftoridsiz egri chiziqlar uchun solishtiring.",
  ("Grafikda ftorid ta'sirida qaysi egri chiziq keskin pasayadi?", ["Sn + EDTA", "Pb + EDTA", "Ikkalasi bir xil darajada"]), "koordinatsion kimyo, analitik kimyo")
P('1.7', m("Ionli tenglama", 1, r"$\mathrm{SnY + n\,F^- + 2\,H^+ \rightarrow SnF_n^{(n-4)-} + H_2Y^{2-}}$, bunda n odatda 4–6"),
  "Ftorid qalay(IV) kompleksidan bitta ligandni siqib chiqaradi.", "Ajralib chiqqan EDTA pH 6 da qaysi protonlangan shaklda bo'lishini hisobga oling.",
  ("Reaksiyada nima ajralib chiqadi?", ["EDTA", "Sn^4+^ akvaioni", "Pb^2+^"]), "koordinatsion kimyo")
P('1.8', m("Ionli tenglama", 1, r"$\mathrm{H_2Y^{2-} + PbXO^{2+} \rightarrow PbY^{2-} + XO\,(sariq) + 2\,H^+}$"),
  "7-bosqichda yangi erkin ligand paydo bo'ladi.", "U qizil kompleksdagi metall ionini tortib oladi.",
  ("Sariq rang nimaning rangi?", ["Erkin ksilenol oranj", "PbY^2−^", "Qalay ftorid kompleksi"]), "koordinatsion kimyo, analitik kimyo")
P('1.9', m("Ionli tenglama va izoh", 1, r"$\mathrm{H^+ + F^- \rightarrow HF}$ — pH 2 dan pastda ftorid protonlanadi va Pb^2+^ uchun Y bilan samarali raqobatlasha olmaydi."),
  "Kuchli kislotali muhitda ftorid ioni qanday holatda bo'ladi?", "HF kuchsiz kislota ekanini eslang.",
  ("Past pH da ftoridning erkin ion konsentratsiyasi qanday?", ["Juda kichik bo'lib qoladi", "Ortadi", "O'zgarmaydi"]), "kislota-asos muvozanati, koordinatsion kimyo")
P('1.10', [s("Sn massa ulushi", 5, 43.72, "%", foiz=0.3), s("Pb massa ulushi", 5, 56.42, "%", foiz=0.3)],
  "Ikki titrlash hajmi ikki xil miqdorni beradi: biri ortiqcha EDTA ni, ikkinchisi qalaydan ajralgan EDTA ni.", "Avval 25.00 mL alikvotadagi boshlang'ich EDTA miqdorini suyultirishni hisobga olib toping, keyin natijani butun namunaga ko'paytiring.",
  ("15.00 mL titr nimaga teng?", ["Alikvotadagi Sn^4+^ miqdoriga", "Alikvotadagi Pb^2+^ miqdoriga", "Sn va Pb yig'indisiga"]), "analitik kimyo, stexiometriya",
  rub=[(5, "Sn ning massa ulushi"), (5, "Pb ning massa ulushi")])

# 2-masala
P('2.1', s("Ekilgan yil", 3, 1819, "", foiz=0.14),
  "Cho'kindi chuqurligi vaqtga bog'liq: 50 cm dagi Pb-210 necha marta kamaygan?", "Aktivliklar nisbatidan o'tgan yarim yemirilish davrlari sonini toping va namuna olingan yildan ayiring.",
  ("Vaqt qaysi ifodadan topiladi?", ["t = T~1/2~·log~2~(A~0~/A)", "t = T~1/2~·A~0~/A", "t = T~1/2~/log~2~(A~0~/A)"]), "yadro kimyosi, kinetika")
P('2.2', t("Bosqich", 1, "U-238 – U-234|U-234 – Th-230|Th-230 – Ra-226|Ra-226 – Rn-222", "Ra-226 – Rn-222"),
  "Yer qobig'idan atmosferaga qanday holatdagi modda chiqa oladi?", "Qatordagi elementlardan qaysi biri gaz ekanini toping.",
  ("Atmosferaga o'tish uchun nuklid qanday bo'lishi kerak?", ["Gaz holatidagi element", "Eng uzoq yashaydigan", "Eng og'ir"]), "yadro kimyosi, elementlar kimyosi")
P('2.3', [t("A tizimining o'rni", 0.75, "1|2|3|4", "4"), t("B tizimining o'rni", 0.75, "1|2|3|4", "1"),
          t("C tizimining o'rni", 0.75, "1|2|3|4", "2"), t("D tizimining o'rni", 0.75, "1|2|3|4", "3")],
  "Ajratish uchun D qiymatlari kamida 10 birlik farq qilishi kerak; D katta ion smolada qoladi, D kichigi yuviladi.", "Har bir bosqichda qaysi ionlar smolada qolishi va qaysi biri yuvilishini ikkala rasmdan o'qing.",
  ("Elyuentda birinchi bo'lib qaysi ion chiqadi?", ["D qiymati eng kichik ion", "D qiymati eng katta ion", "Atom massasi eng kichik ion"]), "analitik kimyo")
P('2.4', tf("abcde", [0, 1, 1, 0, 0], 1),
  "Aralashma xalaqit berishi uchun u o'sha elementda (kimyoviy ajralmaydigan) va uzoqroq yashaydigan bo'lishi kerak.", "1-jadvaldagi yarim yemirilish davrlarini solishtiring va qaysi nuklidlar kimyoviy usulda ajralishini o'ylang.",
  ("Qaysi aralashmani kimyoviy usulda ajratib bo'lmaydi?", ["O'sha elementning boshqa izotopini", "Boshqa elementning nuklidini", "Har qanday uzoq yashovchi nuklidni"]), "yadro kimyosi")
P('2.5', tf("abcd", [1, 1, 1, 0], 1),
  "Ni-57 yemirilib qaysi uzoq yashovchi nuklidni hosil qilishini eslang.", "Uzoq yashovchi aralashma vaqt o'tishi bilan qachon ko'proq to'planadi?",
  ("Ni-57 kutib turilsa nima bo'ladi?", ["Co-57 to'planadi", "Co-55 to'planadi", "Aralashma butunlay yo'qoladi"]), "yadro kimyosi")
P('2.6', tf("abcd", [0, 1, 0, 1], 1),
  "Tabiiy ruxda Zn-68 ulushi qancha?", "Unumni boyitilgan (>98%) va tabiiy nishondagi Zn-68 ulushlari nisbatidan baholang.",
  ("Ga-67 unumi nimaga proporsional?", ["Nishondagi Zn-68 ulushiga", "Ruxning umumiy massasiga", "Zn-64 ulushiga"]), "yadro kimyosi")

# 3-masala
P('3.1', [s("Dodekaedran", 1, 108, "°"), s("Ovalen", 1, 120, "°")],
  "Halqalar muntazam ko'pburchaklar.", "Muntazam n-burchakning ichki burchagi (n − 2)·180°/n.",
  ("Qaysi formula ichki burchakni beradi?", ["(n − 2)·180°/n", "360°/n", "n·180°/(n − 2)"]), "tuzilish va bog'lanish")
P('3.2', [t("Dodekaedran", 1, "tekis uchburchakli|tetraedrik|oktaedrik", "tetraedrik"), t("Ovalen", 1, "tekis uchburchakli|tetraedrik|oktaedrik", "tekis uchburchakli")],
  "Oldingi punktdagi burchaklarni uchta ideal qiymat bilan solishtiring.", "Har bir burchak uchun eng kichik ayirmani toping.",
  ("Nimaga qarab tanlanadi?", ["Burchaklar ayirmasining eng kichikligiga", "Halqadagi atomlar soniga", "Vodorod atomlari soniga"]), "tuzilish va bog'lanish")
P('3.3', [t("Dodekaedran", 1, "sp|sp^2^|sp^3^", "sp^3^"), t("Ovalen", 1, "sp|sp^2^|sp^3^", "sp^2^")],
  "Har bir gibridlanishning o'z ideal burchagi bor.", "Oldingi punktda topgan konfiguratsiyani gibridlanishga bog'lang.",
  ("Tekis uchburchakli geometriyaga qaysi gibridlanish mos?", ["sp^2^", "sp^3^", "sp"]), "tuzilish va bog'lanish")
P('3.4', [s("Dodekaedran", 1, 112, "°", foiz=2.8), s("Ovalen", 1, 90, "°")],
  "O'q uchala bog' bilan bir xil burchak hosil qiladi; yassi tizimda o'q tekislikka qanday joylashadi?", "Dodekaedranda uglerod atrofi deyarli tetraedrik: tetraedrda bitta bog' davomidagi o'q qolgan uchtasi bilan qanday burchak qiladi?",
  ("Yassi molekulada bunday o'q qanday yo'nalgan?", ["Tekislikka perpendikulyar", "Tekislik ichida", "Bitta bog' bo'ylab"]), "tuzilish va bog'lanish, stereokimyo")
P('3.5', t("Yassi tutashma", 1, "dodekaedran, C~20~H~20~|ovalen, C~32~H~14~", "ovalen, C~32~H~14~"),
  "Chetlanish = o'q burchagi − 90°.", "Qaysi tizim uchun ayirma nolga teng?",
  ("Yassilik sharti qaysi?", ["Chetlanish 0° ga teng", "O'q burchagi 120° ga teng", "Halqada 6 atom bor"]), "tuzilish va bog'lanish")
P('3.6', t("Gidrogenlanishi ko'proq ekzotermik", 1, "dodekaedren|ovalen", "dodekaedren"),
  "H~2~ birikkach uglerodlar sp^2^ dan sp^3^ ga o'tadi.", "Har bir karkasda qaysi gibridlanish burchak kuchlanishisiz joylashishini solishtiring.",
  ("Karkasi sp^3^ ga mos alkenda H~2~ birikishi qanday?", ["Kuchlanishni kamaytiradi", "Kuchlanishni oshiradi", "Ta'sir qilmaydi"]), "tuzilish va bog'lanish, termodinamika")
P('3.7', t("Eng ko'p ekzotermik", 1, "C~60~|dodekaedren|ovalen", "dodekaedren"),
  "Tutashmadagi beshburchaklar soni yassilikdan og'ishga ta'sir qiladi.", "Uchala molekulaning tutashmalarini [C~n~,C~m~,C~k~] ko'rinishida yozib chiqing.",
  ("Qaysi tutashma sp^3^ ga eng moyil?", ["[C~5~,C~5~,C~5~]", "[C~5~,C~6~,C~6~]", "[C~6~,C~6~,C~6~]"]), "tuzilish va bog'lanish, termodinamika")
P('3.8', t("Eng kam ekzotermik", 1, "C~60~|dodekaedren|ovalen", "ovalen"),
  "Qaysi molekulada sp^2^ holat eng qulay?", "Yassilikdan og'ishi eng kichik tizimni toping.",
  ("Yassi tizimda H~2~ birikishi nimaga olib keladi?", ["sp^3^ markazlar noqulay joylashadi", "Kuchlanish keskin kamayadi", "Hech narsa o'zgarmaydi"]), "tuzilish va bog'lanish, termodinamika")
P('3.9', t("Eng kichik chetlanish", 1, "A|B|C", "B"),
  "Har bir tutashmada nechta beshburchak borligini sanang.", "Beshburchaklar qancha ko'p bo'lsa, og'ish shuncha katta.",
  ("Qaysi halqa egrilik hosil qiladi?", ["Beshburchak", "Oltiburchak", "Ikkalasi bir xil"]), "tuzilish va bog'lanish")
P('3.10', t("Eng katta chetlanish", 1, "A|B|C", "C"),
  "Har bir tutashmada nechta beshburchak borligini sanang.", "Oldingi punktdagi tendensiyani teskari tomonga qo'llang.",
  ("Nimani solishtirish kerak?", ["Tutashmadagi beshburchaklar sonini", "Atomlarning harfini", "Bog'larning uzunligini"]), "tuzilish va bog'lanish")
P('3.11', t("Bog' raqami", 2, "1|2|3|4|5|6|7|8|9", "9"),
  "Eng qulay bog' yassilikdan eng ko'p og'gan joyda bo'ladi.", "Har bir raqamli bog' qaysi ikki halqa orasida joylashganini aniqlang.",
  ("Qaysi qo'shnilik eng katta kuchlanish beradi?", ["Ikki beshburchak orasi", "Ikki oltiburchak orasi", "Beshburchak va oltiburchak orasi"]), "tuzilish va bog'lanish")
P('3.12', t("Og'ishi kattaroq", 1, "C~60~|C~180~", "C~60~"),
  "Ikkalasini sfera deb tasavvur qiling.", "Sfera radiusi kattalashsa, sirtning mahalliy egriligi qanday o'zgaradi?",
  ("Qaysi sferaning egriligi katta?", ["Kichik diametrlisining", "Katta diametrlisining", "Ikkalasiniki teng"]), "tuzilish va bog'lanish")
_dh = ['a', 'b', 'c', 'd', 'e', 'f']
P('3.13', t("To'g'ri fikr", 2, _dh, "b"),
  "Kuchlanish qancha katta bo'lsa, 1 g moddaga to'g'ri keladigan hosil bo'lish entalpiyasi shuncha yuqori.", "Uchala uglerod shaklini yassilikdan og'ish bo'yicha tartiblang.",
  ("Qaysi shakl eng barqaror?", ["Grafit", "C~60~", "C~180~"]), "termodinamika, tuzilish va bog'lanish")
P('3.14', t("Eng mos grafik", 1, ['a', 'b', 'c', 'd', 'e'], "a"),
  "Ikki narsa muhim: qaysi mahsulot termodinamik barqaror va qaysi biri tezroq hosil bo'ladi.", "C~60~ ko'proq olinadi — bu aktivlanish energiyalari haqida nima deydi? Barqarorlik uchun oldingi punktga qarang.",
  ("Kinetik nazoratda ko'proq hosil bo'ladigan mahsulot qanday?", ["Aktivlanish to'sig'i pastroq mahsulot", "Energiyasi pastroq mahsulot", "Molyar massasi kichik mahsulot"]), "kinetika, termodinamika")

# 4-masala
P('4.1', m("2s, 2p~x~, 2p~y~, 2p~z~ molekulyar orbitallari", 9, "‹m32›"),
  "Avval chetki O~a~ va O~c~ orbitallarining simmetrik va antisimmetrik kombinatsiyalarini tuzing.", "O~b~ orbitali faqat o'ziga mos simmetriyali kombinatsiya bilan qo'shiladi; mos kelmagani bog'lamaydigan bo'lib qoladi.",
  ("Har bir orbital turi uchun nechta molekulyar orbital hosil bo'ladi?", ["3 ta", "2 ta", "1 ta"]), "kvant kimyosi, tuzilish va bog'lanish", rub=[(9, "Har bir to'g'ri orbital uchun 1 ball (rasmiy jami — 9 ball)")])
P('4.2', t("Sabab", 2, ["a", "b", "c", "d"], "c"),
  "Rasmdagi 6a~1~ orbitalida qo'shni bo'laklarning fazalarini burchak o'zgarganda kuzating.", "Molekula to'g'rilanganda ham bog'lovchi, ham bo'shashtiruvchi ta'sirlar qanday o'zgarishini tekshiring.",
  ("Orbital energiyasi qachon ortadi?", ["Bog'lovchi qoplanish bo'shashtiruvchiga almashganda", "Elektronlar soni ortganda", "Atom massasi ortganda"]), "kvant kimyosi")
_o = "4b~2~|1a~2~|6a~1~|2b~1~"
P('4.3', [t("BO~2~", 0.5, _o, "4b~2~"), t("CO~2~", 0.5, _o, "4b~2~"), t("NO~2~", 0.5, _o, "6a~1~"), t("FO~2~", 0.5, _o, "2b~1~")],
  "Har bir molekuladagi elektronlar sonini hisoblab, O~3~ (24 elektron) bilan solishtiring.", "O~3~ da 6a~1~ eng yuqori band orbital; undan pastda 1a~2~ va 4b~2~, yuqorida 2b~1~ turadi deb qarang.",
  ("NO~2~ da nechta elektron bor?", ["23", "24", "17"]), "kvant kimyosi, tuzilish va bog'lanish")
P('4.4', t("To'g'ri fikr", 2, ["a", "b", "c", "d"], "d"),
  "Egilishga asosan 6a~1~ dagi elektronlar soni ta'sir qiladi.", "NO~2~ va FO~2~ da 6a~1~ va 2b~1~ orbitallari qanchadan elektron bilan band ekanini O~3~ bilan solishtiring.",
  ("Bir elektron bilan band orbital geometriyaga qanday ta'sir qiladi?", ["Ikki elektronligidan kuchsizroq", "Ikki elektronligidan kuchliroq", "Umuman ta'sir qilmaydi"]), "kvant kimyosi, tuzilish va bog'lanish")

# 5-masala
P('5.1', [m("1-reaksiya", 1.5, r"$\mathrm{4\,Au + 8\,CN^- + O_2 + 2\,H_2O \rightarrow 4\,[Au(CN)_2]^- + 4\,OH^-}$"),
          m("2-reaksiya", 1.5, r"$\mathrm{Zn + 2\,[Au(CN)_2]^- \rightarrow [Zn(CN)_4]^{2-} + 2\,Au}$")],
  "Birinchisida oksidlovchi havodagi kislorod, ikkinchisida rux qaytaruvchi.", "Har bir yarim reaksiyani yozib, elektronlar sonini tenglang.",
  ("1-reaksiyada oksidlovchi nima?", ["O~2~", "CN^−^", "H~2~O"]), "elektrokimyo, koordinatsion kimyo")
P('5.2', [s("[Au(CN)~2~]^−^", 2.5, 0.030, "M"), s("[Ag(CN)~2~]^−^", 2.5, 0.002, "M", foiz=18)],
  "Ikki kompleksdan qaysi biri rux bilan avval qaytarilishini E° qiymatlari ko'rsatadi.", "Avval 500 L dagi metall mollarini va ruxning molini toping; hajm uch marta kamayganini unutmang.",
  ("Avval qaysi kompleks qaytariladi?", ["[Ag(CN)~2~]^−^", "[Au(CN)~2~]^−^", "Ikkalasi bir vaqtda, teng miqdorda"]), "elektrokimyo, stexiometriya")
P('5.3', s("[CN^−^]", 6, 5e-14, "M", foiz=2),
  "99 % oltin kompleksda bo'lsa, erkin Au^+^ va kompleks nisbati ma'lum.", "K~f~ ifodasiga shu nisbatni qo'ying.",
  ("[Au(CN)~2~^−^]/[Au^+^] nimaga teng?", ["99", "1/99", "100"]), "muvozanat, koordinatsion kimyo")
_v = ["natriy sianid eritmalari kon texnikasini korroziyaga uchratadi", "natriy sianid yer osti suvlariga o'tib ketadi va ko'plab hayvonlar uchun zaharli bo'lgan vodorod sianid hosil qiladi.", "bu jarayonda olingan oltin toza emas."]
P('5.4', t("Sabab", 1, _v, _v[1]),
  "Sianidning asosiy xavfi nimada?", "Sianid tuzi suv bilan qanday modda hosil qilishi mumkinligini o'ylang.",
  ("Muqobil izlashning turtkisi qaysi turdagi muammo?", ["Ekologik va zaharlilik", "Narx", "Reaksiya tezligi"]), "elementlar kimyosi")

# 6-masala
P('6.1', m("Ikki geometriya", 1, "‹m33›\n\nA — tetraedr, B — tekis kvadrat."),
  "To'rtta ligand markaziy atom atrofida ikki xil simmetrik joylasha oladi.", "Biri fazoviy, ikkinchisi yassi shakl.",
  ("To'rt koordinatsiyali markazga qaysi shakl juftligi mos?", ["Fazoviy va yassi to'rt ligandli shakllar", "Chiziqli va uchburchakli", "Oktaedr va prizma"]), "tuzilish va bog'lanish, stereokimyo")
P('6.2', m("Uch geometriya", 1.5, "‹m34›\n\nC — kvadrat piramida, D — trigonal bipiramida, E — tekis beshburchak."),
  "Besh ligandni simmetrik joylashtiring: fazoviy va yassi variantlarni o'ylang.", "Ikki xil piramidal shakl va bitta yassi shakl mumkin.",
  ("Yassi besh koordinatsiyali shakl qaysi?", ["Muntazam beshburchak", "Trigonal bipiramida", "Kvadrat piramida"]), "tuzilish va bog'lanish, stereokimyo")
P('6.3', t("Afzal geometriya", 0.5, "C|D|E", "D"),
  "Sn atrofidagi elektron juftlari sonini sanang.", "Juftlar orasidagi burchaklar qaysi shaklda eng katta bo'lishini solishtiring.",
  ("VSEPR ning asosiy mezoni nima?", ["Elektron juftlari itarilishini minimallashtirish", "Bog'lar uzunligini maksimallashtirish", "Molekulani yassi qilish"]), "tuzilish va bog'lanish")
P('6.4', m("Uch geometriya", 1.5, "‹m35›\n\n‹m36›\n\nF — oktaedr, G — trigonal prizma, H — tekis oltiburchak."),
  "Olti ligand uchun ikkita fazoviy va bitta yassi shakl o'ylang.", "Ikki parallel uchburchakni bir-biriga nisbatan ikki xil burish mumkin.",
  ("Ikki uchburchak asosli shakllar nimasi bilan farq qiladi?", ["Uchburchaklarning o'zaro burilishi bilan", "Ligandlar soni bilan", "Markaziy atom zaryadi bilan"]), "tuzilish va bog'lanish, koordinatsion kimyo")
P('6.5', t("Afzal geometriya", 0.5, "F|G|H", "F"),
  "Olti elektron juftini eng uzoq joylashtiring.", "Har bir shaklda eng yaqin qo'shni bog'lar orasidagi burchakni solishtiring.",
  ("Qaysi shakl itarilishni minimal qiladi?", ["Bog' burchaklari eng katta bo'lgan shakl", "Yassi shakl", "Har qanday simmetrik shakl"]), "tuzilish va bog'lanish")
P('6.6', m("Empirik formula", 1, "**SnCl~5~^−^**"),
  "Manfiy ionli ESMS da m/z anionning massasini beradi (zaryad −1).", "Massadan ^120^Sn ni ayirib, qolganini 35 ga bo'ling.",
  ("Kuzatilgan zarracha zaryadi qanday deb olinadi?", ["−1", "−2", "+1"]), "spektroskopiya, stexiometriya")
P('6.7', m("Empirik formula", 1, "**SnBr~5~^−^**"),
  "Oldingi punktdagi usulni brom uchun takrorlang.", "Massadan ^120^Sn ni ayirib, qolganini 79 ga bo'ling.",
  ("m/z qiymati nimalar massasidan tashkil topgan?", ["Bitta Sn va bir necha Br", "SnBr~6~ va tetrabutilammoniy", "Faqat Br atomlari"]), "spektroskopiya, stexiometriya")
P('6.8', [m("m/z = 339", 1, "**SnCl~4~Br^−^**"), m("m/z = 383", 1, "**SnCl~3~Br~2~^−^**"), m("m/z = 427", 1, "**SnCl~2~Br~3~^−^**"), m("m/z = 471", 1, "**SnClBr~4~^−^**")],
  "Aralashtirilganda galogenlar almashinadi.", "Cl ni Br ga almashtirganda massa qanchaga o'zgarishini hisoblang.",
  ("Ketma-ket cho'qqilar orasidagi 44 birlik nimani bildiradi?", ["Bitta Cl o'rniga Br kelganini", "Bitta Cl qo'shilganini", "Sn izotopi o'zgarganini"]), "spektroskopiya")
P('6.9', [m("-912 ppm", 1, "**SnCl~5~Br^2−^**"), m("-1117 ppm", 1, "**SnCl~4~Br~2~^2−^**"), m("-1322 ppm", 1, "**SnCl~3~Br~3~^2−^**"), m("-1554 ppm", 1, "**SnCl~2~Br~4~^2−^**"), m("-1800 ppm", 1, "**SnClBr~5~^2−^**")],
  "Ikki chetki signal (-732 va -2064 ppm) qaysi zarrachalarga tegishli?", "Cl lar birma-bir Br ga almashgani sari signal bir tomonga siljiydi.",
  ("Br soni ortganda signal qanday siljiydi?", ["-2064 ppm tomon", "-732 ppm tomon", "O'zgarmaydi"]), "spektroskopiya")
P('6.10', [m("-1092 va -1115 ppm", 2, "‹m37›"), m("-1322 va -1336 ppm", 2, "‹m38›")],
  "Past haroratda izomerlar alohida ko'rinadi.", "Oktaedrda ikki bir xil ligand yoki uch bir xil ligand necha xil joylasha oladi?",
  ("Har bir signal juftligi nimaga mos?", ["Bir xil formulali ikki geometrik izomerga", "Ikki xil qalay izotopiga", "Ikki xil formulali zarrachaga"]), "stereokimyo, koordinatsion kimyo, spektroskopiya")

# 7-masala
P('7.1', m("A, B, C, D, F, G, H, I, K, L, M, N, O tuzilishlari", 19.5, "‹m39›"),
  "Zanjirni E dan boshlang: E → F → G → H → K → L → M → N → C va O.", "Li/NH~3~ Birch qaytarilishini, so'ng qo'shmalanish va Diels–Alder reaksiyasidan keyin eten chiqishini ko'ring; D uchun vodorod bog'li OH qaysi karbonil yonida ekanini aniqlang.",
  ("G qanday reaksiyada hosil bo'ladi?", ["Birch qaytarilishi", "Katalitik gidrogenlash", "Friedel–Crafts alkillanishi"]), "organik sintez, mexanizm, spektroskopiya",
  rub=[(1.5, h) for h in "A B C D F G H I K L M N O".split()])
P('7.2', m("B ning ikkinchi tuzilishi", 1.5, "{{smi:COc1cc2c(c(O)c1C)COC2=O|B ning ikkinchi tuzilishi}}"),
  "B metillanganda O beradi; qaysi OH o'rni metillanishi mumkin?", "O dagi ikki metoksi guruhdan qaysi biri OH bo'lgan bo'lishi mumkinligini ko'ring.",
  ("B va O orasidagi farq nima?", ["Bitta OH o'rnida OCH~3~", "Lakton halqasining yo'qligi", "Qo'shimcha COOH guruhi"]), "organik sintez")
