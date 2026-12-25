MANBA = "Yechimlar — 21-IChO (Halle, 1989) rasmiy yechimlarining o'zbekcha tarjimasi."
BALL_RASMIY = False

# 1-masala
P('1.1', [m("Cu^2+^ ning yodid bilan reaksiyasi", 1, "2 Cu^2+^ + 4 IO~3~^−^ + 24 I^−^ + 24 H^+^ → 2 CuI + 13 I~2~ + 12 H~2~O"),
          m("Titrlash reaksiyasi", 1, "I~2~ + 2 S~2~O~3~^2−^ → 2 I^−^ + S~4~O~6~^2−^")],
  "Kislotali muhitda yodid bilan eritmadagi qaysi zarrachalar qaytariladi?", "Mis(II) ham, yodat ham qaytariladi; mis(I) yodid bilan cho'kma beradi. Ajralgan modda tiosulfat bilan titrlanadi.",
  ("Ortiqcha yodid bilan Cu^2+^ qanday mahsulot beradi?", ["CuI cho'kmasi va I~2~", "Cu metali va I~2~", "CuI~2~ eritmasi"]), "stexiometriya, analitik kimyo")
P('1.2', [s("c(Cu^2+^)", 1, 0.0115, "mol dm^−3^", foiz=1), s("K~sp~", 1, 6.08e-6, "", foiz=1.5)],
  "Tiosulfat miqdoridan yod miqdoriga, undan mis miqdoriga o'ting. Cu(IO~3~)~2~ eriganda har bir Cu^2+^ ga nechta yodat to'g'ri keladi?",
  "1.1 tenglamalaridagi koeffitsientlardan n(Cu^2+^) ni toping va K~sp~ = [Cu^2+^][IO~3~^−^]^2^ ifodasiga qo'ying.",
  ("Qaysi ifoda to'g'ri?", ["K~sp~ = 4[Cu^2+^]^3^", "K~sp~ = 2[Cu^2+^]^2^", "K~sp~ = [Cu^2+^]^2^"]), "analitik kimyo, muvozanat, stexiometriya")

# 2-masala
P('2.1', m("Yig'indi reaksiya (3)", 1, "7 CH~4~ + 3 O~2~ + H~2~O → 7 CO + 15 H~2~ (ΔH = 0)"),
  "(1) reaksiya issiqlik chiqaradi, (2) reaksiya issiqlik yutadi. Ularni qanday nisbatda qo'shish kerak?",
  "(1) ning ΔH qiymati −36 kJ mol^−1^: uni nechaga ko'paytirsangiz (2) ning issiqligini to'liq qoplaydi?",
  ("ΔH = 0 bo'lishi uchun (1) va (2) qaysi nisbatda olinadi?", ["6 : 1", "1 : 6", "1 : 1"]), "termodinamika, stexiometriya")
P('2.2', [s("W~a~ (ikki bosqichli usul)", 1, 1.99, "MJ", foiz=1), s("Ikki usulning siqish ishlari farqi", 1, 1.41, "MJ", foiz=1.5)],
  "O'zgarmas haroratda ideal gazni siqish ishi W = nRT ln(p~2~/p~1~). Reaksiyada gaz mollari soni qanday o'zgaradi?",
  "Ikki bosqichli usulda birinchi bosqichda boshlang'ich aralashma, ikkinchisida mahsulotlar aralashmasi siqiladi; bir bosqichli usulda faqat mahsulotlar siqiladi.",
  ("(3) tenglama bo'yicha reaksiyada gaz mollari soni necha marta ortadi?", ["2 marta", "3 marta", "O'zgarmaydi"]), "termodinamika, gazlar")
P('2.3', [s("n(CO)", 1, 6.8, "mol", foiz=1.5), s("n(CO~2~)", 1, 51.2, "mol", foiz=1), s("n(H~2~)", 1, 73.2, "mol", foiz=1),
          s("n(H~2~O)", 1, 166.8, "mol", foiz=1), s("n(N~2~)", 1, 2.0, "mol")],
  "Reaksiyada gaz mollari soni o'zgarmaydi, shuning uchun K ni to'g'ridan-to'g'ri mol sonlari orqali yozish mumkin.",
  "x mol CO reaksiyaga kirsin; to'rtala moddaning muvozanatdagi miqdorini x orqali yozib, kvadrat tenglamani yeching.",
  ("Muvozanatda H~2~ miqdori qanday ifodalanadi?", ["40 + x", "x", "40 − x"]), "muvozanat, gazlar")

# 3-masala
P('3.1', [m("CaCO~3~ suspenziyasi bilan", 1, "SO~2~ + CaCO~3~ + ½ O~2~ + 2 H~2~O → CaSO~4~·2H~2~O + CO~2~"),
          m("Ca(OH)~2~ suspenziyasi bilan", 1, "SO~2~ + Ca(OH)~2~ + ½ O~2~ + H~2~O → CaSO~4~·2H~2~O")],
  "Qoldiq — gips. Oltingugurtning oksidlanish darajasi qanday o'zgarishi kerak?", "SO~2~ havo kislorodi bilan S(VI) gacha oksidlanadi va kalsiy sulfat kristallgidrati hosil bo'ladi.",
  ("Oksidlovchi nima?", ["Havodagi O~2~", "CaCO~3~", "Suv"]), "stexiometriya, elementlar kimyosi")
P('3.2', [s("Kuniga sarflanadigan CaCO~3~", 1, 1530, "kg", foiz=1), s("Kuniga olinadigan gips", 1, 2630, "kg", foiz=1)],
  "Avval bir soatda o'tadigan SO~2~ ning mol sonini toping (V~m~ = 22.4 dm^3^ mol^−1^).", "95 % ushlanadi va sutkada 24 soat ishlanadi; CaCO~3~ va gips mol nisbati 1 : 1.",
  ("Gips massasi CaCO~3~ massasidan qanday olinadi?", ["172/100 ga ko'paytiriladi", "100/172 ga ko'paytiriladi", "136/100 ga ko'paytiriladi"]), "stexiometriya, gazlar")
P('3.3', s("pH", 1, 3.88, "", foiz=0.6),
  "Rasmiy yechimda bir soatlik gaz hajmidagi SO~2~ olingan. Uning suvdagi konsentratsiyasini toping.", "Kislota ancha kuchli va suyultirilgan: soddalashtirmasdan kvadrat tenglama yeching.",
  ("[H~3~O^+^] = √(K~a~·c) taqribiy formulasini bu yerda ishlatib bo'ladimi?", ["Yo'q, kislota deyarli to'liq dissotsilangan", "Ha, har doim", "Ha, chunki c juda kichik"]), "kislota-asos muvozanati")
P('3.4', [m("Yutish reaksiyasi (teskarisi — qayta olish)", 1, "SO~2~ + Na~2~SO~3~ + H~2~O → 2 NaHSO~3~ (qayta olishda muvozanat chapga siljitiladi)"),
          t("SO~2~ ni qayta olishni oshiradigan yo'llar", 1, "haroratni ko'tarish|haroratni pasaytirish|bosimni pasaytirish|bosimni oshirish|pH ni kamaytirish|pH ni oshirish",
            "haroratni ko'tarish|bosimni pasaytirish|pH ni kamaytirish", oz=True)],
  "Sulfit eritmasi SO~2~ bilan nordon tuz hosil qiladi. Gazning suvdan chiqishiga nima yordam beradi?", "Le Shatelye prinsipi: gazlarning eruvchanligiga harorat, bosim va muhit qanday ta'sir qiladi?",
  ("Gazning suyuqlikdagi eruvchanligi harorat ko'tarilganda qanday o'zgaradi?", ["Kamayadi", "Ortadi", "O'zgarmaydi"]), "muvozanat, elementlar kimyosi")

# 4-masala
P('4.1', m("Reaksiya tenglamasi", 1, "2 P + 5 Cl~2~ → 2 PCl~5~ (nishonlangan ^32^P bilan)"),
  "Qizil fosfor xlor bilan bevosita ta'sirlashadi.", "Ortiqcha xlorda fosfor eng yuqori oksidlanish darajasigacha oksidlanadi.",
  ("PCl~5~ olish uchun xlor qanday miqdorda olinadi?", ["Ortiqcha", "Yetishmaydigan", "Fosfor bilan ekvimolyar"]), "elementlar kimyosi, stexiometriya")
P('4.2', [m("II ning to'liq gidrolizi", 1, "PCl~5~ + 8 OH^−^ → PO~4~^3−^ + 5 Cl^−^ + 4 H~2~O"),
          m("III ning to'liq gidrolizi", 1, "Cl~3~PNPOCl~2~ + 11 OH^−^ → 2 PO~4~^3−^ + NH~3~ + 5 Cl^−^ + 4 H~2~O")],
  "Kuchli ishqorda barcha P–Cl va P–N bog'lari uziladi.", "Fosfor fosfat ionga, azot ammiakka, xlor xlorid ionga aylanadi; atomlar va zaryad balansini tekshiring.",
  ("III dagi azot gidrolizdan keyin nimaga aylanadi?", ["NH~3~", "N~2~", "NO~3~^−^"]), "elementlar kimyosi, stexiometriya")
P('4.3', s("Zarur vaqt", 1, 142.5, "kun", foiz=0.5),
  "Radioaktiv yemirilish birinchi tartibli jarayon.", "λ = ln 2 / t~1/2~ va A = A~0~e^−λt^ dan t ni ifodalang.",
  ("A/A~0~ = 10^−3^ bo'lganda t nimaga teng?", ["ln(10^3^)/λ", "λ/ln(10^3^)", "10^3^/λ"]), "yadro kimyosi, kinetika")
P('4.4', [m("1-mexanizm", 1, "Kislorod atomi orqali hujum: ‹m2›"), m("2-mexanizm", 1, "Azot atomi orqali hujum: ‹m3›")],
  "I anionida manfiy zaryad delokallashgan: unda nechta nukleofil markaz bor?", "Elektrofil PCl~4~^+^ anionning ikki xil atomiga birikishi mumkin; har bir holda qaysi mahsulot ^32^P ni olib ketishini kuzating.",
  ("I anionidagi ikkita muqobil nukleofil markaz qaysilar?", ["Kislorod va azot", "Fosfor va xlor", "Xlor va kislorod"]), "mexanizm, elementlar kimyosi")
P('4.5', [t("PCl~4~^+^ hujum qiladigan nukleofil markaz", 1, "kislorod atomi|azot atomi|xlor atomi", "kislorod atomi", oz=True),
          m("Asoslash (solishtirma aktivliklar)", 1, "A~sp~(II) = 18.6 Bq/mg, A~sp~(III) = 0.18 Bq/mg, A~sp~(IV) = 18.5 Bq/mg. A~sp~(II) ≈ A~sp~(IV): nishonlangan fosfor IV (POCl~3~) ga o'tgan, demak birinchi mexanizm ehtimolli.")],
  "Turli massali namunalarni solishtirish uchun har birining solishtirma aktivligini (Bq/mg) hisoblang.", "Qaysi mahsulot boshlang'ich II ning solishtirma aktivligini saqlab qolganini toping va 4.4 dagi mexanizmlar bilan solishtiring.",
  ("Qaysi kattalik solishtiriladi?", ["Aktivlikning cho'kma massasiga nisbati", "Aktivlikning o'zi", "Cho'kma massasining o'zi"]), "mexanizm, yadro kimyosi")
P('4.6', s("Eruvchanlik S", 1, 2.5e-5, "mol dm^−3^", foiz=3),
  "pH = 10 da fosfatning asosiy shaklini aniqlang.", "Mg^2+^ konsentratsiyasi S ga teng; [PO~4~^3−^] ni asosiy shakl va K~3~ orqali ifodalab, K~sp~ ga qo'ying.",
  ("pH = 10 da fosfatning asosiy shakli qaysi?", ["HPO~4~^2−^", "PO~4~^3−^", "H~2~PO~4~^−^"]), "muvozanat, kislota-asos muvozanati")

# 5-masala
P('5.1', m("Uchta konstitutsion izomer va nomlari", 1, "1,1-, 1,2- va 1,3-siklobutandikarbon kislotalar ‹m4›"),
  "To'rt a'zoli halqada ikkita COOH guruhini necha xil joylashtirish mumkin?", "Savol konstitutsion izomerlar haqida: fazoviy izomerlarni hisobga olmang.",
  ("Nechta konstitutsion izomer bor?", ["3 ta", "2 ta", "4 ta"]), "tuzilish va bog'lanish, stereokimyo")
P('5.2', m("I, II va III ning stereoformulalari", 1, "I va II — trans-izomerlar, III — sis-izomer: ‹m5›"),
  "Ikkita COOH guruhi halqa tekisligiga nisbatan bir tomonda yoki turli tomonda bo'lishi mumkin.", "Turli tomonda joylashgan shaklning ko'zgudagi aksi o'zi bilan ustma-ust tushadimi?",
  ("Qaysi shakl simmetriya tekisligiga ega?", ["sis-shakl", "trans-shakl", "Ikkalasi ham"]), "stereokimyo")
P('5.3', [t("Enantiomerlar juftligi", 1, "ikkita trans-izomer|sis-izomer va birinchi trans-izomer|sis-izomer va ikkinchi trans-izomer", "ikkita trans-izomer", oz=True),
          t("Diastereomer juftliklar (barchasi)", 1, "ikkita trans-izomer|sis-izomer va birinchi trans-izomer|sis-izomer va ikkinchi trans-izomer",
            "sis-izomer va birinchi trans-izomer|sis-izomer va ikkinchi trans-izomer", oz=True)],
  "Enantiomerlar — bir-birining ko'zgudagi aksi bo'lgan, ustma-ust tushmaydigan izomerlar.", "Ko'zgu aksi bo'lmagan stereoizomerlar diastereomer deyiladi.",
  ("Mezo-shaklning enantiomeri bormi?", ["Yo'q", "Ha, bitta", "Ha, ikkita"]), "stereokimyo")
P('5.4', m("Reaksiya", 1, "sis-Diastereomer suv yo'qotib angidrid hosil qiladi (trans-izomer bunday qilmaydi): ‹m6›"),
  "Qaysi reaksiya uchun ikkala COOH guruhi fazoda yaqin turishi kerak?", "Qizdirilganda dikarbon kislotalardan halqali hosila olinishi mumkin.",
  ("Qaysi izomerda COOH guruhlari yaqin joylashgan?", ["sis", "trans", "Farqi yo'q"]), "stereokimyo, organik sintez")
P('5.5', m("Ajratish usuli", 1, "trans-Diastereomerni (enantiomerlar aralashmasini) optik faol asos bilan cho'ktirib ajratish mumkin."),
  "Enantiomerlarning fizik xossalari bir xil. Ularni xossalari farq qiladigan birikmalarga aylantirish kerak.", "Kislota bo'lgani uchun xiral reagent bilan tuz hosil qiling.",
  ("Xiral asos bilan ikki enantiomer nima hosil qiladi?", ["Diastereomer tuzlar", "Enantiomer tuzlar", "Bir xil tuz"]), "stereokimyo")
P('5.6', [t("Ikkita trans-izomer (I va II)", 1, "biri R,R, ikkinchisi S,S|ikkalasi ham R,S|biri R,R, ikkinchisi R,S", "biri R,R, ikkinchisi S,S", oz=True),
          t("sis-izomer (III)", 1, "R,R|S,S|R,S", "R,S", oz=True)],
  "Har bir asimmetrik uglerodda o'rinbosarlarning kattalik tartibini aniqlang.", "Tartib: COOH > COOH tutgan halqa uglerodi > CH~2~ > H.",
  ("Asimmetrik ugleroddagi eng katta o'rinbosar qaysi?", ["COOH", "Qo'shni CH(COOH)", "CH~2~"]), "stereokimyo")

# 6-masala
P('6.1', m("Uchala kislotaning tuzilishi", 1, "‹m8›"),
  "Nomdagi son uglerodlar sonini, «9-en» qo'sh bog' o'rnini bildiradi.", "Z belgisi qo'sh bog' atrofidagi zanjir bo'laklari bir tomonda ekanini anglatadi.",
  ("Z-izomerda qo'sh bog' yonidagi zanjirlar qanday joylashadi?", ["Bir tomonda", "Qarama-qarshi tomonda", "Bir to'g'ri chiziqda"]), "tuzilish va bog'lanish, biokimyo")
P('6.2', m("Triatsilglitserid tuzilishi", 1, "Glitserin uchta kislota bilan uchta murakkab efir bog'i hosil qiladi, masalan: ‹m9›"),
  "Glitserinda nechta gidroksil guruhi bor?", "Har bir OH guruhi bitta yog' kislota bilan murakkab efir hosil qiladi.",
  ("Triatsilglitseridda qanday bog'lar bor?", ["Murakkab efir bog'lari", "Oddiy efir bog'lari", "Amid bog'lari"]), "biokimyo")
P('6.3', [m("Gidroliz tenglamasi", 1, "Triglitserid + 3 NaOH → glitserin + uchta yog' kislotaning natriyli tuzi ‹m10›"),
          m("Gidroliz mexanizmi", 1, "OH^−^ karbonil uglerodga birikadi, tetraedrik oraliq zarracha hosil bo'lib, so'ng alkogol ajraladi: ‹m11›")],
  "Ishqoriy muhitda murakkab efir gidrolizi qaytmas (sovunlanish).", "Nukleofil karbonil uglerodga hujum qiladi; tetraedrik oraliq zarrachani chizing.",
  ("Mexanizmning birinchi bosqichi qaysi?", ["OH^−^ ning karbonil uglerodga birikishi", "Efir kislorodining protonlanishi", "Atsil kationining ajralishi"]), "mexanizm, biokimyo")
P('6.4', t("Suvda eng kam eriydigan kislota", 1, "C~21~H~43~COOH|C~17~H~35~COOH|C~5~H~11~COOH", "C~21~H~43~COOH"),
  "Molekulaning qaysi qismi suvni «yoqtirmaydi»?", "Uglevodorod zanjiri uzunligi bilan gidrofoblik qanday o'zgaradi?",
  ("Uglevodorod zanjiri uzaysa, eruvchanlik qanday o'zgaradi?", ["Kamayadi", "Ortadi", "O'zgarmaydi"]), "biokimyo, tuzilish va bog'lanish")
P('6.5', m("Fosfatid kislota tuzilishi", 1, "Glitserinning ikkita OH guruhi yog' kislotalar bilan, uchinchisi fosfat kislota bilan efirlangan: ‹m12›"),
  "Fosfatid kislotada bitta atsil guruhi o'rnida boshqa kislota qoldig'i turadi.", "Glitserinning chetki uglerodidagi atsil guruhini fosfat guruhiga almashtiring.",
  ("Fosfatid kislotada nechta yog' kislota qoldig'i bor?", ["Ikkita", "Uchta", "Bitta"]), "biokimyo")
P('6.6', [m("Gidrofil va gidrofob qismlar (i)", 1, "Bosh qismi gidrofil, dumlari gidrofob: ‹m13›"),
          m("Oltita molekulaning suvdagi ikki xil birikishi (ii)", 1, "Mitsella va ikki qavat: gidrofil boshlar suvga qaragan ‹m14›"),
          m("Membrana modeli (iii)", 1, "Fosfolipid qo'sh qavati: ‹m15›"),
          m("Boshqa biomakromolekulalar (iv)", 1, "Masalan, oqsillar (fermentlar).")],
  "Suvda qaysi qismlar suvga qaraydi, qaysilari undan yashirinadi?", "Gidrofob dumlar bir-biriga yig'iladi: sharsimon va qatlamli joylashuvni o'ylab ko'ring.",
  ("Suvli muhitda dumlar qayerda bo'ladi?", ["Agregatning ichida, suvdan yiroqda", "Suvga qaragan tashqi tomonda", "Glitserin atrofida tashqarida"]), "biokimyo, yuza va nanokimyo")
