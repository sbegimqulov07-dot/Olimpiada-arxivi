MANBA = "Yechimlar — 16-IChO (Frankfurt-na-Mayne, 1984) rasmiy yechimlarining o'zbekcha tarjimasi."
BALL_RASMIY = False

# 1-masala
P('1.1', m("λ va t~1/2~ bog'liqligi", 1, "λ = ln 2 / t~1/2~"),
  "t = t~1/2~ bo'lganda N qancha bo'ladi?", "Shu qiymatlarni (2) tenglamaga qo'ying va logarifmlang.",
  ("Yarim yemirilish davrida N/N~0~ nechaga teng?", ["1/2", "1/e", "ln 2"]), "yadro kimyosi, kinetika")
P('1.2', s("Daraxt kesilgan yil", 1, 948, "yil", foiz=0.3),
  "Yemirilish tezligi ^14^C atomlari soniga proporsional.", "N~0~/N nisbatini tezliklar nisbatidan oling, yoshni toping va o'lchov yilidan ayiring.",
  ("N~0~/N nimaga teng?", ["Dastlabki va hozirgi yemirilish tezliklari nisbatiga", "Hozirgi va dastlabki tezliklar nisbatiga", "Tezliklar ayirmasiga"]), "yadro kimyosi, kinetika")
P('1.3', [s("Yoshning musbat tomonga xatoligi", 1, 139, "yil", foiz=2), s("Yoshning manfiy tomonga xatoligi (kattaligi)", 1, 137, "yil", foiz=2)],
  "Tezlik qiymatining chegaralarini oling.", "Yoshni ikkala chegara qiymati uchun alohida hisoblab, markaziy qiymatdan farqini toping.",
  ("Qaysi tezlik kattaroq yoshga mos keladi?", ["Kichikroq tezlik", "Kattaroq tezlik", "Ikkalasi bir xil yosh beradi"]), "yadro kimyosi")
P('1.4', s("^12^C : ^14^C atomlar nisbati", 1, 8.40e11, "", foiz=1),
  "1 g uglerodda nechta ^14^C atomi borligini yemirilish tezligidan toping.", "N = tezlik / λ; λ ni minut^−1^ da ifodalang. Keyin 1 g dagi ^12^C atomlari sonini hisoblang.",
  ("λ qaysi birlikda bo'lishi kerak?", ["min^−1^", "yil^−1^", "s^−1^"]), "yadro kimyosi, stexiometriya")
P('1.5', m("Tezlik qonuni", 1, "^87^Rb = ^87^Rb~0~ · exp(−λt)\n\nHosil bo'lgan ^87^Sr = ^87^Rb~0~ − ^87^Rb = ^87^Rb · [exp(λt) − 1]"),
  "Har bir yemirilgan ^87^Rb atomi bitta ^87^Sr atomiga aylanadi.", "Dastlabki miqdorni hozirgi miqdor orqali ifodalang.",
  ("Hosil bo'lgan ^87^Sr soni nimaga teng?", ["Yemirilgan ^87^Rb soniga", "Qolgan ^87^Rb soniga", "Dastlabki ^87^Rb soniga"]), "yadro kimyosi, kinetika")
P('1.6', m("Yoshni beradigan bog'liqlik", 1, "^87^Sr = (^87^Sr)~0~ + ^87^Rb · [exp(λt) − 1]\n\nBarqaror ^86^Sr ga bo'lib: (^87^Sr/^86^Sr) = (^87^Sr/^86^Sr)~0~ + (^87^Rb/^86^Sr) · [exp(λt) − 1]; bunda (^87^Sr/^86^Sr)~0~ stronsiyning izotop tarkibidan olinadi."),
  "Mineral hosil bo'lganda unda stronsiy allaqachon bor edi.", "Hozirgi ^87^Sr = boshlang'ich + radiogen; o'zgarmaydigan ^86^Sr ga bo'ling.",
  ("Nima uchun ^86^Sr ga bo'linadi?", ["U barqaror va miqdori o'zgarmaydi", "U radioaktiv", "U ^87^Rb dan hosil bo'ladi"]), "yadro kimyosi")

# 2-masala
P('2.a', [m("Fe(0) karbonili", 1, "Fe(CO)~5~"), m("Cr(0) karbonili", 1, "Cr(CO)~6~")],
  "Metallning valent elektronlarini sanang; har bir CO ikkita elektron beradi.", "18 ga yetguncha nechta CO kerakligini hisoblang.",
  ("CO ligandi nechta elektron beradi?", ["2", "1", "3"]), "koordinatsion kimyo")
P('2.b', m("Tarkibi", 1, "Cr(NO)~4~"),
  "Chiziqli NO ligandi CO dan boshqa sonda elektron beradi.", "Xromga 18 gacha yetishmaydigan elektronlarni bitta NO beradigan elektronlar soniga bo'ling.",
  ("Neytral chiziqli NO nechta elektron beradi?", ["3", "2", "1"]), "koordinatsion kimyo")
P('2.c', m("Tushuntirish", 1, "Mn(CO)~5~ va Co(CO)~4~ fragmentlarida elektronlar soni toq (17); 18 ga yetish uchun ikki fragment metall–metall bog' hosil qiladi."),
  "Mn va Co ning valent elektronlari sonining juft-toqligiga qarang.", "CO lar juft sonda elektron beradi: jami 18 chiqishi mumkinmi?",
  ("17 elektronli fragment 18 ga qanday yetadi?", ["Boshqa fragment bilan bog' hosil qilib", "Yana bitta CO biriktirib", "CO ni yo'qotib"]), "koordinatsion kimyo, tuzilish va bog'lanish")
P('2.d', [m("Ni(CO)~4~", 1, "Tetraedrik"), m("Mn~2~(CO)~10~", 1, "Mn–Mn bog'i bilan ulangan ikkita Mn(CO)~5~ bo'lagi, har bir Mn atrofi oktaedrik (karbonillarning o'zaro konformatsiyasi ham hisobga olinadi)."),
          m("Co~2~(CO)~8~", 1, "CO ko'priklari va Co–Co bog'i bor.")],
  "Har bir metall atrofidagi koordinatsion sonni aniqlang.", "Ikki yadroli komplekslarda CO terminal yoki ko'prik bo'lishi mumkin.",
  ("To'rt ligandli d^10^ kompleks odatda qanday shaklda?", ["Tetraedr", "Tekis kvadrat", "Oktaedr"]), "koordinatsion kimyo, tuzilish va bog'lanish")
MAG = "diamagnit|paramagnit"
P('2.e', [t("V(CO)~6~", 1, MAG, "paramagnit"), t("Fe(CO)~5~", 1, MAG, "diamagnit"), t("Cr(CO)~6~", 1, MAG, "diamagnit"),
          t("Ni(CO)~4~", 1, MAG, "diamagnit"), t("Mn~2~(CO)~10~", 1, MAG, "diamagnit"), t("Co~2~(CO)~8~", 1, MAG, "diamagnit")],
  "Umumiy elektron sonining juft yoki toqligiga qarang.", "18 elektron qoidasiga bo'ysunmaydigan yagona birikmani toping.",
  ("Toq elektronli zarracha qanday bo'ladi?", ["Paramagnit", "Diamagnit", "Ferromagnit bo'lishi shart"]), "koordinatsion kimyo, tuzilish va bog'lanish")
P('2.f', m("Sababi", 1, "Teskari (π-qaytma) bog'lanish: metallning to'ldirilgan d-orbitallari CO ning bo'sh π* orbitaliga elektron beradi; borda bunday elektron juftlari yo'q."),
  "CO metallga faqat σ-donor bo'lib bog'lanmaydi.", "Metallda bor, borda esa yo'q bo'lgan orbitallarni o'ylang.",
  ("CO ning qaysi orbitali metalldan elektron qabul qiladi?", ["Bo'sh π* orbital", "To'ldirilgan σ orbital", "Uglerodning 1s orbitali"]), "koordinatsion kimyo, tuzilish va bog'lanish")
P('2.g', [m("A", 1, "Fe(CO)~5~"), m("B", 1, "[HOCOFe(CO)~4~]^−^"), m("C", 1, "FeBr~2~(CO)~4~"), m("D", 1, "Fe~2~(CO)~9~"), m("E", 1, "[(CO)~4~Fe=C(OLi)CH~3~]"), m("F", 1, "[Fe(NEt~3~)~6~][Fe(CO)~4~] (e = 6, f = 4)")],
  "A — temirning eng oddiy karbonili; C va D uchun ko'rsatmalardagi massa ulushlaridan foydalaning.", "OH^−^, H^−^ va CH~3~^−^ kabi nukleofillar CO ligandining uglerodiga hujum qiladi.",
  ("OH^−^ Fe(CO)~5~ ning qayeriga hujum qiladi?", ["CO uglerodiga", "Temirga, CO ni darhol siqib chiqarib", "CO kislorodiga"]), "koordinatsion kimyo, stexiometriya")
P('2.h', m("Sababi", 1, "NEt~3~ va CO ning teskari bog'lanish qobiliyati turlicha: CO π-akseptor bo'lgani uchun manfiy zaryadli (elektronga boy) temirni barqarorlaydi, NEt~3~ esa bunday qila olmaydi."),
  "Qaysi ligand metalldagi ortiqcha elektron zichligini qabul qila oladi?", "Manfiy va musbat zaryadli temir markazlariga qaysi ligand turi mos kelishini solishtiring.",
  ("Qaysi ligand π-akseptor?", ["CO", "NEt~3~", "Ikkalasi bir xil"]), "koordinatsion kimyo")
P('2.i1', m("Kompleks formulasi", 1, "Dibenzolxrom, Cr(C~6~H~6~)~2~:\n\n‹m3›"),
  "Sendvich tuzilishli komplekslarni eslang.", "Benzol halqasi 6 elektron beradi; xromning elektronlari bilan 18 ni hosil qiling.",
  ("Bitta benzol (η^6^) nechta elektron beradi?", ["6", "2", "5"]), "koordinatsion kimyo")
P('2.i2', [m("Kompleks", 1, "Ferrotsen, Fe(C~5~H~5~)~2~:\n\n‹m4›"), m("Hosil bo'lish tenglamasi", 1, "Manbada javob berilmagan (yechimda faqat ferrotsen tuzilishi keltirilgan).")],
  "Siklopentadien bitta protonini yo'qotsa, aromatik anion hosil bo'ladi.", "Temir oksidlanadi; ajralgan vodorodni ham tenglamada ko'rsating.",
  ("Kompleksdagi ligand qaysi zarracha?", ["C~5~H~5~^−^", "C~5~H~6~", "C~5~H~5~^+^"]), "koordinatsion kimyo")

# 3-masala
P('3.a', m("Tenglama", 1, "A = log(I~0~/I) = ε · c · l (Lambert–Ber qonuni)"),
  "Yutilish (ekstinksiya) qanday aniqlanadi?", "U konsentratsiya va qatlam qalinligiga chiziqli bog'liq.",
  ("Ekstinksiya qanday aniqlanadi?", ["log(I~0~/I)", "I/I~0~", "I~0~ − I"]), "spektroskopiya")
P('3.b', s("[A^−^]", 1, 1.895e-2, "mol dm^−3^", foiz=1),
  "60 % yutilsa, qancha qismi o'tadi?", "Birliklarga e'tibor bering: ε cm^2^ mol^−1^ da berilgan.",
  ("I/I~0~ nechaga teng?", ["0.40", "0.60", "1.67"]), "spektroskopiya, eritmalar")
P('3.c', s("pK~a~", 1, 7.5, "", foiz=1),
  "Umumiy konsentratsiya kislota va anion yig'indisiga teng.", "Henderson–Hasselbalch tenglamasini qo'llang.",
  ("[HA] qanday topiladi?", ["c~umumiy~ − [A^−^]", "c~umumiy~ + [A^−^]", "[H^+^] ga teng deb olinadi"]), "kislota-asos muvozanati")

# 4-masala
P('4.a', [t("Qolgan gaz", 1, "O~2~|CO~2~|C~x~H~y~|N~2~", "O~2~", oz=True), m("Tushuntirish", 1, "Yonish mahsulotlari CO~2~ va H~2~O konsentrlangan KOH eritmasida to'liq yutiladi; ortiqcha kislorod qoladi.")],
  "KOH eritmasi qaysi gazlarni yutadi?", "Kislorod ortiqcha olinganiga e'tibor bering.",
  ("KOH qaysi yonish mahsulotini yutadi?", ["CO~2~", "O~2~", "H~2~"]), "gazlar, stexiometriya")
P('4.b', m("Modda miqdorining o'zgarishi (1 mol uglevodorod uchun)", 1, "(y/4 − 1) mol (suv gaz holida deb olinganda)"),
  "Umumiy yonish tenglamasini yozing.", "Mahsulot mollari yig'indisidan reaktantlar mollari yig'indisini ayiring.",
  ("C~x~H~y~ uchun O~2~ koeffitsienti qancha?", ["x + y/4", "x + y/2", "2x + y/2"]), "stexiometriya, gazlar")
P('4.c', m("Formula va hisob", 1, "15(x + y/4) = 120 − 67.5 = 52.5; x = 2, y = 6: C~2~H~6~ (etan)."),
  "Sarflangan kislorod hajmini toping.", "Sarflangan O~2~ va uglevodorod hajmlari nisbatidan x va y orasidagi tenglamani oling; qaysi butun sonlar real uglevodorodga mos keladi?",
  ("Qancha kislorod sarflangan?", ["120 − 67.5 cm^3^", "67.5 cm^3^", "120 cm^3^"]), "stexiometriya, gazlar")

# 5-masala
P('5.a', t("Monodeyterlangan A ning konfiguratsiyasi", 1, "Z|E", "Z", oz=True),
  "Bromlash va HBr ajralishi qaysi stereokimyo bilan borishini aniqlang.", "B va C tuzilishidan orqaga qarab A dagi D ning joyini toping, so'ng CIP ustunligini qo'llang.",
  ("Brom qo'sh bog'ga qanday birikadi?", ["anti", "syn", "ixtiyoriy"]), "stereokimyo, mexanizm")
P('5.b', m("Reaksiyalar va asoslash", 1, "Br~2~ *trans* (anti) birikadi; E2 mexanizmda H va Br anti-periplanar holatda ajraladi. Shuning uchun Z-A dan faqat B va C hosil bo'ladi:\n\n‹m6›"),
  "Ikkala bosqich ham stereospetsifik.", "Dibromidda qaysi H yoki D bromga anti joylasha olishini Nyumen proyeksiyasida tekshiring.",
  ("E2 ajralish qanday geometriyani talab qiladi?", ["H va Br anti-periplanar", "H va Br syn-periplanar", "Ixtiyoriy"]), "stereokimyo, mexanizm")

# 6-masala
P('6.a', [m("A", 1, "Siklopentadien\n\n‹m7›"), m("B", 1, "Siklopentadien monoepoksidi"), m("C", 1, "*trans*-Siklopent-4-en-1,3-diol (rasemat)"), m("D", 1, "*trans*-Siklopent-3-en-1,2-diol (rasemat)")],
  "Benzol pirolizining yengil fraksiyasidagi, oson dimerlanadigan C~5~ dienni eslang.", "Peroksikislota bitta qo'sh bog'ni epoksidlaydi; suv epoksidni ikki xil yo'l bilan ochadi.",
  ("Peroksikislota alkenni nimaga aylantiradi?", ["Epoksidga", "Diketonga", "Spirtga"]), "organik sintez, stereokimyo")
P('6.b', m("Reaksiya nomi", 1, "Diels–Alder reaksiyasi ([4+2]-siklobirikish); ajratishda dimerlanish va uning teskarisi (retro-Diels–Alder) ishlatiladi."),
  "Dien o'z-o'zi bilan ham reaksiyaga kirishishi mumkin.", "Olti a'zoli halqa hosil qiluvchi siklobirikishni eslang.",
  ("Bu siklobirikishda necha π-elektron qatnashadi?", ["4 + 2", "2 + 2", "4 + 4"]), "organik sintez, mexanizm")
P('6.c', m("Stereokimyoviy qoidalar", 1, "*sis*-birikish (dien va dienofilga nisbatan suprafasial) va endo-qoida: dienofildagi o'rinbosar asosan dien tomonga yo'nalgan bo'ladi.\n\n‹m8›"),
  "Reaksiya bir bosqichli, kelishilgan mexanizmda boradi.", "Ikki jihat: bog'larning bir tomondan hosil bo'lishi va o'rinbosarlarning afzal yo'nalishi.",
  ("Kelishilgan siklobirikishda dienofil geometriyasi nima bo'ladi?", ["Saqlanadi", "Aylanadi", "Aralashib ketadi"]), "stereokimyo, mexanizm")
P('6.d', m("Dimer tuzilishi", 1, "endo-Disiklopentadien:\n\n‹m9›"),
  "Bir molekula dien, ikkinchisi dienofil bo'ladi.", "6.c dagi qoidalardan qaysi izomer afzalligini aniqlang.",
  ("Qaysi izomer asosan hosil bo'ladi?", ["endo", "ekzo", "ikkalasi teng"]), "organik sintez, stereokimyo")
P('6.e', m("Mexanizm", 1, "OH^−^ epoksid halqasini orqa tomondan hujum qilib ochadi (mahsulotlar *trans*):\n\n‹m10›\n\n[Tarjimon izohi: manbada ikkala yo'l ham S~N~2 deb atalgan; C ga olib boradigan hujum qo'sh bog' orqali bo'ladi, ya'ni S~N~2′.]"),
  "Allil epoksidda nukleofil hujum qila oladigan joy bittadan ko'p.", "Epoksid uglerodiga to'g'ridan-to'g'ri yoki qo'sh bog' orqali hujum qilishni ko'rib chiqing.",
  ("Allil sistemada nukleofil yana qayerga hujum qilishi mumkin?", ["Qo'sh bog'ning uzoqdagi uglerodiga", "CH~2~ uglerodiga", "Epoksid kislorodiga"]), "mexanizm")
P('6.f', t("C va D izomerligi", 1, "tuzilish (konstitutsion) izomerlari|enantiomerlar|diastereomerlar|konformerlar", "tuzilish (konstitutsion) izomerlari", oz=True),
  "Atomlarning bog'lanish tartibini solishtiring.", "OH guruhlari qaysi uglerodlarda turganini yozing.",
  ("Stereoizomerlarda nima bir xil bo'ladi?", ["Atomlarning bog'lanish tartibi", "Fazoviy joylashuv", "Optik burish"]), "stereokimyo")
P('6.g', [s("C ning stereoizomerlari soni", 1, 3), s("D ning stereoizomerlari soni", 1, 4),
          m("O'zaro munosabatlari va tuzilishlari", 1, "C: *trans* — enantiomerlar jufti; *sis* — mezo (axiral); *sis* va *trans* diastereomer.\n\nD: ikkita diastereomer, har biri xiral (ikkita enantiomerlar jufti).\n\n‹m11›")],
  "Har bir diolda ikkita stereomarkaz bor.", "Molekulada ichki simmetriya tekisligi bor-yo'qligini tekshiring.",
  ("Stereoizomerlar soni qachon 2^n^ dan kam bo'ladi?", ["Mezo-shakl mavjud bo'lsa", "Halqa mavjud bo'lsa", "Qo'sh bog' mavjud bo'lsa"]), "stereokimyo")

# 7-masala
P('7.a', s("DNK ipining massasi", 1, 1e-3, "g", foiz=10),
  "Uzunlikni bitta nukleotid jufti uzunligiga bo'ling.", "Juftlar sonini 1000 juft massasi (10^−18^ g) yordamida massaga aylantiring.",
  ("Avval nima topiladi?", ["Nukleotid juftlari soni", "Xromosomalar soni", "Oqsillar soni"]), "biokimyo")
P('7.b', s("Nukleotid juftlari soni", 1, 2.25e9, "", foiz=1),
  "Har bir aminokislotani nechta nukleotid jufti kodlaydi?", "Kodlovchi juftlar sonini toping; u butun DNK ning faqat kichik ulushi.",
  ("Bitta aminokislota nechta nukleotid jufti bilan kodlanadi?", ["3", "6", "1"]), "biokimyo")
P('7.c', [t("DNK tuzilishi", 1, "bir zanjirli|qo'sh zanjirli", "bir zanjirli", oz=True), m("Asoslash", 1, "A : T va G : C nisbatlari birdan farq qiladi.")],
  "Chargaff qoidasini eslang.", "A va T, G va C ulushlarini solishtiring.",
  ("Qo'sh zanjirli DNK da qaysi tenglik bajariladi?", ["A = T va G = C", "A = G va T = C", "A + T = G + C"]), "biokimyo")

# 8-masala
P('8.a', m("Aminokislotalar ketma-ketligi", 1, "Tyr–Gly–Gly–Phe–Leu (Leu-enkefalin)"),
  "DNFB qaysi uchdagi aminokislotani belgilaydi?", "Ximotripsin aromatik qoldiqdan keyin uzadi; ajralgan bo'laklarni uchlarga joylashtiring.",
  ("DNFB qaysi qoldiqni belgilaydi?", ["N-uchdagi", "C-uchdagi", "O'rtadagi"]), "biokimyo")
P('8.b', [m("DNFB- va dansil-tirozin tuzilishlari", 1, "‹m12›"), m("Dansillashning afzalligi", 1, "Dansil hosilalari kuchli fluoressensiyalanadi, shuning uchun sezgirlik yuqori.")],
  "Ikkala reagent ham erkin amino guruh bilan reaksiyaga kirishadi.", "Dansil guruhining optik xossasini o'ylang.",
  ("Reagent tirozinning qaysi guruhiga (N-uchni aniqlashda) birikadi?", ["α-amino guruhga", "Karboksil guruhga", "Benzol halqasiga"]), "biokimyo, analitik kimyo")
P('8.c', m("Tushuntirish", 1, "Leu va Met ikkalasi ham qutbsiz aminokislota, yon zanjirlarining van der Waals radiuslari taqqoslanarli: –CH~2~–CH~2~–S–CH~3~ va –CH~2~–CH(CH~3~)~2~."),
  "Yon zanjirlarning qutbliligini solishtiring.", "Retseptor bilan bog'lanishda o'lcham va gidrofoblik muhim.",
  ("Metionin yon zanjiri qanday?", ["Qutbsiz (gidrofob)", "Manfiy zaryadli", "Musbat zaryadli"]), "biokimyo")
