MANBA = "Yechimlar — 8-IChO (Halle, 1976) rasmiy yechimlarining o'zbekcha tarjimasi."
BALL_RASMIY = False

# 1-masala
P('1.1', [m("Perokso birikmalarning belgisi", 1, "Tarkibida O~2~^2−^ (peroksid) funksional guruhi bor birikmalar."),
          m("Oltita misol", 1, "H~2~O~2~, Na~2~O~2~, BaO~2~, H~2~SO~5~, H~2~S~2~O~8~, K~2~C~2~O~6~, CrO~5~, [VO~2~]^3+^ (istalgan oltita to'g'ri misol)")],
  "Kislorodning odatdagi −2 oksidlanish darajasidan farqli holatini va O atomlari orasidagi bog'ni o'ylang.", "Peroksidlar, peroksokislotalar va metallarning perokso komplekslaridan misollar tanlang.",
  ("Perokso birikmada kislorod atomlari qanday bog'langan?", ["O–O bog'i bor, har bir O ning oksidlanish darajasi −1", "Faqat element–O bog'lari bor, O ning darajasi −2", "O~2~ molekulasi qattiq moddaga shunchaki adsorbsiyalangan"]), "elementlar kimyosi, tuzilish va bog'lanish")
P('1.2', [m("Manganometrik usul tenglamasi", 1, "5 H~2~O~2~ + 2 MnO~4~^−^ + 6 H~3~O^+^ → 2 Mn^2+^ + 5 O~2~ + 14 H~2~O"),
          m("Yodometrik usul tenglamalari", 1, "H~2~O~2~ + 2 I^−^ + 6 H~3~O^+^ → I~2~ + 4 H~2~O\n\nI~2~ + 2 S~2~O~3~^2−^ → 2 I^−^ + S~4~O~6~^2−^\n\n[Tarjimon izohi: manbadagi birinchi tenglama tenglashmagan; to'g'risi H~2~O~2~ + 2 I^−^ + 2 H~3~O^+^ → I~2~ + 4 H~2~O. Shuni yozgan bo'lsangiz, to'g'ri hisoblang.]")],
  "Kislota ta'sirida kalsiy peroksiddan qanday modda ajraladi? Uni oksidlovchi yoki qaytaruvchi bilan titrlash mumkin.", "Bir usulda ajralgan modda qaytaruvchi (binafsha titrant bilan), ikkinchisida oksidlovchi (yodid bilan, so'ng tiosulfat) bo'ladi.",
  ("Kalsiy peroksidni suyultirilgan kislotada eritganda nima hosil bo'ladi?", ["Ca^2+^ va H~2~O~2~", "CaO va O~3~", "Ca(OH)~2~ va H~2~"]), "analitik kimyo")
P('1.3', [m("a) Tenglamalar", 1, "[Cr(H~2~O)~6~]^3+^ + 4 OH^−^ → [Cr(OH)~4~(H~2~O)~2~]^−^ + 4 H~2~O\n\n2 [Cr(OH)~4~(H~2~O)~2~]^−^ + 3 H~2~O~2~ + 2 OH^−^ → 2 CrO~4~^2−^ + 12 H~2~O"),
          m("b) Tenglama", 1, "5 H~2~O~2~ + 2 MnO~4~^−^ + 6 H~3~O^+^ → 2 Mn^2+^ + 5 O~2~ + 14 H~2~O")],
  "Har bir rang o'zgarishi qaysi zarrachaga tegishli: yashil, sariq, binafsha?", "Ortiqcha ishqorda xrom(III) gidrokso kompleksga o'tadi va peroksid uni oksidlaydi; ikkinchi holatda peroksid qaytaruvchi.",
  ("b) reaksiyada ajraladigan gaz qaysi moddadan hosil bo'ladi va H~2~O~2~ qanday rol o'ynaydi?", ["O~2~ H~2~O~2~ dan; u qaytaruvchi", "O~2~ permanganatdan; H~2~O~2~ oksidlovchi", "H~2~ H~2~O~2~ dan; u oksidlovchi"]), "elementlar kimyosi, koordinatsion kimyo")

# 2-masala
P('2.1', m("Kristallogidrat formulasi", 1, "CoCl~2~ · 6 H~2~O"),
  "Cho'kmadagi oltingugurt ulushi uning tarkibini ko'rsatadi; SOCl~2~ suv bilan qanday reaksiyaga kirishadi?", "Suv miqdorini sulfat cho'kmasidan, anion miqdori va turini AgNO~3~ bilan titrlashdan toping; so'ng anionning turli zaryadlari uchun metall molyar massasini tekshiring.",
  ("Bir mol suv SOCl~2~ bilan necha mol SO~2~ beradi?", ["1 mol", "2 mol", "0.5 mol"]), "stexiometriya, analitik kimyo")
P('2.2', m("Cheklov tufayli hisobga olinmaydigan gidrat", 1, "YCl~3~ · 9 H~2~O (shuningdek SnCl~4~ · 12 H~2~O)"),
  "Metall zaryadini oshirib, Cl : H~2~O nisbati saqlanadigan formulalarni tekshiring.", "MCl~3~ va MCl~4~ hollarida bir mol gidratdagi suv sonini va metallning molyar massasini hisoblang.",
  ("Cl : H~2~O = 1 : 3 bo'lsa, MCl~n~ gidratida nechta suv molekulasi bo'ladi?", ["3n", "n/3", "n + 3"]), "stexiometriya")

# 3-masala
P('3.1', [s("V(H~2~)", 1, 0.1, "dm^3^", foiz=2), s("V(H~2~S)", 1, 1.21, "dm^3^", foiz=1), s("Gazlarning umumiy hajmi", 1, 1.31, "dm^3^", foiz=1)],
  "Namunada ikki xil modda bor va har biri kislota bilan boshqa gaz beradi.", "Har bir komponentning massasini massa ulushidan, keyin mol miqdori va molyar hajm orqali gaz hajmini toping.",
  ("Metall temir va FeS xlorid kislota bilan qanday gazlar beradi?", ["H~2~ va H~2~S", "H~2~ va SO~2~", "Cl~2~ va H~2~S"]), "stexiometriya, gazlar")
P('3.2', [s("H~2~ (hajm %)", 1, 7.63, "%", foiz=1), s("H~2~S (hajm %)", 1, 92.37, "%", foiz=0.5)],
  "Bir xil sharoitda gazlarning hajm ulushlari mol ulushlariga teng.", "Har bir gaz hajmini umumiy hajmga bo'ling.",
  ("Gaz aralashmasida hajm ulushi nimaga teng?", ["Mol ulushiga", "Massa ulushiga", "Molyar massalar nisbatiga"]), "gazlar, stexiometriya")

# 4-masala
P('4.1', [m("A ning tuzilishi", 1, "Glitsin:\n\n‹m1›"), m("B, C va D ning tuzilishi", 1, "B — alanin, C — β-alanin, D — fenilalanin:\n\n‹m2›")],
  "Ishqor bilan tuz hosil qilish va azot atomi orqali reaksiya — qaysi ikki funksional guruhga xos?", "Tabiatda ko'p uchraydigan aminokislotalarni formulaga moslang; bitta formulaga ikkita izomer to'g'ri keladi.",
  ("Bu moddalar qaysi sinfga mansub?", ["Aminokislotalar", "Nitrobirikmalar", "Kislota amidlari"]), "biokimyo, organik sintez")
P('4.2', m("Optik faol va faol emas moddalar", 1, "A — faol emas; B (alanin) — faol; C (β-alanin) — faol emas; D (fenilalanin) — faol."),
  "Har bir molekulada to'rt xil o'rinbosarli uglerod atomi bormi?", "α-Uglerodga bog'langan to'rt guruhni sanab chiqing.",
  ("Optik faollikning odatiy sharti nima?", ["Assimetrik (xiral) uglerod atomi mavjudligi", "Molekulada ikkita funksional guruh bo'lishi", "Ikki qutbli ion hosil qilishi"]), "stereokimyo, biokimyo")
P('4.3', [m("Funksional guruh", 1, "– NH – CO – (amid, peptid bog'i)"), m("Tabiiy moddalar", 1, "Peptidlar")],
  "Bir molekulaning aminoguruhi ikkinchisining karboksil guruhi bilan reaksiyaga kirishadi.", "Suv ajralib chiqqach, ikki qoldiq orasida qanday bog' qolishini yozing.",
  ("Ikki aminokislota molekulasi odatda qaysi reaksiyaga kirishadi?", ["Kondensatsiya (suv ajralishi bilan)", "Birikish (suvsiz)", "Oksidlanish–qaytarilish"]), "biokimyo, tuzilish va bog'lanish")
P('4.4', [m("a) Siklik birikma", 1, "ε-Kaprolaktam:\n\n‹m3›"), m("b) Undan olinadigan polimer bo'lagi", 1, "– CO – (CH~2~)~5~ – NH –"),
          m("c) Izomer polimer bo'lagi", 1, "– NH – (CH~2~)~6~ – NH – CO – (CH~2~)~4~ – CO –"), m("d) Birikmalar guruhi", 1, "Poliamidlar")],
  "Sanoatda sintetik tola olinadigan yetti a'zoli siklik amidni eslang.", "Halqa ochilib polimerlanadi; izomer polimer esa diamin va dikislotadan olinadi.",
  ("Ichida – NH – CO – guruhi bor halqali birikma qanday ataladi?", ["Laktam", "Lakton", "Angidrid"]), "polimerlar, organik sintez")

# 5-masala
P('5.1', m("Barcha reaksiya tenglamalari", 1, "A + NaOH → CH~3~CH~2~CH~2~OH (B) + CH~3~CH(OH)COONa (E), A = CH~3~CH~2~CH~2~–O–CO–CH(OH)CH~3~\n\nB → CH~3~CH~2~CHO (+O, −H~2~O) → CH~3~CH~2~COOH (C) (+O)\n\nC + Br~2~ → CH~3~CHBrCOOH (D) + HBr\n\nD + 2 NaOH → E + NaBr + H~2~O\n\nE + HCl → CH~3~CH(OH)COOH (F) + NaCl\n\n2 F → CH~3~CH(OH)–CO–O–CH(CH~3~)COOH (G) + H~2~O\n\nCH~3~CH(NH~2~)COOH (H) + HNO~2~ → F + N~2~ + H~2~O"),
  "F ning massa ulushlaridan boshlang: u biologik metabolizmda muhim modda.", "F ni aniqlab, E, D, C, B ga orqaga qayting; H dan F hosil bo'lishidagi massalar H ning molyar massasini beradi.",
  ("F ning eng sodda formulasi qanday chiqadi?", ["CH~2~O", "CH~4~O", "C~2~H~3~O~2~"]), "organik sintez, stexiometriya")
P('5.2', m("A–H tuzilish formulalari", 1, "A — CH~3~CH~2~CH~2~–O–CO–CH(OH)CH~3~\n\nB — CH~3~CH~2~CH~2~OH\n\nC — CH~3~CH~2~COOH\n\nD — CH~3~CHBrCOOH\n\nE — CH~3~CH(OH)COONa\n\nF — CH~3~CH(OH)COOH\n\nG — CH~3~CH(OH)–CO–O–CH(CH~3~)COOH\n\nH — CH~3~CH(NH~2~)COOH"),
  "A murakkab efir: sovunlanishda spirt va kislota tuzi hosil bo'ladi.", "B ikki bosqichda kislotagacha oksidlanadi, demak u qanday spirt ekanini aniqlang.",
  ("Ikki bosqichda kislotagacha oksidlanadigan B qanday spirt?", ["Birlamchi", "Ikkilamchi", "Uchlamchi"]), "organik sintez")

# 6-masala
P('6.1', s("Nayni to'ldirgan azot", 1, 3.33e-3, "mol", foiz=1),
  "Boshlang'ich holatda hajm, bosim va harorat ma'lum.", "Ideal gaz holat tenglamasidan foydalaning; haroratni kelvinga o'tkazing.",
  ("Qaysi tenglama kerak?", ["pV = nRT", "p~1~V~1~ = p~2~V~2~", "ΔG = −RT ln K"]), "gazlar")
P('6.2', s("Naydan chiqqan azot", 1, 1.46e-3, "mol", foiz=1),
  "Chiqqan gaz hajmi qaysi haroratda o'lchanganiga e'tibor bering.", "35 cm^3^ gazga o'sha o'lchov sharoitida holat tenglamasini qo'llang.",
  ("Chiqqan gazning molini hisoblashda qaysi harorat olinadi?", ["20 °C (gaz hajmi o'lchangan harorat)", "Xonaning noma'lum harorati", "0 °C"]), "gazlar")
P('6.3', [s("T", 1, 521, "K", foiz=0.5), s("t", 1, 248, "°C", foiz=0.5)],
  "Issiq holatda nayda qancha gaz qolgan va u qanday hajmni egallaydi?", "Qolgan mol miqdori butun nay hajmini egallaydi; holat tenglamasidan haroratni toping.",
  ("Issiq nayda qolgan azot qaysi hajmni egallaydi?", ["80 cm^3^", "45 cm^3^", "35 cm^3^"]), "gazlar")
P('6.4', t("Aralashma ishlatilsa natija", 1, ["Hech narsa o'zgarmaydi", "Haydalgan gaz hajmi ortadi", "Haydalgan gaz hajmi kamayadi"], "Hech narsa o'zgarmaydi", oz=True),
  "Ideal gaz tenglamasida gazning turi qatnashadimi?", "Bir xil p, V, T da turli ideal gazlarning mol miqdorlarini solishtiring.",
  ("Ideal gazning issiqlikdan kengayishi nimaga bog'liq?", ["Gazning turiga bog'liq emas", "Molyar massaga proporsional", "Molekuladagi atomlar soniga bog'liq"]), "gazlar")

# 7-masala
P('7.1', m("Umumiy reaksiya", 1, "PbO~2~ + Pb + 2 H~2~SO~4~ ⇌ 2 PbSO~4~ + 2 H~2~O (o'ngga — zaryadsizlanish, chapga — zaryadlanish)"),
  "Ikkala elektrodda zaryadsizlanishda qo'rg'oshinning qaysi birikmasi hosil bo'ladi?", "Anod va katod yarim reaksiyalarini sulfat kislota ishtirokida yozib, qo'shing.",
  ("Zaryadsizlanishda ikkala elektrodda nima hosil bo'ladi?", ["PbSO~4~", "PbO", "Pb(HSO~4~)~4~"]), "elektrokimyo")
P('7.2', [s("m(H~2~SO~4~)", 1, 196, "g", foiz=0.5), s("m(H~2~O)", 1, 36, "g", foiz=0.5)],
  "Umumiy tenglamadagi koeffitsientlardan foydalaning.", "Mol miqdorlarini molyar massalarga ko'paytiring; qaysi yo'nalishda qaysi modda sarflanishini belgilang.",
  ("Zaryadsizlanishda qaysi modda sarflanadi?", ["H~2~SO~4~", "H~2~O", "PbSO~4~"]), "elektrokimyo, stexiometriya")
P('7.3', s("Qo'shilishi kerak bo'lgan m(H~2~SO~4~)", 1, 438.8, "g", foiz=0.5),
  "Akkumulyator sig'imi necha mol elektronga to'g'ri keladi?", "Faradey doimiysi yordamida o'tgan elektron molini toping; umumiy tenglamada bir elektronga qancha kislota to'g'ri keladi?",
  ("Umumiy tenglamada 2 mol H~2~SO~4~ ga necha mol elektron to'g'ri keladi?", ["2 mol", "4 mol", "1 mol"]), "elektrokimyo, stexiometriya")
P('7.4', s("Hajmlar farqi ΔV", 1, 105.7, "cm^3^", foiz=1.5),
  "Zaryadlanishda eritmaga kislota qo'shiladi va suv sarflanadi; ikkala holatning massa ulushi ma'lum.", "Zaryadsiz eritma massasi va undagi kislota massasini noma'lum qilib, ikkita massa ulushi tenglamasini tuzing; hajmni zichlikdan toping.",
  ("Zaryadlangan eritmaning massasi zaryadsiz eritma massasi m orqali qanday ifodalanadi?", ["m + m(H~2~SO~4~) − m(H~2~O)", "m + m(H~2~SO~4~)", "m − m(H~2~SO~4~) + m(H~2~O)"]), "elektrokimyo, eritmalar")
