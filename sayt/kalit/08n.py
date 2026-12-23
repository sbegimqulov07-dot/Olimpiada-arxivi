MANBA = "Masalalar va yechimlar bitta manbadan — 40-IChO (Budapesht) rasmiy to'plamining o'zbekcha tarjimasidan."
P('1.a', m('Kislota turi', 4, "Har qanday **bir asosli kuchli kislota** (HCl, HBr, HI, HNO~3~, HClO~4~) qabul qilinadi. HF qabul qilinmaydi (u kuchsiz kislota)."),
 "O'n marta suyultirishda pH ning bir birlikka o'zgarishi nimani bildiradi?", "Kuchli kislotada $[\\mathrm{H^+}] = c$, demak $\\log$ bo'yicha pH chiziqli o'zgaradi.", ("HF nega qabul qilinmaydi?", ["U kuchsiz kislota", "U juda kuchli", "U ikki asosli"]), 'kislota-asos muvozanati', taklif=False)
P('1.b', t("Sulfat kislota bo'lishi mumkinmi?", 2, "Ha|Yo'q", "Yo'q"),
 "Birinchi dissotsilanish bosqichi to'liq boradi.", "Shuning uchun suyultirishda pH kuchli kislotadagidek o'zgaradi — bu ikkinchi bosqichga bog'liq emas.", None, 'kislota-asos muvozanati')
P('1.c', [t("Sirka kislota bo'lishi mumkinmi?", 1, "Ha|Yo'q", "Ha"), s('pH', 3, 6.25, '', 2)],
 "Juda suyultirilgan eritmada suvning dissotsilanishi ham hisobga olinadi.", "Konsentratsiya 5.64·10^−7^ mol/dm^3^ atrofida chiqadi.", ("Juda suyultirilgan kuchsiz kislota eritmasida nima hisobga olinadi?", ["Suvning dissotsilanishi", "Faqat kislota", "Harorat"]), 'kislota-asos muvozanati', taklif=False)
P('1.d', [t("EDTA bo'lishi mumkinmi?", 1, "Ha|Yo'q", "Ha"), s('$c_{EDTA}$', 1, 0.0071, 'mol dm^-3', 3)],
 "EDTA — to'rt asosli kislota; 3- va 4-bosqichlarni e'tiborsiz qoldiring.", "Material balans va zaryad balansini yozing.", None, 'kislota-asos muvozanati', taklif=False)
P('2.a', m('A–H', 18, "**A** — naftalin; **B** — dekalin (dekagidronaftalin); keyingi oraliq mahsulotlar orqali **H** — **azulen**.\n\nTo'liq tuzilishlar rasmiy yechim rasmida (har biri 2 ball, F uchun 4 ball)."),
 "A — yaxshi ma'lum aromatik uglevodorod; C natriy bilan gaz ajratadi (spirt).", "^13^C YaMR da D va E da faqat ikki xil CH~2~ guruh bor — yuqori simmetriya.", ("Azulen nechta halqadan iborat?", ["Besh va yetti a'zoli halqa", "Ikki olti a'zoli", "Olti va besh a'zoli"]), 'organik sintez', taklif=False)
P('3.a', m('A va B', 6, "**A** — vinpocetin sintezidagi oraliq mahsulot; **B** — **vinpocetin** (apovinkamin etil efiri). Tuzilishlar rasmiy yechim rasmida."),
 "Vinpocetin — vinkamin hosilasi (indol alkaloidi).", "Halqa tizimi eburnamonin skeletiga asoslanadi.", None, 'organik sintez, biokimyo', taklif=False)
P('3.b', m('C, D, E, F metabolitlari', 6, "To'rtta metabolit tuzilishi rasmiy yechim rasmida.\n\nBaholash: **D** da yangi xiral markaz atrofidagi ikkala stereoizomer ham qabul qilinadi; **E** da OH guruh uchun barcha aromatik holatlar qabul qilinadi."),
 "Metabolizmda gidrolizlanish, gidroksillanish va oksidlanish boradi.", "Efir guruhining gidrolizi birinchi metabolitni beradi.", ("Efir guruhi organizmda avvalo nima bo'ladi?", ["Gidrolizlanadi", "Oksidlanadi", "Qaytariladi"]), 'biokimyo, organik kimyo', taklif=False)
P('3.c', m('Regioselektivlik', 6, "**B** dan **E** ning hosil bo'lishi elektrofil mexanizm bo'yicha boradi (aromatik halqaga elektrofil hujum).\n\n**B** dan **D** ning hosil bo'lishi ham regioselektiv, ham stereoselektiv — yangi stereomarkaz halqaning ma'lum bir tomonidan hosil bo'ladi."),
 "Aromatik gidroksillanish elektrofil o'rin olish sifatida boradi.", "Halqaning qaysi tomoni ochiqroq ekanini ko'rib chiqing.", None, 'organik mexanizm, stereokimyo', taklif=False)
P('4.a', m('Mahsulotlar', 4, "Kislotali sharoitda (H^+^, CH~3~OH) nukleofil **ko'proq o'rinbosarli** uglerodga hujum qiladi; asosli sharoitda (NaOCH~3~) esa **kamroq o'rinbosarli** uglerodga. Tuzilishlar rasmiy yechim rasmida."),
 "Epoksidning ochilish joyi muhitga bog'liq.", "Kislotali muhitda oraliq holat karbokationga yaqin.", ("Asosli muhitda nukleofil qaysi uglerodga hujum qiladi?", ["Kamroq to'silganiga", "Ko'proq o'rinbosarliga", "Farqi yo'q"]), 'organik mexanizm', taklif=False)
P('4.b', m('Mahsulot', 4, "Tiolat epoksidni ochib, hosil bo'lgan alkoksid qo'shni epoksid/guruh bilan ichki reaksiyaga kirishadi va **1,4-dioksan** hosilalarini (kislorod atomlari 1,4-holatlarda joylashgan olti a'zoli to'yingan halqalar) beradi."),
 "Ochilishdan keyin hosil bo'lgan alkoksid nukleofil bo'lib qoladi.", "Ichki molekulyar hujum halqa hosil qiladi.", None, 'organik mexanizm', taklif=False)
P('4.c', m('Reaktiv va mahsulot', 6, "(*S*)-2-metiloksirandan boshlanganda mahsulot stereokimyosi saqlanadi: hujum kamroq to'silgan uglerodga borgani uchun stereomarkaz konfiguratsiyasi o'zgarmaydi (reaktiv — 2 ball, mahsulot — 2 ball, stereokimyo — 2 ball)."),
 "Hujum qaysi uglerodga borsa, o'sha uglerodda konfiguratsiya teskari bo'ladi.", "Stereomarkaz hujum qilinmagan uglerod bo'lsa, konfiguratsiya saqlanadi.", None, 'stereokimyo', taklif=False)
P('4.d', m('Stereoizomerlar', 6, "(*R*)-1,2-epoksi-2-metilbutandan uch xil mahsulot: **R,R**, **S,S** va **R,S (mezo)** (har bir stereoizomer uchun 2 ball)."),
 "Ikkita stereomarkaz hosil bo'ladi.", "Mezo-shakl ichki simmetriya tekisligiga ega.", ("Mezo-birikma optik faolmi?", ["Yo'q", "Ha", "Qisman"]), 'stereokimyo', taklif=False)
P('4.e', m('Rasemik boshlang\'ich modda', 6, "Rasemik epoksiddan boshlanganda mahsulotlar ham rasemik aralashma bo'ladi — ya'ni enantiomerlar teng nisbatda, mezo-shakl esa optik faol bo'lmaydi (tuzilishlar rasmiy yechimda)."),
 "Rasemik boshlang'ich modda xiral bo'lmagan sharoitda rasemik mahsulot beradi.", "Diastereomerlar nisbati esa o'zgarishi mumkin.", None, 'stereokimyo', taklif=False)
P('5.a', m('A–F', 42, "| **A** Ba(NO~2~)~2~ | **B** (NH~4~)~2~SO~4~ | **C** BaSO~4~ |\n|---|---|---|\n| **D** BaO | **E** BaCO~3~ | **F** BaO~2~ |\n\n(A va B ning ikkalasi ham to'g'ri aniqlansa, 25 bonus ball beriladi.)"),
 "Bariy tuzlarining eruvchanligi kalit beradi.", "BaSO~4~ — amalda erimaydigan oq cho'kma.", ("Qaysi bariy tuzi suvda amalda erimaydi?", ["BaSO₄", "BaCl₂", "Ba(NO₃)₂"]), 'analitik kimyo, elementlar kimyosi', taklif=False)
P('5.b', m('Tenglamalar', 20, "Asosiy tenglamalar:\n\nBaO~2~ + 2I^−^ + 4H^+^ = Ba^2+^ + I~2~ + 2H~2~O — 4 ball\n\nBaCO~3~ = BaO + CO~2~ — 1 ball\n\nNH~4~^+^ + OH^−^ = NH~3~ + H~2~O — 1 ball\n\n(To'liq ro'yxat rasmiy yechimda; kation noto'g'ri aniqlansa ham, tenglamalar izchil bo'lsa qisman ball beriladi.)"),
 "Peroksid yodid ionini oksidlaydi.", "Karbonat qizdirilganda parchalanadi.", None, 'elementlar kimyosi', taklif=False)
P('6.a', s("A turdagi bo'shliqlar soni", 3, 2, ''), "Dodekaedrlarning ichki fazosi — A turdagi bo'shliq.", "Elementar yacheykada ikkita dodekaedr bor.", None, 'kristallokimyo')
P('6.b', s('Suv molekulalari soni', 5, 46, ''),
 "Dodekaedrlar va yoqlardagi molekulalarni alohida sanang.", "46 = 20×2 (dodekaedrlar) + 6×2/2 (yoqlar).", None, 'kristallokimyo')
P('6.c', s('Suv : mehmon nisbati', 3, 5.75, '', 1),
 "Bo'shliqlar soni mehmon molekulalar soniga teng.", "46 : 8 = 5.75.", ("Yacheykada nechta bo'shliq bor?", ["8 (2 ta A + 6 ta B)", "6", "46"]), 'kristallokimyo')
P('6.d', s('Metan gidratining zichligi', 6, 0.962, 'g cm^-3', 2),
 "Yacheyka hajmi 1.182^3^ nm^3^ = 1.651 nm^3^.", "Yacheykada 8 ta metan va 46 ta suv bor (957 g/mol).", None, 'kristallokimyo')
P('6.e', [s("Suv : xlor nisbati", 6, 7.68, '', 2), m("Qaysi bo'shliqlar band?", 0, "Faqat kattaroq **B** turdagi oltita bo'shliqda xlor bo'lishi kutiladi.")],
 "Zichlikdan yacheyka massasini toping.", "Massadan xlor molekulalari sonini hisoblang (≈6).", None, 'kristallokimyo', taklif=False)
P('6.f', m("Bo'shliqlar radiusi", 6, "Metanning radiusi ≈ 37 + 77 + 120 = **234 pm** — u ikkala bo'shliqqa ham sig'adi.\n\nXlor molekulasining radiusi ≈ 180 + 99 = **279 pm** — u faqat **B** ga sig'adi.\n\nDemak: 234 pm < r(**A**) < 279 pm va 279 pm < r(**B**)."),
 "Kovalent va bog'lanmagan (van-der-Vaals) radiuslarni qo'shing.", "Qaysi mehmon qaysi bo'shliqqa sig'ishiga qarab chegaralarni qo'ying.", ("Nega xlor faqat B ga sig'adi?", ["U metandan kattaroq", "U og'irroq", "U qutbli"]), 'kristallokimyo', taklif=False)
P('6.g', m('Termodinamik kattaliklar ishorasi', 10, "| Kattalik | Ishora |\n|---|---|\n| ΔG~m~(1) | + |\n| ΔG~m~(2) | − |\n| ΔH~m~(1) | − |\n| ΔH~m~(2) | − |\n\nTaqqoslashdan: $T(\\Delta S_m(2) - \\Delta S_m(1)) > \\Delta H_m(2) - \\Delta H_m(1)$ — chap tomoni manfiy kattalik."),
 "4 °C da qaysi jarayon o'z-o'zidan boradi?", "Gidrat hosil bo'lishi tartibni oshiradi, demak ΔS manfiy.", None, 'termodinamika', taklif=False)
P('7.a', m('Tenglamalar', 2, "MnO~2~ + 2SO~2~ → Mn^2+^ + S~2~O~6~^2−^\n\nMnO~2~ + SO~2~ → Mn^2+^ + SO~4~^2−^"),
 "SO~2~ ikki xil mahsulotga oksidlanishi mumkin.", "Ditionat (S~2~O~6~^2−^) ikkita oltingugurtdan iborat.", None, 'elementlar kimyosi', taklif=False)
P('7.b', m('Tenglama', 1, "MnS~2~O~6~ + Na~2~CO~3~ → Na~2~S~2~O~6~ + MnCO~3~"),
 "Marganes karbonat kam eriydi.", "Almashinish reaksiyasi boradi.", None, 'elementlar kimyosi', taklif=False)
P('7.c', m('Tarkib va parchalanish', 4, "Formula: **Na~2~S~2~O~6~·2H~2~O**\n\n130 °C: Na~2~S~2~O~6~·2H~2~O → Na~2~S~2~O~6~ + 2H~2~O\n\n300 °C: Na~2~S~2~O~6~ → Na~2~SO~4~ + SO~2~"),
 "Massa yo'qotilishining birinchi bosqichi — kristallizatsion suv.", "Yuqori haroratda ditionat disproporsiyalanadi.", ("130 °C da nima yo'qoladi?", ["Kristallizatsion suv", "SO₂", "Na₂O"]), 'elementlar kimyosi', taklif=False)
P('7.d', m('Tenglama', 2, "S~2~O~6~^2−^ + Br~2~ + 2H~2~O → 2SO~4~^2−^ + 2Br^−^ + 4H^+^"),
 "Brom ditionatni sulfatgacha oksidlaydi.", "Muhitni tenglashtirishda suv va H^+^ ishlating.", None, 'elektrokimyo', taklif=False)
P('7.e', [m('Tartiblar', 3, "Br~2~ bo'yicha **0**, H^+^ bo'yicha **1**, S~2~O~6~^2−^ bo'yicha **1**; tezlik qonuni: $r = k[\\mathrm{S_2O_6^{2-}}][\\mathrm{H^+}]$"), s('k', 1, 2.56e-5, 'dm^3 mol^-1 s^-1', 3)],
 "Brom bo'yicha nol tartib — u tezlikni belgilovchi bosqichdan keyin kirishadi.", "Tezlikni belgilovchi bosqich — kislotali parchalanish.", ("Brom bo'yicha nol tartib nimani anglatadi?", ["U tezlik belgilovchi bosqichdan keyin reaksiyaga kirishadi", "U katalizator", "U ortiqcha"]), 'kinetika', taklif=False)
P('7.f', m('Zarra va reaksiya', 5, "Zarra: **SO~2~** (yoki H~2~SO~3~) — 3 ball (HSO~3~^−^ yoki SO~3~^2−^ uchun 2 ball).\n\nReaksiya: S~2~O~6~^2−^ + H^+^ → HSO~4~^−^ + SO~2~"),
 "Yangi yutilish polosasi oltingugurt(IV) zarrachasiga tegishli.", "Ditionat kislotali muhitda parchalanadi.", None, 'spektroskopiya, kinetika', taklif=False)
P('7.g', [s('$k_{obs}$', 2, 1.79e-5, 's^-1', 3), m('Tezlikni belgilovchi bosqich', 4, "S~2~O~6~^2−^ + H^+^ → HSO~4~^−^ + SO~2~")],
 "$t_{1/2}$ = 10 soat 45 daqiqa = 3.87·10^4^ s.", "$k_{obs} = \\ln 2/t_{1/2}$.", None, 'kinetika', taklif=False)
P('7.h', [m('Tenglamalar', 4, "Ortish: 2H~4~IO~6~^−^ + 7S~2~O~6~^2−^ + 2H~2~O + 2H^+^ → 14HSO~4~^−^ + I~2~\n\n(Kamayish sohasi uchun tegishli tenglama rasmiy yechimda.)"), m('Qiyaliklar nisbati', 3, "1 : −7 — bu nisbat bevosita stexiometriyani aks ettiradi.")],
 "Periodat ditionatni oksidlaydi.", "Yod hosil bo'lishi va sarflanishini alohida ko'rib chiqing.", None, 'analitik kimyo, kinetika', taklif=False)
P('8.a', m('Xlorid ioni konsentratsiyasi', 3, "$$[\\mathrm{Cl^-}] = 10^{-(E + 32.2\\ \\mathrm{mV})/59.1\\ \\mathrm{mV}}$$"),
 "Ion-selektiv elektrod Nernst tenglamasiga bo'ysunadi.", "25 °C da qiyalik 59.1 mV/dekada.", ("Bir zaryadli ion uchun Nernst qiyaligi?", ["59.1 mV", "29.6 mV", "118 mV"]), 'elektrokimyo, analitik kimyo', taklif=False)
P('8.b', m('Ce^3+^ konsentratsiyasi', 2, "$$[\\mathrm{Ce^{3+}}] = \\dfrac{A_{295\\ \\mathrm{nm}}}{35.2\\ \\mathrm{dm^3\\,mol^{-1}}}$$ (l = 1 cm)"),
 "Buger–Lambert–Ber qonuni: $A = \\varepsilon cl$.", "ε(Ce^3+^) = 35.2 dm^3^mol^−1^cm^−1^.", None, 'spektroskopiya', taklif=False)
P('8.c', [s('$A_{295}$', 2, 0.352, '', 2), m('E', 1, "[Cl^−^] = 3·0.0100 = 0.0300 mol/dm^3^ ga mos kuchlanish (Nernst tenglamasidan hisoblanadi).")],
 "CeCl~3~ da har bir Ce^3+^ ga uchta Cl^−^ to'g'ri keladi.", "HCl ham xlorid ioni beradi — uni ham qo'shing.", None, 'analitik kimyo')
P('8.d', m('Mahsulotlar', 4, "Yoritilgan namunada hosil bo'lishi mumkin bo'lganlar: **HCl, Cl~2~** (shuningdek O~3~, ClO~2~) — indikator oksidlanmagani uchun kuchli oksidlovchilar hosil bo'lmagan."),
 "Indikator rangining o'zgarmagani nimani ko'rsatadi?", "Kuchli oksidlovchi mahsulot yo'q.", None, 'fotokimyo', taklif=False)
P('8.e', m("O'zgarish tezligi", 3, "d[Ce^3+^]/dt = d[Cl^−^]/dt = d[H^+^]/dt = **0** — uchala konsentratsiya ham sezilarli o'zgarmagan ([H^+^] = [Cl^−^] − 3[Ce^3+^])."),
 "Jadvaldagi A va E qiymatlari vaqt bo'yicha o'zgarmaydi.", "Demak konsentratsiyalar ham o'zgarmagan.", None, 'analitik kimyo', taklif=False)
P('8.f', m('Yutilgan nur ulushi', 2, "A = 2400 dm^3^mol^−1^cm^−1^ × 5 cm × 0.0100 M = 120 ⇒ yutilish amalda **100 %** ((100 − 10^−118^) %)."),
 "Optik zichlikni hisoblang.", "A = 120 — bu nihoyatda katta yutilish.", ("A = 120 bo'lsa, nurning qancha qismi o'tadi?", ["Amalda hech qanchasi", "Yarmi", "Hammasi"]), 'spektroskopiya', taklif=False)
P('8.g', [s('Gaz miqdori', 3, 3.3e-4, 'mol', 15), m('Gazlar va reaksiya', 5, "Gazlar: **H~2~ va O~2~**\n\n$$\\mathrm{2\\,H_2O \\xrightarrow{h\\nu} 2\\,H_2 + O_2}$$")],
 "Parsial bosim ortishi 11910 Pa.", "$n = p_{parsial}V/(RT)$.", None, 'fotokimyo, gaz qonunlari', taklif=False)
P('8.h', s('Oxirgi bosim', 2, 104740, 'Pa', 1),
 "24 soat to'ldirilganda kamera suv bug'iga to'yinadi.", "To'yingan suv bug'i bosimini qo'shing.", None, 'gaz qonunlari')
P('8.i', s('Kvant unumi', 3, 0.016, '', 10),
 "Jami 3.3·10^−4^ mol gaz: 2.2·10^−4^ mol H~2~ va 1.1·10^−4^ mol O~2~.", "Uni yutilgan fotonlar miqdoriga (6.87·10^−3^ mol) bo'ling (gaz hosil bo'lishi bo'yicha 0.048 ham qabul qilinadi).", None, 'fotokimyo', taklif=False)
P('9.a', [s('$E^\\circ_4$', 6, 1.26, 'V', 2), s('$E^\\circ_5$', 6, 0.550, 'V', 2)],
 "Potensiallarni to'g'ridan-to'g'ri qo'shib bo'lmaydi — Gibbs energiyalari orqali birlashtiring.", "$E_4^\\circ = \\dfrac{3E_2^\\circ - E_1^\\circ}{2}$; $E_5^\\circ = E_3^\\circ + \\dfrac{0.059}{2}\\lg\\dfrac{1}{K_1}$.", ("Nega potensiallar to'g'ridan-to'g'ri qo'shilmaydi?", ["Elektronlar soni har xil", "Harorat farq qiladi", "Ular manfiy"]), 'elektrokimyo', taklif=False)
P('9.b', m('Birikmalar va izomerlanish', 12, "Mumkin bo'lgan birikmalar: **TlI, TlI~3~, TlI~5~, TlI~7~, TlI~9~** (har biri 1 ball).\n\nTlI~3~ ikki xil birikmaga tegishli bo'lishi mumkin: Tl^3+^(I^−^)~3~ yoki Tl^+^(I~3~^−^).\n\nIzomerlanish: Tl^3+^ + 3I^−^ = Tl^+^ + I~3~^−^ (TlI~3~ = Tl(I~3~) uchun 3 ball; Tl^3+^ + 3I^−^ = Tl^+^ + I~2~ uchun 0 ball)."),
 "Yod anion sifatida I^−^ yoki I~3~^−^ bo'lishi mumkin.", "Talliy esa +1 yoki +3 oksidlanish darajasida bo'ladi.", ("TlI₃ qanday ikki xil tuzilishga ega bo'lishi mumkin?", ["Tl³⁺(I⁻)₃ yoki Tl⁺(I₃⁻)", "Faqat Tl³⁺", "Faqat Tl⁺"]), 'elementlar kimyosi, elektrokimyo', taklif=False)
P('9.c', m('Reaksiya va muvozanat konstantasi', 6, "Reaksiya: **Tl^+^ + I~3~^−^ + I^−^ → TlI~4~^−^**\n\nUni uchta reaksiyaning yig'indisi deb qarash mumkin:\n\nTl^+^ → Tl^3+^ + 2e^−^: $-E_4^\\circ = -1.26$ V ⇒ $\\Delta_rG_4^\\circ = +243.1$ kJ/mol\n\nI~3~^−^ + 2e^−^ → 3I^−^: $E_5^\\circ = 0.550$ V ⇒ $\\Delta_rG_5^\\circ = -106.1$ kJ/mol\n\nTl^3+^ + 4I^−^ → TlI~4~^−^: $\\beta_4$ orqali\n\nUmumiy $\\Delta_rG^\\circ$ dan K hisoblanadi (rasmiy yechimda to'liq keltirilgan)."),
 "Barqarorroq izomer — Tl^+^(I~3~^−^).", "Uchta jarayonning Gibbs energiyalarini qo'shing, potensiallarni emas.", ("Reaksiyalarni birlashtirishda nima qo'shiladi?", ["Gibbs energiyalari", "Potensiallar", "Konstantalar"]), 'elektrokimyo, muvozanat', taklif=False)
P('9.d', [m('Empirik formula', 6, "Tl~a~X~b~ uchun: $\\dfrac{a\\cdot204.4}{a\\cdot204.4 + bM_X} = 0.895$.\n\nb = 1, 3 va a = 1, 2, 3 variantlaridan faqat **b = 3, a = 2** haqiqatga yaqin $M_X$ = 16.0 g/mol beradi — demak X kislorod.\n\nFormula: **Tl~2~O~3~**"), m('Hosil bo\'lish tenglamasi', 0, "Tl~2~O~3~ ning hosil bo'lish tenglamasi rasmiy yechimda keltirilgan (talliy(I) birikmasining oksidlanishi).")],
 "Massa ulushidan molyar massalar nisbatini yozing.", "Butun sonli a va b larni sinab ko'ring.", ("M_X = 16.0 g/mol qaysi element?", ["Kislorod", "Oltingugurt", "Azot"]), 'stexiometriya, elementlar kimyosi', taklif=False)
