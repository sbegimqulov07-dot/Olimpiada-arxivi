MANBA = "Masalalar — 37-IChO (Taypey) nazariy turi, yechimlar esa rasmiy javob varaqalaridan; ikkalasi ham o'zbekcha tarjimada."
P('1.1', m('Suyuqlanish haroratlari', 4, "Vodorod bog'lari soniga qarab: **N,N-dimetilformamid (−61 °C) < N-metilatsetamid (28 °C) < propionamid (79 °C)**.\n\nN,N-dimetilformamidda N–H bog'i yo'q, shuning uchun u vodorod bog'i hosil qilmaydi."),
 "Amidlarda N–H guruhi bor-yo'qligiga qarang.", "N–H qancha ko'p bo'lsa, vodorod bog'lari ham shuncha ko'p.", ("N,N-dimetilformamidda N–H bog'i bormi?", ["Yo'q", "Bitta", "Ikkita"]), 'organik kimyo', taklif=False)
P('1.2', t('Amid karbonilining yutilish chastotasi', 8, "(a) 1740 cm^−1^|(b) 1660 cm^−1^, chunki karbonil bog'i uzunroq|(c) 1800 cm^−1^|(d) 1550 cm^−1^", "(b) 1660 cm^−1^, chunki karbonil bog'i uzunroq"),
 "Amidda azotning elektron jufti karbonil bilan qo'shmalanadi.", "Qo'shmalanish C=O bog'ini uzaytiradi va chastotani pasaytiradi.", ("Amidda C=O chastotasi ketondagidan pastroqmi?", ["Ha, qo'shmalanish tufayli", "Yo'q", "Teng"]), 'spektroskopiya')
P('1.3', m('Tripeptidlar', 6, "Uchta glitsindan hosil bo'ladigan tripeptid — **Gly-Gly-Gly** (H~2~N–CH~2~CO–NH–CH~2~CO–NH–CH~2~–COOH); neytral yoki svitter-ion shaklida chizish mumkin (rasmiy yechim rasmida)."),
 "Peptid bog'i amin va karboksil guruhlar orasida hosil bo'ladi.", "Uchta glitsin faqat bitta tripeptid beradi.", None, 'biokimyo', taklif=False)
P('1.4', m('Optik izomerlar', 6, "α-Uglerod to'rtta turli o'rinbosarga ega bo'lgani uchun o'rinbosarli α-aminokislota optik izomerlar (L va D) beradi; glitsinda esa ikkita vodorod bor, shuning uchun u optik faol emas."),
 "Glitsinning α-uglerodida nechta vodorod bor?", "Ikkita bir xil o'rinbosar xirallikni yo'q qiladi.", ("Nega glitsin optik faol emas?", ["α-uglerodda ikkita H bor", "U kichik", "U qutbli"]), 'stereokimyo', taklif=False)
P('1.5', m('Optik faol tripeptidlar', 6, "Optik faol **bo'lmagan** tripeptid: H~2~N-GGG-OH.\n\nOptik faol tripeptidlar: H~2~N-GG^L^A-OH, H~2~N-GG^D^A-OH, H~2~N-G^L^AG-OH, H~2~N-^L^AG^D^A-OH, H~2~N-^L^A^L^A^D^A-OH va hokazo."),
 "Kamida bitta alanin qoldig'i bo'lsa, molekula xiral bo'ladi.", "Faqat glitsindan iborat peptid optik faol emas.", None, 'stereokimyo, biokimyo', taklif=False)
P('1.6', m('Fenollarning kislotaliligi', 8, "Kislotalilik tartibi: **4-nitrofenol > fenol > 4-metilfenol** — nitro guruh elektron tortib, fenolyat ionini barqarorlashtiradi, metil guruh esa aksincha."),
 "O'rinbosar fenolyat ionini barqarorlashtiradimi yoki beqarorlashtiradimi?", "Elektron tortuvchi guruh kislotalilikni oshiradi.", ("Nitro guruh kislotalilikni qanday o'zgartiradi?", ["Oshiradi", "Kamaytiradi", "O'zgartirmaydi"]), 'organik kimyo', taklif=False)
P('1.7', m('Qizg\'ish-pushti rang', 6, "Ishqoriy muhitda fenolftalein ikki marta deprotonlanib, **kengaygan konyugatsiya tizimiga ega xinoid (dianion) shakl** hosil qiladi — shu shakl qizg'ish-pushti rangda bo'ladi. Rang o'zgarish sohasi pH 8.3–10.0."),
 "Rang uchun uzun konyugatsiya zanjiri kerak.", "Laktonli halqa ochilib, xinoid tuzilish hosil bo'ladi.", ("Fenolftalein qaysi pH da pushti bo'ladi?", ["8.3–10.0", "4–6", "1–3"]), 'organik kimyo, spektroskopiya', taklif=False)
P('1.8', m('G birikma', 4, "**G** — **ftal angidridi** (fenol bilan kondensatsiyalanib fenolftalein beradi)."),
 "Fenolftalein ikki fenol va bitta ftal birligidan iborat.", "Sintez kislotali kataliz ostida boradi.", ("Fenolftalein sintezida fenol nima bilan kondensatsiyalanadi?", ["Ftal angidridi", "Benzoy kislota", "Atseton"]), 'organik sintez', taklif=False)
P('2.1', m('A birikma', 4, "**A** — C~10~H~10~O~5~ tarkibli birikma; tuzilishi rasmiy yechim rasmida (J. Org. Chem. 1982, 47, 140)."),
 "Molekulyar formuladan to'yinmaganlik darajasini hisoblang.", "Spektral ma'lumotlardan funksional guruhlarni aniqlang.", None, 'organik sintez', taklif=False)
P('2.2', m('To\'g\'ri/noto\'g\'ri', 8, "(a) A dan B hosil bo'lish reaksiyasida OsO~4~ oksidlovchi vazifasini bajaradi — **To'g'ri**.\n\n(Qolgan bandlar javoblari rasmiy varaqada.)"),
 "OsO~4~ alkenlarni *sin*-digidroksillaydi.", "Bu oksidlanish reaksiyasi.", ("OsO₄ alken bilan nima beradi?", ["sin-diol", "Epoksid", "Keton"]), 'organik mexanizm', taklif=False)
P('2.3', m('Mahsulotlar nisbati', 6, "Qayta kristallashdan oldingi aralashmada nisbat **12.1 : 87.9** (yoki 12.2 : 87.8)."),
 "Diastereoselektivlikni hisobga oling.", "Asosiy mahsulot ustunlik qiladi.", None, 'stereokimyo', taklif=False)
P('2.4', m('To\'g\'ri/noto\'g\'ri', 6, "(a) Reaksiyadan maqsad F birikmani oksidlash edi — **To'g'ri** (MCPBA — oksidlovchi, Bayer–Villiger yoki epoksidlash reaksiyasini beradi)."),
 "MCPBA — perkislota.", "U keton bilan Bayer–Villiger, alken bilan epoksidlanish beradi.", None, 'organik mexanizm', taklif=False)
P('2.5', m('H ning konfiguratsion formulasi', 6, "**H** ning tuzilishi rasmiy yechim rasmida (^1^H YaMR ma'lumotlari bilan tasdiqlangan; J. Org. Chem. 1990, 55, 3853)."),
 "Oldingi bosqich mahsulotining stereokimyosini saqlang.", "Yangi stereomarkazlarni belgilang.", None, 'stereokimyo', taklif=False)
P('2.6', m('R/S belgilari', 6, "C-1: **S**; C-2: **S**; C-3: **R**; C-4: **S**"),
 "Har bir stereomarkaz uchun CIP ustuvorligini aniqlang.", "I birikma — L-riboza.", ("I birikma qaysi qand?", ["L-riboza", "D-glyukoza", "D-riboza"]), 'stereokimyo', taklif=False)
P('2.7', m('Fisher proyeksiyasi', 8, "L-ribozaning Fisher proyeksiyasida P, Q, R, S, T, U o'rinlariga OH va H atomlari navbatma-navbat joylashadi (hammasiga faqat OH yoki faqat H qo'yilsa, ball berilmaydi)."),
 "Fisher proyeksiyasida gorizontal bog'lar o'quvchiga qaragan.", "L-qatorga tegishlilik eng quyi stereomarkaz bilan belgilanadi.", None, 'stereokimyo', taklif=False)
P('2.8', m('J pentasaxarid', 4, "Beshta D-glyukoza qoldig'idan iborat **J** pentasaxaridning tuzilishi rasmiy yechim rasmida."),
 "Glikozid bog'lanish turini aniqlang.", "Qaytaruvchi uchni belgilang.", None, 'biokimyo', taklif=False)
P('3.1', m('C va D', 8, "**C** va **D** birikmalarning tuzilishlari rasmiy yechim rasmida (fotokimyoviy sintez oraliq mahsulotlari)."),
 "Fotokimyoviy sikloqo'shilishni ko'rib chiqing.", "Yorug'lik qo'sh bog'ni qo'zg'atadi.", None, 'fotokimyo, organik sintez', taklif=False)
P('3.2', t('HCl qo\'shilganda kuchliroq fluoressensiya', 4, "(a) E|(b) F|(c) G|(d) ularning barchasi", "(d) ularning barchasi"),
 "Protonlanish amin guruhining elektron juftini bog'laydi.", "Shunda PET (fotoinduksiyalangan elektron ko'chish) so'nishi to'xtaydi.", ("Amin protonlanganda fluoressensiya qanday o'zgaradi?", ["Kuchayadi", "Kamayadi", "O'zgarmaydi"]), 'fotokimyo')
P('3.3', t('Eng kuchli fluoressensiya', 4, "(a) E|(b) F|(c) G", "(a) E"),
 "Molekulada so'ndiruvchi guruh bor-yo'qligiga qarang.", "Qattiqroq (rigid) va so'ndiruvchisiz tuzilish kuchliroq nur chiqaradi.", None, 'fotokimyo')
P('3.4', t('Bir ekvivalent reagent', 4, "(a) natriy atsetat|(b) natriy gidroksid|(c) xlorid kislota", "(a) natriy atsetat"),
 "Kuchsiz asos tanlanishi kerak.", "Kuchli asos boshqa guruhlarga ham ta'sir qiladi.", None, 'organik kimyo')
P('3.5', m('H birikma', 4, "**H** birikmaning tuzilishi rasmiy yechim rasmida."),
 "Fotokimyoviy qayta guruhlanish mahsulotini ko'rib chiqing.", "Molekulyar formulani saqlang.", None, 'fotokimyo', taklif=False)
P('3.6', t('Ikki H atomining nisbiy stereokimyosi', 4, "*cis*|*trans*", "*trans*"),
 "Sikloqo'shilish stereoselektiv boradi.", "Sterik to'siq *trans*-mahsulotni afzal qiladi.", None, 'stereokimyo')
P('3.7', t("Uzunroq to'lqin uzunligini yutadigan birikma", 4, "(a) J|(b) K|(c) L", "(b) K"),
 "Konyugatsiya qanchalik uzun bo'lsa, yutilish shuncha uzun to'lqinda bo'ladi.", "HOMO–LUMO oralig'ini solishtiring.", None, 'spektroskopiya')
P('3.8', m('CF~3~CO~2~H bilan reaksiya', 8, "**K** birikma bir ekvivalent trifloratsetat kislota bilan protonlanib, rangi va fluoressensiyasi o'zgaradi; mahsulot tuzilishi rasmiy yechim rasmida."),
 "Kislota eng asosli markazni protonlaydi.", "Protonlanish konyugatsiyani o'zgartiradi.", None, 'fotokimyo', taklif=False)
P('4A.1', m("Au(CN)~2~^−^ tuzilishi", 4, "**Chiziqli**: [N≡C–Au–C≡N]^−^ (Au(I) — d^10^ ion)."),
 "Au(I) — d^10^ ion.", "d^10^ ionlar ikki koordinatali chiziqli komplekslar beradi.", ("Au(I) kompleksining geometriyasi?", ["Chiziqli", "Tetraedrik", "Kvadrat tekis"]), 'kompleks birikmalar')
P('4A.2', s('KCN massasi', 6, 13.024, 'g', 1),
 "Reaksiya tenglamasidan Au : CN^−^ nisbatini oling.", "4Au + 8CN^−^ + O~2~ + 2H~2~O → 4[Au(CN)~2~]^−^ + 4OH^−^.", None, 'stexiometriya')
P('4A.3', m('Yarim reaksiyalar', 6, "Oksidlanish: Au + 4Cl^−^ → AuCl~4~^−^ + 3e^−^\n\nQaytarilish: NO~3~^−^ + 2H^+^ + e^−^ → NO~2~ + H~2~O\n\nUmumiy: Au + 3NO~3~^−^ + 6H^+^ + 4Cl^−^ ⇌ AuCl~4~^−^ + 3NO~2~ + 3H~2~O"),
 "Zar suvida oltin nitrat kislota bilan oksidlanadi.", "Xlorid ioni kompleks hosil qilib, muvozanatni suradi.", ("Nega oltin faqat zar suvida eriydi?", ["Cl⁻ barqaror kompleks beradi", "HCl kuchli kislota", "NO₃⁻ zaif oksidlovchi"]), 'elektrokimyo', taklif=False)
P('4A.4', m('Oksidlovchi va qaytaruvchi', 4, "Oksidlovchi: **HNO~3~** (nitrat kislota); qaytaruvchi: **Au**."),
 "Elektron beradigan modda qaytaruvchi.", "Oltin oksidlanadi.", None, 'elektrokimyo', taklif=False)
P('4A.5', s("AuCl~4~^−^ ning hosil bo'lish konstantasi", 6, 2.6e25, '', 10),
 "$\\Delta G^\\circ = -RT\\ln K = -nFE^\\circ$.", "$0.50 = \\dfrac{0.059}{3}\\log K$.", None, 'elektrokimyo, muvozanat', taklif=False)
P('4A.6', t("HCl ning vazifasi", 4, '(a)|(b)|(c)|(d)', '(c)'),
 "HCl xlorid ioni manbai.", "Xlorid kompleks hosil qilib, oltinning oksidlanishini osonlashtiradi.", None, 'kompleks birikmalar')
P('4B.1', t("Tayyorlash uslubi", 4, "(a) yuqoridan pastga (top-down)|(b) pastdan yuqoriga (bottom-up)", "(b) pastdan yuqoriga (bottom-up)"),
 "Nanozarracha ionlardan o'sib chiqadimi yoki katta bo'lakdan maydalanadimi?", "Kimyoviy qaytarilish — pastdan yuqoriga usul.", None, 'nanokimyo')
P('4B.2', t("Fazalararo ko'chiruvchi vazifasi", 4, '(a)|(b)|(c)|(d)', '(b)'),
 "To'rtlamchi ammoniy tuzi ionni organik fazaga o'tkazadi.", "U ikki faza orasida \"tashuvchi\" bo'ladi.", None, 'nanokimyo')
P('4B.3', t("NaBH~4~ ning vazifasi", 4, '(a) qaytaruvchi|(b) oksidlovchi|(c) stabilizator', '(a) qaytaruvchi'),
 "Au(III) ni Au(0) ga aylantirish kerak.", "NaBH~4~ — kuchli qaytaruvchi.", ("NaBH₄ nima vazifasini bajaradi?", ["Qaytaruvchi", "Oksidlovchi", "Kataliizator"]), 'nanokimyo')
P('4B.4', s('Nanozarrachadagi Au atomlari soni', 6, 1000, 'atom', 20),
 "Hajmlar nisbatidan foydalaning.", "$\\left(\\dfrac{r_{AuNP}}{r_{Au}}\\right)^3 = \\left(\\dfrac{15\\ \\text{Å}}{1.44\\ \\text{Å}}\\right)^3$.", None, 'nanokimyo')
P('4B.5', m('Sirtdagi atomlar ulushi', 6, "Nanozarracha sirtida joylashgan Au atomlarining taxminiy soni va ulushi sirt yuzasi va atom kesimi nisbatidan hisoblanadi (rasmiy yechimda to'liq hisob keltirilgan) — 3 nm li zarrachada atomlarning sezilarli qismi sirtda bo'ladi."),
 "Sirt atomlari soni $r^2$ ga, umumiy son $r^3$ ga proporsional.", "Shuning uchun kichik zarrachada sirt ulushi katta.", ("Zarracha kichraysa, sirtdagi atomlar ulushi qanday o'zgaradi?", ["Ortadi", "Kamayadi", "O'zgarmaydi"]), 'nanokimyo', taklif=False)
P('5.1', m('Lyuis tuzilishlari', 2, "Har bir molekula uchun oktet qoidasiga mos Lyuis tuzilishlari rasmiy yechim rasmida (bir nechta to'g'ri variant bor; noto'g'rilari ham ko'rsatilgan)."),
 "Valent elektronlarni sanang.", "Oktetni to'ldiring va formal zaryadlarni minimal qiling.", None, 'kimyoviy bog\'lanish', taklif=False)
P('5.2', m('CO ning tuzilishi', 4, "Lyuis tuzilishi: :C≡O: (uchlamchi bog')\n\n**Formal zaryad:** C^−1^, O^+1^\n\n**Oksidlanish darajasi:** C^2+^, O^2−^"),
 "Formal zaryad bog' elektronlarini teng bo'lishdan kelib chiqadi.", "Oksidlanish darajasi esa elektronni elektromanfiyroq atomga beradi.", ("Formal zaryad va oksidlanish darajasi bir xilmi?", ["Yo'q, turlicha hisoblanadi", "Ha", "Faqat CO uchun"]), 'kimyoviy bog\'lanish', taklif=False)
P('5.3', m('Formal zaryadsiz tuzilish', 4, "Barcha atomlarida formal zaryad nolga teng bo'lgan tuzilish rasmiy yechim rasmida; muqobil tuzilishda formal zaryad paydo bo'ladi va u noto'g'ri hisoblanadi."),
 "Markaziy atomning valent qavatini kengaytirish mumkinmi?", "3-davr elementlari oktetdan ortiq elektron qabul qila oladi.", None, 'kimyoviy bog\'lanish', taklif=False)
P('5.4', m('VSEPR geometriyalari', 6, "S: **(b) tekis uchburchak**\n\nC: **(b) tekis uchburchak**\n\nN: **(a) trigonal piramidal**"),
 "Elektron domenlar sonini hisoblang.", "Taqsimlanmagan juft geometriyani buzadi.", ("Uchta bog' va bitta taqsimlanmagan juft qanday geometriya beradi?", ["Trigonal piramidal", "Tekis uchburchak", "T-simon"]), 'kimyoviy bog\'lanish', taklif=False)
P('5.5', m('Mos Lyuis tuzilishi', 5, "Aniqlangan geometriyaga mos keladigan Lyuis tuzilishi rasmiy yechim rasmida."),
 "Geometriya elektron domenlar sonini belgilaydi.", "Tuzilishni shunga moslang.", None, 'kimyoviy bog\'lanish', taklif=False)
P('6.1', [s('(a) nisbat', 2, 4.48e-4, '', 3), s('(b) nisbat', 2, 4.69e-4, '', 3)],
 "Berilgan pH da har bir zarrachaning ulushini hisoblang.", "Nisbat (a) : 1.00 : (b) ko'rinishida yoziladi.", None, 'kislota-asos muvozanati', taklif=False)
P('6.2', s('$[\\mathrm{CO_{2(aq)}}]$', 4, 1.24e-5, 'mol L^-1', 3),
 "Genri qonunini qo'llang.", "Atmosferadagi CO~2~ parsial bosimidan foydalaning.", None, 'muvozanat')
P('6.3', s("CO~2~ ning eruvchanligi", 6, 1.33e-5, 'mol L^-1', 3),
 "Erigan CO~2~ va undan hosil bo'lgan HCO~3~^−^ ni qo'shing.", "1.11×10^−5^ + 2.225×10^−6^ (manbada 1.34×10^−5^ deb yaxlitlangan).", None, 'muvozanat', taklif=False)
P('6.4', m("NaOH dagi eruvchanlik", 6, "1.00×10^−3^ mol/L NaOH eritmasida CO~2~ ishqor bilan reaksiyaga kirishib HCO~3~^−^/CO~3~^2−^ ga aylangani uchun eruvchanlik **ancha yuqori** bo'ladi (hisob rasmiy yechimda)."),
 "Ishqor kislotali gazni bog'laydi.", "Le-Shatelye prinsipi bo'yicha eruvchanlik ortadi.", ("Ishqor qo'shilsa CO₂ eruvchanligi qanday o'zgaradi?", ["Ortadi", "Kamayadi", "O'zgarmaydi"]), 'muvozanat', taklif=False)
P('6.5', s('$K_{eq}$', 4, 4.28e-5, '', 3),
 "Reaksiyani bosqichlarga ajrating va konstantalarni ko'paytiring.", "Natija 4.28×10^−5^ (keyingi bandlarda 5.00×10^−5^ deb olish mumkin).", None, 'muvozanat')
P('6.6', s('$[\\mathrm{Ca^{2+}}]$', 6, 19.70, 'mg L^-1', 2),
 "CaCO~3~ ning eruvchanligi CO~2~ bilan muvozanatda ortadi.", "$K_{sp}$ va karbonat muvozanatlarini birgalikda yeching.", None, 'muvozanat', taklif=False)
P('6.7', m('Ishqoriylik', 6, "Ishqoriylik = [HCO~3~^−^] + 2[CO~3~^2−^] + [OH^−^] − [H^+^]; hisoblangan [Ca^2+^] qiymatiga qarab 2.00×10^−3^ mol/L atrofida chiqadi (rasmiy yechimda bir necha variant qabul qilinadi)."),
 "Elektroneytrallik shartidan foydalaning.", "Ishqoriylik kalsiy konsentratsiyasi orqali ifodalanadi.", None, 'kislota-asos muvozanati', taklif=False)
P('6.8', m('Yer osti ko\'lidagi CO~2~', 4, "CaCO~3~ bilan to'yingan yer osti ko'lida suvdagi CO~2~ miqdori yuqoriroq bo'ladi (hisob rasmiy yechimda keltirilgan)."),
 "Yopiq sistemada CO~2~ to'planadi.", "Karbonat muvozanatini qayta hisoblang.", None, 'muvozanat', taklif=False)
P('7.1', m('Tezlik tenglamalari', 6, "$$-\\dfrac{d[\\mathrm{O_3}]}{dt} = k_1[\\mathrm{O_3}] - k_{-1}[\\mathrm{O}][\\mathrm{O_2}] + k_2[\\mathrm{O_3}][\\mathrm{O}]$$\n\n$$\\dfrac{d[\\mathrm{O}]}{dt} = k_1[\\mathrm{O_3}] - k_{-1}[\\mathrm{O}][\\mathrm{O_2}] - k_2[\\mathrm{O_3}][\\mathrm{O}]$$"),
 "Har bir bosqichning hissasini alohida yozing.", "2-bosqich qaytmas deb olinadi.", None, 'kinetika', taklif=False)
P('7.2', m('Tezlik qonuni', 6, "Statsionar holat yaqinlashuvidan:\n\n$$-\\dfrac{d[\\mathrm{O_3}]}{dt} = \\dfrac{2k_1k_2[\\mathrm{O_3}]^2}{k_{-1}[\\mathrm{O_2}] + k_2[\\mathrm{O_3}]}$$\n\n*[Izoh: manbaning 7-2 bandida 2 koeffitsienti tushib qolgan; 7-3 da u to'g'ri yozilgan.]*"),
 "Kislorod atomi uchun statsionarlik shartini yozing.", "Har bir O~3~ parchalanishida ikkita O~3~ sarflanadi.", None, 'kinetika', taklif=False)
P('7.3', m('Statsionar holat sharti', 6, "$$-\\dfrac{d[\\mathrm{O}]}{dt} = 0$$\n\nya'ni kislorod atomining konsentratsiyasi vaqt bo'yicha o'zgarmaydi."),
 "Juda faol oraliq zarracha tez hosil bo'lib, tez sarflanadi.", "Uning konsentratsiyasi doimiy va juda kichik bo'ladi.", ("Statsionar holat yaqinlashuvi nimani anglatadi?", ["d[oraliq]/dt = 0", "Muvozanat", "Tezlik nolga teng"]), 'kinetika', taklif=False)
P('7.4', m('Katalitik sikl', 4, "Cl(g) + O~3~(g) → ClO(g) + O~2~(g)\n\n**ClO(g) + O~3~(g) → Cl(g) + 2O~2~(g)**\n\nUmumiy: 2O~3~ → 3O~2~ (Cl atomi sarflanmaydi)."),
 "Katalizator siklning oxirida qayta tiklanadi.", "Ikkinchi bosqichda Cl qaytib keladi.", ("Nega bitta Cl atomi minglab O₃ ni buzadi?", ["U katalizator — qayta tiklanadi", "U og'ir", "U barqaror"]), 'kinetika, kataliz', taklif=False)
P('7.5', m('Katalizlangan parchalanish', 6, "Cl bilan katalizlanadigan parchalanishning tezlik qonuni statsionar holat yaqinlashuvi orqali keltirib chiqariladi (rasmiy yechimda to'liq).\n\n*[Izoh: asl jadvalda ustunlar 8-7 va 8-8 deb belgilangan, yechimlarda esa 8-6 va 8-7 deb raqamlangan.]*"),
 "ClO uchun statsionarlik shartini yozing.", "Umumiy tezlik Cl ning umumiy konsentratsiyasiga proporsional.", None, 'kinetika', taklif=False)
P('8.1', s('Nativ va denaturatsiyalangan holatlar nisbati', 2, 1, '', 1),
 "T~½~ da ikkala holat teng miqdorda bo'ladi.", "Demak $K = 1$.", None, 'biokimyo, termodinamika')
P('8.2', s('ΔG°', 4, 0, 'kJ mol^-1', 1),
 "$K = 1$ bo'lganda $\\Delta G^\\circ = -RT\\ln K$.", "$\\ln 1 = 0$.", None, 'termodinamika')
P('8.3', m('Ulush ifodasi', 4, "$$f_U^{eq} = \\dfrac{C_U^{eq}/C_N^{eq}}{1 + C_U^{eq}/C_N^{eq}} = \\dfrac{K}{1+K}$$"),
 "Denaturatsiyalangan holatning umumiy miqdordagi ulushini yozing.", "Surat va maxrajni $C_N$ ga bo'ling.", None, 'biokimyo', taklif=False)
P('8.4', t('ΔG° ning ishorasi', 4, "(a) ikkala holda ham musbat|(b) ikkala holda ham manfiy|(c) T~½~ dan past haroratda musbat, yuqorida manfiy|(d) aksincha", "(c) T~½~ dan past haroratda musbat, yuqorida manfiy"),
 "Past haroratda oqsil nativ holatda barqaror.", "Yuqori haroratda denaturatsiya qulay bo'lib qoladi.", None, 'termodinamika, biokimyo')
P('8.5', t('Nativ holat ulushi', 4, "(a) ikkalasida ham ortadi|(b) ikkalasida ham kamayadi|(c) yuqorida ortadi|(d) T~½~ dan yuqorida kamayadi, pastda ortadi", "(d) T~½~ dan yuqorida kamayadi, pastda ortadi"),
 "Harorat ortganda muvozanat denaturatsiya tomonga suriladi.", "Pasayganda esa nativ holat ustun keladi.", None, 'termodinamika, biokimyo')
P('8.6', m('K ning ifodasi', 4, "$$K = \\dfrac{k_f}{k_b}$$"),
 "Muvozanatda to'g'ri va teskari tezliklar teng.", "$k_f C_N = k_b C_U$.", ("Muvozanat konstantasi tezlik konstantalari bilan qanday bog'liq?", ["K = k(f)/k(b)", "K = k(f)·k(b)", "K = k(b)/k(f)"]), 'kinetika, termodinamika', taklif=False)
P('8.7', m('Tezlik qonuni', 8, "$$\\dfrac{dC_U}{dt} = -(k_f + k_b)\\left[C_U - (C_U)_{eq}\\right]$$\n\nDemak muvozanatga yaqinlashish birinchi tartibli bo'lib, uning kuzatiladigan konstantasi $k_f + k_b$ ga teng."),
 "Qaytar birinchi tartibli reaksiyani ko'rib chiqing.", "Muvozanat qiymatidan chetlanish eksponensial kamayadi.", ("Qaytar birinchi tartibli reaksiyada kuzatiladigan konstanta nimaga teng?", ["k(f) + k(b)", "k(f)", "k(f) − k(b)"]), 'kinetika', taklif=False)
