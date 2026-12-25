MANBA = "Yechimlar — 24-IChO (Pittsburgh, 1992) rasmiy yechimlarining o'zbekcha tarjimasi."
BALL_RASMIY = False

# 1-masala
P('1.1', s("CO~2~ hajmi (n.sh.)", 1, 1.0e10, "dm^3^", foiz=3),
  "Oziq zanjiri bo'ylab orqaga yuring: kit → krill → diatom suvo'ti → fotosintez.", "Besh yildagi massa ortishini ikki marta o'nga ko'paytiring, so'ng fotosintez tenglamasi bo'yicha CO~2~ miqdorini va molyar hajmdan foydalanib hajmini toping.",
  ("1 mol glyukoza uchun necha mol CO~2~ kerak?", ["6", "1", "12"]), "stexiometriya, gazlar")
P('1.2', [s("Qayta ishlanadigan suv hajmi", 1, 4e13, "dm^3^", foiz=22), s("Okean hajmining ulushi (1000 kit)", 1, 3e-5, "", foiz=18)],
  "1 litr suvda qancha CO~2~ borligi 1.1-javobdagi hajm bilan solishtiriladi.", "Suv hajmi = kerakli CO~2~ hajmi / (1 dm^3^ suvdagi CO~2~ hajmi); ii) uchun dm^3^ va m^3^ birliklarini bir xil qiling.",
  ("1 dm^3^ necha m^3^?", ["10^−3^", "10^3^", "10^−6^"]), "stexiometriya, eritmalar")
P('1.3', s("NH~4~^+^ ning maksimal massasi", 1, 3e3, "kg", foiz=18),
  "Azot atomlari saqlanadi: har bir N atomidan bitta NH~4~^+^ hosil bo'lishi mumkin.", "Azot massasini toping, molga o'ting va NH~4~^+^ ning molyar massasiga ko'paytiring.",
  ("n(NH~4~^+^) nimaga teng?", ["n(N) ga", "n(N)/4 ga", "4·n(N) ga"]), "stexiometriya")
P('1.4', s("1000 ta kitdan CaSiO~3~ massasi", 1, 7.5e10, "g", foiz=6),
  "Nurash tenglamasida CaSiO~3~ va CO~2~ nisbatiga e'tibor bering.", "Bitta kitdagi uglerod massasidan n(CO~2~) ni toping, tenglama koeffitsientidan n(CaSiO~3~) ga o'ting va 1000 ga ko'paytiring.",
  ("n(CaSiO~3~) : n(CO~2~) nisbati qanday?", ["1 : 2", "1 : 1", "2 : 1"]), "stexiometriya")

# 2-masala
P('2.1', m("S~2~^2−^ ning Lyuis formulasi", 1, "S–S yakka bog', har bir S da uchta bo'linmagan elektron jufti, ionning zaryadi 2−:\n\n‹y1›"),
  "Ionda jami nechta valent elektron borligini sanang.", "Har bir S 6 ta valent elektron beradi, zaryad yana ikkita qo'shadi; oktet qoidasini qo'llang.",
  ("S~2~^2−^ da nechta valent elektron bor?", ["14", "12", "10"]), "tuzilish va bog'lanish")
P('2.2', m("Reaksiya tenglamasi", 1, "FeS~2~ + 7/2 O~2~ + H~2~O → Fe^2+^ + 2 SO~4~^2−^ + 2 H^+^"),
  "Oksidlovchi — kislorod; temirning oksidlanish darajasi o'zgarmaydi.", "Faqat oltingugurt oksidlanadi: elektron balansini tuzing, so'ng zaryadni H^+^ bilan tenglang.",
  ("Bu reaksiyada qaysi element oksidlanadi?", ["Oltingugurt", "Temir", "Vodorod"]), "elementlar kimyosi, stexiometriya")
P('2.3', m("Reaksiya tenglamasi", 1, "Fe^2+^ + 1/4 O~2~ + 3/2 H~2~O → FeOOH + 2 H^+^\n\n(1 mol Fe^2+^ ga qo'shimcha 2 mol H^+^)"),
  "FeOOH da temirning oksidlanish darajasi qanday?", "Fe(II) → Fe(III) bir elektronli oksidlanish; O~2~ koeffitsientini elektron balansidan toping.",
  ("FeO(OH) da temirning oksidlanish darajasi?", ["+3", "+2", "+4"]), "elementlar kimyosi, stexiometriya")
P('2.4', s("Zarur pirit miqdori", 1, 2.5e-4, "mol"),
  "Ikkala bosqichda hosil bo'ladigan H^+^ ni qo'shing.", "pH dan n(H^+^) ni toping va 1 mol FeS~2~ beradigan jami H^+^ moliga bo'ling.",
  ("1 mol FeS~2~ FeOOH gacha oksidlanganda jami necha mol H^+^ hosil bo'ladi?", ["4", "2", "6"]), "stexiometriya, kislota-asos muvozanati")
P('2.5', s("Fe~2~O~3~ massasi", 1, 1.05e7, "g"),
  "Ikki yildagi umumiy suv hajmidan boshlang.", "Hajm → n(Fe^2+^) → 75 % i Fe(III) → ikki mol Fe(III) dan bir mol Fe~2~O~3~.",
  ("n(Fe~2~O~3~) qanday bog'langan?", ["n(Fe(III))/2", "n(Fe(III))", "2·n(Fe(III))"]), "stexiometriya")

# 3-masala
P('3.1', [m("Koniferil spirti", 1, "{{smi:COc1cc(C=CCO)ccc1O|koniferil spirti}}"), m("A", 1, "{{smi:COc1cc(C(Br)C(Br)CO)ccc1O|A}}"),
          m("B", 1, "{{smi:O=CCO|B}}"), m("C", 1, "Dibenzoat:\n\n{{smi:COc1cc(C=CCOC(=O)c2ccccc2)ccc1OC(=O)c1ccccc1|C}}"),
          m("D", 1, "{{smi:COc1cc(C=CCBr)ccc1O|D}}"), m("E", 1, "{{smi:Oc1ccc(C=CCI)cc1O|E}}"), m("F", 1, "{{smi:COc1cc(C=CCO)ccc1OC|F}}")],
  "Ozonoliz mahsulotlari qo'sh bog' joyini va uglerod skeletini ko'rsatadi.", "NaHCO~3~ da erimaslik — karboksil yo'q; benzoil xlorid ikki joyga birikadi — ikkita OH bor; HI efir bog'ini uzadi.",
  ("Koniferil spirtida qanday gidroksil guruhlari bor?", ["Bitta fenol va bitta spirt OH", "Ikkita fenol OH", "Bitta karboksil guruhi"]), "organik sintez, tuzilish va bog'lanish")
P('3.2', m("A: xiral markazlar, to'rtta Fischer proyeksiyasi va R/S", 1, "Ikkita xiral markaz (rasmda yulduzcha bilan), 4 ta stereoizomer (2 juft enantiomer): (S,R) va (R,S); (S,S) va (R,R).\n\n‹y4›"),
  "Brom birikkan har bir uglerodning to'rt xil o'rinbosari borligini tekshiring.", "n ta xiral markaz uchun ko'pi bilan 2^n^ stereoizomer; Fischer proyeksiyasida H gorizontal turganda aniqlangan yo'nalish teskarisiga o'zgaradi.",
  ("A da nechta xiral markaz bor?", ["2", "1", "3"]), "stereokimyo")

# 4-masala
P('4.1', m("Geraniol (A)", 1, "(CH~3~)~2~C=CHCH~2~CH~2~C(CH~3~)=CHCH~2~OH\n\n‹y6›"),
  "Kuchli oksidlash qo'sh bog'larni uzadi; bo'laklarni uglerod uchlari bo'yicha ulang.", "Oksidlash aldegid yoki shu uglerod sonli kislota berishi — birlamchi spirt belgisi.",
  ("Oksidlanib aldegid bera oladigan spirt qanday spirt?", ["Birlamchi", "Ikkilamchi", "Uchlamchi"]), "organik sintez, tuzilish va bog'lanish")
P('4.2', m("B birikma", 1, "2,3,6,7-tetrabromo hosila:\n\n‹y7›"),
  "Brom qo'sh bog'ga birikadi.", "Ikkala C=C bog'ining har biriga bittadan Br~2~ molekulasi birikadi.",
  ("Br~2~ (CCl~4~) alken bilan qanday reaksiyaga kirishadi?", ["Qo'sh bog'ga birikadi", "Allil vodorodini almashtiradi", "OH ni almashtiradi"]), "organik sintez")
P('4.3', m("Ikki bromid", 1, "Uchlamchi (allil qayta guruhlanishi mahsuloti) va birlamchi bromid:\n\n‹y8›"),
  "Kislotali muhitda suv ajralib qanday karbokation hosil bo'ladi?", "Allil kationida musbat zaryad ikki uglerodga taqsimlanadi.",
  ("Geraniolning OH guruhi ketganda qanday kation hosil bo'ladi?", ["Rezonans barqarorlashgan allil kationi", "Vinil kationi", "Metil kationi"]), "mexanizm, organik sintez")
P('4.4', m("Qaysi bromid ko'proq hosil bo'ladi?", 1, "Manbada bu savolga aniq javob berilmagan: rasmiy yechim faqat ikkala bromidga olib boruvchi mexanizmni ko'rsatadi (har bir Br^−^ hujumi uchun 1 balldan).\n\n‹y9›"),
  "Allil kationining qaysi uglerodiga Br^−^ birikishi mumkin?", "Mahsulotlardagi qo'sh bog' necha o'rinbosarli ekanini va reaksiya sharoitining ta'sirini solishtiring.",
  ("Ikkala bromid qaysi umumiy oraliq zarrachadan hosil bo'ladi?", ["Allil kationidan", "Allil radikalidan", "Karbanionidan"]), "mexanizm")

# 5-masala
P('5.1', m("NO~2~ bog'lari (rezonans)", 1, "Ikki rezonans tuzilish; N da toq elektron:\n\n‹y10›"),
  "NO~2~ da valent elektronlar soni toq.", "Toq elektronni N ga qo'ying va ikkala N–O bog'ining teng kuchliligini rezonans bilan ifodalang.",
  ("NO~2~ nega paramagnit?", ["Juftlashmagan elektroni bor", "Hamma elektronlari juftlashgan", "Ionli birikma"]), "tuzilish va bog'lanish")
P('5.2', m("N~2~O~4~ hosil bo'lishi", 1, "Ikki NO~2~ ning toq elektronlari N–N bog'ini hosil qiladi:\n\n‹y11›"),
  "Dimerlanishda toq elektronlar nima bo'ladi?", "Ikki radikal azot atomlari orqali birikadi.",
  ("N~2~O~4~ da yangi bog' qaysi atomlar orasida hosil bo'ladi?", ["N va N", "O va O", "N va boshqa molekulaning O si (rasmiy javobdagi asosiy tuzilish)"]), "tuzilish va bog'lanish")
P('5.3', s("Parchalangan ulush", 1, 0.166, "", foiz=1.5),
  "Reaksiyaning ΔG° qiymatini hosil bo'lish qiymatlaridan toping.", "K~p~ = exp(−ΔG°/RT); 1 mol dan x qismi parchalansa, mol ulushlarni yozing va p = 1 atm ni qo'ying.",
  ("Muvozanatda jami mollar soni nechaga teng?", ["1 + x", "1 − x", "2x"]), "muvozanat, termodinamika")
P('5.4', s("Harorat", 1, 318, "K", foiz=0.5),
  "Yangi ulush uchun K~p~ ni qayta hisoblang.", "Vant-Goff tenglamasi: ln(K~2~/K~1~) = −(ΔH°/R)(1/T~2~ − 1/T~1~); ΔH° ni J mol^−1^ da qo'ying.",
  ("Endotermik reaksiyada ulush ikki barobar bo'lishi uchun harorat qanday o'zgaradi?", ["Ortadi", "Kamayadi", "O'zgarmaydi"]), "termodinamika, muvozanat")
P('5.5', s("Vaqt", 1, 4.2e-6, "s"),
  "Birinchi tartibli kinetikaning integral tenglamasini yozing.", "20 % parchalansa, qolgan ulushni logarifm ostiga qo'ying.",
  ("Qaysi tenglama to'g'ri?", ["ln(c/c~0~) = −kt", "1/c − 1/c~0~ = kt", "c~0~ − c = kt"]), "kinetika")
P('5.6', s("K~c~", 1, 1.8e2, "dm^3^ mol^−1^", foiz=4),
  "Muvozanatda to'g'ri va teskari reaksiya tezliklari teng.", "K~c~ to'g'ri va teskari tezlik konstantalarining nisbati; teskari reaksiya 5.5 da berilgan.",
  ("K~c~ qanday ifodalanadi?", ["k(to'g'ri)/k(teskari)", "k(teskari)/k(to'g'ri)", "k(to'g'ri)·k(teskari)"]), "kinetika, muvozanat")

# 6-masala
P('6.1', s("[CO~2~(aq)]", 1, 1.51e-5, "mol dm^−3^"),
  "Gazning eruvchanligi uning parsial bosimiga proporsional.", "Genri qonuni: c = K~H~·p; ppm ni atmosferaga o'tkazilgan qiymatdan foydalaning.",
  ("Genri qonuni qaysi?", ["c = K~H~·p", "c = K~H~/p", "p = K~H~·c^2^"]), "eritmalar, gazlar")
P('6.2', s("pH", 1, 5.59, "", foiz=0.5),
  "CO~2~ suv bilan H^+^ va HCO~3~^−^ beradi; ΔG° dan K ni toping.", "K = x^2^/[CO~2~], bu yerda x = [H^+^].",
  ("ΔG° va K bog'lanishi qanday?", ["K = exp(−ΔG°/RT)", "K = exp(ΔG°/RT)", "K = ΔG°/RT"]), "kislota-asos muvozanati, termodinamika")
P('6.3', s("ΔH°", 1, 7.5, "kJ mol^−1^"),
  "Gess qonuni: mahsulotlar minus reagentlar.", "H^+^(aq) ning hosil bo'lish entalpiyasi nol; suvni ham reagentlar qatoriga qo'shing.",
  ("Qaysi ifoda to'g'ri?", ["ΣΔ~f~H°(mahsulot) − ΣΔ~f~H°(reagent)", "ΣΔ~f~H°(reagent) − ΣΔ~f~H°(mahsulot)", "Faqat mahsulotlar yig'indisi"]), "termodinamika")
P('6.4', t("pH qanday o'zgaradi?", 1, "ortadi|kamayadi", "kamayadi"),
  "6.3-javobning ishorasiga qarang.", "Le-Shatelye prinsipi: isitish qaysi yo'nalishni qo'llaydi va [H^+^] ga nima bo'ladi?",
  ("Endotermik reaksiyada harorat ortsa K qanday o'zgaradi?", ["Ortadi", "Kamayadi", "O'zgarmaydi"]), "muvozanat, termodinamika")

# 7-masala
P('7.1', s("c(Cl^−^)", 1, 5.30e-4, "mol dm^−3^"),
  "Titrlashda Ag^+^ va Cl^−^ qanday mol nisbatida reaksiyaga kirishadi?", "n = cV dan n(Ag^+^) ni toping va namuna hajmiga bo'ling.",
  ("Mol nisbati Ag^+^ : Cl^−^ qanday?", ["1 : 1", "1 : 2", "2 : 1"]), "analitik kimyo, stexiometriya")
P('7.2', [s("Xlorid konsentratsiyasi", 1, 18.8, "mg dm^−3^"), t("Ustritsalar uchun yetarlimi?", 1, "Ha|Yo'q", "Ha", oz=True)],
  "Molyar konsentratsiyani massa konsentratsiyasiga o'tkazing.", "c(mg dm^−3^) = c(mol dm^−3^)·M·1000 va chegaraviy qiymat bilan solishtiring.",
  ("Qaysi molyar massa ishlatiladi?", ["Cl ning atom massasi", "Cl~2~ ning molyar massasi", "AgCl ning molyar massasi"]), "analitik kimyo")
P('7.3', m("Titrlash reaksiyasi", 1, "Ag^+^(aq) + Cl^−^(aq) → AgCl(s)"),
  "Analit va titrant nima ekanini aniqlang.", "Kam eriydigan oq cho'kma hosil bo'ladi.",
  ("Bu yerda titrant qaysi?", ["AgNO~3~", "K~2~CrO~4~", "Cl^−^"]), "analitik kimyo")
P('7.4', [m("Qisqa ionli tenglama", 1, "2 Ag^+^(aq) + CrO~4~^2−^(aq) → Ag~2~CrO~4~(s)"),
          t("G'isht-qizil rang beruvchi birikma", 1, "Ag~2~CrO~4~|AgCl|K~2~Cr~2~O~7~", "Ag~2~CrO~4~", oz=True)],
  "Indikator sifatida qanday tuz qo'shilgan edi?", "Cl^−^ tugagach, ortiqcha Ag^+^ indikator anioni bilan cho'kadi.",
  ("Indikator anioni qaysi?", ["Xromat", "Nitrat", "Xlorid"]), "analitik kimyo")
P('7.5', s("[Cl^−^]", 1, 2.5e-5, "mol dm^−3^"),
  "Qizil cho'kma paydo bo'layotganda ikkala cho'kma uchun ham muvozanat bajariladi.", "Avval Ag~2~CrO~4~ ning K~sp~ idan [Ag^+^] ni, so'ng AgCl ning K~sp~ idan [Cl^−^] ni toping.",
  ("Ag~2~CrO~4~ uchun K~sp~ ifodasi qaysi?", ["[Ag^+^]^2^[CrO~4~^2−^]", "[Ag^+^][CrO~4~^2−^]", "[Ag^+^][CrO~4~^2−^]^2^"]), "eritmalar, analitik kimyo")
P('7.6', m("Raqobatchi reaksiya", 1, "2 CrO~4~^2−^ + 2 H^+^ → Cr~2~O~7~^2−^ + H~2~O\n\nyoki CrO~4~^2−^ + H^+^ → HCrO~4~^−^"),
  "Kislotali muhitda xromat ioniga nima bo'ladi?", "Xromat protonlanadi va indikator ionining konsentratsiyasi kamayadi.",
  ("Kislota qo'shilganda xromatning sariq eritmasi qanday tusga kiradi?", ["To'q sariq (dixromat)", "Yashil", "Rangsiz"]), "kislota-asos muvozanati, analitik kimyo")
P('7.7', t("Bufer sistema", 1, ["0.10 M sut kislota / 0.10 M natriy laktat", "0.10 M sirka kislota / 0.10 M natriy atsetat", "0.10 M natriy digidrofosfat / 0.10 M natriy gidrofosfat", "0.10 M ammoniy xlorid / 0.10 M ammiak"], "0.10 M natriy digidrofosfat / 0.10 M natriy gidrofosfat"),
  "Bufer sig'imi qachon eng katta bo'ladi?", "Har bir kislota uchun pK~a~ ni hisoblab, kerakli pH bilan solishtiring.",
  ("Teng konsentratsiyali bufer uchun pH nimaga teng?", ["pK~a~", "14 − pK~a~", "K~a~"]), "kislota-asos muvozanati")
P('7.8', [s("m(NaH~2~PO~4~)", 1, 6.0, "g"), s("m(Na~2~HPO~4~)", 1, 7.1, "g")],
  "Zaxira eritmada har ikkala komponent konsentratsiyasi bufer ro'yxatidagidek.", "m = c·V·M; V ni dm^3^ ga o'tkazing.",
  ("500 cm^3^ necha dm^3^?", ["0.500", "5.00", "0.0500"]), "stexiometriya, kislota-asos muvozanati")
P('7.9', s("c(Cl^−^)", 1, 5.16e-4, "mol dm^−3^"),
  "Volhard usuli — teskari titrlash.", "n(Cl^−^) = qo'shilgan n(Ag^+^) − KSCN bilan titrlangan n(Ag^+^).",
  ("Ag^+^ va SCN^−^ qanday nisbatda reaksiyaga kirishadi?", ["1 : 1", "1 : 2", "2 : 1"]), "analitik kimyo, stexiometriya")
P('7.j', [t("Tuyulma massa qanday bo'ladi?", 1, "yuqori|past", "yuqori"), s("Ikki qiymat farqi", 1, 0.006, "g", foiz=3)],
  "Parchalanishdan keyin qattiq qoldiqda nimalar qoladi?", "Yo'qolgan AgCl, hosil bo'lgan Ag va Cl~2~ dan qayta hosil bo'lgan AgCl massalarini alohida hisoblang.",
  ("Cl~2~ ortiqcha Ag^+^ bilan reaksiyasida 3 mol Cl~2~ dan necha mol AgCl hosil bo'ladi?", ["5", "3", "6"]), "stexiometriya, analitik kimyo")

# 8-masala
P('8.1', m("Ustun azot zarrachalari", 1, "Manbadagi javob: i) N~2~; ii) NO~3~^−^.\n\n**Diqqat:** diagrammaga ko'ra javoblar o'rin almashib qolgan. O'zingizni shunday baholang: i) NO~3~^−^; ii) N~2~."),
  "O~2~ ga boy suvda potensial yuqori, O~2~ kam suvda past bo'ladi.", "Azot diagrammasida ko'rsatilgan pH da potensiali turlicha sohalarni o'qing; kislorod chizig'ini suv diagrammasidan oling.",
  ("O~2~ ga boy muhit diagrammaning qaysi qismiga mos?", ["Yuqori E", "Past E", "E ga bog'liq emas"]), "elektrokimyo, elementlar kimyosi")
P('8.2', [t("pH ≈ 6, O~2~ ga boy (i)", 1, "Mn^2+^|MnO~2~|Mn(OH)~2~|MnO~4~^−^", "MnO~2~", oz=True),
          t("pH ≈ 12, O~2~ kamaygan (ii)", 1, "Mn^2+^|MnO~2~|Mn(OH)~2~|MnO~4~^−^", "Mn(OH)~2~", oz=True)],
  "Marganes diagrammasida berilgan pH bo'ylab vertikal chiziq o'tkazing.", "O~2~ ga boy holatda yuqoridagi, kamaygan holatda pastroqdagi sohani o'qing.",
  ("Kislorodsiz muhitda Mn ning qanday oksidlanish darajasi kutiladi?", ["Past", "Eng yuqori", "Faqat +7"]), "elektrokimyo, elementlar kimyosi")
P('8.3', [m("Qora qattiq modda (i)", 1, "MnO~2~"), m("Yer osti suvidagi zarracha (ii)", 1, "Mn^2+^(aq)")],
  "Yer ostida kislorod kam, unitazda suv havo bilan to'qnashadi.", "pH ≈ 5 da past va yuqori potensialdagi marganes sohalarini solishtiring.",
  ("Suv havoda turganda marganes bilan nima bo'ladi?", ["Oksidlanadi", "Qaytariladi", "O'zgarmaydi"]), "elektrokimyo, elementlar kimyosi")
P('8.4', [m("Ikki azot zarrachasi (i)", 1, "NO~3~^−^ va N~2~"), t("Amalda oksidlamaydigani (ii)", 1, "NO~3~^−^|N~2~", "N~2~", oz=True)],
  "Oksidlovchining sohasi Mn^2+^/Mn chizig'idan yuqorida yotishi kerak.", "Termodinamik imkoniyat kinetik to'siqni hisobga olmaydi; qaysi molekulada bog' juda mustahkam?",
  ("Termodinamik ruxsat etilgan reaksiya nega bormasligi mumkin?", ["Aktivlanish energiyasi katta", "ΔG musbat", "Muvozanat konstantasi birga teng"]), "elektrokimyo, kinetika")
P('8.5', t("NH~3~/NH~4~^+^ ni N~2~ gacha oksidlaydigan shakllar", 1, ["Mn", "Mn(OH)~2~", "Mn^2+^", "Mn~3~O~4~", "Mn~2~O~3~", "MnO~2~", "MnO~4~^2−^", "MnO~4~^−^"], "Mn~3~O~4~|Mn~2~O~3~|MnO~2~|MnO~4~^2−^|MnO~4~^−^"),
  "Oksidlovchining barqarorlik chegarasi N~2~/NH~4~^+^ chizig'idan yuqorida bo'lishi kerak.", "Avval Mn ning qaysi shakllari qaytarila olishini ajrating, so'ng ikki diagrammadagi chiziqlarni solishtiring.",
  ("Oksidlovchi reaksiyada nima bo'ladi?", ["Qaytariladi", "Oksidlanadi", "O'zgarmaydi"]), "elektrokimyo, elementlar kimyosi")
P('8.6', [m("NH~4~MnO~4~ barqarormi? (i)", 1, "Manbadagi javob: **HA**.\n\n**Diqqat:** bu javob 8.5 va iii) bandga zid ko'rinadi (diagrammaga ko'ra MnO~4~^−^ NH~4~^+^ ni oksidlaydi). «Yo'q» deb asoslab javob bergan bo'lsangiz, o'zingizga ball qo'ying."),
          t("(NH~4~)~2~MnO~4~ barqarormi? (ii)", 1, "Ha|Yo'q", "Yo'q", oz=True),
          m("NH~4~MnO~4~ parchalanishi (iii)", 1, "2 NH~4~MnO~4~ → 2 MnO~2~ + N~2~ + 4 H~2~O"),
          m("(NH~4~)~2~MnO~4~ parchalanishi (iv)", 1, "(NH~4~)~2~MnO~4~ → Mn + N~2~ + 4 H~2~O")],
  "Tuzdagi kation va anion bir-biri bilan oksidlanish-qaytarilish reaksiyasiga kirisha oladimi?", "8.5-javobingizni ikkala anionga qo'llang; tenglamalarda N, O va H ni tenglang.",
  ("Bu tuzlarda qaytaruvchi qaysi?", ["NH~4~^+^", "Manganat anionlari", "Suv"]), "elektrokimyo, stexiometriya")
P('8.7', [t("KNO~3~ + Mn: xavflimi? (i)", 1, "Xavfli|Xavfli emas", "Xavfli", oz=True),
          t("KNO~3~ + MnO~2~: xavflimi? (ii)", 1, "Xavfli|Xavfli emas", "Xavfli emas", oz=True)],
  "Portlash xavfi — kuchli oksidlovchi va qaytaruvchi birga bo'lganda.", "Har juftlikda qaytaruvchi bor-yo'qligini diagrammalardagi chiziqlar joylashuvidan aniqlang.",
  ("Qaysi juftlikda reaksiya kutiladi?", ["Oksidlovchi + qaytaruvchi", "Ikki kuchli oksidlovchi", "Ikki inert modda"]), "elektrokimyo")
P('8.8', s("E", 1, 1.34, "V", foiz=2),
  "Yarim reaksiyani H^+^ bilan yozing: nechta elektron va proton?", "Nernst: E = E° + (0.0591/n)·log([oksidlangan shakl][H^+^]^m^).",
  ("MnO~4~^−^ → MnO~2~ da nechta elektron qatnashadi?", ["3", "5", "1"]), "elektrokimyo")

# 9-masala
P('9.1', m("Mahsulotlar", 1, "Natriy atsetat va 3-metilbutan-1-ol (izoamil spirti):\n\n{{smi:CC(=O)[O-].[Na+]|natriy atsetat}}\n\n{{smi:CC(C)CCO|3-metilbutan-1-ol}}"),
  "Ishqor murakkab efirga nima qiladi?", "Atsil–kislorod bog'i uziladi.",
  ("Ishqoriy gidrolizda nima hosil bo'ladi?", ["Karboksilat tuzi va spirt", "Kislota va alken", "Aldegid va spirt"]), "organik sintez")
P('9.2', [m("I~2~/NaOH bilan (i)", 1, "CHI~3~ va natriy geksanoat CH~3~(CH~2~)~4~COO^−^Na^+^"),
          m("NaBH~4~ bilan (ii)", 1, "Geptan-2-ol: CH~3~(CH~2~)~4~CH(OH)CH~3~"),
          m("CH~3~CH~2~MgBr, so'ng H~3~O^+^ (iii)", 1, "3-Metiloktan-3-ol: CH~3~(CH~2~)~4~C(OH)(CH~3~)CH~2~CH~3~")],
  "Har uchala reagent karbonil guruhiga ta'sir qiladi, lekin turlicha.", "Metilketonlar uchun galoform reaksiyasi; gidrid va Grignard — nukleofil birikish.",
  ("I~2~/NaOH qaysi birikmalar uchun xos sinov?", ["Metilketonlar", "Uchlamchi spirtlar", "Alkanlar"]), "organik sintez")
P('9.3', [m("O~3~; Zn, H~3~O^+^ (i)", 1, "2 HCHO, (CH~3~)~2~CO, CH~3~COCH~2~CH~2~CHO, OHCCH~2~CH~2~COCHO\n\n‹y24›"),
          m("O~3~; H~2~O~2~, H~3~O^+^ (ii)", 1, "Rasmiy javob:\n\n‹y25›\n\n**Diqqat:** uchinchi mahsulot oksidlovchi sharoitda CH~3~COCH~2~CH~2~COOH (levulin kislota) bo'lishi kerak; rasmda diketon chizilgan. Kislotani yozgan bo'lsangiz, to'g'ri deb baholang.")],
  "Har bir C=C bog'ini uzing va har ikki uchga kislorod qo'ying.", "Qaytaruvchi ishlovda aldegidlar qoladi, oksidlovchi ishlovda ular kislotagacha oksidlanadi.",
  ("Molekulada nechta C=C bog'i bor?", ["4", "3", "2"]), "organik sintez, tuzilish va bog'lanish")
P('9.4', [m("H~2~SO~4~, isitish (i)", 1, "Alkenlar (qayta guruhlanish bilan):\n\n‹y26›"),
          m("Oksidlanish va eterifikatsiya (ii, iii)", 1, "ii) 4-metilgeksan-3-on; iii) sirka kislota efiri:\n\n‹y27›")],
  "Ikkilamchi spirt: degidratlanish, oksidlanish va eterifikatsiya.", "Degidratlanishda karbokation qo'shni uglerodga gidrid siljishi bilan qayta guruhlanishi mumkin.",
  ("Ikkilamchi spirt Na~2~Cr~2~O~7~ bilan nima beradi?", ["Keton", "Aldegid", "Karbon kislota"]), "organik sintez, mexanizm")
P('9.5', m("Olti reaksiya mahsulotlari (sis/trans bilan)", 1, "i) *trans*-1,2-dibromo-1-metilsiklogeksan; ii) *sis*-1-metilsiklogeksan-1,2-diol; iii) 1-metilsiklogeksanol; iv) 1-bromo-2-metilsiklogeksan (*sis* va *trans*); v) *trans*-2-metilsiklogeksanol; vi) metilsiklogeksan.\n\n‹y28›"),
  "Har bir reaksiya uchun birikish yo'nalishi (Markovnikov yoki aksi) va stereokimyosini aniqlang.", "Br~2~ — anti birikish; KMnO~4~ va BH~3~ — sin; peroksid ishtirokida HBr radikal mexanizm bo'yicha boradi.",
  ("Peroksid ishtirokida HBr qanday birikadi?", ["Markovnikov qoidasiga qarshi", "Markovnikov qoidasi bo'yicha", "Umuman birikmaydi"]), "organik sintez, stereokimyo")
