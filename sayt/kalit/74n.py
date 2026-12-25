MANBA = "Yechimlar — 6-IChO (Buxarest, 1974) rasmiy yechimlarining o'zbekcha tarjimasi."
BALL_RASMIY = False

# 1-masala
P('1.1', m("Barcha reaksiya tenglamalari (A, B, C, D orqali metiloranjgacha)", 1, "N~2~ + 3 H~2~ ⇌ 2 NH~3~ (A)\n\n4 NH~3~ + 5 O~2~ → 4 NO + 6 H~2~O\n\n2 NO + O~2~ → 2 NO~2~\n\n2 NO~2~ + H~2~O + ½ O~2~ → 2 HNO~3~ (B)\n\nBenzoldan boshlab organik bosqichlar:\n\n‹m2›"),
  "Vodorod bilan sintezda olinadigan va kislorod bilan oksidlanadigan gazni eslang.", "B — nitrolovchi reagent; C dan qaytarish bilan olinadigan D sulfanil kislota beradigan aromatik amindir.",
  ("Sulfat kislota bilan 180 °C da sulfanil kislota beradigan D nima?", ["Anilin", "Nitrobenzol", "Fenol"]), "organik sintez, elementlar kimyosi")
P('1.2', s("D mahsulot massasi", 1, 31, "g", foiz=1),
  "Avval zanjirdagi tok kuchini toping.", "Batareyaning umumiy EYuK dan qutblanish kuchlanishini ayirib, to'liq qarshilikka bo'ling; Faradey qonuni bilan H~2~ ni, so'ng reaksiyalar zanjiri bo'yicha D ni hisoblang.",
  ("Ketma-ket ulangan 10 elementli zanjirning to'liq qarshiligi qanday?", ["Tashqi qarshilik + 10 ta ichki qarshilik", "Tashqi qarshilik + bitta ichki qarshilik", "Faqat tashqi qarshilik"]), "elektrokimyo, stexiometriya")
P('1.3', [m("Metiloranjning kimyoviy nomi", 1, "4'-Dimetilamino-azobenzol-4-sulfon kislota (indikator sifatida — natriyli tuzi)."),
          m("Muhitga qarab tuzilish o'zgarishi", 1, "Sariq anion shakli H^+^ biriktirib, xinoid tuzilishli qizil shaklga o'tadi:\n\n‹m3›")],
  "Indikator rangi o'zgarishi molekulaning qaysi qismiga proton birikishi bilan bog'liq?", "Azo guruh azotiga proton birikkanda qo'shbog'lar qayta taqsimlanadi.",
  ("Kislotali muhitda metiloranjda nima yuz beradi?", ["Proton birikib, xinoid tuzilish hosil bo'ladi", "Sulfoguruh uzilib ketadi", "Azo bog' uziladi"]), "organik sintez, kislota-asos muvozanati")

# 2-masala
P('2.1', [m("A: molekulyar va tuzilish formulasi", 1, "C~3~H~6~O~2~; CH~3~–CH~2~–COOH (propan kislota)"), m("D: molekulyar va tuzilish formulasi", 1, "C~2~H~4~O; CH~3~–CHO (atsetaldegid)")],
  "Kumush tuzi karbon kislotaga, NaHSO~3~ bilan birikish karbonil guruhiga ishora qiladi.", "Massa ulushlaridan eng sodda formulani toping; molyar massani kumush tuzi va oltingugurt ulushidan aniqlang.",
  ("Bir asosli kislotaning 1 moli necha mol kumush tuzi beradi?", ["1 mol", "2 mol", "0.5 mol"]), "organik sintez, stexiometriya")
P('2.2', m("B, C, E, F va G tuzilish formulalari", 1, "B — CH~3~–CHCl–COOH\n\nC — CH~3~–CH(NH~2~)–COOH\n\nE — CH~3~–CH(OH)–CN\n\nF — CH~3~–CH(NH~2~)–CN\n\nG — CH~3~–CH(OH)–COOH"),
  "Sxemaning ikki uchidan — kislota A va aldegid D dan boshlang.", "Xlorlash α-uglerodga boradi; HCN karbonil guruhiga birikadi; nitril gidrolizda kislotaga aylanadi.",
  ("Propan kislota xlorlanganda (masaladagi sxema uchun) xlor qayerga o'rnashadi?", ["α-uglerodga", "β-uglerodga", "Karboksil guruhiga"]), "organik sintez")
P('2.3', [m("Reaksiyalar tasnifi (I–VIII)", 1, "I (A → B) — o'rin olish; II (B → G) — nukleofil o'rin olish; III (B → C) — nukleofil o'rin olish; IV (C → G) — o'rin olish; V (D → E) — nukleofil birikish; VI (E → G) — birikish, gidroliz; VII (D → F) — birikish; VIII (F → C) — birikish, gidroliz."),
          m("B → G va D → E muhokamasi", 1, "B → G: xlor gidroksil guruhiga almashinadi (nukleofil o'rin olish). D → E: HCN karbonil guruhiga birikadi (nukleofil birikish).\n\n(Manbada bundan batafsilroq muhokama berilmagan.)")],
  "Har bir strelkada atom yoki guruh almashyaptimi yoki qo'shilyaptimi?", "Galogenli uglerodda va karbonil uglerodida hujum qiluvchi zarracha qanday tabiatli?",
  ("Aldegidga HCN birikishi qaysi turga kiradi?", ["Nukleofil birikish", "Elektrofil o'rin olish", "Radikal birikish"]), "mexanizm, organik sintez")
P('2.4', m("G ning izomerlari va izomeriya turlari", 1, "Holat izomeriyasi: CH~3~–CH(OH)–COOH va HO–CH~2~–CH~2~–COOH.\n\nTuzilish izomeriyasi: HO–CH~2~–CH(OH)–CHO va HO–CH~2~–CO–CH~2~–OH.\n\nStereoizomeriya (optik): d(+) va l(−) sut kislota, ularning rasemik aralashmasi."),
  "G tarkibidagi atomlarni boshqacha joylashtirib ko'ring va xiral markazni unutmang.", "Uch turni tekshiring: gidroksil guruhining o'rni, boshqa funksional guruhlar, fazoviy joylashuv.",
  ("G molekulasida optik izomeriya bo'lishiga sabab nima?", ["To'rt xil o'rinbosarli uglerod atomi", "Qo'sh bog' atrofida burilish yo'qligi", "Ikkita karboksil guruhi"]), "stereokimyo")

# 3-masala
P('3.1', s("[H~3~O^+^] (C eritmada)", 1, 1.9e-3, "mol dm^−3^", foiz=2),
  "Kuchsiz kislota qisman ionlanadi.", "K~a~ ifodasida ikki ionning konsentratsiyasi teng; ionlangan qismni c ga nisbatan hisobga olmasa ham bo'ladi.",
  ("Kuchsiz kislota uchun taqribiy formula qaysi?", ["[H~3~O^+^] = √(K~a~·c)", "[H~3~O^+^] = K~a~·c", "[H~3~O^+^] = c"]), "kislota-asos muvozanati")
P('3.2', s("pH (A eritma)", 1, 0.7, "", foiz=1),
  "A qanday kislota — kuchlimi yoki kuchsizmi?", "To'liq ionlanadigan kislota uchun [H~3~O^+^] dastlabki konsentratsiyaga teng.",
  ("pH ta'rifi qaysi?", ["−lg[H~3~O^+^]", "lg[H~3~O^+^]", "14 + lg[H~3~O^+^]"]), "kislota-asos muvozanati")
P('3.3', m("Tenglama va tutash juftlar", 1, "HSO~4~^−^ + CO~3~^2−^ ⇌ SO~4~^2−^ + HCO~3~^−^\n\nTutash juftlar: HSO~4~^−^ / SO~4~^2−^ va HCO~3~^−^ / CO~3~^2−^."),
  "Qaysi zarracha proton beradi, qaysi biri qabul qiladi?", "Tutash juftdagi ikki zarracha bir-biridan bitta protonga farq qiladi.",
  ("Bu juftlikda proton akseptori qaysi?", ["CO~3~^2−^", "HSO~4~^−^", "Ikkalasi ham proton beradi"]), "kislota-asos muvozanati")
P('3.4', m("Solishtirish va xulosa", 1, "Kislota kuchi kamayishi: HCl > HSO~4~^−^ > CH~3~COOH. Shunga ko'ra CH~3~COO^−^ — eng kuchli tutash asos, Cl^−^ — eng kuchsizi (manbadagi javob).\n\n[Tarjimon izohi: savol moddalarning o'zi haqida; HSO~4~^−^ ni eng kuchli asos deb to'g'ri asoslagan bo'lsangiz, o'zingizni jazolamang.]"),
  "Kislota va uning tutash asosi kuchi o'zaro qanday bog'langan?", "Ionlanish konstantalarini solishtiring: kislota qancha kuchsiz bo'lsa, tutash asosi shuncha kuchli.",
  ("Kislota kuchsizroq bo'lsa, uning tutash asosi qanday bo'ladi?", ["Kuchliroq", "Kuchsizroq", "O'zgarmaydi"]), "kislota-asos muvozanati")
P('3.5', [m("Reaksiya tenglamasi", 1, "HSO~4~^−^ + HPO~4~^2−^ ⇌ H~2~PO~4~^−^ + SO~4~^2−^"), m("Muvozanat siljishi", 1, "Muvozanat H~2~PO~4~^−^ va SO~4~^2−^ hosil bo'lishi tomon siljigan, chunki HSO~4~^−^ ancha kuchli kislota.")],
  "Ikkala zarrachadan qaysi biri kuchliroq kislota?", "Muvozanat kuchsizroq kislota va kuchsizroq asos tomonga siljiydi.",
  ("Kislota–asos muvozanati qaysi tomonga siljiydi?", ["Kuchsizroq kislota va asos tomonga", "Kuchliroq kislota va asos tomonga", "Har doim teng ulushda qoladi"]), "kislota-asos muvozanati, muvozanat")
P('3.6', [m("Reaksiya tenglamalari", 1, "CH~3~COOH + CO~3~^2−^ ⇌ CH~3~COO^−^ + HCO~3~^−^\n\nCH~3~COOH + HCO~3~^−^ ⇌ CH~3~COO^−^ + H~2~CO~3~"),
          m("Muvozanat siljishi", 1, "K~a~(CH~3~COOH) > K~a~(H~2~CO~3~) > K~a~(HCO~3~^−^), shuning uchun muvozanat CH~3~COO^−^ va H~2~CO~3~ tomon siljigan (manbadagi javob).\n\n[Tarjimon izohi: 1 : 1 nisbatda asosiy mahsulot HCO~3~^−^ bo'ladi; shunday yozgan bo'lsangiz ham to'g'ri hisoblang.]")],
  "Karbonat ioni ketma-ket nechta proton qabul qila oladi?", "Uchta konstantani solishtiring: proton kuchliroq kislotadan kuchsizroq kislotaning tutash asosiga o'tadi.",
  ("Sirka kislota karbonat kislotaga nisbatan qanday?", ["Kuchliroq", "Kuchsizroq", "Teng kuchli"]), "kislota-asos muvozanati, muvozanat")
P('3.7', s("D eritma hajmi", 1, 0.04, "dm^3^", foiz=1),
  "H — ikki asosli kislota.", "Kislota molini toping, to'liq neytrallash uchun ishqor moli ikki baravar.",
  ("1 mol H~2~SO~4~ ni to'liq neytrallashga necha mol NaOH kerak?", ["2 mol", "1 mol", "0.5 mol"]), "stexiometriya, analitik kimyo")
P('3.8', s("V(HCl)", 1, 2.544, "dm^3^", foiz=1),
  "Bir litr eritmada necha mol HCl bor?", "Ideal gaz holat tenglamasiga haroratni kelvinda qo'ying.",
  ("Qaysi tenglama kerak?", ["V = nRT / p", "V = n · 22.4 dm^3^ mol^−1^", "V = p / (nRT)"]), "gazlar")

# 4-masala
P('4.1', m("A va B ning tuzilishi", 1, "A — CH~3~–CH(OH)–CH~3~ (propan-2-ol), B — CH~3~–CO–CH~3~ (atseton); oksidlanish mahsuloti C — atseton."),
  "NaHSO~3~ bilan birikadigan modda karbonil birikma; molyar massalar nisbatidan C ni toping.", "B oksidlanmay qoladi, A esa oksidlanib o'sha moddaga aylanadi.",
  ("Oksidlanganda keton beradigan modda qaysi sinfga mansub?", ["Ikkilamchi spirt", "Birlamchi spirt", "Uchlamchi spirt"]), "organik sintez, stexiometriya")
P('4.2', m("Mol nisbati", 1, "n(propan-2-ol) : n(atseton) = 1 : 4 (0.0025 mol va 0.01 mol)"),
  "Ba(OH)~2~ qaysi gazni yutadi va qaysi gaz qoladi?", "Ikki moddaning yonish tenglamalarini havo azoti bilan yozib, CO~2~ va N~2~ hajmlari uchun ikkita tenglama tuzing.",
  ("Yutilmay qolgan gaz asosan nima?", ["N~2~", "CO~2~", "O~2~"]), "stexiometriya, gazlar")

# 5-masala
P('5.1', [m("Metallar", 1, "Ca va Na"), s("m(Ca)", 1, 0.080, "g", foiz=2), s("m(Na)", 1, 0.023, "g", foiz=2)],
  "Ionli gidrid hosil qiladigan metallar qaysi guruhlarda? Cho'kma qaysi metallga tegishli?", "Cho'kma qizdirilgandagi massa kamayishidan ikki valentli metallni toping; so'ng massa ulushlari orqali eritmadagi gidroksidlarni hisoblang.",
  ("Qizdirilganda massasi kamayadigan cho'kma nima?", ["Ishqoriy-yer metall gidroksidi", "Ishqoriy metall gidroksidi", "Metall gidridi"]), "stexiometriya, elementlar kimyosi")
