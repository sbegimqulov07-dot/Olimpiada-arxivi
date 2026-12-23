MANBA = "Yechimlar — rasmiy baholash sxemasining (50-IChO, Slovakiya va Chexiya) o'zbekcha tarjimasi."
P('1.1', s('Dodekanukleotidlar soni', 5, 4096, ''), "Palindrom dupleksda ikkinchi yarim birinchisi bilan to'liq aniqlanadi.", "Faqat birinchi oltita nukleotidni erkin tanlaymiz: 4^6^.", ("12 ta asos juftida nechtasi erkin tanlanadi?", ["6", "12", "4"]), 'biokimyo, stexiometriya',
 tipik=[('a', 16777216, "Ikkinchi yarmi komplementarlik bilan aniqlanadi — u erkin emas.")])
P('1.2', s('Undekanukleotidlar soni', 5, 0, ''), "Palindrom uchun zanjirni teng ikkiga bo'lish kerak.", "Asoslar juftlari soni toq bo'lsa, o'rtadagi juft o'z-o'ziga komplementar bo'lishi kerak — bu mumkin emas.", ("Nega toq son bo'lmaydi?", ["O'rtadagi juft o'z-o'ziga komplementar bo'la olmaydi", "DNK faqat juft bo'ladi", "Hisoblash murakkab"]), 'biokimyo')
P('1.3', s('Ehtimollik', 3, 0.333, '', 3), "T~m~ ortishi uchun A–T jufti G–C ga almashishi kerak.", "Drew–Dickerson dodekanukleotidida 12 ta juftdan 4 tasi A–T.", ("G–C jufti T(m) ni qanday o'zgartiradi?", ["Oshiradi", "Kamaytiradi", "O'zgartirmaydi"]), 'biokimyo, termodinamika')
P('1.4', [s('$K_{np}$', 3, 2e6, '', 5), s('$K_{p}$', 3, 5e5, '', 5)],
 "T~m~ da dupleksning yarmi eriydi.", "Nopalindromda ikkita har xil zanjir: $K = \\dfrac{[\\mathrm{ds}]c_0}{[\\mathrm{ss_1}][\\mathrm{ss_2}]}$; palindromda bitta zanjir turi: $K = \\dfrac{[\\mathrm{ds}]c_0}{[\\mathrm{ss}]^2}$.", ("Palindrom dupleks eriganda nechta har xil zanjir chiqadi?", ["1 (ikkalasi bir xil)", "2", "4"]), 'biokimyo, muvozanat', taklif=False)
P('1.5', [s('Asoslar juftlari soni', 4, 7, ''), t('Turi', 2, 'palindrom|nopalindrom', 'nopalindrom')],
 "T~m~ = 330 K da ΔG° ni hisoblang, keyin uni bitta C–G juftining hissasiga bo'ling.", "Eng qisqa oligonukleotid barcha juftlari C–G bo'lganda chiqadi: n = 6.2 → 7; toq son faqat nopalindromda bo'ladi.", ("Nega nopalindrom?", ["7 — toq son, palindrom juft son talab qiladi", "Palindrom beqaror", "Farqi yo'q"]), 'biokimyo, termodinamika', taklif=False)
P('1.6', [s('ΔH°', 5, -420, 'kJ mol^-1', 3), s('ΔS°', 5, -1.2, 'kJ mol^-1 K^-1', 5)],
 "Ikki xil konsentratsiyada o'lchangan T~m~ qiymatlaridan foydalaning.", "$\\dfrac{1}{T_m} = \\dfrac{R}{\\Delta H^\\circ}\\ln\\left(2\\dfrac{c_{init}}{c_0}\\right) + \\dfrac{\\Delta S^\\circ}{\\Delta H^\\circ}$ — chiziqli bog'liqlik.", ("Grafikda qaysi kattaliklar chiziqli bog'langan?", ["1/T(m) va ln c", "T(m) va c", "ln T(m) va 1/c"]), 'termodinamika, biokimyo', taklif=False)
P('2.1', t("To'g'ri fikr", 1, "Bir xil solishtirma burilish, turli suyuqlanish harorati|Turli burilish, bir xil suyuqlanish harorati|Turli burilish va turli suyuqlanish harorati|D-allo-izoleysin optik faol emas",
 "Turli burilish va turli suyuqlanish harorati"),
 "D-allo-izoleysin va L-izoleysin enantiomer emas, diastereomer.", "Diastereomerlarning barcha fizik xossalari farq qiladi.", ("Diastereomerlarning fizik xossalari qanday?", ["Turlicha", "Bir xil", "Faqat rangi farq qiladi"]), 'stereokimyo')
P('2.2', m('Konfiguratsiyalar', 4, "A — (2S,3S) L-izoleysin; B — (2R,3R) D-izoleysin; C — (2S,3R) L-allo-izoleysin; D — (2R,3S) D-allo-izoleysin."),
 "Har bir stereomarkaz uchun CIP ustuvorligini aniqlang.", "L- va D- juftlari ko'zgu aksi; allo- shakllar C3 bo'yicha farq qiladi.", None, 'stereokimyo', taklif=False)
P('2.3', [s('A', 1, 0, 'kJ mol^-1'), s('B', 1, 0, 'kJ mol^-1'), s('C', 1, -1.0, 'kJ mol^-1', 10), s('D', 1, -1.0, 'kJ mol^-1', 10)],
 "$\\Delta G^\\circ = -RT\\ln K_{ep}$.", "Enantiomerlarning Gibbs energiyalari teng.", ("K(ep) > 1 bo'lsa, mahsulot qanday?", ["Barqarorroq (ΔG < 0)", "Beqarorroq", "Teng"]), 'termodinamika, stereokimyo')
P('2.4', s('Stereoizomerlar soni', 2, 64, ''), "Har bir izoleysin qoldig'ida ikkita stereomarkaz bor.", "Tripeptidda N = 6, demak 2^6^.", None, 'stereokimyo')
P('2.5', [s('a) Qaynatishdan oldin', 1, 100, '%'), s('b) Qaynatishdan keyin', 3, 67.8, '%', 2)],
 "Tabiiy L-izoleysin enantiomer jihatdan toza.", "Qaynatishdan keyingi [D]/[L] nisbatini kinetik tenglamadan toping, keyin de ni hisoblang.", ("Toza L uchun de qancha?", ["100%", "0%", "50%"]), 'kinetika, stereokimyo', taklif=False)
P('2.6', s('t', 5, 9610, 'yil', 10), "298 K dagi tezlik konstantasini Arrhenius tenglamasidan baholang.", "Ikki haroratdagi (374 K va 421 K) k qiymatlaridan E~a~ va A ni toping; keyin 10% aylanish uchun vaqtni hisoblang.", ("k(298 K) qanday topiladi?", ["Arrhenius tenglamasidan ekstrapolyatsiya", "O'rtacha olib", "Jadvaldan"]), 'kinetika', taklif=False)
P('2.7', s("$k'_1$", 3, 6.54e-5, 'h^-1', 5), "Gidroliz vaqtidagi rasemizatsiya tezlik konstantasi boshqacha.", "Qaynatilmagan suyaklardagi [D]/[L] = 0.059 nisbatidan hisoblang.", None, 'kinetika', taklif=False)
P('2.8', s('Qaynatish vaqti', 4, 6.11, 'h', 5), "Qaynatish va gidroliz rasemizatsiyaga qo'shilgan hissa beradi.", "Lotar III suyaklaridagi nisbatdan gidroliz hissasini ayiring.", ("Nega gidroliz hissasi ayiriladi?", ["Rasemizatsiya gidroliz vaqtida ham boradi", "Gidroliz tezlikni oshiradi", "Suyak eriydi"]), 'kinetika', taklif=False)
P('3.1', t("To'g'ri omillar", 2, "Mexanik qismlarda ishqalanishni kamaytirish|Issiqlik manbai haroratini oshirish|Harorat oralig'ini toraytirish|Gazning ishchi bosimini oshirish",
 "Issiqlik manbai haroratini oshirish|Gazning ishchi bosimini oshirish"),
 "Karno FIK = 1 − T~C~/T~H~.", "Harorat farqi qancha katta bo'lsa, FIK shuncha yuqori.", ("Karno FIK nimaga bog'liq?", ["Harorat farqiga", "Ishqalanishga", "Gaz turiga"]), 'termodinamika')
P('3.2', [s('H~2~ uchun', 3, -141.8, 'MJ kg^-1', 3), s('Izooktan uchun', 3, -44.3, 'MJ kg^-1', 5)],
 "Avval mol uchun yonish entalpiyasini hisoblang.", "Keyin molyar massaga bo'ling: solishtirma entalpiya kg uchun.", ("Vodorodning solishtirma yonish issiqligi nega katta?", ["Molyar massasi juda kichik", "Entalpiyasi katta", "Zichligi kichik"]), 'termodinamika, stexiometriya', taklif=False)
P('3.3', s('EYuK', 7, 1.21, 'V', 2), "Reaksiya Gibbs energiyasini 323.15 K uchun hisoblang.", "$E = -\\dfrac{\\Delta_rG^\\circ}{zF}$, z = 2.", ("z nimaga teng?", ["2", "4", "1"]), 'elektrokimyo, termodinamika', taklif=False,
 rub=[(1, "ΔG formulasi"), (1, "ΔG qiymati"), (1, "EYuK formulasi"), (1, "EYuK qiymati"), (3, "Oraliq hisob-kitoblar")])
P('3.4', s('η', 3, 80.19, '%', 2), "Ideal termodinamik FIK — Gibbs energiyasining entalpiyaga nisbati.", "$\\eta = \\dfrac{\\Delta_rG^\\circ}{\\Delta_fH^\\circ}$.", ("Yoqilg'i elementi FIK i Karno chegarasidan oshadimi?", ["Ha, u Karno sikliga bo'ysunmaydi", "Yo'q", "Teng"]), 'termodinamika')
P('3.5', m('Elektroliz', 7, "$W = P\\tau = 10\\ \\mathrm{MW}\\times8\\ \\mathrm{soat} = 2.88\\times10^{11}$ J; $Q = W/U = 1.44\\times10^{11}$ C; $n(\\mathrm{H_2}) = Q/(2F)$ — nazariy miqdor; o'lchangan miqdor bilan solishtirib elektroliz samaradorligi topiladi."),
 "Energiya = quvvat × vaqt.", "Zaryad = energiya/kuchlanish; keyin Faradey qonuni.", ("1 mol H₂ uchun qancha zaryad kerak?", ["2F", "F", "4F"]), 'elektrokimyo, stexiometriya', taklif=False)
P('3.6', m('Vodorod miqdori', 8, "Safar vaqti $\\tau = \\dfrac{330\\ \\mathrm{km}}{100\\ \\mathrm{km/soat}} = 11\\,880$ s; ideal ish $W = P f \\tau = 5.52\\times10^8$ J; FIK ni hisobga olib $7.75\\times10^8$ J; undan vodorod massasi hisoblanadi."),
 "Avval safar vaqtini toping.", "Quvvat × yuklanish ulushi × vaqt = kerakli ish.", None, 'termodinamika, stexiometriya', taklif=False)
P('3.7', m('Latimer diagrammalari', 6, "Kislotali muhitda: N~2~ → N~2~H~5~^+^ (−0.23 V) → NH~4~^+^ (+1.28 V).\n\nIshqoriy muhitda: N~2~ → N~2~H~4~ (−1.16 V) → NH~3~ (+0.10 V)."),
 "Har bir muhitda azotning ustun shakli qanday protonlangan?", "Kislotalida N~2~H~5~^+^ va NH~4~^+^, ishqoriyda N~2~H~4~ va NH~3~.", ("pH 0 da gidrazin qaysi shaklda?", ["N₂H₅⁺", "N₂H₄", "N₂H₃⁻"]), 'elektrokimyo', taklif=False)
P('3.8', m('Parchalanish', 10, "(i) 3N~2~H~4~(aq) → 4NH~3~(aq) + N~2~(g)\n\n(ii) N~2~H~4~(aq) → N~2~(g) + 2H~2~(g)\n\nHar ikkisi uchun $K = \\exp\\left(\\dfrac{|z|FE^\\circ}{RT}\\right)$ formulasi bilan muvozanat konstantalari hisoblanadi — ikkalasi ham juda katta, ya'ni gidrazin termodinamik jihatdan beqaror."),
 "Latimer diagrammasidagi potensiallardan foydalaning.", "Disproporsiyalanish va to'liq parchalanish — ikki xil yo'l.", ("Gidrazin termodinamik jihatdan barqarormi?", ["Yo'q, parchalanishi juda qulay", "Ha", "Faqat ishqorda"]), 'elektrokimyo, termodinamika', taklif=False)
P('3.9', m('Umumiy reaksiya', 5, "Razryadlanishda: Li(C)~n~ + Co^IV^O~2~ → LiCo^III^O~2~ + (C)~n~ (kobalt +IV dan +III ga qaytariladi, litiy oksidlanadi)."),
 "Litiy grafitdan chiqib, kobalt oksidiga interkalyatsiyalanadi.", "Kobaltning oksidlanish darajasi o'zgaradi.", ("Razryadlanishda kobalt qanday o'zgaradi?", ["+IV → +III (qaytariladi)", "+III → +IV", "O'zgarmaydi"]), 'elektrokimyo', taklif=False)
P('3.10', m('Elektrodlar', 2, "Li(C)~n~ elektrod — anod (litiy oksidlanadi); LiCoO~2~ elektrod — katod (kobalt ionlari qaytariladi)."),
 "Oksidlanish qayerda borsa — o'sha anod.", "Razryadlanishda litiy elektrod manfiy qutb.", None, 'elektrokimyo', taklif=False)
P('3.11', m('Energiya zichligi', 6, "Bitta elektron ko'chirish uchun zarur massa (C~6~ birligi + LiCoO~2~ birligi) hisoblanadi; solishtirma zaryad sig'imi $Q_m = \\dfrac{F}{M}$, EYuK ≈ 3.2 V, energiya zichligi $= Q_m\\times E$."),
 "Bitta elektronga to'g'ri keladigan formula birligi massasini toping.", "$E = E^\\circ(\\mathrm{Li_xCoO_2}) - E^\\circ(\\mathrm{Li^+/Li})$.", ("Energiya zichligi qanday hisoblanadi?", ["Solishtirma sig'im × EYuK", "F × E", "Q/M"]), 'elektrokimyo', taklif=False)
P('4.1', m('Yadro reaksiyasi', 2, "^64^Zn + ^2^H → ^64^Cu + 2^1^H (yoki ^64^Zn(d,2p)^64^Cu)"),
 "Massa va zaryad saqlanadi.", "Deyteriy yadrosi: ^2^~1~H.", None, 'yadro kimyosi')
P('4.2', m('Zarrachalar', 3, "Mis xlorido-komplekslari: Cu^2+^, [CuCl]^+^, [CuCl~2~]^0^, [CuCl~3~]^−^, [CuCl~4~]^2−^. Konsentrlangan HCl da manfiy zaryadli komplekslar ustun bo'ladi — shuning uchun anionit smolada ushlanadi."),
 "Har bir ligand bitta manfiy zaryad qo'shadi.", "Cu^2+^ ga to'rtta Cl^−^ birikkanda zaryad 2− bo'ladi.", ("Anionit nimani ushlaydi?", ["Manfiy zaryadli komplekslarni", "Kationlarni", "Neytral zarrachalarni"]), 'koordinatsion kimyo, analitik kimyo', taklif=False)
P('4.3', t("Harorat o'zgarishi", 1, "Yo'q|Ha, harorat pasayadi|Ha, harorat ko'tariladi", "Ha, harorat ko'tariladi"),
 "Konsentrlangan kislota suv bilan aralashganda nima bo'ladi?", "Erish/aralashish ekzotermik.", None, 'termodinamika')
P('4.4', m('Elyutsiya hajmlari', 4, "$V = V_0 + D_g\\cdot m_{smola}$ formulasi bilan mis va rux zarrachalari uchun elyutsiya hajmlari hisoblanadi; D~g~ larning farqi ularni ajratish imkonini beradi."),
 "Taqsimot koeffitsienti qancha katta bo'lsa, modda shuncha kech chiqadi.", "Kolonkadagi smola massasini hisobga oling.", ("D(g) katta bo'lsa, modda qachon chiqadi?", ["Kechroq", "Erta", "Farqi yo'q"]), 'analitik kimyo', taklif=False)
P('4.5', [m('Hisob', 3, "$V_{0.001}(\\mathrm{Cu}) = 69.7\\ \\mathrm{cm^3}\\times\\left(1 - 6.91\\sqrt{\\dfrac{0.125\\ \\mathrm{mm}}{130\\ \\mathrm{mm}}}\\right) = 54.8\\ \\mathrm{cm^3}$ — zonalarning kengayishi hisobga olinadi."), t('Xulosa', 2, "To'g'ri|Noto'g'ri", "To'g'ri")],
 "Zonalar kengligi zarracha o'lchami va kolonka uzunligiga bog'liq.", "V~0.999~(Zn) < V~0.001~(Cu) bo'lsa, ajratish to'liq.", ("Ajratish to'liq bo'lishi uchun nima kerak?", ["Zonalar kesishmasligi", "D(g) teng bo'lishi", "Kolonka qisqa bo'lishi"]), 'analitik kimyo', taklif=False)
P('4.6', s('$Q_{m,theor}$', 2, 3.45, 'mmol g^-1', 3), "Har bir tetraalkilammoniy guruhda bitta azot bor.", "$Q = \\dfrac{w(\\mathrm{N})}{M(\\mathrm{N})}$.", None, 'analitik kimyo')
P('4.7', s('$Q_v$', 3, 1.12, 'mmol cm^-3', 3), "Titrlash ma'lumotlaridan faol guruhlar mollarini toping.", "Suyultirishni unutmang: alikvota va kolba hajmlari.", ("Nima unutilmasligi kerak?", ["Suyultirish koeffitsienti", "Harorat", "Zichlik"]), 'analitik kimyo', taklif=False)
P('4.8', s('x', 2, 0.891, '', 2), "$x = \\dfrac{Q_v V_c}{Q_{m,theor} m_{smola}}$.", "Faol guruhlar mollarini umumiy guruhlar mollariga bo'ling.", None, 'analitik kimyo')
P('5.1', s('Zichlik', 3, 4.3, 'g cm^-3', 10), "Almandin — Fe~3~Al~2~(SiO~4~)~3~; granat tuzilishida yacheykada 8 ta formula birligi bor.", "$\\rho = \\dfrac{ZM}{N_Aa^3}$.", ("Granat yacheykasida nechta formula birligi bor?", ["8", "4", "1"]), 'kristallografiya', taklif=False)
P('5.2', m('Diagramma', 2, "[Cr^III^O~6~]~okt~: d^3^ — uchta elektron t~2g~ orbitallarida Xund qoidasiga ko'ra yakka-yakka joylashadi (yuqori spinli, S = 3/2)."),
 "Cr^III^ — d^3^.", "Oktaedrik maydonda t~2g~ pastda, e~g~ yuqorida.", ("d³ uchun nechta juftlashmagan elektron?", ["3", "1", "0"]), 'koordinatsion kimyo', taklif=False)
P('5.3', t('Kation', 1, 'Mn|Fe|Co|Ni', 'Co'),
 "Past spinli d^6^ diamagnit (t~2g~^6^), yuqori spinlisi esa to'rtta juftlashmagan elektronli.", "M^III^ uchun d^6^ — bu Co^III^.", ("Qaysi M(III) d⁶ konfiguratsiyaga ega?", ["Co³⁺", "Fe³⁺", "Mn³⁺"]), 'koordinatsion kimyo')
P('5.4', m('Konfiguratsiya', 4, "[Fe^II^O~8~]~dod~: d^6^ — dodekaedrik maydondagi sathlarga yuqori spinli (to'rtta juftlashmagan elektron) yoki past spinli (diamagnit) joylashuv; granatda yuqori spinli holat kuzatiladi."),
 "Fe^II^ — d^6^.", "Yuqori va past spinli joylashuvlar umumiy spini bilan farq qiladi.", None, 'koordinatsion kimyo', taklif=False)
P('5.5', m('Tengsizliklar', 3, "a) Yuqori spinli joylashuv: $P > E_1 - E_3$\n\nb) Past spinli joylashuv: $P < E_1 - E_3$"),
 "Elektron yuqori sathga chiqadimi yoki juftlashadimi?", "Juftlashish energiyasi sathlar farqidan katta bo'lsa — yuqori spin.", ("P katta bo'lsa qaysi holat barqaror?", ["Yuqori spinli", "Past spinli", "Ikkalasi"]), 'koordinatsion kimyo', taklif=False)
P('5.6', t('Kation', 1, 'Cr|Mn|Fe|Co|Ni', 'Ni'),
 "Dodekaedrik maydonda past spinli diamagnit bo'lishi uchun elektronlar soni mos kelishi kerak.", "M^II^ uchun berilgan sxemada bu Ni^II^ (d^8^).", None, 'koordinatsion kimyo')
P('5.7', m('Moslik', 4, "Bogemiya granati — B; uvarovit — C; ko'k sapfir — D; sitrin — A."),
 "Mineralning rangi yutilgan rangga qo'shimcha.", "Ko'k mineral qizil-sariq sohada yutadi.", None, 'spektroskopiya, koordinatsion kimyo', taklif=False)
P('5.8', t("Ko'rinishi", 1, "Qizil|Ko'k|Sariq-to'q sariq|Qora|Sariq|Ko'k-yashil|Binafsha|Oq", "Qora"),
 "Granat ko'k-yashil nurni yutadi.", "Faqat shu nur tushsa, qaytariladigan nur qolmaydi.", ("Modda tushayotgan yagona nurni yutsa, qanday ko'rinadi?", ["Qora", "Oq", "O'z rangida"]), 'spektroskopiya')
P('5.9', s('p', 2, 3.33, '%', 2), "Zaryad balansi: Ti^IV^ ning kirishi boshqa o'rindagi zaryadni muvozanatlashi kerak.", "5% × 2 = p × 3.", None, 'kristallografiya, stexiometriya')
P('5.10', m('Diagrammalar', 5, "[Fe^III^O~6~]~okt~: d^5^ yuqori spinli — t~2g~^3^e~g~^2^. [Fe^III^O~4~]~tet~: d^5^ yuqori spinli — e^2^t~2~^3^. Ikkalasida ham beshta juftlashmagan elektron."),
 "Fe^III^ — d^5^.", "Tetraedrik maydonda ajralish kichikroq (Δ~tet~ = 4/9 Δ~okt~), shuning uchun har doim yuqori spin.", ("Tetraedrik komplekslar odatda qanday spinli?", ["Yuqori spinli", "Past spinli", "Diamagnit"]), 'koordinatsion kimyo', taklif=False)
P('5.11', m('Hisob', 7, "Berilgan d–d o'tish energiyalaridan: Δ~okt~ = 11 000 cm^−1^, Δ~tet~ = 22 000 cm^−1^ emas — aksincha, oktaedrik xromofor uchun birinchi o'tish 11 000 cm^−1^, tetraedriki 22 000 cm^−1^; bundan P ning kattaligi ikkala Δ dan ham katta ekani kelib chiqadi (yuqori spinli holat)."),
 "Yuqori spinli holat P > Δ bo'lganda barqaror.", "Berilgan spektral o'tishlardan Δ larni baholang.", None, 'koordinatsion kimyo, spektroskopiya', taklif=False)
P('5.12', m('Joylashuv', 3, "A o'rni — Y^III^ (eng yirik kation, dodekaedrik); B o'rni — Al^III^ (oktaedrik); Si o'rni — Al^III^ (tetraedrik)."),
 "Koordinatsion son qancha katta bo'lsa, kation shuncha yirik bo'lishi kerak.", "Y^III^ Al^III^ dan ancha yirik.", ("Eng yirik kation qaysi o'rinni egallaydi?", ["Dodekaedrik (A)", "Tetraedrik (Si)", "Oktaedrik (B)"]), 'kristallografiya', taklif=False)
P('5.13', [s('x', 1, 2.85, ''), s('y', 1, 0.15, '')], "Itriy atomlarining 5% i seriy bilan almashgan.", "Y~3~ dan 5% — 0.15.", None, 'kristallografiya, stexiometriya')
P('5.14', m('Tenglama', 6, "3(1−0.05)·½Y~2~O~3~ + 5·½Al~2~O~3~ + 3·0.05CeO~2~ + H~2~ → Y~2.85~Ce~0.15~Al~5~O~12~ + H~2~O (H~2~ Ce^IV^ ni Ce^III^ gacha qaytaradi)."),
 "CeO~2~ da seriy +IV, YAG da esa +III.", "Vodorod qaytaruvchi vazifasini bajaradi va suv hosil bo'ladi.", ("H₂ atmosferasi nima uchun kerak?", ["Ce(IV) ni Ce(III) ga qaytarish uchun", "Erituvchi sifatida", "Haroratni oshirish uchun"]), 'elementlar kimyosi, stexiometriya', taklif=False)
P('5.15', t('Kation', 1, 'Er^3+^|Sm^3+^|Tm^3+^|Pr^3+^|Yb^3+^|Nd^3+^|Tb^3+^', 'Er^3+^'),
 "Ko'k nur ≈ 450–490 nm.", "$\\tilde\\nu = 1/\\lambda$: 21 277 cm^−1^ ≈ 470 nm.", ("470 nm qaysi to'lqin soniga mos?", ["≈21 300 cm⁻¹", "≈16 700 cm⁻¹", "≈9 700 cm⁻¹"]), 'spektroskopiya')
P('5.16', s('λ', 1, 470, 'nm', 2), "$\\lambda = \\dfrac{1}{\\tilde\\nu}$.", "21 277 cm^−1^ ni metrga o'tkazing.", None, 'spektroskopiya')
P('5.17', t("Ko'rinishi", 1, "Qizil|Ko'k|Sariq-to'q sariq|Qora|Sariq|Ko'k-yashil|Binafsha|Oq", "Ko'k-yashil"),
 "Faqat fotolyuminessensiya hisobga olinadi.", "Granatdagi xromoforlar ko'k-yashil sohada nur chiqaradi.", None, 'fotokimyo')
P('6.1', m('A–E', 8, "A — koprin (qo'ziqorindagi aminokislota hosilasi) gidrolizidan hosil bo'ladigan 1-aminotsiklopropanol; B–E — uning parchalanish va oksidlanish mahsulotlari (rasmiy yechimda tuzilishlar chizma bilan berilgan)."),
 "Koprin gidrolizlanganda siklopropanol hosilasi chiqadi.", "Hosil bo'lgan modda atsetaldegiddegidrogenazani ingibirlaydi.", ("Koprin qanday ta'sir qiladi?", ["Atsetaldegiddegidrogenazani ingibirlaydi", "Spirtni parchalaydi", "Fermentni faollashtiradi"]), 'biokimyo, organik sintez', taklif=False)
P('6.2', m('F', 4, "**F** — ferment faol markazidagi sistein tioli bilan kovalent bog'langan (siklopropanon gidrati orqali) ingibirlangan ferment."),
 "Ingibirlanish kovalent — faol markazdagi SH guruhi bilan.", "Siklopropanon gidrati elektrofil sifatida ishlaydi.", ("Fermentning qaysi guruhi hujum qiladi?", ["Sistein tioli (–SH)", "Lizin amini", "Serin OH"]), 'biokimyo, mexanizm', taklif=False)
P('6.3', m('G va H', 4, "**G** — disulfiram (antabus) ning parchalanish mahsuloti; **H** — besh uglerodli birikma (dietilditiokarbamat hosilasi)."),
 "Antabus — disulfiram.", "H beshta uglerod atomini saqlaydi.", None, 'biokimyo, organik sintez', taklif=False)
P('6.4', t('I reagentlari', 3, "m-xlorperoksibenzoy kislota|Zn/CH~3~COOH|NaBH~4~|I~2~|issiq konsentrlangan H~2~SO~4~|K~2~CO~3~, H~2~O|AlCl~3~", "I~2~"),
 "Tiolni disulfidga aylantirish kerak.", "Yod yumshoq oksidlovchi sifatida tiollarni disulfidga bog'laydi.", ("2 RSH → RSSR uchun qaysi reagent?", ["I₂", "NaBH₄", "AlCl₃"]), 'organik sintez')
P('6.5', m('J', 4, "**J** — disulfiram bilan ingibirlangan ferment: faol markazdagi sistein tioli disulfid bog'i orqali dietilditiokarbamat qoldig'i bilan bog'langan."),
 "Disulfiram tiol-disulfid almashinuviga kirishadi.", "Natijada ferment faol markazi bloklanadi.", None, 'biokimyo, mexanizm', taklif=False)
P('6.6', m('K–M', 6, "**K**–**M** — giromitrin (qo'ziqorin toksini) ning gidroliz mahsulotlari: atsetaldegid metilgidrazoni, metilgidrazin va mos karbonil birikma."),
 "Giromitrin — gidrazon hosilasi.", "Gidrolizda metilgidrazin ajraladi.", ("Giromitrin gidrolizida qaysi zaharli modda chiqadi?", ["Metilgidrazin", "Metanol", "Formaldegid"]), 'biokimyo, organik sintez', taklif=False)
P('6.7', s('KIE', 16, 1.1166, '', 2), "Izotop effekti nol nuqta energiyalari farqidan kelib chiqadi.", "$\\mathrm{KIE} = \\exp\\left(\\dfrac{\\Delta E_{ZPE}}{k_BT}\\right)$; tebranish to'lqin sonlaridan ZPE larni hisoblang.", ("KIE nimaga bog'liq?", ["Nol nuqta energiyalari farqiga", "Massalar nisbatiga", "Haroratga emas"]), 'kinetika, spektroskopiya', taklif=False)
P('6.8', t('Tezlikni belgilovchi bosqich', 3, "Suvning protonlangan amid guruhiga nukleofil hujumi|C−N bog'ining uzilishi|Giromitrin molekulasining protonlanishi", "Suvning protonlangan amid guruhiga nukleofil hujumi"),
 "Izotop almashinuvi tezlikka ta'sir qilmagan.", "Demak tezlikni belgilovchi bosqichda C–N bog'i uzilmaydi.", ("KIE kichik bo'lsa, nima haqida xulosa chiqariladi?", ["Shu bog' sekin bosqichda uzilmaydi", "Reaksiya tez", "Izotop yo'q"]), 'kinetika, mexanizm')
P('7.1', m('A–D', 12, "**A** — polihidroksi birikma (bitta molekulasi **B** ning ikkita molekulasi bilan reaksiyaga kirishadi); **B**–**D** — benzil himoyali oraliq mahsulotlar (barcha birlamchi OH guruhlar benzil bilan himoyalangan)."),
 "Benzil guruhi birlamchi OH larni himoyalaydi.", "Stereokimyo saqlanadi.", ("Bn himoyasi qanday kiritiladi?", ["BnBr/asos", "H₂/Pd", "Kislota"]), 'organik sintez, stereokimyo', taklif=False)
P('7.2', m('3 ning muqobili', 2, "**3** o'rnida xuddi shu reaksiyalar ketma-ketligida bir xil **2** diolni beradigan simmetrik boshlang'ich modda ishlatilishi mumkin (masalan, mos epoksid yoki simmetrik diol hosilasi)."),
 "Mahsulot simmetrik — demak boshlang'ich modda ham simmetrik bo'lishi mumkin.", "Simmetriya tufayli ikki yo'l bir xil mahsulotga olib keladi.", None, 'organik sintez', taklif=False)
P('7.3', m('E–I', 15, "**E**–**H** — MMT (4-metoksitritil) va boshqa himoya guruhlari bilan ketma-ket hosilalar; **I** — mezilat (MsO–) hosilasi, keyingi nukleofil almashinish uchun tayyorlangan."),
 "MMT — kislotaga sezgir himoya guruhi.", "Mezilat yaxshi chiquvchi guruh beradi.", ("MsCl nima uchun ishlatiladi?", ["OH ni chiquvchi guruhga aylantirish", "Himoyalash", "Oksidlash"]), 'organik sintez', taklif=False)
P('7.4', m('J–L', 9, "**J** — fosfit yoki dialkilfosfonat tuzi; **K** — qayta eterifikatsiyadan hosil bo'lgan dietilfosfonat; **L** — fosfonat fragmentli oraliq mahsulot."),
 "Fosfonatlar P(OR)~3~ dan olinadi.", "Mixaelis–Arbuzov qayta guruhlanishi.", ("P(OR)₃ + RX qanday reaksiya beradi?", ["Mixaelis–Arbuzov (fosfonat)", "Vittig", "Aldol"]), 'organik sintez', taklif=False)
P('7.5', m('M, N, O, P', 11, "**M** va **N** — ikki izomer (sitozin azotining turli holatida alkillangan); **O** — benzil himoyasi olib tashlangan mahsulot; **P** — sitozinning aromatik tautomeri (amino-shakli)."),
 "Sitozin bir nechta azot bo'yicha alkillanishi mumkin.", "Aromatik tautomer — amino shakli (imino emas).", ("Sitozinning barqaror tautomeri?", ["Amino-shakl", "Imino-shakl", "Enol"]), 'organik sintez, biokimyo', taklif=False)
P('7.6', m('Q va R', 6, "**Q** — siklogeksadiendan ajralgan benzol; **R** — himoya guruhidan ajralgan toluol (yoki mos aromatik birikma)."),
 "Gidrogenoliz paytida benzil guruhi toluol holida ajraladi.", "Birkh tipidagi qaytarilishda siklogeksadien benzolga aylanadi.", ("Bn himoyasi olinganda qaysi yon mahsulot chiqadi?", ["Toluol", "Benzoy kislota", "Fenol"]), 'organik sintez', taklif=False)
P('8.1', m('A–D', 12, "**A**–**D** — kariofillen sintezidagi oraliq mahsulotlar; A → **2** o'zgarishida sililketen atsetal hosil bo'lib, Ireland–Klaysen qayta guruhlanishiga uchraydi (stereokimyo saqlanadi)."),
 "Sililketen atsetal — Klaysen qayta guruhlanishining boshlang'ich shakli.", "[3,3]-sigmatrop qayta guruhlanish yangi C–C bog'ini beradi.", ("Ireland–Klaysen nima beradi?", ["γ,δ-to'yinmagan kislota/efir", "Keton", "Epoksid"]), 'organik sintez, stereokimyo', taklif=False)
P('8.2', m('E, F, G', 9, "**E** — epoksidlovchi reagent (*m*-CPBA); **F** va **G** — epoksid va undan hosil bo'ladigan oraliq mahsulotlar; *trans*-siklookten hosil qilish uchun stereokimyo muhim."),
 "Alkenni epoksidlash uchun peroksikislota kerak.", "*trans*-Siklookten — qo'sh bog'ni sig'dira oladigan eng kichik halqa.", ("Alken + m-CPBA nima beradi?", ["Epoksid", "Diol", "Keton"]), 'organik sintez, stereokimyo', taklif=False)
P('8.3', m('Enantiomer', 2, "*trans*-Siklookten (**4**) planar xirallikka ega — uning enantiomeri qo'sh bog'ning halqaga nisbatan teskari burilishi bilan hosil bo'ladi."),
 "*trans*-Siklookten stereomarkazsiz bo'lsa ham xiral.", "Bu planar xirallik.", ("trans-Siklooktenning xirallik turi?", ["Planar xirallik", "Markaziy xirallik", "Aksial xirallik"]), 'stereokimyo', taklif=False)
P('8.4', m('Ha + Hb, I, Ja + Jb', 12, "**Ha** va **Hb** — endotsiklik qo'sh bog'ning *sin*-gidratlanishidan hosil bo'lgan diastereomer spirtlar; **I** — oraliq mahsulot; **Ja** va **Jb** — keyingi diastereomer juftlik."),
 "β-Kariofillenda endotsiklik qo'sh bog' halqa kuchlanishi tufayli faolroq.", "Gidroborlash-oksidlash *sin*-qo'shilish beradi.", ("Gidroborlash-oksidlash qanday qo'shiladi?", ["sin, Markovnikovga zid", "anti", "Markovnikov bo'yicha"]), 'organik sintez, stereokimyo', taklif=False)
P('8.5', m('Ka va Kb', 6, "**Ka** va **Kb** — izokariofillen (**5**) dan hosil bo'lgan diastereomerlar juftligi: bu holda ekzotsiklik qo'sh bog' faolroq bo'lib chiqadi."),
 "Izokariofillenda qo'sh bog'larning reaksion qobiliyati teskari.", "Shuning uchun boshqa qo'sh bog' reaksiyaga kirishadi.", None, 'organik sintez, stereokimyo', taklif=False)
P('8.6', m('L va M', 6, "**L** va **M** — izotop bilan nishonlangan β-kariofillen analoglarini sintez qilishdagi oraliq mahsulotlar."),
 "Nishonlangan birikmalar mexanizmni tekshirish uchun kerak.", "Nishon sintez davomida saqlanadi.", None, 'organik sintez', taklif=False)
P('8.7', m('O, Pa, Qa', 9, "**O** — protonlangan oraliq mahsulot; **Pa** — birlamchi karbokation; **Qa** — uglerod–uglerod bog'ining uzilishi bilan qayta guruhlangan kation, u deprotonlanib **7a** ni beradi."),
 "Karbokation qayta guruhlanib barqarorroq shaklga o'tadi.", "Halqaning C–C bog'i siljiydi.", ("Karbokation nega qayta guruhlanadi?", ["Barqarorroq kation hosil bo'lishi uchun", "Halqa kichrayishi uchun", "Zaryadni yo'qotish uchun"]), 'mexanizm, organik sintez', taklif=False)
P('8.8', m('Na + Nb', 7, "**Na** va **Nb** — **Pa**/**Pb** kationlarining gidratlanishidan hosil bo'lgan diastereomer spirtlar (suv to'g'ri karbokation oraliq mahsulotiga to'g'ri regio-yo'nalishda hujum qiladi)."),
 "Suv kationga hujum qiladi.", "Qaysi kationga va qaysi tomondan hujum qilishi mahsulotni belgilaydi.", None, 'mexanizm, stereokimyo', taklif=False)
