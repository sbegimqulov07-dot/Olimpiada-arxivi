MANBA = "Yechimlar — rasmiy baholash sxemasining (47-IChO, Boku) o'zbekcha tarjimasi."
P('1.1.1', [s('Ammiak: Q', 1, 21.3, 'kJ', 3), s('Ammiak: W', 1, 2.67, 'kJ', 3), s('CHClF~2~: Q', 1, 20.0, 'kJ', 3), s('CHClF~2~: W', 1, 4.88, 'kJ', 3)],
 "Bug'lanishda olingan issiqlik Q = νΔH~vap~.", "Adiabatik siqishdagi ish $W = \\nu C_V(T_2-T_1)$.", ("Bug'lanish bosqichida qaysi kattalik kerak?", ["ΔH(vap)", "C(p)", "ΔS"]), 'termodinamika', taklif=False)
P('1.1.2', t("O'zgarmas kattalik", 2, 'G|V|S|H|p', 'S'),
 "Jarayon qaytar va adiabatik.", "Qaytar adiabatik jarayon — izoentropik.", ("Qaytar adiabatik jarayonda nima o'zgarmaydi?", ["Entropiya", "Hajm", "Bosim"]), 'termodinamika')
P('1.1.3', [s('Ammiak COP', 1, 7.98, '', 3), s('CHClF~2~ COP', 1, 4.10, '', 3)],
 "COP = Q/W.", "1.1 dagi qiymatlarni qo'ying.", None, 'termodinamika')
P('1.2.1', t('Sabab', 1, "sovutish sikllarining energetik samaradorligini oshirish uchun|ammiakning zichligi havo zichligidan kichik bo'lgani uchun|foydalanuvchi xavfsizligi nuqtai nazaridan", "foydalanuvchi xavfsizligi nuqtai nazaridan"),
 "Ammiakning COP i aslida yuqoriroq.", "Ammiak zaharli va yoqilg'i bo'la oladigan gaz.", ("Ammiakning asosiy kamchiligi?", ["Zaharliligi", "Past COP", "Qimmatligi"]), 'elementlar kimyosi')
P('1.2.2', t('Sabab', 1, "C–F bog'i oson uziladi|C–F bog'i nurlanish ta'sirida uziladi|ozon C–Cl bog'iga birikadi|C–Cl bog'i nurlanish ta'sirida oson uziladi, erkin radikallar hosil bo'ladi",
 "C–Cl bog'i nurlanish ta'sirida oson uziladi, erkin radikallar hosil bo'ladi"),
 "Ozon qatlamini buzadigan zarracha — xlor radikali.", "C–Cl bog'i C–F dan ancha kuchsiz.", ("Qaysi bog' kuchsizroq?", ["C–Cl", "C–F", "C–H"]), 'fotokimyo, mexanizm')
P('1.2.3', t('Sabab', 1, "u reaksiyaga ko'proq kirishadi va oson parchalanadi|u ozon bilan oson reaksiyaga kirishadi|u suvda yaxshiroq eriydi", "u reaksiyaga ko'proq kirishadi va oson parchalanadi"),
 "Parnik effektiga hissa moddaning atmosferadagi yashash vaqtiga bog'liq.", "Tez parchalanadigan modda uzoq saqlanmaydi.", ("Parnik gazining ta'siri nimaga bog'liq?", ["Atmosferada yashash vaqtiga", "Zichligiga", "Rangiga"]), 'fotokimyo')
P('1.3', [s('CF~3~CH~2~F uchun COP', 1, 2.80, '', 3), s('CF~3~CF=CH~2~ uchun COP', 1, 1.59, '', 3), t("Samaradorlik yaxshilandimi?", 0.5, "Ha|Yo'q", "Yo'q")],
 "COP = ΔH~vap~/(C~V~(gaz)(T~2~ − T~1~)).", "Natijalarni xlordiftormetanning COP i (4.10) bilan solishtiring.", ("Yangi avlod agentlarining COP i qanday?", ["Pastroq", "Yuqoriroq", "Teng"]), 'termodinamika', taklif=False)
P('1.4.1', m('T~0~, ΔV va Q', 5, "0-nuqtada bug' mol ulushi x = 0.13 bo'lgan muvozanatli aralashma; p~1~ = 3.0 bar ga mos T~0~ ni jadvaldan olinadi. Bug'lanish va qizish bosqichlarini qo'shib: $Q = \\nu[(1-x)\\Delta H_{vap} + (C_V(\\mathrm{gaz})+R)(T_1-T_0)] = 19.8$ kJ."),
 "Aralashmaning faqat suyuq qismi bug'lanadi.", "Keyin butun gaz T~1~ gacha izobarik qiziydi.", ("Izobarik qizishda qaysi issiqlik sig'imi kerak?", ["C(p) = C(V) + R", "C(V)", "C(V) − R"]), 'termodinamika', taklif=False)
P('1.4.2', [s('W', 1, 3.15, 'kJ', 3), s('COP', 1, 6.3, '', 3)],
 "Adiabatik siqishda $W = \\nu C_V(\\mathrm{gaz})(T_2-T_1)$.", "COP = Q/W, Q = 19.8 kJ.", None, 'termodinamika')
P('1.4.3', s('$T_3$', 3, 298, 'K', 2), "3-nuqtada sovutish agenti boshlang'ich holatga qaytishi kerak.", "Adiabatik kengayish 3 → 0 nol ish bilan boradi, demak ichki energiya o'zgarmaydi.", ("3 → 0 kengayishida nima saqlanadi?", ["Ichki energiya (W = 0)", "Bosim", "Entropiya"]), 'termodinamika', taklif=False)
P('1.4.4', t('COP', 1, 'Ortadi|O\'zgarmaydi|Kamayadi', 'Kamayadi'),
 "T~3~ ortsa, 0-nuqtadagi aralashmada bug' ulushi x ortadi.", "Demak bug'lanadigan suyuqlik kamroq qoladi va Q kamayadi.", ("x ortsa Q qanday o'zgaradi?", ["Kamayadi", "Ortadi", "O'zgarmaydi"]), 'termodinamika')
P('2.1.1', m('$I_\\infty$', 4, "$I_\\infty = \\dfrac{1}{\\beta}$ — oraliq mahsulot R ning hammasi (3c) reaksiyaga kirishganda erishiladigan chegaraviy qiymat."),
 "[Ac]~0~ cheksiz katta bo'lganda R ning hammasi qaysi yo'ldan ketadi?", "I — ingibitorning bitta molekulasiga to'g'ri keladigan P~1~ molekulalari soni.", ("β nima?", ["Ingibitorning stexiometrik koeffitsienti", "Tezlik konstantasi", "Konsentratsiya"]), 'kinetika', taklif=False)
P('2.1.2', m('I uchun ifoda', 6, "Kvazistatsionar yaqinlashuvda R uchun hosil bo'lish va sarflanish tezliklarini tenglashtirib, I ni tezlik konstantalari va [Ac]~0~, [In]~0~ orqali ifodalash mumkin; [Ac]~0~ → ∞ da u 1/β ga intiladi."),
 "Oraliq mahsulot konsentratsiyasini statsionar deb oling.", "I — ikki raqobatlashuvchi yo'l tezliklari nisbatidan kelib chiqadi.", None, 'kinetika', taklif=False)
P('2.1.3', m('Chegaraviy qiymat', 3, "(4) sxemada ingibitor katalizator sifatida ham ishtirok etadi, shuning uchun I chegaraviy qiymati cheksizga intiladi (bitta ingibitor molekulasi ko'p marta ishlaydi)."),
 "(4) sxemada In qanday rol o'ynaydi?", "Katalitik rolda ingibitor sarflanmaydi.", ("Katalizator sarflanadimi?", ["Yo'q", "Ha", "Qisman"]), 'kinetika, kataliz', taklif=False)
P('2.2.1', [s('K', 1, 1.8e-6, '', 10), s('$r_5/r_{-5}$', 2, 1.8e-6, '', 10)],
 "$K = e^{-\\Delta G^\\circ/RT}$.", "Barcha bosimlar standart bo'lsa, tezliklar nisbati K ga teng.", ("Standart sharoitda r₅/r₋₅ nimaga teng?", ["K", "1", "ΔG"]), 'kinetika, termodinamika')
P('2.2.2', m('ΔG va nisbat', 4, "Statsionarlik shartidan $\\dfrac{[\\mathrm{H}]}{[\\mathrm{Br}]} = \\dfrac{k_5/k_{-5}}{1+k_6/k_{-5}} = \\dfrac{1.8\\cdot10^{-6}}{11} = 1.6\\cdot10^{-7}$; bundan $\\dfrac{r_5}{r_{-5}} = 11$ va $\\Delta G_{(5)} = -RT\\ln\\dfrac{r_5}{r_{-5}} < 0$ — reaksiya (6) bilan qo'shilgani uchun u endi qulay."),
 "H radikali uchun statsionarlik shartini yozing.", "k~6~ = 10k~−5~ ekanini hisobga oling.", ("Nega ΔG manfiy bo'lib qoladi?", ["(6) reaksiya H ni tez sarflaydi", "Harorat o'zgaradi", "K ortadi"]), 'kinetika, termodinamika', taklif=False)
P('2.3', s('$r_{7(max)}$', 2, 6.3e-7, 'M min^-1', 5), "Qo'shilgan reaksiyalarda umumiy Gibbs energiyasi manfiy bo'lishi kerak.", "$r_7 \\le \\dfrac{|\\Delta G_{(8)}|}{|\\Delta G_{(7)}|}r_8$.", ("Ikkinchi qonun nimani cheklaydi?", ["Qo'shilgan reaksiya tezligini", "Haroratni", "Konsentratsiyani"]), 'termodinamika, kinetika')
P('3.1.1', m('β qiymatlari', 3, "Hamkorlik (kooperativlik): β > 1; raqobat: 0 < β < 1; mustaqillik: β = 1."),
 "β bitta markazning band bo'lishi ikkinchisiga qanday ta'sir qilishini ko'rsatadi.", "Birinchi mehmon ikkinchisini osonlashtirsa — kooperativlik.", ("β > 1 nimani bildiradi?", ["Kooperativlik", "Raqobat", "Mustaqillik"]), 'muvozanat', taklif=False)
P('3.1.2', m('K', 2, "$K = \\beta K_a$"),
 "Termodinamik sikl bo'yicha konstantalarni ko'paytiring.", "$\\dfrac{[\\mathrm{HG_2}]}{[\\mathrm{HG_b}][\\mathrm{G}]} = \\beta K_b\\cdot\\dfrac{K_a}{K_b}$.", None, 'muvozanat', taklif=False)
P('3.2.1', [s('$K_a$', 1, 2, '', 5), s('β', 2, 3, '', 5)],
 "Muvozanat konsentratsiyalaridan konstantalarni toping.", "Moddiy balans tenglamalarini yozing.", None, 'muvozanat', taklif=False)
P('3.2.2', m('Tartib', 3, "Standart molyar Gibbs energiyalari kamayish tartibida: H > HG~a~ > HG~b~ > HG~2~."),
 "Har bir bog'lanish bosqichi Gibbs energiyasini pasaytiradi.", "HG~a~ barqarorroq, chunki K~a~ > K~b~.", None, 'termodinamika, muvozanat', taklif=False)
P('3.2.3', s('$n_0(G)$', 6, 1.375, 'mol', 2), "Teng miqdordagi H va HG~2~ shartidan muvozanat konsentratsiyalarini toping.", "G bo'yicha moddiy balans: $[\\mathrm{G}]_0 = [\\mathrm{G}] + [\\mathrm{HG_a}] + [\\mathrm{HG_b}] + 2[\\mathrm{HG_2}]$.", None, 'muvozanat', taklif=False)
P('3.2.4', m('Tarkib', 6, "a) β = 0: HG~2~ hosil bo'lmaydi — eritmada H, G, HG~a~ va HG~b~ muvozanatda bo'ladi.\n\nb) β → ∞: HG~2~ hosil bo'lishi amalda qaytmas — [HG~2~] = 1 M, qolgan barcha zarrachalar nolga teng."),
 "β — ikkinchi bog'lanishning kuchayish koeffitsienti.", "β → ∞ da ikkinchi mehmon darhol birikadi.", ("β → ∞ da nima qoladi?", ["Faqat HG₂", "Faqat H va G", "HGa va HGb"]), 'muvozanat', taklif=False)
P('4.1', [t('X~1~', 4, 'P~4~S~3~|P~2~S~5~|P~4~S~10~|PS~3~', 'P~4~S~3~'), t('X~2~', 1, 'BaSO~4~|BaCO~3~|Ba(NO~3~)~2~', 'BaSO~4~'), t('X~3~', 1, 'AgCl|AgBr|Ag~2~S', 'AgCl'), t('X~4~', 2, 'Ag~3~PO~4~|Ag~2~SO~4~|AgNO~3~', 'Ag~3~PO~4~')],
 "Sariq cho'kmalar: BaSO~4~ oq, Ag~3~PO~4~ sariq.", "Cho'kmalar massalaridan P : S nisbatini toping.", ("Sariq kukun X₄ nima?", ["Ag₃PO₄", "AgCl", "BaSO₄"]), 'analitik kimyo, elementlar kimyosi', taklif=False)
P('4.2', [t('Gaz', 1, 'NO~2~|NO|SO~2~|H~2~S', 'NO~2~'), m('Tenglamalar', 7, "P~4~S~3~ + 38HNO~3~ = 4H~3~PO~4~ + 3H~2~SO~4~ + 38NO~2~ + 10H~2~O\n\nH~2~SO~4~ + BaCl~2~ = BaSO~4~↓ + 2HCl\n\nAg~2~SO~4~ + 2HCl = 2AgCl↓ + H~2~SO~4~\n\n2H~3~PO~4~ + 6NaOH + 3Ag~2~SO~4~ = 2Ag~3~PO~4~↓ + 3Na~2~SO~4~ + 6H~2~O")],
 "Gazning havoga nisbatan zichligi 1.586.", "M = 1.586 × 29 = 46 g/mol.", ("46 g/mol qaysi gaz?", ["NO₂", "NO", "CO₂"]), 'elementlar kimyosi, stexiometriya', taklif=False)
P('4.3', m('Tuzilish', 3, "P~4~S~3~ — tetraedrsimon skelet: uchta fosfor atomi oltingugurt ko'priklari bilan bog'langan uchburchak hosil qiladi, to'rtinchi (apikal) fosfor esa shu uchtasi bilan bevosita P–P bog'lar orqali bog'langan. Barcha oltingugurt atomlari ekvivalent."),
 "Faqat bitta element atomlari ekvivalent bo'lishi kerak.", "Uchta S atomi bir xil holatda, fosforlar esa ikki xil.", ("Qaysi atomlar ekvivalent?", ["Uchala oltingugurt", "Barcha fosfor", "Hech biri"]), 'elementlar kimyosi, stereokimyo', taklif=False)
P('4.4', m('Reaksiyalar', 5, "a) P~4~S~3~ + ortiqcha O~2~ → P~4~O~10~ + 3SO~2~\n\nb) P~4~S~3~ + konsentrlangan H~2~SO~4~ → H~3~PO~4~ + SO~2~ (oltingugurt S gacha oksidlanishi ham qabul qilinadi)\n\nc) 3P~4~S~3~ + 16KClO~3~ = 16KCl + 6P~2~O~5~ + 9SO~2~"),
 "P~4~S~3~ — kuchli qaytaruvchi (gugurt boshida ishlatiladi).", "Oksidlovchilar bilan fosfor +5 ga, oltingugurt +4 ga o'tadi.", None, 'elementlar kimyosi', taklif=False)
P('5.1.1', m('Tenglama', 2, "Fehling reaktividagi mis(II) qaytaruvchi shakar bilan: RCHO + 2Cu^2+^ + 5OH^−^ → RCOO^−^ + Cu~2~O↓ + 3H~2~O"),
 "Qaytaruvchi shakar aldegid guruhiga ega.", "Qizil Cu~2~O cho'kmasi hosil bo'ladi.", ("Fehling sinamasida qanday cho'kma tushadi?", ["Qizil Cu₂O", "Oq CuO", "Ko'k Cu(OH)₂"]), 'analitik kimyo, biokimyo', taklif=False)
P('5.1.2', m('Tenglamalar', 3, "Cu~2~O + ... yod bilan: 2Cu^2+^ + 4I^−^ → 2CuI↓ + I~2~\n\nOrtiqcha yod tiosulfat bilan: 2Na~2~S~2~O~3~ + I~2~ = 2NaI + Na~2~S~4~O~6~"),
 "Qolgan mis(II) yodid bilan yod ajratadi.", "Yod tiosulfat bilan titrlanadi.", None, 'analitik kimyo', taklif=False)
P('5.1.3', s('Shakarlarning massa konsentratsiyasi', 8, 12.6, 'g L^-1', 3),
 "Sarflangan mis(II) miqdorini farqdan toping.", "1 mol shakar 2 mol Cu^2+^ ni qaytaradi.", ("Ortiqcha yod nima bilan titrlanadi?", ["Tiosulfat", "Permanganat", "EDTA"]), 'analitik kimyo, stexiometriya', taklif=False)
P('5.1.4', m('Tenglamalar', 3, "IO~3~^−^ + 5I^−^ + 6H^+^ = 3I~2~ + 3H~2~O; glyukoza yod bilan ishqoriy muhitda glyukonat ionigacha oksidlanadi; ortiqcha yod tiosulfat bilan titrlanadi."),
 "Yodat yodid bilan yod beradi.", "Bu sharoitda faqat glyukoza oksidlanadi.", None, 'analitik kimyo', taklif=False)
P('5.1.5', [s('Glyukoza', 1, 5.82, 'g L^-1', 3), s('Fruktoza', 1, 6.78, 'g L^-1', 3)],
 "Ikkinchi titrlash faqat glyukozani o'lchaydi.", "Fruktoza = umumiy shakarlar − glyukoza.", None, 'analitik kimyo')
P('5.1.6', s('Non birligi', 1, 0.2, 'NB', 30), "200 mL sharbatdagi uglevodlar massasini hisoblang.", "1 NB = 12 g hazm bo'ladigan uglevod.", None, 'stexiometriya', taklif=False)
P('5.2.1', m('Yadro reaksiyalari', 2, "a) ^18^O + p → ^18^F + n\n\nb) ^20^Ne + d → ^18^F + α\n\nc) ^19^F + d → ^20^F + p\n\nd) ^16^O + α → ^18^F + p + n"),
 "Massa va zaryad saqlanadi.", "Siklotronda proton yoki deyteron tezlatiladi.", None, 'yadro kimyosi', taklif=False)
P('5.2.2', m('Yemirilish turlari', 2, "Neytronlarga boy yadrolar β^−^-yemirilishga, protonlarga boylari esa β^+^-yemirilish (yoki elektron qamrab olish) ga uchraydi. ^18^F — protonlarga boy, demak β^+^."),
 "n/p nisbatiga qarang.", "Barqarorlik chizig'idan qaysi tomonda ekanini aniqlang.", ("¹⁸F qanday yemiriladi?", ["β⁺ (pozitron)", "β⁻", "α"]), 'yadro kimyosi', taklif=False)
P('5.2.3', s('ω(H~2~^18^O)', 4, 99.97, '%', 1), "Besh daqiqadan keyingi aktivliklar tengligidan yadrolar sonini toping.", "Aktivlik $A = \\lambda N$; yarim yemirilish davrlari turlicha.", None, 'yadro kimyosi', taklif=False)
P('5.2.4', s('η', 2, 90.0, '%', 2), "Sintez davomida radioaktivlik yemirilish hisobiga ham kamayadi.", "$A_{3.5} = A_0e^{-\\lambda t}$, keyin unumni hisoblang.", ("Nega unum aktivlikdan to'g'ridan-to'g'ri hisoblanmaydi?", ["Sintez davomida yemirilish boradi", "Aktivlik o'lchanmaydi", "Massa o'zgaradi"]), 'yadro kimyosi')
P('5.2.5', s('Aktivlik', 2, 0.32, 'MBq', 10), "Jami yo'qotish — radioaktiv yemirilish va biologik chiqarilish.", "$\\lambda_{jami} = \\lambda_{yadro} + \\lambda_{bio}$.", ("Ikki jarayon birga borganda nima qo'shiladi?", ["Yemirilish konstantalari", "Yarim yemirilish davrlari", "Aktivliklar"]), 'yadro kimyosi')
P('6.1', m('A–E, X, Y', 10, "Non pishirishdagi Mayar reaksiyasi zanjiri: reduksiyalovchi shakar + aminokislota → N-glikozilamin (**A**) → Amadori qayta guruhlanishi mahsuloti (**B**) → degidratatsiya va parchalanish mahsulotlari (**C**–**E**), jumladan gidroksimetilfurfurol; **X** va **Y** — hidli oraliq mahsulotlar. Tuzilishlar rasmiy yechim rasmida."),
 "Mayar reaksiyasi aminokislota va qaytaruvchi shakar orasida boradi.", "Birinchi mahsulot — glikozilamin, keyin Amadori qayta guruhlanishi.", ("Mayar reaksiyasining birinchi mahsuloti?", ["N-glikozilamin", "Furfurol", "Karamel"]), 'biokimyo, organik sintez', taklif=False)
P('6.2', m('F va G', 6, "**F** va **G** — Mayar zanjirining keyingi mahsulotlari (furan va piroziy hosilalari); tuzilishlar rasmiy yechimda."),
 "Degidratatsiya furan halqasini beradi.", "Azot tutgan halqalar nonning hidini belgilaydi.", None, 'biokimyo, organik sintez', taklif=False)
P('6.3', m('I va J', 6, "**I** va **J** — akrilamid hosil bo'lish yo'lidagi oraliq mahsulotlar (asparagin va qaytaruvchi shakar reaksiyasi)."),
 "Nonning qovurilgan qismida akrilamid hosil bo'ladi.", "Uning manbai — asparagin.", ("Akrilamid qaysi aminokislotadan hosil bo'ladi?", ["Asparagin", "Lizin", "Glitsin"]), 'biokimyo', taklif=False)
P('7.1', m('XW va XS', 8, "**XW** va **XS** — pelletierin alkaloidining ikki shakli: 1-(piperidin-2-il)propan-2-on skeletiga ega (XS stereokimyosi ko'rsatilgan holda)."),
 "Alkaloid piperidin halqasini saqlaydi.", "Yon zanjir — atsetonil guruh.", None, 'organik sintez, stereokimyo', taklif=False)
P('7.2', m('B–G', 12, "**B**–**G** — nortropanol A dan pelletierin sintezidagi oraliq mahsulotlar; har birida stereokimyo ko'rsatiladi (rasmiy yechim rasmida)."),
 "Nortropanol halqasining ochilishi kuzatiladi.", "Har bosqichda stereomarkazlarni kuzating.", None, 'organik sintez, stereokimyo', taklif=False)
P('7.3', s('Stereoizomerlar soni', 2, 4, ''), "A molekulasidagi stereomarkazlarni sanang, lekin simmetriyani ham hisobga oling.", "Bitsiklik skeletdagi simmetriya ba'zi izomerlarni ustma-ust tushiradi.", ("Nega 8 emas, 4?", ["Molekulada simmetriya bor", "Bitta markaz yo'q", "Ikkitasi beqaror"]), 'stereokimyo')
P('7.4', m('I–L', 12, "**I**–**L** — xiral *tert*-butansulfinamid (**H**) yordamida XS ning enantiomerini sintez qilishdagi oraliq mahsulotlar (sulfinilimin, undan qo'shilish mahsuloti va himoyasizlantirish bosqichlari)."),
 "Sulfinamid xiral yordamchi vazifasini bajaradi.", "U iminga aylanib, nukleofil qo'shilishini stereo-yo'naltiradi.", ("tert-Butansulfinamid qanday vosita?", ["Xiral yordamchi", "Katalizator", "Oksidlovchi"]), 'organik sintez, stereokimyo', taklif=False)
P('8.2', s('Grafik raqami', 5, 1, ''), "X~1~ siydik bilan chiqariladi — uning miqdori vaqt bilan avval ortib, keyin kamayadi.", "Birinchi tartibli kirish va chiqish jarayonlariga mos egri chiziqni tanlang.", None, 'kinetika, biokimyo', taklif=False)
P('8.3', m('P–P~3~', 10, "**P** — monotsiklik aromatik uglevodorod (toluol); **P~1~**–**P~3~** — uning aerob biologik parchalanish mahsulotlari. **P~3~** yodoform sinamasida musbat natija beradi (metil keton fragmenti) va 100 mg i 0.641 mmol KOH ni sarflaydi."),
 "Yodoform sinamasi metil keton yoki CH~3~CH(OH)– fragmentini ko'rsatadi.", "Neytrallash ma'lumotidan ekvivalent massani hisoblang.", ("Yodoform sinamasi nimani ko'rsatadi?", ["Metil keton fragmentini", "Aldegidni", "Fenolni"]), 'organik sintez, analitik kimyo', taklif=False)
P('8.4', m('Y~1~–Y~4~, T~1~, T~2~', 10, "**Y~1~**–**Y~4~** — jarayonda ishtirok etadigan oddiy moddalar/ionlar (**Y~4~** = O~2~); **T~1~** va **T~2~** — tuzilishlari rasmiy yechimda keltirilgan oraliq mahsulotlar (T~2~ ning eng barqaror tautomeri so'raladi)."),
 "Oksigenazalar molekulyar kislorodni ishlatadi.", "Tautomerlardan aromatik shakl barqarorroq.", ("Oksigenaza qaysi moddani ishlatadi?", ["O₂", "H₂O₂", "NAD⁺"]), 'biokimyo', taklif=False)
