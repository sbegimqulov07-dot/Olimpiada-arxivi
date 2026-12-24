MANBA = "Masalalar va yechimlar bitta manbadan — 36-IChO (Kil) rasmiy to'plamining o'zbekcha tarjimasidan."
tf = "to'g'ri|noto'g'ri"
tfx = "to'g'ri|noto'g'ri|xulosa qilib bo'lmaydi"

## 1-masala
P('1.1', [m('Reaksiya tenglamalari', 2, "CH~4~ + 2 O~2~ → CO~2~ + 2 H~2~O\n\n2 C~2~H~6~ + 7 O~2~ → 4 CO~2~ + 6 H~2~O"),
          s('Metan: ΔH°', 1, -802.5, 'kJ mol^−1^', 0.3), s('Metan: ΔS°', 0.5, -5.3, 'J mol^−1^ K^−1^', 3), s('Metan: ΔG°', 0.5, -800.9, 'kJ mol^−1^', 0.3),
          s('Etan: ΔH°', 1, -2856.8, 'kJ mol^−1^', 0.3), s('Etan: ΔS°', 0.5, 93.2, 'J mol^−1^ K^−1^', 2), s('Etan: ΔG°', 0.5, -2884.6, 'kJ mol^−1^', 0.3)],
 "Barcha mahsulotlar gaz holida deb oling; hosil bo'lish entalpiyalari va entropiyalar 1-jadvalda.", "$\\Delta G^\\circ = \\Delta H^\\circ - T\\Delta S^\\circ$ (T = 298.15 K).",
 ("Reaksiya entalpiyasini hisoblashda qaysi ifoda ishlatiladi?", ["Mahsulotlarning ΔfH° yig'indisidan reagentlarnikini ayirish", "Reagentlarning ΔfH° yig'indisidan mahsulotlarnikini ayirish", "Barcha ΔfH° qiymatlarini qo'shish"]), 'termodinamika')
P('1.2', [s('n(CH~4~)', 4, 43.83, 'mol', 1), s('n(C~2~H~6~)', 3, 0.495, 'mol', 2),
          s('Yonish energiyasi E (ishorasi bilan)', 1, -35881, 'kJ', 1), s('PUC qiymatidan chetlanish, (E − E~PUC~)/E', 1, -0.14, '%', 10)],
 "Avval gazning o'rtacha molyar massasini toping.", "n~um~ = m/M~o'rt~; har bir komponent uchun n(i) = x(i)·n~um~. Etan yonishi tenglamasi 2 mol etanga yozilganini unutmang.", None, 'termodinamika, stexiometriya, gazlar',
 rub=[(2, "G'oya: gaz massasi va o'rtacha molyar massa orqali hisoblash"), (1, "m = 740 g"), (2, "M~o'rt~ = 16.43 g mol^−1^"), (1, "n~um~ = 45.04 mol"), (1, "n(CH~4~) va n(C~2~H~6~)"), (1, "Yonish energiyasi"), (1, "Chetlanish")])
P('1.3', [s('E~suv~', 1.5, 1316, 'MJ', 1), s('E~havo~', 2.5, 12.05, 'MJ', 2)],
 "Suv hajmi havza o'lchamlaridan, uydagi havo hajmi rasmdan topiladi; havo mollarini ideal gaz qonunidan hisoblang.", "$E = nC_p\\Delta T$; suv uchun $C_p$ suyuq holatniki, havo uchun O~2~ va N~2~ ning o'rtachasi.", None, 'termodinamika, gazlar')
P('1.4', s("E~yo'qotish~", 2, 1556, 'MJ', 1),
 "Issiqlik oqimi: $J = \\lambda\\Delta T/d$.", "Yo'qotish devorlar va tom yuzasi orqali boradi; tom qiyaligining uzunligini Pifagor teoremasi bilan toping.", None, 'termodinamika')
P('1.5', [s('Jami energiya', 0.5, 2884, 'MJ', 1), s('Tabiiy gaz hajmi', 1, 89.18, 'm^3^', 1),
          s('Gaz bilan isitishning umumiy xarajati', 0.5, 185.67, '€', 0.5), s('Elektr bilan isitishning umumiy xarajati', 1, 209.75, '€', 0.5)],
 "1.3 va 1.4 dagi energiyalarni qo'shing.", "Gaz uchun FIKni hisobga oling; har ikkala variantga uskuna ijarasini qo'shing.", None, 'termodinamika, stexiometriya')

## 2-masala
P('2.1', m('Reaksiya tenglamalari', 3, "2 CO + O~2~ → 2 CO~2~\n\n2 NO + 2 CO → N~2~ + 2 CO~2~\n\n2 C~8~H~18~ + 25 O~2~ → 16 CO~2~ + 18 H~2~O"),
 "Uch yo'lli katalizator bir vaqtda oksidlaydi va qaytaradi.", "Mahsulotlar faqat CO~2~, N~2~ va H~2~O.", None, 'kataliz, stexiometriya',
 rub=[(1, "CO oksidlanishi"), (1, "NO ning qaytarilishi"), (1, "Oktanning oksidlanishi")])
P('2.2', [t('1-fikr (λ-oyna oralig\'i)', 1, tfx, "to'g'ri"), t('2-fikr (λ > 1)', 1, tfx, "to'g'ri"), t('3-fikr (λ < 0.975)', 1, tfx, "noto'g'ri")],
 "λ — kirayotgan havo miqdorining zarur miqdorga nisbati.", "Grafikdan har bir λ sohasida uchala egri chiziqning balandligini o'qing.", ("λ > 1 nimani bildiradi?", ["Havo (kislorod) ortiqcha", "Yoqilg'i ortiqcha", "Aniq stexiometrik nisbat"]), 'kataliz')
P('2.3a', s('θ', 1, 0.356, '', 2),
 "Lengmyur izotermasi: $\\theta = \\dfrac{Kp}{1 + Kp}$.", "K = 0.85 kPa^−1^, p = 0.65 kPa.", None, 'yuza va nanokimyo')
P('2.3b', s('p', 2, 0.21, 'kPa', 3),
 "Lengmyur tenglamasini p ga nisbatan yeching.", "θ = 0.15 ni qo'ying.", None, 'yuza va nanokimyo')
P('2.3c', [s('Past bosimdagi reaksiya tartibi', 1.5, 1, ''), s('Yuqori bosimdagi reaksiya tartibi', 1.5, 0, '')],
 "Lengmyur izotermasining chegaraviy hollarini ko'rib chiqing.", "Kp ≪ 1 va Kp ≫ 1 da θ qanday soddalashadi?", ("Tartibni aniqlash uchun nima qilinadi?", ["r = kθ ga θ(p) ni qo'yib, chegaraviy hollar ko'riladi", "Tenglamadagi stexiometrik koeffitsient olinadi", "Faqat k ning birligiga qaraladi"]), 'kinetika, yuza va nanokimyo')
P('2.3d', [s('V~a,max~', 2, 0.53, 'cm^3^', 4), s('K·V~a,max~', 2, 1.7e-3, 'cm^3^ Pa^−1^', 10)],
 "Lengmyur tenglamasini chiziqli shaklga keltiring.", "p/V~a~ ning p ga bog'liqligida qiyalik va kesma qaysi kattaliklarni berishini toping.", None, 'yuza va nanokimyo',
 rub=[(2, "Chiziqli tenglama"), (1, "V~a,max~ (qiyalikdan)"), (1, "K·V~a,max~ (kesmadan)")])
P('2.4', m('Tezlik tenglamasi', 7, "$$r = k_2\\,\\dfrac{k_1}{k_{-1}}\\,\\dfrac{K_{CO}p_{CO}(K_{O_2}p_{O_2})^{1/2}}{(1 + K_{CO_2}p_{CO_2} + K_{CO}p_{CO} + K_{O_2}p_{O_2})^{3/2}}$$"),
 "Tezlikni sekin bosqich belgilaydi; tez muvozanat uchun massalar ta'siri qonunini yozing.", "Har bir θ ni uchala gaz hisobga olingan Lengmyur izotermasi bilan almashtiring.",
 ("Umumiy tezlikni qaysi bosqich belgilaydi?", ["CO~2~ ning desorbsiyasi", "Birinchi bosqichdagi tez muvozanat", "CO ning gaz fazadan diffuziyasi"]), 'kinetika, yuza va nanokimyo',
 rub=[(2, "r = k~2~·θ(CO~2~)"), (1, "θ(CO~2~) ni muvozanatdan ifodalash"), (1.5, "Lengmyur izotermalari"), (2.5, "Yakuniy tenglama")])

## 3-masala
P('3.1', m('Reaksiya tenglamalari', 3, "(a) CaCl~2~ + Ca → 2 CaCl\n\n(b) 2 CaCl~2~ + H~2~ → 2 CaCl + 2 HCl\n\n(c) 4 CaCl~2~ + C → 4 CaCl + CCl~4~"),
 "CaCl hosil bo'lishi uchun Ca^2+^ qaytarilishi kerak.", "Har bir qaytaruvchi qanday mahsulotga oksidlanishini o'ylang.", None, 'elementlar kimyosi, stexiometriya',
 rub=[(1, "(a)"), (1, "(b)"), (1, "(c)")])
P('3.2', m('Moddalar', 2, "Kumushsimon metall zarralari — **Ca**; rangsiz kristallar — **CaCl~2~**."),
 "Reaksiya amalda CaCl gacha bormaydi.", "Bir jinsli bo'lmagan aralashmada ikki xil modda ko'rinayapti: biri metall, biri tuz.", None, 'elementlar kimyosi',
 rub=[(1, "Metall zarralari"), (1, "Rangsiz kristallar")])
P('3.3', m('Empirik formula', 4, "**CaClH**"),
 "Ca va Cl ulushlarining yig'indisi 100 % ga teng emas.", "Qolgan massa qaysi elementga tegishli ekanini reaksiya sharoitidan toping va mol nisbatlarni hisoblang.",
 ("Birinchi qadam qaysi?", ["Ca va Cl dan qolgan massa ulushini topish", "Namunani faqat CaCl deb hisoblash", "Ulushlarni to'g'ridan-to'g'ri nisbat qilib olish"]), 'stexiometriya, elementlar kimyosi',
 rub=[(1, "Qolgan 1.32 % massani topish"), (2, "Mol nisbatlar"), (1, "Formula")])
P('3.4', [m('a) Gazning ikki asiklik izomeri', 2, "**Allen (propadien)**, H~2~C=C=CH~2~, va **propin**, HC≡C−CH~3~. ‹y14›"),
          m('b) CaCl~2~ va uglerod reaksiyasi mahsuloti', 2, "**Ca~3~C~3~Cl~2~**")],
 "Mg~2~C~3~ gidrolizida qanday uglevodorod hosil bo'lishini eslang.", "Anion zaryadini aniqlang va elektroneytrallik shartini yozing.",
 ("Qizil moddadagi uglerodli anionning zaryadi qanday aniqlanadi?", ["Mg~2~C~3~ dagi Mg^2+^ zaryadlari yig'indisidan", "CaC~2~ dagi anion bilan bir xil deb olinadi", "Uglerod atomlari soniga teng deb olinadi"]), 'elementlar kimyosi')
P('3.5a', t('Tuzilish turi', 1, "NaCl|CsCl|ZnS|BN|xulosa qilib bo'lmaydi", 'NaCl'),
 "Ion radiuslari nisbatidan foydalaning.", "Nisbatni hisoblab, jadvaldagi oraliqlar bilan solishtiring.",
 ("Avval nima hisoblanadi?", ["r(Ca^+^)/r(Cl^−^)", "r(Ca^+^) + r(Cl^−^)", "r(Cl^−^) − r(Ca^+^)"]), 'kristallar va qattiq jism')
P('3.5b', s('Δ~f~H^0^(CaCl)', 5, -231.9, 'kJ mol^−1^', 0.5),
 "Born–Haber siklini tuzing.", "Sublimatlanish = suyuqlanish + bug'lanish; Cl~2~ dissotsilanishining yarmi olinadi; panjara entalpiyasi tanlangan tuzilish turiga mos.", None, 'termodinamika, kristallar va qattiq jism',
 rub=[(1, "Sublimatlanish entalpiyasi"), (0.5, "Birinchi ionlanish"), (1, "½ Δ~diss~H(Cl~2~)"), (0.5, "Elektronga moyillik"), (1, "Panjara entalpiyasi"), (1, "Natija")])
P('3.6', [s('Disproporsiyalanish ΔH^0^ (2 mol CaCl uchun)', 1, -332.2, 'kJ mol^−1^', 1),
          t('CaCl disproporsiyalanishga nisbatan barqarormi?', 1, "Ha|Yo'q|Xulosa qilib bo'lmaydi, qo'shimcha ma'lumot kerak", "Yo'q", oz=True)],
 "2 CaCl → Ca + CaCl~2~ jarayonini ko'ring.", "Hosil bo'lish entalpiyalaridan reaksiya entalpiyasini hisoblang va ishorasini tahlil qiling.",
 ("Qaysi kattaliklar kerak?", ["CaCl va CaCl~2~ ning Δ~f~H^0^ qiymatlari", "Faqat CaCl ning panjara entalpiyasi", "Faqat Ca ning ionlanish entalpiyalari"]), 'termodinamika')

## 4-masala
P('4.1', [s('M(X)', 5, 28.14, 'g mol^−1^', 1), t('X ning belgisi', 1, 'C|Si|Ge|Sn', 'Si', oz=True),
          m('Ikkala mahsulotning fazoviy tuzilishi', 1, "Silan SiH~4~ va disilan Si~2~H~6~: ‹y16›")],
 "Ikkala mahsulot uchun X dan hosil bo'lish tenglamalarini yozing.", "X massasi va mahsulotlar massasi uchun ikkita tenglama tuzing; mol nisbat 2:1.", None, 'stexiometriya, elementlar kimyosi',
 rub=[(2, "Ikkita reaksiya tenglamasi"), (2, "Mol nisbat sharti"), (1, "Tenglamalardan M(X)"), (1, "X belgisi"), (1, "3D tuzilishlar")])
P('4.2', [s('M(Y)', 7, 72.57, 'g mol^−1^', 1), t('Y ning belgisi', 1, 'Si|Ge|Sn|Ti', 'Ge', oz=True),
          m('Argiroditning empirik formulasi', 1, "**Ag~8~GeS~6~**")],
 "Reaksiyani Ag~a~Y~b~S~0.5a+2b~ umumiy formulasi bilan yozing.", "Vodorod miqdori va m(Ag) : m(Y) nisbati ikkita tenglama beradi.", None, 'stexiometriya, elementlar kimyosi',
 rub=[(3, "Argirodit massasi tenglamasi"), (1, "n(H~2~) va argirodit miqdori"), (1, "Massalar nisbati tenglamasi"), (2, "M(Y) ni yechish"), (1, "a : b nisbati"), (1, "Belgi va formula")])
P('4.3', [s('k(C–H)', 1, 491.94, 'N m^−1^', 1), s('k(Z–H)', 1, 505.18, 'N m^−1^', 1),
          s('M(Z)', 1, 72.68, 'g mol^−1^', 3), t('Z ning belgisi', 1, 'C|Si|Ge|Sn', 'Ge', oz=True)],
 "Guk qonuni: $\\tilde\\nu = \\dfrac{1}{2\\pi c}\\sqrt{\\dfrac{k}{\\mu}}$; keltirilgan massani bitta molekulaga o'tkazing.", "k bog' entalpiyasiga proporsional; so'ng Z–H chastotasidan M(Z) ni toping.",
 ("Keltirilgan massani formulaga qanday birlikda qo'yish kerak?", ["Bitta molekulaga, kg da", "g mol^−1^ da, o'zgartirmasdan", "kg mol^−1^ da, Avogadro sonisiz"]), 'spektroskopiya, tuzilish va bog\'lanish')

## 5-masala
P('5.1', s("ΔG'", 2, -51.8, 'kJ mol^−1^', 1),
 "$\\Delta G' = \\Delta G^{\\circ\\prime} + RT\\ln Q$.", "Q ni haqiqiy konsentratsiyalardan (mol L^−1^ da) hisoblang; H^+^ yozilmaydi.", None, 'termodinamika, biokimyo')
P('5.2', [s("K'", 1.5, 0.0038, '', 3), s('c(glyukoza-6-fosfat) / c(glyukoza)', 1.5, 6.3e-6, '', 3)],
 "$\\Delta G^{\\circ\\prime} = -RT\\ln K'$.", "Nisbatni topishda fosfatning haqiqiy konsentratsiyasini K' ifodasiga qo'ying.", None, 'termodinamika, biokimyo, muvozanat')
P('5.3', [s("ΔG°'", 1, -16.7, 'kJ mol^−1^', 1), s("K'", 1.5, 843, '', 2), s('c(glyukoza-6-fosfat) / c(glyukoza)', 1.5, 7587, '', 2)],
 "(3) reaksiya — (1) va (2) ning yig'indisi.", "Gibbs energiyalari qo'shiladi; nisbat uchun c(ATP^4−^)/c(ADP^3−^) kerak.", None, 'termodinamika, biokimyo, muvozanat')
P('5.4', [s("a) Bir kunda hosil bo'ladigan ATP massasi", 2, 38.7, 'kg', 1), s("b) Tanadagi o'rtacha ATP massasi", 1, 26.9, 'g', 1),
          t('c) Qolgan erkin energiya', 2, ["U tananing entropiyasini kamaytirishga sarflanadi", "U tanadan suv molekulasining O–H bog'lari va karbonat angidrid molekulasining C=O bog'lari tarkibida chiqariladi",
                                            "U ATP hosil bo'lishida katalizator vazifasini bajaruvchi fermentlar holatini tiklashga sarflanadi", "U odam tanasini isitadi"], "U odam tanasini isitadi")],
 "Energiyaning yarmini 1 mol ATP uchun zarur energiyaga bo'ling.", "b) uchun: 1 daqiqada hosil bo'ladigan massani toping.", None, 'biokimyo, stexiometriya')
P('5.5', [s('a) Mitoxondriyadagi protonlar soni', 2, 31, 'proton', 3), s('b) Har bir mitoxondriyaga kiradigan protonlar soni', 2, 718, 'proton', 1)],
 "a) Shar hajmi va pH dan foydalaning; b) ATP molekulalari sonidan boshlang.", "a) n = c·V·N~A~; b) natijani mitoxondriyalar soniga bo'ling.", None, 'biokimyo, stexiometriya')

## 6-masala
P('6.1', m('A ning tuzilishi', 2, "Siklopentadienning p-benzoxinonga monoaddukti: ‹y17›"),
 "Dien va dienofilni aniqlang.", "A ning formulasi bitta dien molekulasi birikkanini ko'rsatadi.", None, 'organik sintez, mexanizm')
P('6.2', m('D1 va D2 tuzilishlari', 2, "D1 va D2 — CN guruhlari trans joylashgan, bir-biriga enantiomer bo'lgan ikki addukt: ‹y19›"),
 "Reaksiya stereospetsifik: alkendagi o'rinbosarlarning o'zaro joylashuvi mahsulotda saqlanadi.", "E-alkendagi ikki CN mahsulotda qanday joylashishini va dien qaysi tomondan yaqinlashishini o'ylang.",
 ("E-alkendan olingan adduktda CN guruhlari qanday joylashadi?", ["Trans", "Sis", "Bitta uglerodda"]), 'stereokimyo, mexanizm',
 rub=[(1, "D1"), (1, "D2")])
P('6.3', t("B ning ajratib olingan stereoizomeri", 4, '1|2|3|4|5|6', '2'),
 "C ning hosil bo'lishidagi stereokimyoni ikkala birikishga qo'llang.", "Mos keladigan izomerlar ichidan fazoviy jihatdan kamroq to'silganini tanlang.",
 ("Saralashning birinchi mezoni nima?", ["Har ikki birikishda C dagi kabi endo-konfiguratsiya", "Har ikki birikishda ekzo-konfiguratsiya", "Molekulaning eng yuqori suyuqlanish harorati"]), 'stereokimyo',
 rub=[(4, "2-tuzilish (rasmiy yechimga ko'ra 1-javobga 2 ball)")])
P('6.4', [t('1) Diels–Alder reaksiyasi qaytar', 1, tfx, "to'g'ri"), t("2) Dastlabki reaksiyada B ning hosil bo'lishi termodinamik nazorat ostida", 1, tfx, "noto'g'ri"),
          t('3) B termodinamik jihatdan E dan barqarorroq', 1, tfx, "noto'g'ri"), t('4) E termodinamik jihatdan F dan beqarorroq', 1, tfx, "to'g'ri"),
          t('5) G — B ning enantiomeri', 1, tfx, "noto'g'ri"), t('6) G termodinamik jihatdan F dan barqarorroq', 1, tfx, "xulosa qilib bo'lmaydi")],
 "Muvozanat tarkibi izomerlarning nisbiy barqarorligini ko'rsatadi.", "Faqat bitta muvozanatda qatnashgan izomerlarni bevosita solishtirish mumkin.",
 ("Muvozanatda ko'proq ulushga ega izomer haqida nima deyiladi?", ["U termodinamik barqarorroq", "U tezroq hosil bo'ladi", "Uning suyuqlanish harorati yuqoriroq"]), 'stereokimyo, muvozanat')
P('6.5', [m('I ning tuzilishi', 2, "{{smi:COC(=O)C(=CC1CCCCC1=O)C(=O)OC|I}}"),
          m('K ning tuzilishi', 2, "{{smi:COC(=O)c1cc2c(oc1=O)CCCC2|K}}"),
          m('L ning tuzilishi', 2, "{{smi:COC(=O)C12C=C3CCCCC3(OC1=O)C(OC)(OC)C2|L}}\n\nRasmiy rasm: ‹y20›")],
 "I — Maykl birikishi va MeOH ajralishi mahsuloti; K da faqat bitta halqa esteri (lakton) va bitta metil guruhi qoladi.", "K — 1,3-dien; L uning berilgan alken bilan adduktidir va keyin CO~2~ hamda MeOH ajraladi.", None, 'organik sintez, mexanizm')

## 7-masala
P('7.1', [t('–SCH~3~ ? –P(CH~3~)~2~', 1, '>|<', '>'), t('2-metiltetragidropiran-4-il ? tetragidrofuran-3-il', 1, '>|<', '<'), t('–CCl~3~ ? –CH~2~Br', 1, '>|<', '<')],
 "Avval birinchi atomning tartib raqamini solishtiring.", "Teng bo'lsa, keyingi qavatdagi atomlar to'plamini eng kattasidan boshlab solishtiring.",
 ("Ustuvorlik birinchi navbatda nimaga qarab belgilanadi?", ["Bog'langan atomning tartib raqamiga", "Guruhning molyar massasiga", "Guruhdagi atomlar soniga"]), 'stereokimyo')
P('7.2', [m('Stereomarkazlar (*)', 0.5, "‹y23›"),
          m('OH tutgan uglerodning o\'rinbosarlari (ustuvorlik tartibida)', 1, "OH > CH(NHCH~3~)CH~3~ > Ph > H"),
          m('NHCH~3~ tutgan uglerodning o\'rinbosarlari (ustuvorlik tartibida)', 1, "NHCH~3~ > CH(OH)Ph > CH~3~ > H"),
          t('OH tutgan uglerod konfiguratsiyasi', 0.75, 'R|S', 'S'), t('NHCH~3~ tutgan uglerod konfiguratsiyasi', 0.75, 'R|S', 'S')],
 "To'rtta turli o'rinbosarli uglerodlarni toping.", "Eng kichik o'rinbosarni o'zingizdan uzoqqa qaratib, 1→2→3 yo'nalishini aniqlang.",
 ("C(OH) da fenil va CH(NHCH~3~)CH~3~ dan qaysi biri ustun va nega?", ["CH(NHCH~3~)CH~3~, chunki uning uglerodida (N,C,H), fenilnikida (C,C,C)", "Fenil, chunki u kattaroq", "Fenil, chunki unda qo'shbog'lar bor"]), 'stereokimyo')
P('7.3', [m('Newman yoki "arra taxtasi" proyeksiyasi', 1, "To'g'ri stereomarkazlarni ko'rsatadigan istalgan proyeksiya qabul qilinadi: ‹y24›"),
          m('Fischer proyeksiyasi', 2, "To'g'ri stereomarkazlarni ko'rsatadigan istalgan proyeksiya qabul qilinadi (rasmning o'ng qismi): ‹y24›")],
 "7.2 da topilgan konfiguratsiyalarni saqlang.", "Fischer proyeksiyasida gorizontal bog'lar kuzatuvchi tomonga yo'nalgan.", None, 'stereokimyo',
 rub=[(0.5, "Newman: birinchi markaz"), (0.5, "Newman: ikkinchi markaz"), (1, "Fischer: birinchi markaz"), (1, "Fischer: ikkinchi markaz")])
P('7.4', [m('2 ning tuzilishi', 1, "{{smi:CN[C@@H](C)C(=O)c1ccccc1|2 — metkatinon}}"),
          m('Tenglashtirilgan tenglama', 1, "5 **1** + 2 MnO~4~^−^ + 6 H^+^ → 5 **2** + 2 Mn^2+^ + 8 H~2~O\n\n‹y25›"),
          s('1 dagi OH tutgan uglerodning oksidlanish darajasi', 0.5, 0, ''), s('2 dagi karbonil uglerodining oksidlanish darajasi', 0.5, 2, ''),
          s('MnO~4~^−^ dagi Mn ning oksidlanish darajasi', 0.5, 7, ''), s('Mahsulotdagi marganes ionining oksidlanish darajasi', 0.5, 2, '')],
 "Faqat spirt guruhi oksidlanadi.", "Elektron balansini tuzing: kislotali muhitda permanganat marganes(II) gacha qaytariladi.", None, 'organik sintez, stexiometriya, stereokimyo')
P('7.5a', m('3 ning tuzilishi', 2, "1 dan OH tutgan uglerod konfiguratsiyasi bilan farq qiladigan diastereomer: ‹y26›"),
 "Qaytarilishda karbonil uglerodida yana stereomarkaz hosil bo'ladi.", "3 ning suyuqlanish harorati 1 nikidan farq qiladi; qo'shni markazga tegilmaydi.", None, 'stereokimyo, organik sintez',
 rub=[(1, "To'g'ri formula"), (1, "To'g'ri stereokimyo")])
P('7.5b', [t('1 va 3 — stereoizomerlar', 0.5, tf, "to'g'ri"), t('1 va 3 — enantiomerlar', 0.5, tf, "noto'g'ri"),
           t('1 va 3 — diastereomerlar', 0.5, tf, "to'g'ri"), t('1 va 3 — konformatsion izomerlar', 0.5, tf, "noto'g'ri")],
 "1 va 3 da nechta stereomarkaz bir xil, nechtasi farqli ekanini solishtiring.", "Enantiomerlarda barcha stereomarkazlar teskari bo'ladi.",
 ("Konformatsion izomerlar qanday farq qiladi?", ["Faqat oddiy bog'lar atrofida burilish bilan", "Stereomarkaz konfiguratsiyasi bilan", "Atomlarning bog'lanish tartibi bilan"]), 'stereokimyo')
P('7.5c', m('Strukturaviy model', 3, "Li^+^ bilan xelatlangan (yoki vodorod bog'li) halqasimon model; gidrid fazoviy jihatdan eng kam to'silgan tomondan hujum qiladi: ‹y27›\n\nGidridning karbonil guruhiga to'g'ri tomondan hujumini ko'rsatadigan har qanday tasvirga 1 ball: ‹y28›"),
 "Kation karbonil kislorodi bilan bir vaqtda yana qaysi atomga bog'lanishi mumkin?", "Halqa hosil bo'lgach, karbonil tekisligining qaysi tomoni ochiq qolishini ko'ring.", None, 'stereokimyo, mexanizm',
 rub=[(1, "Xelat (yoki vodorod bog'i)"), (1, "Qo'shni markaz o'rinbosarlarining fazoviy to'sig'i"), (1, "Gidrid hujumi yo'nalishi")])

## 8-masala
P('8.1', s('pH', 3, 11.2, '', 1),
 "Karbonat ioni suvda gidrolizlanadi.", "K~b2~ = K~w~/K~a2~; faqat birinchi protonlanishni hisobga oling va x ni kvadrat tenglamadan toping.", None, 'kislota-asos muvozanati')
P('8.2', [s('Ca(OH)~2~ uchun ionlar ko\'paytmasi', 1.5, 8.0e-11, 'mol^3^ L^−3^', 5), t("Ca(OH)~2~ cho'kmada bo'ladimi?", 0.5, "Ha|Yo'q", "Yo'q"),
          s('CaCO~3~ uchun ionlar ko\'paytmasi', 3, 2.04e-5, 'mol^2^ L^−2^', 5), t("CaCO~3~ cho'kmada bo'ladimi?", 1, "Ha|Yo'q", "Ha")],
 "Aralashtirishda konsentratsiyalar ikki marta suyuladi; har bir tuz uchun ionlar ko'paytmasini K~sp~ bilan solishtiring.", "pH = 10 da karbonatning bir qismi HCO~3~^−^ ko'rinishida bo'ladi.",
 ("Karbonat uchun qaysi konsentratsiya olinadi?", ["pH = 10 da protolizni hisobga olgan c(CO~3~^2−^)", "Na~2~CO~3~ ning umumiy konsentratsiyasi", "A eritmadagi boshlang'ich konsentratsiya"]), 'eritmalar, muvozanat, kislota-asos muvozanati')
P('8.3', t('Sirtga birikadigan blok', 1, ["Poli(etilen oksid) bloki", "Poli(akril kislota) bloki"], "Poli(akril kislota) bloki"),
 "Kristall sirti ionlardan iborat.", "Bloklarning qutblanganligi va zaryadini solishtiring.", None, 'polimerlar, yuza va nanokimyo')
P('8.4', [s('c~0~(COOH)', 4, 0.018, 'mol L^−1^', 5), s('M(polimer)', 1, 3574.66, 'g mol^−1^', 0.3), s('Gibrid zarralardagi polimer massasi', 2, 2.0, 'g', 5)],
 "pH va pK~a~ dan COOH guruhlarining umumiy konsentratsiyasini toping.", "Sarflangan OH^−^ miqdorini hisoblang; bitta zanjirda nechta COOH borligini rasmdan oling.", None, 'kislota-asos muvozanati, polimerlar, stexiometriya')
P('8.5', [s('Noorganik zarra zichligi', 4, 2.54, 'g cm^−3^', 2), t('CaCO~3~ modifikatsiyasi', 1, 'Kalsit|Vaterit|Aragonit', 'Vaterit')],
 "Zaryaddan bitta zarradagi polimer zanjirlari sonini toping.", "Zarra massasidan polimer massasini ayirib, shar hajmiga bo'ling.",
 ("Zichlik uchun qaysi massa olinadi?", ["Gibrid zarra massasidan polimer massasi ayirilgani", "Faqat polimer massasi", "1 mol CaCO~3~ massasi"]), 'kristallar va qattiq jism, yuza va nanokimyo')
