MANBA = "Masalalar va yechimlar bitta manbadan — 43-IChO (Anqara) rasmiy to'plamining o'zbekcha tarjimasidan."
P('1.a', [m('Tezlik qonuni', 2.5, "$$\\text{Tezlik} = k\\,(P_{\\mathrm{NO}})^2 P_{\\mathrm{H_2}}$$"), s('k', 0.5, 1.00e-7, 'torr^-2 s^-1', 3)],
 "Tajribalar juftini taqqoslab, har bir reagent bo'yicha tartibni toping.", "$R_1/R_2$ va $R_3/R_2$ nisbatlarini oling.", ("NO bosimi ikki marta ortganda tezlik 4 marta ortsa, tartib nechaga teng?", ["2", "1", "4"]), 'kinetika')
P('1.b', s("NO ning yo'qolish tezligi", 2, 0.80, 'torr s^-1', 3),
 "Avval N~2~O hosil bo'lish tezligini hisoblang.", "Stexiometriyaga ko'ra NO ikki marta tez sarflanadi.", None, 'kinetika')
P('1.c', s('$t_{1/2}$', 6, 10.8, 's', 3),
 "$P_{NO} \\gg P_{H_2}$ bo'lgani uchun NO bosimi amalda o'zgarmaydi.", "Psevdo-birinchi tartib: $k' = k(P_{NO})^2$, $t_{1/2} = \\ln 2/k'$.", ("Bir reagent katta ortiqchada bo'lsa, reaksiya qanday tartibga aylanadi?", ["Psevdo-birinchi", "Nol", "Ikkinchi"]), 'kinetika')
P('1d.i', m('Tezlik qonuni', 6, "Oraliq mahsulot (N~2~O~2~) uchun statsionar holat shartidan:\n\n$$\\text{Tezlik} = \\dfrac{\\Delta P_{\\mathrm{N_2O}}}{\\Delta t} = k_1k_2\\dfrac{(P_{\\mathrm{NO}})^2 P_{\\mathrm{H_2}}}{k_{-1} + k_2P_{\\mathrm{H_2}}}$$"),
 "Oraliq mahsulotning hosil bo'lish va sarflanish tezliklarini tenglashtiring.", "Undan oraliq mahsulot bosimini topib, ikkinchi bosqich tezligiga qo'ying.", None, 'kinetika', taklif=False)
P('1d.ii', t('Shart', 1.5, "$k_{-1} \\ll k_2P_{H_2}$ bo'lsa|$k_{-1} \\gg k_2P_{H_2}$ bo'lsa|$k_{-1} > k_2$ bo'lsa|$k_1 > k_{-1}$ bo'lsa", "$k_{-1} \\gg k_2P_{H_2}$ bo'lsa"),
 "Maxrajdagi qaysi had ustunlik qilsa, tajribaviy qonun chiqadi?", "Tajribada H~2~ bo'yicha tartib 1 ga teng.", None, 'kinetika')
P('1d.iii', m('k', 1, "$$k = \\dfrac{k_1k_2}{k_{-1}}$$"), "Oldingi bandning natijasini soddalashtiring.", "Maxrajda faqat $k_{-1}$ qoladi.", None, 'kinetika', taklif=False)
P('1.e', m('Energetik diagramma', 2.5, "To'g'ri javob — **d)** diagrammasi: birinchi bosqich tez muvozanatda (past to'siq), ikkinchi bosqich esa tezlikni belgilovchi (eng baland to'siq)."),
 "Tezlikni belgilovchi bosqich eng baland to'siqqa ega.", "Birinchi bosqich muvozanatda bo'lgani uchun uning to'sig'i past.", ("Tezlikni belgilovchi bosqich diagrammada qanday ko'rinadi?", ["Eng baland to'siq", "Eng past to'siq", "Chuqur minimum"]), 'kinetika', taklif=False)
P('2.a', s('Ajralgan issiqlik', 6, 228, 'kJ', 2),
 "Reaksiyaga kirishgan ammiak miqdorini cheklovchi reagentdan toping.", "Bomba kalorimetrda $q_V = \\Delta E$.", ("O'zgarmas hajmda o'lchangan issiqlik nimaga teng?", ["ΔE (ichki energiya)", "ΔH", "ΔG"]), 'termokimyo')
P('2b.i', s('pH', 9, 10.59, '', 1),
 "Yonishdan keyin idishda ammiakning qolgan qismi suvda eriydi.", "$K_b$ orqali kvadrat tenglamani yeching: $[\\mathrm{OH^-}] = 3.96\\times10^{-4}$ M.", None, 'kislota-asos muvozanati')
P('2b.ii', [m('$K_b(\\mathrm{SO_4^{2-}})$', 3, "$$K_b = \\dfrac{K_w}{K_a(\\mathrm{HSO_4^-})} = 9.1\\times10^{-13}$$"), s('$K_a(\\mathrm{NH_4^+})$', 3, 5.6e-10, '', 3)],
 "Har bir ion uchun suv bilan reaksiya tenglamasini yozing.", "$K_a \\cdot K_b = K_w$.", ("NH₄⁺ ning Ka si qanday topiladi?", ["Kw / Kb(NH₃)", "Kw · Kb", "Kb / Kw"]), 'kislota-asos muvozanati')
P('2b.iii', t('Ekvivalentlik nuqtasida', 2, 'pH > 7.0|pH = 7.0|pH < 7.0', 'pH < 7.0'),
 "Ekvivalentlik nuqtasida eritmada NH~4~^+^ qoladi.", "NH~4~^+^ — kuchsiz kislota.", ("NH₄⁺ eritmasi qanday muhit beradi?", ["Kislotali", "Ishqoriy", "Neytral"]), 'kislota-asos muvozanati')
P('3.a', s('ΔH', 7, 0.6544, 'kJ mol^-1', 2),
 "Nol tebranish energiyalarini (ZPE) hisobga oling.", "$\\Delta H = \\Delta E$ (0 K da); izotopik almashinish energiyasi ZPE lar farqidan keladi.", ("0 K da molekulaning tebranish energiyasi nolga tengmi?", ["Yo'q, nol tebranish energiyasi qoladi", "Ha", "Faqat H₂ uchun"]), 'kvant kimyosi, termokimyo')
P('3.b', s('ν', 4, 1.1428e14, 's^-1', 2),
 "$\\varepsilon_{HD} = 7.5724\\times10^{-20}$ J (a qismdan).", "$\\nu = \\varepsilon/h$.", None, 'spektroskopiya')
P('3c.i', s('$H_2$ ning dissotsilanish energiyasi', 2, 4.478, 'eV', 2),
 "$E = 2E(\\mathrm{H}) - E(\\mathrm{H_2})$.", "$2(-13.5984) - (-31.675)$.", None, 'kvant kimyosi')
P('3c.ii', s('Kinetik energiya', 5, 1.4, 'eV', 10),
 "77.0 nm fotonning energiyasi 16.1 eV ga teng.", "$n_1 = 1$, $n_2 = 2$ holatiga mos keladigan dissotsilanish energiyasini ayiring.", ("Ortiqcha energiya qayerga ketadi?", ["Atomlarning kinetik energiyasiga", "Nurlanishga", "Yo'qoladi"]), 'kvant kimyosi')
P('3.d', s('$EA(\\mathrm{H_2^+})$', 5, -15.426, 'eV', 1),
 "Termodinamik sikl tuzing: $H_2^+ \\to H + H^+$ va $H_2 \\to 2H$.", "$EA(\\mathrm{H_2^+}) = DE(\\mathrm{H_2^+}) - IP(\\mathrm{H}) - DE(\\mathrm{H_2})$.", None, 'termokimyo, kvant kimyosi', taklif=False)
P('4.a', s('Ru massasi', 4, 4.5, 'mg', 3),
 "Kerakli H~2~ oqimini mollarga aylantiring.", "Katalizatorning solishtirma faolligidan Ru mollarini toping.", None, 'kataliz, stexiometriya')
P('4.b', s('Vaqt', 3, 98, 'min', 2),
 "1 mol NaBH~4~ dan 4 mol H~2~ chiqadi.", "Umumiy H~2~ miqdorini oqim tezligiga bo'ling.", ("NaBH₄ gidrolizida 1 moldan necha mol H₂ chiqadi?", ["4", "2", "1"]), 'stexiometriya')
P('4.c', s('T', 6, 311, 'K', 2),
 "Tezlikni ikki marta oshirish kerak.", "Arrenius: $\\ln\\dfrac{k_2}{k_1} = \\dfrac{E_a}{R}\\left(\\dfrac{1}{T_1}-\\dfrac{1}{T_2}\\right)$.", None, 'kinetika')
P('4.d', s('$E^\\circ_{katod}$', 3, 0.40, 'V', 3),
 "Avval $\\Delta G^\\circ$ dan elementning EYK ini toping.", "$\\Delta G^\\circ = -nFE^\\circ$, n = 4.", ("Yonilg'i elementida nechta elektron o'tadi?", ["4", "2", "1"]), 'elektrokimyo')
P('4.e', s('Havo hajmi', 4, 8.6, 'L', 3),
 "Tok miqdoridan o'tgan elektronlar mollarini toping.", "4 elektronga 1 mol O~2~; havo 20 % O~2~.", None, 'elektrokimyo, stexiometriya')
P('4.f', s('η', 6, 0.83, '', 2),
 "Maksimal ish $\\Delta G^\\circ$ ga teng.", "$\\eta = \\Delta G^\\circ/\\Delta H^\\circ$ (bu yerda $\\Delta H^\\circ$ = −571.4 kJ).", ("Yonilg'i elementida maksimal foydali ish nimaga teng?", ["ΔG°", "ΔH°", "TΔS°"]), 'termodinamika, elektrokimyo')
P('4.g', s('$T_H$', 4, 1.8e3, 'K', 3),
 "Karno samaradorligi: $\\eta = 1 - T_C/T_H$.", "$T_C$ = 313 K va $\\eta$ = 0.83 ni qo'ying.", None, 'termodinamika')
P('5.a', m("N~5~^+^ va siklik N~5~^−^", 3, "N~5~^+^ uchun uchta energetik qulay rezonans shakl (V-simon, markaziy azotda musbat zaryad) va siklik N~5~^−^ ning tekis beshburchak geometriyasi — tuzilishlar rasmiy yechim rasmida."),
 "Formal zaryadlarni minimal qilib taqsimlang.", "Siklik N~5~^−^ aromatik (6 π elektron).", ("Siklik N₅⁻ qanday geometriyaga ega?", ["Tekis beshburchak", "Piramidal", "Chiziqli"]), 'kimyoviy bog\'lanish', taklif=False)
P('5.b', m('Tenglama', 1, "$$\\mathrm{[N_2F^+][AsF_6^-] + HN_3 \\xrightarrow[\\text{HF(suyuq) da}]{-78\\,^\\circ C} [N_5^+][AsF_6^-] + HF}$$"),
 "HN~3~ azot zanjirini uzaytiradi.", "HF ajralib chiqadi.", None, 'elementlar kimyosi', taklif=False)
P('5.c', s('[cis]/[trans]', 6, 14.3, '', 3),
 "$\\Delta G^\\circ = \\Delta H^\\circ - T\\Delta S^\\circ$ ni hisoblang.", "$K = e^{-\\Delta G^\\circ/RT}$; muvozanatda nisbat K ga teng.", None, 'termodinamika, muvozanat')
P('5.d', m('Geometriya va gibridlanish', 5, "*trans*- va *cis*-N~2~F~2~: har ikkala azot **sp^2^** gibridlangan (burchakli, qo'sh bog'li).\n\nN~2~F^+^: har ikkala azot **sp** gibridlangan (chiziqli, uch bog'li)."),
 "Qo'sh bog'li azotda uchta elektron domen bor.", "Uch bog'li azotda ikkita domen.", ("N₂F⁺ dagi azotning gibridlanishi?", ["sp", "sp²", "sp³"]), 'kimyoviy bog\'lanish', taklif=False)
P('5.e', m('Tenglama', 2, "$$\\mathrm{4\\,[N_5^+][AsF_6^-] + 2\\,H_2O \\rightarrow 4\\,AsF_5 + 4\\,HF + 10\\,N_2 + O_2}$$"),
 "N~5~^+^ kuchli oksidlovchi — suvni oksidlaydi.", "Azot N~2~ gacha, suv O~2~ gacha o'tadi.", None, 'elementlar kimyosi', taklif=False)
P('5.f', m('Metatez reaksiyalari', 2, "$$\\mathrm{2\\,[N_5^+][SbF_6^-] + [Cs^+]_2[SnF_6^{2-}] \\rightarrow [N_5^+]_2[SnF_6^{2-}] + 2\\,[Cs^+][SbF_6^-]}$$\n\n$$\\mathrm{[N_5^+][SbF_6^-] + [K^+][B(CF_3)_4^-] \\rightarrow [N_5^+][B(CF_3)_4^-] + [K^+][SbF_6^-]}$$"),
 "Bu — oddiy ion almashinish (metatez) reaksiyalari.", "Kam eriydigan tuz cho'kadi.", None, 'elementlar kimyosi', taklif=False)
P('5.g', m('Polianionlar', 6, "Dimer **Sn~2~F~10~^2−^** va tetramer **Sn~4~F~20~^4−^**: har bir Sn atomi oktaedrik muhitda, qo'shni oktaedrlar ftor ko'priklari orqali bog'langan (tuzilishlar rasmiy yechim rasmida)."),
 "Qalay(IV) oktaedrik koordinatsiyani afzal ko'radi.", "Oktaedrlar qirralari orqali birlashadi.", ("Sn atomining koordinatsion soni?", ["6", "4", "8"]), 'kristallokimyo', taklif=False)
P('6.a', m('Umumiy reaksiya', 5, "$$\\mathrm{Au(q) + [Cu(NH_3)_4]^{2+} + 5\\,S_2O_3^{2-} \\rightarrow [Au(S_2O_3)_2]^{3-} + [Cu(S_2O_3)_3]^{5-} + 4\\,NH_3}$$"),
 "Oltin oksidlanadi, mis(II) qaytariladi.", "Yarim reaksiyalarni qo'shing.", None, 'elektrokimyo, kompleks birikmalar', taklif=False)
P('6.b', m('Tenglama', 3, "$$\\mathrm{4\\,[Cu(S_2O_3)_3]^{5-} + 16\\,NH_3 + O_2 + 2\\,H_2O \\rightarrow 4\\,[Cu(NH_3)_4]^{2+} + 12\\,S_2O_3^{2-} + 4\\,OH^-}$$"),
 "Kislorod ishqoriy muhitda OH^−^ gacha qaytariladi.", "Mis(I) mis(II) gacha oksidlanadi.", None, 'elektrokimyo', taklif=False)
P('6.c', m('Katalitik sikl', 4, "Ikki reaksiyani qo'shganda mis komplekslari qisqaradi:\n\n$$\\mathrm{4\\,Au(q) + 8\\,S_2O_3^{2-} + O_2 + 2\\,H_2O \\rightarrow 4\\,[Au(S_2O_3)_2]^{3-} + 4\\,OH^-}$$\n\nDemak [Cu(NH~3~)~4~]^2+^ sarflanmaydi — u katalizator."),
 "Ikki bosqichni qo'shib ko'ring.", "Katalizator umumiy tenglamada qisqarishi kerak.", ("Katalizator umumiy tenglamada qanday ko'rinadi?", ["Qisqaradi (yo'qoladi)", "Mahsulot sifatida", "Reagent sifatida"]), 'kataliz', taklif=False)
P('6.d', m('Koordinatsion geometriya', 2, "Ikkalasi ham **chiziqli** (koordinatsion son 2):\n\n[H~3~N–Au–NH~3~]^+^ va [O~3~S–S–Au–S–SO~3~]^3−^ (tiosulfat oltingugurt orqali koordinatlanadi)."),
 "Au(I) — d^10^ ion.", "d^10^ ionlar uchun ikki koordinatali chiziqli geometriya xos.", ("Au(I) komplekslarining odatiy geometriyasi?", ["Chiziqli", "Kvadrat tekis", "Tetraedrik"]), 'kompleks birikmalar', taklif=False)
P('6.e', s('[Au(S~2~O~3~)~2~]^3−^ ulushi', 5, 99.0, '%', 1),
 "Ikki kompleks orasidagi almashinish muvozanatini yozing.", "Hosil bo'lish konstantalari nisbati muvozanat konstantasini beradi.", None, 'muvozanat, kompleks birikmalar', taklif=False)
P('6.f', m('Disproporsiyalanish', 3, "$$\\mathrm{4\\,S_4O_6^{2-} + 6\\,OH^- \\rightarrow 5\\,S_2O_3^{2-} + 2\\,S_3O_6^{2-} + 3\\,H_2O}$$\n\nTetrationat ishqoriy muhitda tiosulfat va tritionatga disproporsiyalanadi."),
 "Oltingugurtning oraliq oksidlanish darajasiga e'tibor bering.", "Bir qismi qaytariladi, bir qismi oksidlanadi.", None, 'elementlar kimyosi', taklif=False)
P('6.g', m('Tenglama', 1, "$$\\mathrm{2\\,S_2O_3^{2-} + 2\\,O_2 \\rightarrow SO_4^{2-} + S_3O_6^{2-}}$$"),
 "Ortiqcha kislorod tiosulfatni chuqurroq oksidlaydi.", "Mahsulotlar — sulfat va tritionat.", None, 'elementlar kimyosi', taklif=False)
P('7.a', m('A, B, C, D va S', 10, "**S** — dixlorketen (Cl~2~C=C=O), ruxning trixloratsetil xloridga ta'siridan hosil bo'ladi.\n\n**A** — benzolning suyuq ammiakdagi natriy bilan qaytarilish mahsuloti (Birch qaytarilishi, 1,4-siklogeksadien).\n\n**B** — dixlorketenning [2+2] birikishidan hosil bo'lgan dixlorsiklobutanon bilan birikkan bitsiklik mahsulot.\n\n**C** va **D** — keyingi oraliq mahsulotlar (D — Bayer–Villiger oksidlanishidan hosil bo'lgan laktonli bitsiklik mahsulot). Tuzilishlar rasmiy yechim rasmida."),
 "Birch qaytarilishi benzoldan konjugatlanmagan dien beradi.", "Ketenlar alkenlar bilan [2+2] sikloqo'shilish reaksiyasiga kirishadi.", ("m-CPBA keton bilan qanday reaksiya beradi?", ["Bayer–Villiger (lakton)", "Epoksidlanish", "Qaytarish"]), 'organik sintez', taklif=False)
P('7.b', m('E va F', 3, "**E** — D ning LiAlH~4~ bilan qaytarilishidan hosil bo'lgan diol (asimmetrik uglerodlarda R/S konfiguratsiyasi ko'rsatiladi).\n\n**F** — E ning ortiqcha atsetil xlorid/piridin bilan atsillanishidan hosil bo'lgan **diatsetat**.\n\n(Tuzilishlar rasmiy yechimning 7.d bandidagi rasmda birga keltirilgan.)"),
 "LiAlH~4~ laktonni diolgacha qaytaradi.", "Atsetil xlorid gidroksil guruhlarni atsetat efirga aylantiradi.", ("Atsetil xlorid + piridin spirt bilan nima beradi?", ["Atsetat efir", "Keton", "Xlorid"]), 'organik sintez', taklif=False,
 yechim="**E** — D laktonining LiAlH~4~ bilan qaytarilishidan hosil bo'lgan **diol** (ikkala stereomarkaz saqlanadi).\n\n**F** — E ning ikkala gidroksil guruhi atsillangan **diatsetat**.\n\nTuzilishlar rasmiy yechimda 7.d bandining rasmida (E — 2 ball, F — 1 ball) birga keltirilgan.\n\n*[Bu band uchun alohida yechim matni manbada ajratilmagan.]*")
P('7.c', m('G1 va G2', 2, "**G1** va **G2** — F ning brom bilan reaksiyasidan hosil bo'ladigan ikkita **dibromdiatsetat** diastereomeri (bromning qo'sh bog'ga anti-birikishi natijasi)."),
 "Brom qo'sh bog'ga anti-birikadi.", "Ikki tomondan birikish ikki diastereomer beradi.", ("Br₂ ning alkenga birikishi qanday boradi?", ["Anti (ikki tomondan)", "Sin", "Markovnikov"]), 'organik sintez, stereokimyo', taklif=False,
 yechim="F dagi qo'sh bog'ga brom **anti**-birikadi; halqaning ikki tomonidan hujum ikkita diastereomer — **G1** va **G2** dibromdiatsetatlarini beradi (har biri 1 ball).\n\nTuzilishlar rasmiy yechimda 7.d bandining rasmida keltirilgan.\n\n*[Bu band uchun alohida yechim matni manbada ajratilmagan.]*")
P('7.d', m('H', 2, "**H** — G1/G2 aralashmasining DBU bilan ikki marta degidrogalogenlanishidan hosil bo'lgan **dien-diatsetat** (tuzilish rasmiy yechim rasmida)."),
 "DBU — kuchli, to'silgan asos: eliminirlanishni qo'zg'atadi.", "Ikki HBr ajralib, konjugatlangan dien hosil bo'ladi.", ("DBU qanday reaksiyani qo'zg'atadi?", ["Degidrogalogenlanish (E2)", "Qo'shilish", "Oksidlanish"]), 'organik sintez', taklif=False)
P('7.e', m('I, J, K, L, M, 1a, 1b', 8, "**I** — dienning singlet kislorod bilan [4+2] reaksiyasidan hosil bo'lgan **endoperoksid** diatsetat.\n\n**J** — endoperoksidning uzilishi va gidrolizidan hosil bo'lgan **tetraol** (C~8~H~14~O~4~).\n\n**K** — tetraatsetat; **L** va **M** — gidroksi-triatsetatlar.\n\n**1a** va **1b** — izlangan ikki izomer karbashakar (stereokimyosi uzilgan-ponasimon chiziqlar bilan ko'rsatiladi)."),
 "Singlet kislorod konjugatlangan dien bilan sikloqo'shilish reaksiyasiga kirishadi.", "Endoperoksid O–O bog'ining uzilishi ikkita yangi gidroksil beradi.", ("Singlet O₂ + konjugatlangan dien nima beradi?", ["Endoperoksid", "Epoksid", "Ozonid"]), 'organik sintez, stereokimyo', taklif=False)
P('8.a', m('D va E', 4, "**D** — azidospirt (Ph–CH(N~3~)–CH~2~OH tipidagi), epoksidning azid ioni bilan regioselektiv ochilishidan hosil bo'ladi.\n\n**E** — shu ochilishning ikkinchi **regioizomeri**. Tuzilishlar rasmiy yechim rasmida."),
 "Azid ioni epoksidga nukleofil hujum qiladi.", "Hujum qaysi uglerodga borishiga qarab ikki regioizomer hosil bo'ladi.", ("Azid ioni epoksidni qanday ochadi?", ["Nukleofil hujum bilan", "Radikal yo'l bilan", "Kislotali gidroliz bilan"]), 'organik sintez, stereokimyo', taklif=False)
P('8.b', m('F, G, H, I', 4, "**F** va **G** — azid-alkin «klik» reaksiyasining oraliq mahsulotlari; **H** — triazol halqasi bilan birikkan bitsiklik (morfolin tipidagi) mahsulot (fenil guruh bilan); **I** — uning izomeri. Tuzilishlar rasmiy yechim rasmlarida."),
 "Klik-kimyoning asosi — azid va alkinning 1,3-dipolyar sikloqo'shilishi.", "Cu(I) kataliz 1,4-regioizomerni beradi.", ("Azid + alkin «klik» reaksiyasida qanday halqa hosil bo'ladi?", ["1,2,3-triazol", "Tetrazol", "Pirazol"]), 'organik sintez', taklif=False)
P('8.c', m('J, K, L, M', 6, "**J** va **K** — keyingi klik-reaksiya mahsulotlari (har biri 1.5 ball); **L** va **M** — CO~2~CH~3~ guruhli triazol-oksazin tipidagi bitsiklik mahsulotlar (fenil guruh bilan, har biri 1.5 ball). Tuzilishlar rasmiy yechim rasmida."),
 "Ichki molekulyar klik-reaksiya bitsiklik tizim beradi.", "Stereokimyoni boshlang'ich epoksiddan kuzatib boring.", None, 'organik sintez, stereokimyo', taklif=False)

# --- audit tuzatmalari ---
TUZ('1.a', [m('Tezlik qonuni', 2.5, r"$$\text{Tezlik} = k\,(P_{\mathrm{NO}})^2 P_{\mathrm{H_2}}$$"), s('k', 0.5, 1.00e-7, 'torr^−2^ s^−1^', 3)])
TUZ('1.b', [s("NO ning yo'qolish tezligi", 2, 0.80, 'torr s^−1^', 3)])
TUZ('1d.ii', [t('Shart', 1.5, [r"$k_{-1} \ll k_2P_{H_2}$ bo'lsa", r"$k_{-1} \gg k_2P_{H_2}$ bo'lsa", r"$k_{-1} > k_2$ bo'lsa", r"$k_1 > k_{-1}$ bo'lsa"], [r"$k_{-1} \gg k_2P_{H_2}$ bo'lsa"])])
TUZ('1.e', [t('Diagramma', 2.5, "a)|b)|c)|d)|e)|f)", "d)")], i1="Mexanizmda nechta bosqich (demak, nechta to'siq) bor?", i2="Tezlik qonunidan qaysi bosqich sekin ekanini aniqlang.")
TUZ('2b.i', i2=r"Qolgan NH~3~ ning konsentratsiyasini teskari titrlashdan toping, so'ng $K_b$ ifodasini yeching.")
TUZ('2b.ii', [m('SO~4~^2−^ muvozanati', 1.5, r"$\mathrm{SO_4^{2-} + H_2O \rightleftharpoons HSO_4^- + OH^-}$"), s('$K_b(\\mathrm{SO_4^{2-}})$', 1.5, 9.1e-13, '', 2),
              m('NH~4~^+^ muvozanati', 1.5, r"$\mathrm{NH_4^+ + H_2O \rightleftharpoons NH_3 + H_3O^+}$"), s('$K_a(\\mathrm{NH_4^+})$', 1.5, 5.6e-10, '', 2)])
TUZ('2b.iii', [t('Ekvivalentlik nuqtasida', 2, ['pH > 7.0', 'pH = 7.0', 'pH < 7.0'], ['pH < 7.0'])])
TUZ('3.a', [s('ΔH', 7, 0.6544, 'kJ mol^−1^', 1)])
TUZ('3.b', [s('ν', 4, 1.1428e14, 's^−1^', 1)], i1=r"$v=0 \to v=1$ o'tish energiyasi nimaga teng?", i2=r"$\nu = \Delta E/h$.")
TUZ('3c.ii', [t('Mumkin bo\'lgan holatlar (n~1~, n~2~)', 1, ["(1,1)", "(1,1), (1,2), (2,1)", "(1,1), (1,2), (2,1), (2,2)", "(1,2), (2,1), (2,2)"], ["(1,1), (1,2), (2,1)"], oz=True),
               s('Kinetik energiya, n = 1 va 1', 2, 11.6, 'eV', 2), s('Kinetik energiya, n = 1 va 2', 2, 1.4, 'eV', 4)],
    i1="Avval foton energiyasini eV da hisoblang.", i2=r"Har bir $(n_1, n_2)$ uchun kerakli dissotsilanish energiyasini foton energiyasidan ayiring; manfiy chiqsa, holat mumkin emas.")
TUZ('3.d', [s('$EA(\\mathrm{H_2^+})$', 5, -15.426, 'eV', 1)], i2=r"$H_2^+ + e^- \to H_2$ ni uchta ma'lum jarayondan yig'ing.")
TUZ('4.f', i2=r"$\Delta H^\circ = \Delta G^\circ + T\Delta S^\circ$; $\Delta S^\circ$ ni jadvaldan, $\Delta G^\circ$ ni $\Delta_fG^\circ(\mathrm{H_2O})$ dan toping.")
TUZ('4.g', [s('$T_H$', 4, 1800, 'K', 3)], i2=r"$T_C$ ni kelvinga o'tkazib, f qismdagi $\eta$ ni qo'ying.")
TUZ('5.a', [m('(i) N~5~^+^: rezonans shakllar va geometriya', 5, "Uchta rezonans shakl; molekula V-simon (egilgan).\n\n‹m5›"),
             m('(ii) siklik N~5~^−^: rezonans shakllar va geometriya', 3, "Beshta rezonans shakl; tekis beshburchak.\n\n‹m6›")],
    i1="Har bir azotda oktet bajarilsin, formal zaryadlar imkon qadar kam va ajralgan bo'lsin.", i2="Kationda markaziy azotning taqsimlanmagan juftlariga, anionda elektronlarning delokallanishiga e'tibor bering.",
    kalit=("N₅⁺ da nechta valent elektron bor?", ["24", "25", "26"]))
TUZ('5.d', [m('Lyuis tuzilishlari va geometriya', 3, "‹m8›"), t('N~2~F~2~ dagi N gibridlanishi', 1, "sp|sp^2^|sp^3^", "sp^2^", oz=True), t('N~2~F^+^ dagi N gibridlanishi', 1, "sp|sp^2^|sp^3^", "sp", oz=True)],
    kalit=("Gibridlanishni aniqlash uchun nimani sanash kerak?", ["σ-bog'lar va taqsimlanmagan juftlar sonini", "Faqat π-bog'lar sonini", "Faqat formal zaryadni"]))
TUZ('5.f', [m('[N~5~]~2~[SnF~6~] olish tenglamasi', 0.75, "2 [N~5~^+^][SbF~6~^−^] + [Cs^+^]~2~[SnF~6~^2−^] → [N~5~^+^]~2~[SnF~6~^2−^] + 2 [Cs^+^][SbF~6~^−^]"),
             t('1-reaksiya erituvchisi', 0.25, "suv|suvsiz HF|SO~2~", "suvsiz HF", oz=True),
             m('[N~5~][B(CF~3~)~4~] olish tenglamasi', 0.75, "[N~5~^+^][SbF~6~^−^] + [K^+^][B(CF~3~)~4~^−^] → [N~5~^+^][B(CF~3~)~4~^−^] + [K^+^][SbF~6~^−^]"),
             t('2-reaksiya erituvchisi', 0.25, "suv|suvsiz HF|SO~2~", "SO~2~", oz=True)])
TUZ('5.g', [m('Dimer Sn~2~F~10~^2−^', 3, "Ikki SnF~6~ oktaedri qirra orqali (ikkita ko'prik F) birikkan.\n\n‹m9›"),
             m('Tetramer Sn~4~F~20~^4−^', 3, "To'rtta oktaedr halqa hosil qiladi: har bir qo'shni juft bitta ko'prik F (uch) orqali bog'langan.")],
    i2="Har bir Sn atrofida 6 ta F bo'lishi uchun nechta F umumiy bo'lishi kerakligini hisoblang.",
    kalit=("Sn₂F₁₀²⁻ da koordinatsion soni 6 bo'lishi uchun nechta F ko'prik bo'ladi?", ["2", "1", "0"]))
TUZ('6.d', [m('[Au(NH~3~)~2~]^+^', 1, "Chiziqli: [H~3~N–Au–NH~3~]^+^ (N atomlari orqali)."), m('[Au(S~2~O~3~)~2~]^3−^', 1, "Chiziqli: [O~3~S–S–Au–S–SO~3~]^3−^ (chetki S atomlari orqali).")],
    i2="Au(I) ning elektron konfiguratsiyasi va ligandlar sonini hisobga oling.", kalit=("Au(I) ning d-elektronlari nechta?", ["10", "8", "9"]))
TUZ('7.a', [m('A', 2, "1,4-siklogeksadien (Birch qaytarilishi).\n\n‹m12›"), m('S', 2, "Dixlorketen Cl~2~C=C=O."),
             m('B', 2, "A ning bir qo'sh bog'iga [2+2] birikkan dixlorsiklobutanonli bitsiklik keton."), m('C', 2, "B dan ikkala Cl olib tashlangan bitsiklik siklobutanon."), m('D', 2, "Bayer–Villiger mahsuloti: siklogeksen bilan birikkan besh a'zoli lakton.")])
TUZ('7.b', [m('E', 1.5, "sis-Diol: halqada OH va CH~2~CH~2~OH; (R,R) yoki ko'zgu aksida (S,S).\n\n‹m14›"),
             t("E dagi konfiguratsiya (chizilgan enantiomerga mos)", 0.5, ["(R,R) yoki uning ko'zgu aksi (S,S)", "(R,S)", "(S,R)"], ["(R,R) yoki uning ko'zgu aksi (S,S)"], oz=True),
             m('F', 1, "E ning diatsetati (ikkala OH → OCOCH~3~).")], yechim=None)
TUZ('7.c', [m('G~1~', 1, "Dibromdiatsetat: trans-joylashgan ikki Br (birinchi diastereomer).\n\n‹m14›"), m('G~2~', 1, "Ikkinchi trans-dibromid diastereomeri (Br lar qarama-qarshi tomondan birikkan).")], yechim=None)
TUZ('7.d', [m('H', 2, "Siklogeksa-1,3-dien hosilasi: diatsetat, atsetoksi va yon zanjir sis-holatda.\n\n‹m14›")])
TUZ('7.e', [m('I', 2, "Endoperoksid diatsetat.\n\n‹m16›"), m('J', 2, "Tetraol C~8~H~14~O~4~ (siklogeksen halqali)."), m('K', 1, "J ning tetraatsetati."),
             m('L va M', 2, "Qo'sh bog'ning sis-digidroksillanishidan hosil bo'lgan ikki diastereomer diol-tetraatsetat."), m('1a va 1b', 2, "Atsetatlar olib tashlangan ikki izomer geksaol.")],
    kalit=("Singlet kislorod dien bilan qanday turdagi reaksiyaga kirishadi?", ["[4+2] sikloqo'shilish", "Radikal o'rin olish", "Elektrofil o'rin olish"]))
TUZ('8.a', [m('B', 2, "Birlamchi OH tosillangan: Ph–CH(OH)–CH~2~OTs, (R).\n\n‹m19›"), m('C', 2, "(R)-stirol oksidi."),
             m('D', 2, "2-azido-2-feniletanol (S).\n\n‹m21›"), m('E', 2, "2-azido-1-feniletanol (R).")], ball=8,
    i1="TsCl (1 ekv.) qaysi gidroksil guruh bilan oson reaksiyaga kirishadi?", i2="Epoksidda azid ikki ugleroddan biriga hujum qiladi; fenil yonidagi markazda konfiguratsiya o'zgaradi.")
TUZ('8.b', [m('F', 1, "D ning propargil efiri (azid saqlanadi).\n\n‹m23›"), m('G', 1, "E ning propargil efiri."),
             m('H', 1, "F ning ichki molekulyar azid–alkin sikloqo'shilish mahsuloti (fenil N yonidagi uglerodda).\n\n‹m24›"), m('I', 1, "G dan hosil bo'lgan bitsiklik triazol (fenil O yonidagi uglerodda).")],
    i2="Qizdirilganda bitta molekuladagi ikki funksional guruh o'zaro reaksiyaga kirishadi.",
    kalit=("NaH + propargil bromid spirtni nimaga aylantiradi?", ["Propargil efirga", "Ketonga", "Alkil bromidga"]))
TUZ('8.c', [m('J', 1.5, "D + DMAD dan triazol-dikarboksilat.\n\n‹m26›"), m('K', 1.5, "E + DMAD dan triazol-dikarboksilat."),
             m('L', 1.5, "J ning ichki molekulyar lakton hosil qilish mahsuloti."), m('M', 1.5, "K ning ichki molekulyar lakton hosil qilish mahsuloti.")],
    i1="Azid DMAD bilan sikloqo'shilib triazol hosil qiladi.", i2="NaH alkoksid beradi; u yaqindagi efir guruhiga hujum qiladi.")
