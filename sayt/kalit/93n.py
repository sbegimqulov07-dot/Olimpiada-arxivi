MANBA = "Yechimlar — 25-IChO (Perujiya, 1993) rasmiy yechimlarining o'zbekcha tarjimasi."
BALL_RASMIY = False

# 1-masala
P('1.1', m("Yemirilish reaksiyasi", 1, "^131^I → ^131^Xe + e^−^ (β^−^ yemirilish)"),
  "Nurlanayotgan zarracha qaysi? Massa soni va zaryad saqlanishini yozing.", "Yadrodan elektron chiqqanda massa soni o'zgarmaydi, tartib raqami esa birga o'zgaradi.",
  ("Elektron chiqqanda yadroning tartib raqami qanday o'zgaradi?", ["Birga ortadi", "Birga kamayadi", "O'zgarmaydi"]), "yadro kimyosi")
P('1.2', s("Yarim yemirilish davri", 1, 8.08, "kun"),
  "Radioaktiv yemirilish birinchi tartibli jarayon.", "t~1/2~ = ln 2 / k; natijani sekunddan kunga o'tkazing.",
  ("Birinchi tartibli jarayonda t~1/2~ ifodasi qaysi?", ["ln 2 / k", "k / ln 2", "1 / (k c~0~)"]), "yadro kimyosi, kinetika")
P('1.3', s("Zarur vaqt", 1, 14.03, "kun"),
  "Aktivlik yadrolar soniga proporsional.", "ln(N~0~/N) = k t; qolgan ulushni to'g'ri qo'ying.",
  ("Qaysi nisbat logarifm ostiga qo'yiladi?", ["Dastlabki aktivlikning qolgan aktivlikka nisbati", "Yemirilgan ulushning dastlabki ulushga nisbati", "Qolgan ulushning yemirilgan ulushga nisbati"]), "yadro kimyosi, kinetika")
P('1.4', s("Minimal massa", 1, 8.11e-16, "g"),
  "Aktivlik — birlik vaqtdagi parchalanishlar soni: A = kN.", "Mikrokyurini parchalanish s^−1^ ga o'tkazing, N = A/k ni toping, so'ng molyar massa va Avogadro soni orqali massaga o'ting.",
  ("Aktivlik va yadrolar soni qanday bog'langan?", ["A = kN", "A = N/k", "A = k/N"]), "yadro kimyosi")

# 2-masala
P('2.1', [s("R (GCA/CA), A kolonka", 1, 0.91, "", foiz=2), s("R (i.s./GCA), A kolonka", 1, 1.9, "", foiz=3),
          s("R (GCA/CA), B kolonka", 1, 2.2, "", foiz=3), s("R (i.s./GCA), B kolonka", 1, 1.6, "", foiz=3),
          t("Qaysi kolonka ishlatiladi?", 1, "A kolonka|B kolonka", "B kolonka", oz=True),
          m("α va K' qiymatlari hamda tanlovni asoslash", 1, r"A kolonka: α(GCA/CA) = 1.07, K'(GCA) = 2.32; α(i.s./GCA) = 1.15, K'(i.s.) = 2.68." "\n\n" r"B kolonka: α(GCA/CA) = 1.20, K'(GCA) = 2.04; α(i.s./GCA) = 1.13, K'(i.s.) = 2.31." "\n\nBazaviy chiziqqacha ajralish uchun har bir juftda R ≥ 1.5 bo'lishi kerak; bu faqat B kolonkada bajariladi.")],
  "Bazaviy chiziqqacha ajralish uchun R ning chegaraviy qiymatini eslang; yonma-yon cho'qqilar juftlarini tekshiring.", "Avval N ni 25 cm kolonka uchun hisoblang, so'ng har bir juft uchun α va ikkinchi cho'qqining K' qiymatini toping.",
  ("Qaysi cho'qqilar juftlari tekshiriladi?", ["GCA/CA va i.s./GCA", "CA/ushlanmaydigan birikma va GCA/CA", "Faqat i.s./CA"]), "analitik kimyo")
P('2.2', [s("n(CA)", 1, 51.6, "µmol"), s("n(GCA)", 1, 206, "µmol")],
  "Ichki standart usuli: yuzalar nisbati javob koeffitsienti orqali mol nisbatiga bog'lanadi.", "n(kislota)/n(i.s.) = yuza(kislota)/(yuza(i.s.)·F); tahlil qilingan namuna butun ekstraktning qanday qismi ekanini hisobga oling.",
  ("Butun ekstraktga o'tish uchun nima qilinadi?", ["1 cm^3^ / 100 µL nisbatiga ko'paytiriladi", "100 µL / 1 cm^3^ nisbatiga ko'paytiriladi", "Hech narsa qilinmaydi"]), "analitik kimyo")

# 3-masala
P('3.1', [s("K~I~ (1500 K)", 1, 4.62e27, "", foiz=3), s("K~II~ (1500 K)", 1, 2.13e22, "", foiz=3)],
  "Jadvaldan har bir reaksiyaning ΔH^o^ va ΔS^o^ qiymatini hisoblang.", "ΔG^o^ = ΔH^o^ − TΔS^o^ va K = exp(−ΔG^o^/RT); birliklarga e'tibor bering.",
  ("K qanday hisoblanadi?", ["K = exp(−ΔG^o^/RT)", "K = exp(ΔG^o^/RT)", "K = −ΔG^o^/RT"]), "termodinamika, muvozanat")
P('3.2', [m("O~2~ va CO mol sonlari orasidagi bog'lanish", 1, "n(O~2~) = 0.5 n(CO)"),
          m("n(CH~4~) ≅ 0 taxminini asoslash", 1, "K~I~ va K~II~ juda katta, shuning uchun ikkala muvozanat ham deyarli to'liq o'ngga siljigan — metan qolmaydi.")],
  "Uglerod va kislorod atomlari bo'yicha material balans tuzing.", "1 mol CH~4~ olinsa, CO~2~ va CO mollari yig'indisi nechaga teng? Sarflangan O~2~ ni ikkala reaksiya bo'yicha yozing.",
  ("Qaysi balans to'g'ri?", ["n(CO~2~) + n(CO) = 1", "n(CO~2~) = n(CO)", "n(CO~2~) + n(O~2~) = 1"]), "muvozanat, stexiometriya")
P('3.3', [s("x(CO)", 1, 7.06e-5, "", foiz=2),
          m("Umumiy mollar soni o'zgarmaydi degan taxminni asoslash", 1, "I reaksiyada gaz mollari soni o'zgarmaydi; II reaksiyada o'zgaradi (N~2~ bilan 8.5 dan 9 gacha), ammo K~II~ ≪ K~I~ bo'lgani uchun bu umumiy mollar soniga juda kam ta'sir qiladi.")],
  "K~II~/K~I~ qaysi reaksiyaning muvozanat konstantasi ekanini aniqlang.", "Nisbatni mol ulushlar orqali yozing, x(O~2~) ni 3.2-banddagi bog'lanishdan x(CO) orqali ifodalang.",
  ("K~II~/K~I~ qaysi jarayonga mos?", ["CO~2~ ⇌ CO + ½ O~2~", "CO + ½ O~2~ ⇌ CO~2~", "CH~4~ + ½ O~2~ ⇌ CO + 2 H~2~"]), "muvozanat, gazlar")
P('3.4', [m("O~2~ va CO mol sonlari orasidagi bog'lanish", 1, "n(O~2~) = 2 + 0.5 n(CO) ≈ 2 mol"),
          s("x(CO)", 1, 7.11e-7, "", foiz=2)],
  "Endi kislorod ortiqcha: uning miqdori CO ga deyarli bog'liq emas.", "Havo bilan birga kiradigan azotni ham qo'shib umumiy mollar sonini qayta hisoblang.",
  ("Ortiqcha havo CO ulushiga qanday ta'sir qiladi?", ["Kamaytiradi", "Oshiradi", "Ta'sir qilmaydi"]), "muvozanat, gazlar")
P('3.5', [s("CO, 3.2-sharoit", 1, 86, "ppm", foiz=1), s("CO, 3.4-sharoit", 1, 0.8, "ppm", foiz=3)],
  "Suv kondensatsiyalangach, gaz fazasidagi umumiy mollar soni kamayadi.", "Umumiy mollar sonidan suv mollarini ayirib, mol ulushni qayta hisoblang; ppm = x·10^6^.",
  ("Suv kondensatsiyalangach x(CO) qanday o'zgaradi?", ["Ortadi", "Kamayadi", "O'zgarmaydi"]), "gazlar, stexiometriya")

# 4-masala
P('4.1', [m("A", 1, "{{smi:CCOC(=O)C(CC(=C)C)C(=O)OCC|A}}"), m("B", 1, "{{smi:C=C(C)CCC(=O)O|B}}"),
          m("C", 1, "{{smi:C=C(C)CCCO|C}}"), m("D", 1, "{{smi:C=C(C)CCCC#N|D}}"), m("E", 1, "{{smi:C=C(C)CCCC(C)=O|E}}"),
          m("F", 1, "{{smi:CC1(CCCC(C)=O)CO1|F}}"), m("G (frontalin)", 1, "1,5-dimetil-6,8-dioksabitsiklo[3.2.1]oktan:\n\n{{smi:CC12CCCC(C)(OC1)O2|G}}")],
  "Har bir reagent qaysi funksional guruhni o'zgartirishini ketma-ket kuzating.", "Malon efiri sintezi → gidroliz va dekarboksillash → qaytarish → nitril → keton → epoksid → ichki atsetal.",
  ("Birinchi bosqich qanday reaksiya?", ["Malon efiri karbanionining alkillanishi", "Alkenga nukleofil birikish", "Klayzen kondensatsiyasi"]), "organik sintez, mexanizm")

# 5-masala
P('5.1', m("Spirtlarning tuzilishlari", 1, "*trans*-2-Metilsiklopentanolning ikki enantiomeri:\n\n‹y3›"),
  "Gidroborlash–oksidlash qanday regio- va stereoselektivlikka ega?", "OH kamroq o'rinbosarli uglerodga boradi; H va B bir tomondan birikadi.",
  ("OH qo'sh bog'ning qaysi uglerodiga birikadi?", ["Metil guruhi bo'lmagan uglerodga", "Metil guruhi bor uglerodga", "Metil guruhining o'ziga"]), "organik sintez, stereokimyo")
P('5.2', m("Xiral markazlar konfiguratsiyasi", 1, "Bir enantiomer (1*R*,2*R*), ikkinchisi (1*S*,2*S*):\n\n‹y3›"),
  "Har bir stereomarkazda o'rinbosarlarni Kan–Ingold–Prelog qoidasi bo'yicha tartiblang.", "Eng kichik o'rinbosarni (H) kuzatuvchidan uzoqqa qaratib, 1 → 2 → 3 yo'nalishini aniqlang.",
  ("OH li uglerodda eng katta ustunlik qaysi o'rinbosarda?", ["OH", "Halqadagi metilli uglerod", "Halqadagi CH~2~"]), "stereokimyo")
P('5.3', m("Optik faollik sababi (bir gap)", 1, "Gidroborlovchi reagentning xiralligi tufayli bir enantiomer ikkinchisidan ko'proq hosil bo'ladi (R,R > S,S yoki S,S > R,R)."),
  "Ratsemat nima uchun nur qutblanish tekisligini burmaydi?", "Xiral reagent ikki enantiomerik o'tish holatini qanday farqlashini o'ylang.",
  ("Aralashma optik faol bo'lishi uchun nima kerak?", ["Enantiomerlar teng bo'lmagan miqdorda bo'lishi", "Enantiomerlar teng miqdorda bo'lishi", "Molekulalarda qo'sh bog' qolishi"]), "stereokimyo")
