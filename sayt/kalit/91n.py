MANBA = "Yechimlar — 23-IChO (Lodz, 1991) rasmiy yechimlarining o'zbekcha tarjimasi."
BALL_RASMIY = False

# 1-masala
P('1.1', m("Tl~2~S erishining isboti", 1, r"$[\mathrm{Tl^+}] = 0.2$ mol dm^−3^; $[\mathrm{H^+}] \approx 1$ da $[\mathrm{S^{2-}}] \approx 0.1/10^{20}$. $[\mathrm{Tl^+}]^2[\mathrm{S^{2-}}] = 4\times10^{-23} < K_{sp}(\mathrm{Tl_2S}) = 10^{-20}$, demak Tl~2~S eriydi."),
  "Cho'kma to'liq erishi uchun ionlar ko'paytmasi qaysi qiymatdan oshmasligi kerak?", "Oltingugurtning umumiy konsentratsiyasini S^2−^, HS^−^ va H~2~S yig'indisi sifatida yozing.",
  ("Birinchi qadam qaysi?", ["Berilgan [H^+^] da [S^2−^] ulushini kislota konstantalari orqali topish", "[S^2−^] ni umumiy oltingugurt konsentratsiyasiga teng deb olish", "Tl^+^ ning oksidlanish potensialini hisoblash"]), "eritmalar, kislota-asos muvozanati")
P('1.2', [m("1 M HCl da erimasligi", 1, r"$[\mathrm{S^{2-}}] \approx 0.1/10^{20}$; $[\mathrm{Cu^{2+}}][\mathrm{S^{2-}}] > K_{sp}(\mathrm{CuS}) = 10^{-35}$, demak CuS erimaydi (manbada ko'paytma $10^{-23}$; to'g'risi $10^{-22}$)."),
          m("1 M HNO~3~ da erishi", 1, r"S^2−^ S gacha oksidlanadi: 2 NO~3~^−^ + 8 H^+^ + 3 S^2−^ → 3 S + 2 NO + 4 H~2~O; ΔE = 1.44 V, K juda katta (manbada: $10^{144}$), $[\mathrm{S^{2-}}]$ nihoyatda kichik (manbada: $8.62\times10^{-51}$), $[\mathrm{Cu^{2+}}][\mathrm{S^{2-}}] \ll K_{sp}$, demak CuS eriydi.")],
  "Ikki kislotaning farqi nimada: ulardan biri S^2−^ ni boshqa yo'l bilan ham yo'qota oladimi?", "HCl uchun faqat protonlanishni, HNO~3~ uchun esa qo'shimcha ravishda oksidlanish-qaytarilish muvozanatini hisobga oling.",
  ("HNO~3~ CuS ni nima uchun eritadi?", ["U sulfid ionini oksidlab, [S^2−^] ni keskin kamaytiradi", "U Cu^2+^ bilan barqaror kompleks hosil qiladi", "U HCl dan ancha ko'p H^+^ beradi"]), "eritmalar, elektrokimyo, muvozanat")

# 2-masala
P('2.1', [m("Y ning molekulyar formulasi", 1, "C~5~H~8~ (izopren)"), s("Y ning molyar massasi", 1, 68, "g mol^−1^")],
  "Bug'ning vodorodga nisbatan zichligi nimani beradi?", "Molyar massani toping, so'ng C va H massa ulushlaridan atomlar sonini hisoblang.",
  ("M qanday topiladi?", ["M = 34 × M(H~2~)", "M = 34 × M(H)", "M = 34 × 22.4"]), "stexiometriya, gazlar")
P('2.2', [m("Y", 1, "Izopren:\n\n{{smi:C=CC(C)=C|Y}}"), m("A", 1, "Formaldegid:\n\n{{smi:C=O|A}}"), m("B", 1, "Metilglioksal (2-oksopropanal):\n\n{{smi:CC(=O)C=O|B}}")],
  "Ozonolizda har bir qo'sh bog' uziladi: C~5~H~8~ nechta qo'sh bog'ga ega bo'lishi mumkin?", "A : B = 2 : 1 va faqat B yodoform beradi — demak B da CH~3~CO guruhi bor.",
  ("Yodoform reaksiyasi nimani ko'rsatadi?", ["CH~3~CO– (yoki oksidlanib shunga aylanadigan) guruhni", "Har qanday aldegid guruhini", "Qo'sh bog' borligini"]), "organik sintez, tuzilish va bog'lanish")
P('2.3', m("Reaksiya tenglamasi", 1, "Rasmiy javob:\n\n‹m2›\n\nTarjimon izohi: rasmdagi mahsulot tuzilishi xato; to'g'risi C~5~H~8~ + 2 Br~2~ → BrCH~2~–CBr(CH~3~)–CHBr–CH~2~Br (1,2,3,4-tetrabrom-2-metilbutan)."),
  "Brom massa ulushi 82.5 % bo'lishi uchun nechta brom atomi kerak?", "Har ikkala qo'sh bog'ga brom birikadi; metil guruhi qaysi uglerodda turganiga e'tibor bering.",
  ("Nechta mol Br~2~ birikadi?", ["2 mol", "1 mol", "4 mol"]), "organik sintez, stexiometriya")
P('2.4', [m("Z ning molekulyar formulasi", 1, "C~5~H~8~O~2~"), s("X ning har bir monomer zvenosidagi qo'sh bog'lar soni", 1, 1, "")],
  "13.6 g X necha mol monomer zvenosiga to'g'ri keladi?", "Zveno molini yutilgan H~2~ moli bilan solishtiring; Z uchun C, H, O nisbatini toping.",
  ("To'yinmaganlik darajasi qanday topiladi?", ["n(H~2~) ni n(zveno) ga bo'lib", "n(H~2~) ni X massasiga bo'lib", "C % ni H % ga bo'lib"]), "stexiometriya, polimerlar")
P('2.5', [s("C ning molyar massasi", 1, 116, "g mol^−1^"), m("Z dagi funksional guruhlar", 1, "Aldegid va keton guruhlari (Z — ketoaldegid; karbonil yonida metil guruhi bor).")],
  "Titrlashda 1 mol kislotaga necha mol KOH sarflanishini yodoform natijasi bilan tekshiring.", "Fehling reaksiyasi va yodoform reaksiyasi har biri qaysi guruhga ishora qiladi?",
  ("Fehling reaktivi nimani aniqlaydi?", ["Aldegid guruhini", "Keton guruhini", "Karboksil guruhini"]), "analitik kimyo, organik sintez")
P('2.6', [m("C", 1, "4-oksopentan kislota:\n\n{{smi:CC(=O)CCC(=O)O|C}}"), m("D", 1, "Qahrabo kislota:\n\n{{smi:OC(=O)CCC(=O)O|D}}"),
          m("E", 1, "Qahrabo angidridi:\n\n{{smi:O=C1CCC(=O)O1|E}}"), m("F", 1, "Dietil suksinat:\n\n{{smi:CCOC(=O)CCC(=O)OCC|F}}"),
          m("Z", 1, "4-oksopentanal:\n\n{{smi:CC(=O)CCC=O|Z}}")],
  "Yodoform reaksiyasi metilketonni qaysi kislotaga aylantiradi?", "D qizdirilganda halqali angidrid beradi; F ning formulasidan dietil efirni tanib oling.",
  ("Yodoform reaksiyasida uglerod zanjiri qanday o'zgaradi?", ["Bitta uglerodga qisqaradi", "O'zgarmaydi", "Bitta uglerodga uzayadi"]), "organik sintez")
P('2.7', [m("Birinchi stereoizomer", 1, "To'liq sis-1,4-poliizopren (tabiiy kauchuk):\n\n‹m5›\n\n(rasmda chapda)"), m("Ikkinchi stereoizomer", 1, "To'liq trans-1,4-poliizopren (rasmda o'ngda):\n\n‹m5›")],
  "Zvenoda qolgan qo'sh bog' atrofida qanday izomeriya bo'ladi?", "Stereomuntazam polimerda barcha qo'sh bog'lar bir xil konfiguratsiyaga ega.",
  ("Bu yerda qaysi izomeriya muhim?", ["Geometrik (sis-trans) izomeriya", "Optik izomeriya", "Konformatsion izomeriya"]), "polimerlar, stereokimyo")

# 3-masala
P('3.1', [m("Musbat elektrod (qaytarilish)", 1, "1/2 Hg~2~Cl~2~ + e^−^ → Hg + Cl^−^"), m("Manfiy elektrod (oksidlanish)", 1, "Ag + Cl^−^ → AgCl + e^−^"), m("Umumiy reaksiya", 1, "Ag + 1/2 Hg~2~Cl~2~ → Hg + AgCl")],
  "Element sxemasida (+) va (−) ishoralari qaysi elektrodda qaytarilish borishini ko'rsatadi.", "Har bir elektrodda metall, uning kam eriydigan xloridi va Cl^−^ ishtirok etadi.",
  ("Musbat elektrodda qanday jarayon boradi?", ["Qaytarilish", "Oksidlanish", "Cho'kmaning erishi, elektron almashinmasdan"]), "elektrokimyo")
P('3.2', [s("ΔG^0^", 1, -4.39, "kJ mol^−1^"), t("Ishorasi nimani anglatadi", 1, "Reaksiya o'z-o'zidan boradi|Reaksiya o'z-o'zidan bormaydi|Tizim muvozanatda", "Reaksiya o'z-o'zidan boradi", oz=True)],
  "EYuK va Gibbs energiyasi qaysi formula bilan bog'langan?", "Umumiy reaksiyada nechta elektron ko'chishini aniqlang.",
  ("Qaysi formula to'g'ri?", ["ΔG^0^ = −nFE^0^", "ΔG^0^ = +nFE^0^", "ΔG^0^ = −RT E^0^"]), "elektrokimyo, termodinamika")
P('3.3', s("ΔH", 1, 5.36, "kJ mol^−1^", 1),
  "Gibbs–Gelmgols tenglamasini eslang.", "ΔS ni EYuK ning harorat koeffitsientidan toping, so'ng ΔH = ΔG + TΔS.",
  ("ΔS qanday topiladi?", ["ΔS = nF·dE/dT", "ΔS = −nF·E/T", "ΔS = RT·dE/dT"]), "termodinamika, elektrokimyo")
P('3.4', [s("E^0^(Ag, AgCl/Cl^−^)", 1, 0.222, "V"), m("Bog'lanish ifodasi", 1, r"$E^{0}(\mathrm{Ag,AgCl/Cl^-}) = E^{0}(\mathrm{Ag/Ag^+}) + 0.0591\log K_{sp}$")],
  "AgCl ustidagi eritmada [Ag^+^] nima bilan belgilanadi?", "Nernst tenglamasiga [Ag^+^] = K~sp~/[Cl^−^] ni qo'ying.",
  ("Standart holatda [Cl^−^] nechaga teng?", ["1 mol dm^−3^", "K~sp~", "√K~sp~"]), "elektrokimyo, eritmalar")
P('3.5', s("K~sp~(Hg~2~Cl~2~)", 1, 1.03e-18, "", 10),
  "Avval elementning EYuK idan kalomel elektrodining potensialini toping.", "E(kalomel) = E(Hg~2~^2+^/Hg) + (0.0591/2) log K~sp~.",
  ("Kalomel elektrodining potensiali qanday topiladi?", ["Element EYuK iga Ag,AgCl elektrodi potensialini qo'shib", "Element EYuK idan 0.799 V ni ayirib", "Element EYuK ini ikkiga bo'lib"]), "elektrokimyo, eritmalar")

# 4-masala
P('4.1', [s("ΔE (n = 2 va n = 1)", 1, 1.635e-18, "J"), s("ΔE (n = 7 va n = 1)", 1, 2.135e-18, "J")],
  "Har bir sath energiyasini berilgan formuladan hisoblang.", "Farq: E~n~ − E~1~.",
  ("Qaysi ifoda to'g'ri?", ["2.18×10^−18^ (1 − 1/n^2^)", "2.18×10^−18^ (1 − 1/n)", "2.18×10^−18^/(n − 1)^2^"]), "kvant kimyosi, spektroskopiya")
P('4.2', t("Spektr sohasi", 1, "Ultrabinafsha|Ko'rinadigan|Infraqizil|Rentgen", "Ultrabinafsha", oz=True),
  "Seriyaning chegaralariga mos to'lqin uzunliklarini hisoblang.", "λ = hc/ΔE.",
  ("Lyman seriyasida elektron qaysi sathga o'tadi?", ["n = 1", "n = 2", "n = 3"]), "spektroskopiya, kvant kimyosi")
P('4.3', [t("a) asosiy holatdagi vodorod atomini", 1, "Ionlay oladi|Ionlay olmaydi", "Ionlay olmaydi", oz=True), t("b) Cu kristalidagi mis atomini", 1, "Ionlay oladi|Ionlay olmaydi", "Ionlay oladi", oz=True)],
  "Foton energiyasini kerakli ionlash energiyasi bilan solishtiring.", "Kristall uchun erkin atomning emas, chiqish ishining qiymati kerak.",
  ("Fotoeffekt sharti qaysi?", ["hν ≥ Φ", "hν ≥ 2Φ", "hν < Φ"]), "kvant kimyosi, spektroskopiya")
P('4.4', [m("λ (birinchi chiziq fotoni, 2→1)", 1, "Manba javobi: 4.16×10^−10^ m.\n\nTarjimon izohi: manbada qiymatlar o'rni almashgan; to'g'risi 5.20×10^−10^ m (5.20 Å)."),
          m("λ (oltinchi chiziq fotoni, 7→1)", 1, "Manba javobi: 5.20×10^−10^ m.\n\nTarjimon izohi: manbada qiymatlar o'rni almashgan; to'g'risi 4.16×10^−10^ m (4.16 Å).")],
  "Avval elektronning kinetik energiyasini fotoeffekt tenglamasidan toping.", "λ = h/p, p = √(2m~e~E~kin~).",
  ("Elektron impulsi qanday topiladi?", ["p = √(2m~e~E~kin~)", "p = E~kin~/c", "p = 2m~e~E~kin~"]), "kvant kimyosi")

# 5-masala
P('5.1', m("A, B, C, D, E, F, G~1~, G~2~ va G~3~ tuzilishlari", 9, "Sxema (A benzol, B bifenil; C–F — ketma-ket xlorlanish; G~1~, G~2~, G~3~ — pentaxlorbifenil izomerlari):\n\n‹m6›"),
  "0.25 mol A dan olingan B massasi va H~2~ hajmidan A ning formulasini toping.", "A ikki molekulasi H~2~ ajratib birikadi; keyingi galogenlash orto va para qoidalariga bo'ysunadi.",
  ("A va B orasidagi bog'lanish qaysi?", ["2 A → B + H~2~", "A → B + H~2~", "3 A → B + 3 H~2~"]), "organik sintez, stexiometriya")
P('5.2', m("Galogenni tanlash asosi", 1, "E da uchta galogen atomi bor. Xlor uchun ^35^Cl : ^37^Cl ≈ 3 : 1, shunda cho'qqilar nisbati 1 : 1 : 0.33 : 0.04 — kuzatilganiga (1 : 1 : 0.3) mos. Brom uchun nisbat 1 : 3 : 3 : 1 bo'lardi; F va I bitta izotopli. Demak, galogen — xlor."),
  "Qaysi galogenlarda ikkita tabiiy izotop bor?", "Uchta galogen atomi uchun (x + y)^3^ yoyilmasini yozing.",
  ("Izotop cho'qqilari nisbati qanday hisoblanadi?", ["Binomial yoyilma orqali", "Izotop massalari nisbati orqali", "Molyar massani uchga bo'lib"]), "spektroskopiya, analitik kimyo")
P('5.3', m("D ning to'rtta konformeri (Φ = 0, π/2, π, 3π/2)", 1, "‹m7›"),
  "Dieder burchagi qaysi ikki o'rinbosar orasida o'lchanadi?", "Φ = 0 da eng katta guruhlar bir-birining ro'parasida turadi; bir halqani ketma-ket 90° ga buring.",
  ("Energiyasi eng katta holat qaysi?", ["Ikki Cl atomi bir tomonda, halqalar bir tekislikda", "Ikki Cl atomi qarama-qarshi tomonda", "Halqalar o'zaro perpendikulyar"]), "stereokimyo")
P('5.4', [m("C uchun energiya profili", 1, "Rasmiy rasm (chapdagi — C):\n\n‹m8›\n\nTarjimon izohi: grafik nomlari almashib qolgan ko'rinadi — C da 0° va 180° dagi maksimumlar teng bo'lishi kerak."),
          m("D uchun energiya profili", 1, "Rasmiy rasm (o'ngdagi — D):\n\n‹m8›\n\nTarjimon izohi: D da 0° dagi maksimum 180° dagidan baland bo'lishi kerak.")],
  "Qaysi burchaklarda orto o'rinbosarlar bir-biriga eng yaqin keladi?", "Halqalardan biri almashinmagan bo'lsa, 180° ga burish molekulani o'zgartiradimi — tekshiring.",
  ("Profilda maksimumlar nimaga mos?", ["Halqalar bir tekislikka yaqin holatlarga", "Halqalar perpendikulyar holatlarga", "Har doim faqat 90° ga"]), "stereokimyo")
P('5.5', [t("Rasemlanish qiyinligining ortish tartibi", 1, "G~1~ < G~2~ < G~3~|G~3~ < G~2~ < G~1~|G~2~ < G~1~ < G~3~|G~1~ < G~3~ < G~2~", "G~1~ < G~2~ < G~3~", oz=True),
          m("Tushuntirish", 1, "Xlorning katta Van der Vaals radiusi tufayli fazoviy to'siq ortgan sari C–C bog' atrofida aylanish qiyinlashadi (atropizomeriya).")],
  "Orto holatlarda nechta xlor borligini sanang.", "Orto soni teng bo'lsa, yonidagi meta xlorning ta'sirini ham hisobga oling.",
  ("Rasemlanish uchun nima kerak?", ["Halqalarning C–C bog' atrofida aylanib tekis holatdan o'tishi", "C–Cl bog'ining uzilishi", "Stereomarkazdan proton ajralishi"]), "stereokimyo")
P('5.6', m("G~3~ enantiomerlari", 1, "‹m9›"),
  "Halqalar bir tekislikda yotmaydigan holatni chizing.", "Ikkinchi shaklni birinchisining ko'zgudagi aksi sifatida oling.",
  ("Bu enantiomerlik nimadan kelib chiqadi?", ["C–C bog' atrofida aylanishning cheklanganidan (xirallik o'qi)", "Asimmetrik uglerod atomidan", "Qo'sh bog'dagi sis-trans holatdan"]), "stereokimyo")
P('5.7', m("Yo'q qilish usuli", 1, "Qo'shimcha yondirish kamerasi va skrubberli pechda to'liq yondirish; kuchli asos bilan fenollarga aylantirish; suvda OH radikallari yordamida ArOH ga aylantirish; polixlorbifenillarni metabolizm qiluvchi bakteriyalar (bittasi yetarli)."),
  "Bu moddalar juda barqaror: qanday keskin sharoit yoki tirik organizm ularni parchalay oladi?", "C–Cl bog'ini uzadigan kimyoviy va biologik yo'llarni o'ylang.",
  ("Nega oddiy yondirish yetarli emas?", ["Zaharli mahsulotlar qolmasligi uchun yuqori harorat va gazlarni tozalash kerak", "Bu moddalar umuman yonmaydi va erimaydi, shuning uchun ko'miladi", "Yondirishda ular bifenilga qaytadi"]), "organik sintez")

# 6-masala
P('6.1', s("Suv massasi", 1, 61.56, "kg"),
  "Avval 1000 m^3^ gazdagi SO~3~ molini toping.", "100 kg oleumni hosil qilish uchun jami qancha SO~3~ va H~2~O kerakligini hisoblang.",
  ("Oleumdagi H~2~SO~4~ ni hosil qilishga nima sarflanadi?", ["Teng molda SO~3~ va H~2~O", "2 mol SO~3~ va 1 mol H~2~O", "Faqat SO~3~"]), "stexiometriya, gazlar")
P('6.2', [s("Suv massasi", 1, 89.36, "kg"), s("Mahsulot (98 % li H~2~SO~4~) massasi", 1, 446.56, "kg")],
  "98 % li kislotadagi jami SO~3~ va jami suvni hisoblang.", "Jami suv = H~2~SO~4~ tarkibiga kirgan suv + erkin suv.",
  ("Mahsulot massasi qanday topiladi?", ["SO~3~ massasi va qo'shilgan suv massasi yig'indisi", "Faqat H~2~SO~4~ massasi", "Gaz massasidan suv massasini ayirib"]), "stexiometriya")
P('6.3', m("y = f(x) ifodasi va tekshiruv", 1, r"$y = \dfrac{61.56x + 83.79}{x + 0.9378}$ (manbada suratda 61.65 bosilgan — xato). $x \to \infty$ (faqat oleum): y = 61.56; $x = 0$ (faqat kislota): y = 89.35."),
  "Ikki mahsulot uchun suv balansi va SO~3~ balansini yozing.", "Ikkala tenglamani bir-biriga bo'lib, m~1~/m~2~ = x ni kiriting.",
  ("Qaysi balans x ni y bilan bog'lashga yordam beradi?", ["SO~3~ va H~2~O moddalarining balansi", "Azot balansi", "Faqat mahsulotlarning umumiy massasi"]), "stexiometriya")
