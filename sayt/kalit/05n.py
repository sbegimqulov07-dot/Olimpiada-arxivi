MANBA = "Masalalar — 37-IChO (Taypey, 2005) nazariy turi; yechimlar va ballar rasmiy javob varaqalaridan, ikkalasi ham o'zbekcha tarjimada."

# ---------- 1-masala ----------
P('1.1', t("Suyuqlanish haroratlari tartibi (yuqoridan pastga)", 4, "C > B > A|A > B > C|B > C > A|C > A > B", "C > B > A", oz=True),
 "Molekulalararo qanday ta'sir suyuqlanish haroratini belgilaydi?", "Har bir amiddagi N–H bog'lari sonini sanang.",
 ("Vodorod bog'ida donor bo'lish uchun nima kerak?", ["N–H bog'i", "C=O guruhi", "N–CH₃ guruhi"]), 'tuzilish va bog\'lanish')
P('1.2', t("Propionamiddagi C=O yutilishi", 4, "a|b", "a"),
 "Rezonans tuzilishda C=O bog'ining tartibi qanday o'zgaradi?", "Bog' tartibi, bog' uzunligi va tebranish chastotasi o'zaro bog'liq.",
 ("Bog' zaiflashsa, uning tebranish chastotasi qanday o'zgaradi?", ["Kamayadi", "Ortadi", "O'zgarmaydi"]), 'spektroskopiya')
SV('1.2', 2)
P('1.3', m("Gly-Gly-Gly tuzilishi", 4, "Ikkita peptid (amid) bog'li chiziqli tripeptid; neytral yoki svitter-ion shakli qabul qilinadi: ‹y1›"),
 "Amid bog'i qaysi ikki guruhdan hosil bo'ladi?", "Zanjirning bir uchida erkin amino, ikkinchi uchida erkin karboksil guruh qoladi.", None, 'biokimyo, tuzilish va bog\'lanish')
P('1.4', s("Chiziqli tripeptidlar soni", 4, 27, ''),
 "Tripeptiddagi har bir o'rin mustaqil tanlanadi.", "Har bir o'ringa nechta xil aminokislota qo'yish mumkinligini ko'paytiring.", None, 'biokimyo, stereokimyo')
P('1.5', s("Optik faol tripeptidlar soni", 6, 26, ''),
 "Qaysi tripeptidda birorta ham stereomarkaz bo'lmaydi?", "Umumiy sondan optik nofaollarini ayiring; peptid uchlari har xil ekanini unutmang.", None, 'stereokimyo, biokimyo')
P('1.6', t("Bog'lanish moyilligi tartibi (yuqoridan pastga)", 4, "F > D > E|E > D > F|F > E > D|D > F > E", "F > D > E", oz=True),
 "Bog'lanish kuchi fenolning kislotaliligiga bog'liq.", "Har bir o'rinbosar fenolyat ionidagi manfiy zaryadga qanday ta'sir qilishini solishtiring.",
 ("Elektron tortuvchi guruh kislotalilikni qanday o'zgartiradi?", ["Oshiradi", "Kamaytiradi", "O'zgartirmaydi"]), 'kislota-asos muvozanati')
P('1.7', m("H ning tuzilishi", 8, "Lakton halqasi ochilgan, xinoid tuzilishli karboksilat anioni (mono- yoki dianion): ‹y2›"),
 "Rangli shaklda konyugatsiya ikki va undan ortiq aromatik halqaga yoyiladi.", "Asos fenol protonini olgach, lakton halqasiga nima bo'lishini o'ylang.", None, 'tuzilish va bog\'lanish, kislota-asos muvozanati')
P('1.8', t("Eng samarali reagent G", 4, "(a)|(b)|(c)|(d)|(e)", "(e)"),
 "Fenolftaleindagi markaziy uglerod G ning qaysi uglerodidan kelganini toping.", "Mahsulotda lakton halqasi saqlanishi uchun G ning oksidlanish darajasi mos bo'lishi kerak.", None, 'organik sintez')

# ---------- 2-masala ----------
P('2.1', m("A ning tuzilishi", 4, "Furan va dimetil atsetilendikarboksilatning Dils–Alder mahsuloti: ‹y4›"),
 "Furan — dien, ikkinchi reagent — dienofil.", "[4+2] birikishda kislorod ko'prigi bor bitsiklik tizim hosil bo'ladi.", None, 'organik sintez, mexanizm')
P('2.2', [t("(a)", 2, "T|F", "T"), t("(b)", 2, "T|F", "T"), t("(c)", 2, "T|F", "T"), t("(d)", 2, "T|F", "T")],
 "B dan C ga o'tish — diolni atsetonid ko'rinishida himoyalash.", "Atsetonid hosil bo'lishida reagentlarning har birining vazifasini alohida ko'rib chiqing.", None, 'organik sintez, mexanizm')
P('2.3', [s("D ning mol ulushi", 3, 12.1, '%', 1), s("E ning mol ulushi", 3, 87.9, '%', 1)],
 "D va E enantiomerlar: burishlari teng va qarama-qarshi ishorali.", "Aralashmaning burishi toza E burishiga nisbatan enantiomer ortiqlikni beradi.", None, 'stereokimyo',
 rub=[(3, "D ulushi: 12.1% (12.2% ham qabul qilinadi)"), (3, "E ulushi: 87.9% (87.8% ham)")])
P('2.4', [t("(a)", 2, "T|F", "T"), t("(b)", 2, "T|F", "T"), t("(c)", 2, "T|F", "F")],
 "MCPBA ketonga kislorod kiritadi (Bayer–Villiger).", "R/S belgisi o'rinbosarlarning CIP ustuvorligiga bog'liq; C-1 dagi atomlarni qayta solishtiring.", None, 'mexanizm, stereokimyo')
P('2.5', m("H ning konfiguratsion formulasi", 6, "Metil glikozid, atsetonid va birlamchi spirt: ‹y5›"),
 "YaMR dagi 3H li singletlar nechta metil guruhini ko'rsatadi?", "Kislotali metanolda C-1 da glikozid hosil bo'ladi; LiAlH~4~ esa murakkab efirni qaytaradi. Halqa stereokimyosi saqlanadi.", None, 'organik sintez, spektroskopiya')
P('2.6', [t("C-1", 2, "R|S", "S"), t("C-2", 2, "R|S", "S"), t("C-3", 2, "R|S", "R"), t("C-4", 2, "R|S", "S")],
 "Har bir markaz uchun to'rtta o'rinbosarning CIP ustuvorligini yozing.", "Eng kichik o'rinbosar (H) kuzatuvchidan uzoqda turadigan qilib qarang.", None, 'stereokimyo')
P('2.7', [t("P", 1, "OH|H", "OH", oz=True), t("Q", 1, "OH|H", "H", oz=True), t("R", 1, "OH|H", "OH", oz=True),
          t("S", 1, "OH|H", "H", oz=True), t("T", 1, "OH|H", "OH", oz=True), t("U", 1, "OH|H", "H", oz=True)],
 "Sxemadagi I ning halqali shaklidan ochiq zanjirli shaklga o'ting.", "L-qatorni CH~2~OH ga eng yaqin stereomarkaz belgilaydi.", None, 'stereokimyo, biokimyo',
 rub=[(6, "P, R, T — OH; Q, S, U — H. Hammasiga OH yoki hammasiga H qo'yilsa, ball berilmaydi")])
P('2.8', s("Diastereomerlar soni", 4, 32, ''),
 "Rasmdagi to'lqinli bog'lar qaysi markazlarning konfiguratsiyasi aniqlanmaganini ko'rsatadi?", "Har bir bunday markaz ikki xil bo'lishi mumkin; ularning sonini sanang.", None, 'stereokimyo, biokimyo')

# ---------- 3-masala ----------
P('3.1', [m("C ning tuzilishi", 4, "9-(Xlormetil)antratsen (rasmda chapda): ‹y7›"),
          m("D ning tuzilishi", 4, "1-Aza-18-kraun-6: {{smi:C1COCCOCCOCCOCCOCCN1|D}}")],
 "Birinchi qatorda aldegid avval spirtga, keyin boshqa funksional guruhga aylanadi.", "Ikkinchi qatorda diol ditozilatga aylanib, dietanolamin bilan halqa yopadi.", None, 'organik sintez')
P('3.2', t("HCl qo'shilganda fluoressensiyalanadigan birikma", 4, "a|b", "a"),
 "So'nish azotning taqsimlanmagan juftidan elektron ko'chishi bilan bog'liq.", "Kislota azotning juftiga nima qiladi va bu uch birikmaning qaysilariga tegishli?", None, 'fotokimyo')
SV('3.2', 4)
P('3.3', t("Eng kuchli fluoressensiya", 4, "a|b", "a"),
 "K^+^ ioni azot juftini band qilsa, so'nish kamayadi.", "Kirishdagi jadvalga qarab, qaysi halqa K^+^ ni eng mahkam bog'lashini aniqlang.", None, 'fotokimyo, koordinatsion kimyo')
TUZ('3.3', [t("Eng kuchli fluoressensiya", 4, "(a) E|(b) F|(c) G", "(a) E")])
P('3.4', t("F uchun metall atsetati", 4, "a|b", "a"),
 "F dagi kraun-halqaning o'lchamini aniqlang.", "Kirishdagi jadvalda xuddi shunday halqali birikma qaysi kationni kuchliroq bog'laydi?", None, 'fotokimyo, koordinatsion kimyo')
SV('3.4', 1)
P('3.5', m("H ning tuzilishi", 4, "*sis*-Stilben: ‹y8›"),
 "Yorug'lik qo'sh bog' atrofida qanday o'zgarishga olib keladi?", "Halqalanish uchun ikki benzol halqasi bir-biriga yaqin turishi kerak.", None, 'fotokimyo, stereokimyo')
P('3.6', t("Ikki H atomining nisbiy stereokimyosi", 4, "sis|trans", "trans"),
 "H → I — 6π-elektronli elektrotsiklik reaksiya.", "Fotokimyoviy sharoitda uchlar bir xil yo'nalishda (konrotator) yoki qarama-qarshi (disrotator) buriladimi — Vudvord–Xoffman qoidasi.", None, 'fotokimyo, stereokimyo')
P('3.7', t("Uzunroq to'lqinni yutadigan birikma", 4, "a|b", "a"),
 "J rangsiz ekanini eslang.", "Ikkala tuzilishda uzluksiz konyugatsiyalangan tizim uzunligini solishtiring.", None, 'spektroskopiya, fotokimyo')
TUZ('3.7', [t("Uzunroq to'lqinni yutadigan birikma", 4, "(a) J|(b) K", "(b) K")])
P('3.8', t("Protonlanadigan holat", 4, "a|b", "a"),
 "Tuz aromatik bo'lishi kerak.", "Yetti a'zoli halqa qachon aromatik kationga aylanadi va anion qayerda barqarorlashadi?", None, 'mexanizm, kislota-asos muvozanati')
SV('3.8', 2)

# ---------- 4-masala ----------
P('4A.1', m("Au(CN)~2~^−^ tuzilishi", 2, "Chiziqli: ‹y9›"),
 "Au(I) ning d-elektron konfiguratsiyasi qanday?", "Ikkita ligand bir-biridan imkon qadar uzoqda joylashadi; CN^−^ qaysi atomi bilan bog'lanishini ham ko'rsating.", None, 'koordinatsion kimyo')
P('4A.2', s("KCN massasi", 4, 13.024, 'g', 1),
 "Reaksiya tenglamasidan Au : CN^−^ mol nisbatini oling.", "Oltinning mol miqdorini hisoblab, nisbatga ko'paytiring.", None, 'stexiometriya')
P('4A.3', [m("Oksidlanish yarim reaksiyasi", 1, "Au(s) + 4 Cl^−^ → AuCl~4~^−^ + 3 e^−^"),
           m("Qaytarilish yarim reaksiyasi", 1, "3 NO~3~^−^ + 6 H^+^ + 3 e^−^ → 3 NO~2~ + 3 H~2~O"),
           m("Umumiy tenglama", 2, "Au(s) + 3 NO~3~^−^ + 6 H^+^ + 4 Cl^−^ ⇌ AuCl~4~^−^ + 3 NO~2~ + 3 H~2~O")],
 "Oltin va azotning oksidlanish darajasi qanday o'zgarishini yozing.", "Kislorodni H~2~O, vodorodni H^+^ bilan tenglang, so'ng elektronlar sonini moslang.", None, 'elektrokimyo, stexiometriya')
P('4A.4', [m("Oksidlovchi", 1, "HNO~3~ (NO~3~^−^)"), m("Qaytaruvchi", 1, "Au (oltin metali)")],
 "Elektron qabul qiluvchi va beruvchini ajrating.", "4A-3 dagi ikki yarim reaksiyaga qarang.", None, 'elektrokimyo')
P('4A.5', s("AuCl~4~^−^ ning hosil bo'lish konstantasi", 6, 2.6e25, '', 10),
 "Ikki yarim reaksiyani shunday birlashtiringki, natija kompleks hosil bo'lishi bo'lsin.", "Hosil bo'lgan element EYuK sini $\\log K$ bilan bog'lang: $E^\\circ = \\dfrac{0.059}{n}\\log K$.", None, 'elektrokimyo, muvozanat')
P('4A.6', t("Cl^−^ ning vazifasi", 2, "a|b", "a"),
 "Cl^−^ ning oksidlanish darajasi o'zgaradimi?", "Mahsulotda xlor qaysi zarracha tarkibida turganiga qarang.", None, 'koordinatsion kimyo')
SV('4A.6', 3)
P('4B.1', t("Tayyorlash uslubi", 2, "a|b", "a"),
 "Zarracha nimadan yig'iladi?", "Boshlang'ich modda eritmadagi ionmi yoki yirik metall bo'lagimi?", None, 'yuza va nanokimyo')
SV('4B.1', 2)
P('4B.2', t("Fazalararo ko'chiruvchining xossasi", 2, "a|b", "a"),
 "Reagent ikki aralashmaydigan suyuqlik chegarasida ishlaydi.", "Molekulaning zaryadli boshi va uzun uglevodorod dumi qaysi fazaga intiladi?", None, 'eritmalar, yuza va nanokimyo')
SV('4B.2', 2)
P('4B.3', t("NaBH~4~ ning vazifasi", 2, "a|b", "a"),
 "Oltinning boshlang'ich va oxirgi oksidlanish darajasini solishtiring.", "NaBH~4~ tarkibidagi vodorod qanday zaryadlanganini eslang.", None, 'yuza va nanokimyo, elektrokimyo')
SV('4B.3', 1)
P('4B.4', [t("Har bir nanozarrachadagi Au atomlari soni", 4, "a|b", "a"),
           m("Hisob", 4, "$N = \\left(\\dfrac{r_{AuNP}}{r_{Au}}\\right)^3 = \\left(\\dfrac{15\\ \\text{Å}}{1.44\\ \\text{Å}}\\right)^3 \\approx 1000$")],
 "Zarracha va atomni shar deb oling.", "Atomlar sonini ikki sharning hajmlari nisbati sifatida baholang.", None, 'yuza va nanokimyo')
SV('4B.4', 2)
P('4B.5', [t("Sirtdagi atomlar foizi", 4, "a|b", "a"),
           m("Hisob", 4, "1-usul: $N_S \\approx \\dfrac{4\\pi r_{AuNP}^2}{\\pi r_{Au}^2} = 4N^{2/3}$, $P \\approx 4/N^{1/3} \\approx 40\\%$. 2-usul: tashqi qatlam hajmi ulushi $\\dfrac{15^3 - 12.12^3}{15^3} \\approx 47\\%$.")],
 "Sirt atomlari qalinligi bitta atom diametriga teng qatlamni tashkil qiladi.", "Shu qatlam hajmining butun shar hajmiga ulushini yoki sirt yuzasining atom kesimiga nisbatini baholang.", None, 'yuza va nanokimyo')
SV('4B.5', 2)

# ---------- 5-masala ----------
P('5.1', [m("N~2~", 0.5, "Uchlamchi bog', har bir azotda bittadan juft: :N≡N: ‹y11›"),
          m("NH~3~", 0.5, "Uchta N–H bog'i va azotda bitta taqsimlanmagan juft"),
          m("O~3~", 0.5, "Kamida ikkita rezonans shakl: O=O–O ↔ O–O=O (yakka juftlari bilan)"),
          m("SO~3~", 0.5, "S=O bog'li yoki S→O donor-akseptor bog'li tuzilishlar (kamida ikki shakl)")],
 "Har bir molekulaning valent elektronlari sonini sanang.", "Avval skeletni chizing, keyin juftlarni oktet to'ladigan qilib tarqating.", None, 'tuzilish va bog\'lanish')
P('5.2', [m("Lyuis tuzilishi", 2, "Uchlamchi bog'li, C va O da bittadan taqsimlanmagan juft: ‹y14›"),
          s("C ning formal zaryadi", 0.5, -1, ''), s("O ning formal zaryadi", 0.5, 1, ''),
          s("C ning oksidlanish darajasi", 0.5, 2, ''), s("O ning oksidlanish darajasi", 0.5, -2, '')],
 "CO da jami 10 ta valent elektron bor; ikkala atomda oktet bo'lsin.", "Formal zaryadda bog' elektronlari teng bo'linadi, oksidlanish darajasida esa elektromanfiyroq atomga beriladi.", None, 'tuzilish va bog\'lanish')
P('5.3', m("Formal zaryadsiz tuzilish", 4, "Oltingugurt kengaytirilgan valent qavatli: ikkita S=O va S=C qo'sh bog', har bir N da taqsimlanmagan juft: ‹y15›"),
 "Oltingugurt oktetdan ortiq elektronga ega bo'lishi mumkin.", "Har bir atomning formal zaryadi nol bo'lishi uchun u nechta bog' hosil qilishi kerakligini aniqlang.", None, 'tuzilish va bog\'lanish')
LUG = "(a) trigonal piramidal|(b) uchburchakli yassi|(c) T-shaklli"
P('5.4', [t("S atrofidagi geometriya", 2, LUG, "(b) uchburchakli yassi"),
          t("C atrofidagi geometriya", 2, LUG, "(b) uchburchakli yassi"),
          t("N atrofidagi geometriya", 2, LUG, "(a) trigonal piramidal")],
 "Har bir markaz atrofidagi elektron domenlarini sanang (qo'sh bog' — bitta domen).", "Taqsimlanmagan juft ham domen, lekin molekula shaklining nomiga kirmaydi.", None, 'tuzilish va bog\'lanish')
P('5.5', [m("Geometriyaga mos Lyuis tuzilishi (S da manfiy, N da musbat zaryad, C=N)", 3, "‹y17›"),
          m("C=N bog'ining delokallanishini ko'rsatuvchi rezonans shakl", 1, "Qo'sh bog' ikkinchi azotga ko'chgan shakl (uchta shakldan o'rtadagisi)"),
          m("S→O donor-akseptor bog'lari", 1, "Ikkala S–O bog'i S dan O ga yo'nalgan donor-akseptor bog' sifatida ko'rsatilgan")],
 "Tekis NH~2~ guruhlar va piramidal oltingugurt nimani anglatadi?", "Azot juftini uglerod tomonga siljiting va S da juft qoldiring.", None, 'tuzilish va bog\'lanish')

# ---------- 6-masala ----------
M_L = 'mol L^−1^'
P('6.1', [s("(a) nisbat", 2, 4.48e-4, '', 3), s("(b) nisbat", 2, 4.69e-4, '', 3)],
 "Har bir nisbat bitta dissotsilanish konstantasidan topiladi.", "$K_a$ ifodasini zarrachalar nisbati ko'rinishida yozing va $[\\mathrm{H^+}]$ ni qo'ying.", None, 'kislota-asos muvozanati')
P('6.2', s("$[\\mathrm{CO_2(aq)}]$", 4, 1.24e-5, M_L, 3),
 "Genri qonunini qo'llang.", "Avval CO~2~ ning parsial bosimini toping; konstanta standart bosimga nisbatan berilgan.", None, 'gazlar, muvozanat')
P('6.3', s("CO~2~ ning sof suvdagi eruvchanligi", 6, 1.48e-5, M_L, 10),
 "Eruvchanlikka asosan qaysi ikki zarracha hissa qo'shadi?", "Sof suvda $[\\mathrm{H^+}] = [\\mathrm{HCO_3^-}]$; ikkita muvozanatni birlashtiring.", None, 'muvozanat, eritmalar',
 rub=[(3, "Eruvchanlik ≈ [CO~2~(aq)] + [HCO~3~^−^]"), (3, "1.48×10^−5^ mol L^−1^ (1.11×10^−5^ M bilan hisoblansa 1.34×10^−5^)")])
P('6.4', s("CO~2~ ning NaOH eritmasidagi eruvchanligi", 6, 1.02e-3, M_L, 2),
 "Ishqor deyarli to'liq qaysi zarrachaga aylanadi?", "Muvozanatlarni qo'shib katta $K$ li reaksiyani toping, so'ng barcha uglerodli zarrachalarni yig'ing.", None, 'muvozanat, kislota-asos muvozanati',
 rub=[(4, "[HCO~3~^−^] ≈ 1.00×10^−3^ mol L^−1^"), (2, "Eruvchanlik = 1.02×10^−3^ mol L^−1^")])
P('6.5', s("$K_{eq}$", 4, 4.28e-5, '', 3),
 "Berilgan reaksiyani jadvaldagi muvozanatlar yig'indisi sifatida yozing.", "Reaksiyalar qo'shilsa konstantalar ko'paytiriladi, teskari yozilsa bo'linadi.", None, 'muvozanat')
P('6.6', s("$[\\mathrm{Ca^{2+}}]$", 6, 20.5, 'mg L^−1^', 5.5),
 "Ca^2+^ va HCO~3~^−^ qanday nisbatda hosil bo'ladi?", "Massa balansini $K_{eq}$ ifodasiga qo'yib, kub tenglamani yeching.", None, 'muvozanat, eritmalar',
 rub=[(3, "Massa balansi: [HCO~3~^−^] = 2[Ca^2+^]"), (3, "20.5 mg/L (zaxira qiymatlar bilan 19.70; 20.75; 21.53 mg/L ham qabul qilinadi)")])
P('6.7', s("Ishqoriylik", 6, 1.02e-3, M_L, 6),
 "Bu eritmaning pH qiymatida qaysi asosli zarracha ustun?", "Kichik hadlarni tashlab yuboring va 6-6 dagi massa balansidan foydalaning.", None, 'kislota-asos muvozanati, eritmalar',
 rub=[(3, "Ishqoriylik ≈ [HCO~3~^−^] = 2[Ca^2+^]"), (3, "Qiymat 6-6 dagi [Ca^2+^] ga mos: 0.98–1.07×10^−3^; 40.1 mg/L olinsa 2.00×10^−3^ mol L^−1^")])
P('6.8', s("CO~2~ ning effektiv bosimi", 4, 4.28e3, 'Pa', 15),
 "Ca^2+^ konsentratsiyasini mol/L ga o'tkazing.", "$K_{eq}$ dan $[\\mathrm{CO_2(aq)}]$ ni, so'ng Genri qonunidan bosimni toping.", None, 'muvozanat, gazlar',
 rub=[(2, "[CO~2~(aq)] = 1.46×10^−3^ mol L^−1^"), (2, "P = 4.28×10^3^ Pa (K~eq~ = 5.00×10^−5^ olinsa 3.67×10^3^ Pa)")])

# ---------- 7-masala ----------
P('7.1', [m("O~3~ uchun tenglama", 2, "$-\\dfrac{d[\\mathrm{O_3}]}{dt} = k_1[\\mathrm{O_3}] - k_{-1}[\\mathrm{O}][\\mathrm{O_2}] + k_2[\\mathrm{O_3}][\\mathrm{O}]$"),
          m("O~2~ uchun tenglama", 2, "$-\\dfrac{d[\\mathrm{O_2}]}{dt} = -k_1[\\mathrm{O_3}] + k_{-1}[\\mathrm{O}][\\mathrm{O_2}] - 2k_2[\\mathrm{O_3}][\\mathrm{O}]$"),
          m("O uchun tenglama", 2, "$-\\dfrac{d[\\mathrm{O}]}{dt} = -k_1[\\mathrm{O_3}] + k_{-1}[\\mathrm{O}][\\mathrm{O_2}] + k_2[\\mathrm{O_3}][\\mathrm{O}]$")],
 "Har bir elementar bosqich uchun tezlik ifodasini alohida yozing.", "Har bir zarracha uchun hosil bo'lish va sarflanish hadlarini stexiometrik koeffitsient bilan qo'shing.", None, 'kinetika')
P('7.2', m("O~3~ sarflanishining tezlik tenglamasi", 6, "$-\\dfrac{d[\\mathrm{O_3}]}{dt} = \\dfrac{k_1k_2[\\mathrm{O_3}]^2}{k_{-1}[\\mathrm{O_2}]}$ (manbadagi javob; 2 koeffitsientli ifoda kimyoviy jihatdan to'g'riroq)"),
 "Birinchi bosqich muvozanatda deb, $[\\mathrm{O}]$ ni toping.", "Topilgan $[\\mathrm{O}]$ ni sekin bosqich tezligiga qo'ying.", None, 'kinetika')
P('7.3', m("Statsionar holat bilan keltirib chiqarish", 6, "$d[\\mathrm{O}]/dt = 0$ dan $[\\mathrm{O}] = \\dfrac{k_1[\\mathrm{O_3}]}{k_{-1}[\\mathrm{O_2}] + k_2[\\mathrm{O_3}]}$; $-\\dfrac{d[\\mathrm{O_3}]}{dt} = 2k_2[\\mathrm{O_3}][\\mathrm{O}] = \\dfrac{2k_1k_2[\\mathrm{O_3}]^2}{k_{-1}[\\mathrm{O_2}] + k_2[\\mathrm{O_3}]}$"),
 "O atomi uchun 7-1 dagi tenglamani nolga tenglang.", "Statsionarlik shartidan foydalanib, $-d[\\mathrm{O_3}]/dt$ ifodasidagi $k_1$ va $k_{-1}$ hadlarini soddalashtiring.", None, 'kinetika')
P('7.4', m("Mexanizmning ikkinchi bosqichi", 4, "ClO(g) + O~3~(g) → Cl(g) + 2 O~2~(g)"),
 "Katalizator sikl oxirida qayta tiklanishi kerak.", "Ikki bosqich yig'indisi umumiy reaksiyani bersin.", None, 'kataliz, kinetika')
P('7.5', s("$k_{kat}/k$ nisbati", 6, 122, '', 3),
 "Arrenius tenglamasini ikkala reaksiya uchun yozing.", "Chastota koeffitsientlari qisqaradi; aktivlanish energiyalari farqini J/mol da qo'ying.", None, 'kinetika, kataliz')

# ---------- 8-masala ----------
P('8.1', s("Muvozanat konstantasi K", 2, 1, ''),
 "K ni N va U konsentratsiyalari orqali yozing.", "Teng ulush shartini shu ifodaga qo'ying.", None, 'muvozanat, biokimyo')
P('8.2', s("ΔG°", 2, 0, 'kJ mol^−1^'),
 "ΔG° va K orasidagi bog'lanishni yozing.", "8-1 dagi K qiymatini qo'ying.", None, 'termodinamika')
P('8.3', m("$f_U$ ning ifodasi", 6, "$f_U = \\dfrac{C_U^{eq}}{C_N^{eq} + C_U^{eq}} = \\dfrac{K}{1+K}$"),
 "Umumiy konsentratsiyani ikki shakl yig'indisi sifatida yozing.", "Surat va maxrajni nativ shakl konsentratsiyasiga bo'ling.", None, 'muvozanat, biokimyo')
P('8.4', t("ΔG° ning ishorasi", 4, "a|b", "a"),
 "Grafikdan T~½~ ning ikki tomonida K birdan katta yoki kichikligini aniqlang.", "ΔG° ning ishorasi ln K orqali topiladi.", None, 'termodinamika, biokimyo')
SV('8.4', 3)
P('8.5', t("ΔG° ning o'zgarishi", 4, "a|b", "a"),
 "Harorat ortganda K qanday o'zgarishini grafikdan ko'ring.", "8-4 dagi ishoralardan foydalanib ΔG°(T) ning borishini tasavvur qiling.", None, 'termodinamika, biokimyo')
SV('8.5', 4)
P('8.6', m("K va tezlik konstantalari bog'lanishi", 2, "$K = k_f/k_b$"),
 "Muvozanatda ikki yo'nalish tezliklari qanday?", "Tengliklarni yozib, $C_U/C_N$ nisbatini ajrating.", None, 'kinetika, muvozanat')
P('8.7', m("$dC_U/dt$ uchun tezlik qonuni", 6, "$\\dfrac{dC_U}{dt} = -(k_f + k_b)\\left[C_U - (C_U)_{eq}\\right]$"),
 "$dC_U/dt$ ni hosil bo'lish va sarflanish hadlari bilan yozing.", "$C_N$ ni umumiy konsentratsiya orqali almashtiring, so'ng $C$ ni $(C_U)_{eq}$ orqali ifodalang.", None, 'kinetika')
