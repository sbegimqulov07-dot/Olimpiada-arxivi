MANBA = "Masalalar va yechimlar bitta manbadan — 45-IChO (Moskva) rasmiy to'plamining o'zbekcha tarjimasidan."
P('1.1', s('n', 2, 5.75, '', 2), "Ajralgan metan miqdorini ideal gaz qonunidan toping.", "Qolgan massa suvga to'g'ri keladi; suv va metan mollari nisbatini oling.", ("1.00 g gidratdan 205 mL metan chiqdi. Metan mollari qanday topiladi?", ["pV = νRT dan", "Massadan", "Zichlikdan"]), 'stexiometriya, gaz qonunlari')
P('1.2', m('Tenglama', 1, "CH~4~·6H~2~O = CH~4~ + 6H~2~O(s)"), "Klatrat parchalanib gaz va muz beradi.", "Koeffitsientlarni formuladan oling.", None, 'stexiometriya', taklif=False)
P('1.3', s('p', 3, 2.2, 'MPa', 5), "Parchalanishni fazaviy o'tish deb qarang.", "Klauzius–Klapeyron: $p = p_0\\exp\\left(\\frac{\\Delta H}{R}\\left(\\frac{1}{T_0}-\\frac{1}{T}\\right)\\right)$, $T_0$ = 192.15 K.", ("Qaysi tenglama bosimning haroratga bog'liqligini beradi?", ["Klauzius–Klapeyron", "Vant-Goff", "Arrenius"]), 'termodinamika')
P('1.4', s('h', 3, 250, 'm', 4), "Avval gidrat suyuq suv bilan birga mavjud bo'la oladigan minimal haroratni tanlang (272.9 K).", "$h = \\dfrac{p - p_{atm}}{g\\rho}$.", ("Minimal harorat qaysi?", ["272.9 K", "273.15 K", "273.4 K"]), 'termodinamika')
P('1.5', s('T', 2, 277.3, 'K', 1), "372 m chuqurlikdagi bosimni hisoblang.", "Muzning suyuqlanish egri chizig'i uchun Klauzius–Klapeyron tenglamasini qo'llang.", None, 'termodinamika')
P('1.6', s('ΔT', 2, 7, 'K', 15), "500 Gt metanning yonish issiqligini hisoblang.", "Uni atmosferaning issiqlik sig'imiga (4·10^21^ J/K) bo'ling.", None, 'termokimyo')
P('2.1', m('Tenglama', 1, "H~2~O + CO~2~ = {CH~2~O} + O~2~"), "Uglevodni {CH~2~O} deb belgilang.", "Tenglamani tenglashtiring.", None, 'biokimyo', taklif=False)
P('2.2', m('Oksidlovchi va qaytaruvchi', 2, "| | Oksidlovchi | Qaytaruvchi |\n|---|---|---|\n| Tabiiy fotosintez | CO~2~ | H~2~O |\n| Xill reaksiyasi | K~3~[Fe(C~2~O~4~)~3~] | H~2~O |"),
 "Xill tajribasida CO~2~ o'rniga sun'iy akseptor ishlatiladi.", "Ikkala holatda ham kislorod manbai bir xil.", ("Fotosintezda O₂ qayerdan keladi?", ["Suvdan", "CO₂ dan", "Xlorofilldan"]), 'biokimyo', taklif=False)
P('2.3', [s('Fe/O~2~ nisbati', 1.5, 4, '', 25), s('ΔG', 2, 257, 'kJ mol^-1', 5), t("Reaksiya o'z-o'zidan boradimi?", 0.5, "Boradi|Bormaydi", "Bormaydi")],
 "Bir O~2~ hosil bo'lishi uchun 4 elektron kerak.", "ΔG musbat — reaksiya endoergik, yorug'lik zarur.", ("Bitta O₂ molekulasi uchun nechta elektron o'tadi?", ["4", "2", "1"]), 'biokimyo, termodinamika')
P('2.4', [m('Tartib', 2, "Past intensivlikda tartib **1** ga, yuqori intensivlikda **0** ga yaqin (yorug'lik to'yinadi)."), s('Nisbat', 2, 2200, '', 5)],
 "Yorug'lik intensivligi ortganda qaysi bosqich cheklovchi bo'lib qoladi?", "Xlorofill va kislorod mollarini hisoblab nisbatini oling.", ("Yuqori intensivlikda tezlik yorug'likka bog'liqmi?", ["Yo'q (nol tartib)", "Ha (birinchi tartib)", "Kvadratik"]), 'kinetika, fotokimyo')
P('2.5', s('Kvant talabi', 3, 2.5, '', 5), "$n(\\mathrm{O_2})$ ni gaz qonunidan toping.", "Bir O~2~ uchun 4 elektron; kvant talabi = n(foton)/n(e).", None, 'fotokimyo')
P('2.6', m('Xulosalar', 2.5, "Rasmiy javob: xloroplastlarda O~2~ suvdan hosil bo'ladi; xlorofill molekulalarining ko'pchiligi O~2~ hosil bo'lishida **bevosita ishtirok etmaydi** (antenna vazifasini bajaradi); yutilgan har bir foton bitta elektron o'tishiga olib **kelmaydi** (kvant talabi 1 dan katta)."),
 "Xlorofill : O~2~ nisbati 2200 ekanini eslang.", "Kvant talabi 2.5 — demak har bir foton bitta elektron bermaydi.", None, 'biokimyo, fotokimyo', taklif=False)
P('3.1a', s('Massa nisbati', 1, 6.9, '', 3), "Muvozanat konstantasidan izopropanol:siklogeksanon mol nisbatini (11.2) toping.", "Mol nisbatini molyar massalarga ko'paytiring: 11.2·60/98.", None, 'muvozanat, organik kimyo')
P('3.1b', m('Usullar', 1.5, "To'g'ri tanlovlar: **atseton(ni haydab) chiqarish** va **reaksion aralashmaga bir oz etanol qo'shish**. Etanal qo'shish esa noto'g'ri (u gidrid akseptori sifatida muvozanatni teskari suradi)."),
 "Muvozanatni mahsulot tomonga surish kerak.", "Le-Shatelye: mahsulotni chiqarib tashlang yoki qaytaruvchi spirt qo'shing.", ("Atsetonni haydab chiqarish nima qiladi?", ["Muvozanatni mahsulot tomonga suradi", "Tezlikni kamaytiradi", "Katalizatorni buzadi"]), 'muvozanat, organik kimyo', taklif=False)
P('3.2', m('Tezlik ifodasi va tartiblar', 4.5, "$r = k[\\mathrm{A'\\cdot C'}][\\mathrm{B}] = kK_1K_2[\\mathrm{A}][\\mathrm{B}][\\mathrm{C}]$\n\nTartiblar: karbonil birikma bo'yicha **1**, izopropanol bo'yicha **1**, katalizator bo'yicha **1**."),
 "Tezlikni belgilovchi bosqich — gidridning ko'chishi.", "Undan oldingi muvozanatlarni $K_1$ va $K_2$ bilan ifodalang.", None, 'kinetika, kataliz', taklif=False)
P('3.3', m('Barqaror enantiomerlar', 6, "Rasmiy javob: ikkinchi qatordagi chapdagi va o'ngdagi fenol tuzilmalari — ya'ni aylanishi sterik to'sqinlik tufayli qulflangan (atropizomer hosil qiladigan) tuzilmalar."),
 "Bu yerda xirallik stereomarkazdan emas, aylanishning qulflanishidan keladi.", "O'rinbosarlar yetarlicha katta bo'lsa, atropizomerlar xona haroratida barqaror bo'ladi.", ("Bunday xirallik qanday ataladi?", ["Atropizomeriya", "Enantiotopiya", "Tautomeriya"]), 'stereokimyo', taklif=False)
P('3.4', s('ee', 8, 41, '%', 3), "Ratsemik katalizator 50 % *R* + 50 % *S* dan iborat.", "Mahsulotdagi ulushlarni qo'shib, $ee = R\\% - S\\%$ ni oling.", ("Ratsemik katalizator qanday mahsulot beradi?", ["Ikkala enantiomerni teng ulushda", "Faqat R", "Ratsemat emas"]), 'stereokimyo, kataliz')
P('4.1', m('X, A, B', 5, "X — **Ag** (M = 107.9), A — **AgNO~3~** (M = 170 g/mol), B — **Ag~2~O**."),
 "Qizdirishda kumush tuzlari metallgacha qaytariladi.", "Massa yo'qotilishidan A ning molyar massasini toping.", ("M = 170 g/mol qaysi tuzga mos?", ["AgNO₃", "AgCl", "Ag₂SO₄"]), 'analitik kimyo, elementlar kimyosi', taklif=False)
P('4.2', m('Tenglamalar', 12, "C — **[Ag~8~S~3~]SO~4~** (1.10 g C da 0.90 g Ag).\n\nParchalanish: [Ag~8~S~3~]SO~4~ → 2Ag~2~S + 4Ag + 2SO~2~\n\nGazni yutish: SO~2~ + Ca(OH)~2~ = CaSO~3~ + H~2~O"),
 "Tiosulfat kumush bilan avval kompleks, so'ng aralash sulfid-sulfat beradi.", "Kumush va oltingugurt nisbatini tahlildan toping.", None, 'analitik kimyo, elementlar kimyosi', taklif=False)
P('4.3', m('D', 7, "D — **[Ag~3~S]NO~3~** (M = 418; 418 − 3·108 = 94 = NO~3~ + S).\n\nTenglama: [Ag~8~S~3~]SO~4~ + AgNO~3~ + 2NaNO~3~ → 3[Ag~3~S]NO~3~ + Na~2~SO~4~"),
 "Ona eritmada AgNO~3~ ortiqcha.", "Molyar massadan qolgan qismni hisoblang.", None, 'analitik kimyo', taklif=False)
P('5.1a', s('Solishtirma sirt', 2, 2630, 'm^2 g^-1', 5),
 "Grafenda har bir uglerod atomiga olti burchakning ma'lum ulushi to'g'ri keladi.", "Ikki o'lchamli materialda qatlamning **ikkala** tomoni ham adsorbsiya uchun ochiq — yuzani 2 ga ko'paytiring.", ("Erkin grafen qatlamining nechta tomoni adsorbsiya uchun ochiq?", ["2", "1", "4"]), 'yuza kimyosi, kristallokimyo', taklif=False)
P('5.1b', [s('$m(\\mathrm{N_2})$', 1, 0.39, 'g', 3), s('$V(\\mathrm{N_2})$', 1, 0.34, 'dm^3', 3)],
 "Tayanchga joylashtirilgan qatlamning faqat bitta tomoni ochiq.", "Bir N~2~ molekulasi bitta adsorbsiya markazini egallaydi deb oling.", None, 'yuza kimyosi')
P('5.2', m('Adsorbsiya', 4, "Grafitning 1 m² sirtidagi adsorbsiya ma'lumotidan Genri konstantasi topiladi va 1a da hisoblangan grafen yuzasiga ko'chiriladi; rasmiy yechimda hisob to'liq keltirilgan (yuzani 2 ga ko'paytirish uchun jarima berilmaydi)."),
 "Adsorbsiya miqdori yuzaga proporsional.", "Genri qonuni: $a = K_H p$.", None, 'yuza kimyosi, muvozanat', taklif=False)
P('5.3', s("Etan miqdori", 5.5, 5.6e-4, '%', 5),
 "Adsorbsiya konstantalari nisbatidan kerakli bosimni toping.", "$p = \\dfrac{1.7\\cdot10^{-11}}{3.0\\cdot10^{-6}}$ bar, so'ng mol % ga o'tkazing.", None, 'yuza kimyosi')
P('6.1', m('C ning tuzilishi', 8, "Reaksiya elektrofil aromatik o'rin olish sifatida boradi; elektrofil metoksi guruhga nisbatan **orto-/para-** holatga hujum qiladi va sterik jihatdan ochiqroq C4 holatiga hujum ustunlik qiladi. C — shu para-hujum mahsuloti (tuzilish rasmiy yechim rasmida)."),
 "Metoksi guruh — kuchli orto-/para-yo'naltiruvchi.", "Ikki mumkin holatdan sterik jihatdan ochiqrog'ini tanlang.", ("CH₃O– guruh qayerga yo'naltiradi?", ["Orto va para", "Meta", "Yo'naltirmaydi"]), 'organik sintez, mexanizm', taklif=False)
P('6.2', m('D va E', 8, "D — dimetil 2,5-bis(4-metoksifenil)tetragidrofuran-3,4-dikarboksilat.\n\nE — D ning dekarboksillanish mahsuloti: **2,5-bis(4-metoksifenil)tetragidrofuran**; aril guruhlar *cis*-joylashgan, chunki E simmetriya tekisligiga ega."),
 "Molekulyar formuladan nechta karboksil guruh ketganini aniqlang.", "Simmetriya tekisligining mavjudligi stereokimyoni belgilaydi.", ("E simmetriya tekisligiga ega bo'lsa, arillar qanday joylashgan?", ["cis", "trans", "Aniqlab bo'lmaydi"]), 'organik sintez, stereokimyo', taklif=False)
P('6.3', m('F–J, K, L', 12, "F–J — siklopropan halqasining ochilishi va qayta yopilishi bilan boradigan oraliq mahsulotlar; L — kation markazi bilan trimetoksifenil o'rinbosarining orto-uglerodi orasidagi reaksiyadan hosil bo'ladigan **indan hosilasi**; K ning asosiy izomeri ham rasmiy yechimda keltirilgan."),
 "Siklopropan halqasi kuchlanganligi uchun kation ta'sirida ochiladi.", "Hosil bo'lgan kation yaqindagi aromatik halqa bilan ichki hujumga kirishadi.", None, 'organik sintez, mexanizm', taklif=False)
P('7.1', m('Tenglama', 2, "2MnO~4~^–^ + HCOO^–^ + 3OH^–^ = 2MnO~4~^2–^ + CO~3~^2–^ + 2H~2~O"),
 "Kuchli ishqoriy muhitda permanganat manganatgacha (MnO~4~^2−^) qaytariladi.", "Formiat karbonatgacha oksidlanadi.", ("0.5 M NaOH da MnO₄⁻ qaysi zarrachaga qaytariladi?", ["MnO₄²⁻", "MnO₂", "Mn²⁺"]), 'analitik kimyo', taklif=False)
P('7.2', m('Bostiriladigan jarayon', 2, "Bariy tuzi manganat ionini kam eriydigan BaMnO~4~ holida bog'lab, uning **disproporsiyalanishini** bostiradi:\n\n3MnO~4~^2–^ + 2H~2~O = MnO~2~ + 2MnO~4~^–^ + 4OH^–^"),
 "MnO~4~^2−^ oraliq oksidlanish darajasiga ega.", "Oraliq daraja disproporsiyalanishga moyil.", ("MnO₄²⁻ ning asosiy yon jarayoni?", ["Disproporsiyalanish", "Dimerlanish", "Gidroliz"]), 'analitik kimyo', taklif=False)
P('7.3', s('$m$(krotonat kislota)', 6, 2.49, 'mg', 3),
 "Ortiqcha permanganat va hosil bo'lgan mahsulotlarni alohida hisobga oling.", "$n_{KK} = (c_{Ag}V_{Ag} - c_{CN}V_{CN} + \\tfrac12 c_{Mn}V_{Mn})/5$.", None, 'analitik kimyo', taklif=False)
P('7.4', s('$m$(krotonat kislota)', 7, 13.00, 'mg', 2),
 "Bariy nitratsiz sharoitda manganat disproporsiyalanadi.", "$n_{KK} = \\tfrac12 c_{Mn}V_{Mn} - 0.1c_SV_{S1}$.", None, 'analitik kimyo', taklif=False)
P('7.5', s('$m$(Sn)', 7, 96.4, 'mg', 2),
 "Qalay(II) permanganatni Mn~3~O~4~ gacha qaytaradi.", "$n_{Sn} = n(\\mathrm{Mn_3O_4})\\cdot\\tfrac{13}{2}$.", None, 'analitik kimyo', taklif=False)
P('8.1', [s('A ning hajm ulushi', 1, 25, '%', 1), s('B ning hajm ulushi', 1, 75, '%', 1)],
 "Gazlar uchun hajm nisbati mol nisbatiga teng.", "Mol nisbati 1 : 3.", None, 'stexiometriya')
P('8.2', m('A va B', 7, "A — **^13^C^16^O~2~**, B — **^13^C^1^H~4~**. Neytral pH da ammiak NH~4~^+^ holida bo'lib, gaz fazasiga o'tmaydi, shuning uchun azot tutgan gaz variantlari chiqarib tashlanadi."),
 "Gazda azot atomlari yo'q.", "Molyar massalar ^13^C izotopiga mos kelishi kerak.", ("Neytral pH da ammiak qanday shaklda bo'ladi?", ["NH₄⁺ (eritmada qoladi)", "NH₃ gaz", "N₂"]), 'biokimyo, izotoplar', taklif=False)
P('8.3', m('Tenglama', 3, "4 ^13^CH~3~NH~3~^+^ + 2H~2~O → 3 ^13^CH~4~ + ^13^CO~2~ + 4NH~4~^+^"),
 "Metilaminning bir qismi oksidlanadi, qolgani qaytariladi (disproporsiyalanish).", "Mol nisbati CH~4~ : CO~2~ = 3 : 1.", None, 'biokimyo', taklif=False)
P('8.4', m('X ning formulasi', 8, "X = **C~12~H~21~N~3~O~3~** (M = 255): 12 ta uglerod, 3 ta azot, qolgan 21 g/mol vodorodga to'g'ri keladi."),
 "Molekulyar massadan uglerod va azot hissasini ayiring.", "255 − 12·12 − 3·14 − 3·16 = 21.", None, 'biokimyo, stexiometriya', taklif=False)
P('8.5', [m('C, D, E', 4, "| C | D | E |\n|---|---|---|\n| C~6~H~14~N~2~O~2~ | C~12~H~26~N~4~O~3~ | C~12~H~23~N~3~O~4~ |"), t('E3 ferment reaksiyasi turi', 1, "Oksidlovchi dezaminlanish|Dekarboksillanish|Molekulalararo dezaminlanish|Gidroksillanish|Peptid bog'ining gidrolizi", "Oksidlovchi dezaminlanish")],
 "C — tabiiy aminokislota (lizin).", "Formulalar farqidan qaysi guruh o'zgarganini aniqlang.", ("C₆H₁₄N₂O₂ qaysi aminokislota?", ["Lizin", "Arginin", "Glutamin"]), 'biokimyo', taklif=False)
P('8.6', m("O'rinbosarlar", 4, "H, Me va R o'rinbosarlarining halqadagi o'rinlari rasmiy yechim rasmida ko'rsatilgan (4- yoki 5-uglerod atomiga bog'lanish variantlari solishtiriladi)."),
 "Biosintez yo'lidagi oldingi bosqichlar qaysi uglerodning band bo'lishini belgilaydi.", "Formulalardagi vodorodlar sonini solishtiring.", None, 'biokimyo, stereokimyo', taklif=False)
P('8.7', m('C va X', 5, "C — **lizin**; X — **pirrolizin**, genetik kodning 22-aminokislotasi (stereomarkazlari bilan; tuzilish rasmiy yechim rasmida)."),
 "X — oqsilga bevosita kiritiladigan noyob aminokislota.", "U lizin qoldig'i va metillangan pirrolin halqasidan iborat.", ("Genetik kodning 22-aminokislotasi qaysi?", ["Pirrolizin", "Selenotsistein", "Ornitin"]), 'biokimyo', taklif=False)
P('8.8', m('Kodon', 4, "X ni kodlovchi kodon — **UAG**: tahlildan bitta U, so'ng A, oxirgisi esa G ekanligi kelib chiqadi."),
 "Nukleotid tarkibidagi amino guruhlar va kislorod atomlari sonidan foydalaning.", "Bu kodon odatda STOP vazifasini bajaradi.", ("Pirrolizin qaysi kodon bilan kodlanadi?", ["UAG", "UGA", "UAA"]), 'biokimyo', taklif=False)
P('8.9a', s('Aminokislotalar soni', 3, 8, ''), "Fragment uzunligini uchga bo'ling.", "Har bir kodon uchta nukleotiddan iborat.", None, 'biokimyo', taklif=False,
 yechim="Fragmentdagi nukleotidlar soni uchga bo'linadi: har uchta nukleotid bitta kodonni, ya'ni bitta aminokislotani kodlaydi.\n\nNatijada zanjirga **8 ta** aminokislota qoldig'i qo'shiladi (8.9b dagi ketma-ketlik ham shuni tasdiqlaydi).\n\n*[Bu punktning rasmiy javob matni manbada alohida keltirilmagan — son keyingi punktdagi ketma-ketlikdan olindi.]*")
P('8.9b', m('Ketma-ketlik', 7, "| X | Asn | X | Arg | Asn | Arg | Gly | Sec |\n|---|---|---|---|---|---|---|---|\n\nFragmentda bir nechta X qoldig'i borligi UAG kodonining X (pirrolizin) ni kodlashini ko'rsatadi; UGA esa selenotsistein (Sec) ni kodlaydi (STOP deb yozilsa ham jarima yo'q)."),
 "Ikki marta uchraydigan kodon X ga to'g'ri keladi.", "Qolgan to'xtatuvchi kodon selenotsisteinni kodlaydi.", None, 'biokimyo', taklif=False)

# --- 25-dekabr: rasmiy yechim va ball jadvallari bilan qayta tekshirildi ---
TUZ('1.4', [t("Minimal harorat", 2, "272.9 K|273.15 K|273.4 K", "272.9 K"), s('h', 3, 250, 'm', 4)],
    i1="Gidrat suyuq suv bilan birga mavjud bo'la oladigan eng past haroratni tanlang: bosim ortsa muzning suyuqlanish harorati qanday o'zgaradi?",
    kalit=("Minimal chuqurlikda qaysi bosimlar yig'indisi dissotsiatsiya bosimiga teng?", ["Atmosfera va suv ustuni bosimlari", "Faqat suv ustuni bosimi", "Faqat atmosfera bosimi"]))
TUZ('1.5', [s('ΔH (CH~4~·6H~2~O → CH~4~ + 6H~2~O(l))', 2, 53.53, 'kJ mol^−1^', 1), s('T', 4, 277.3, 'K', 0.3)])
TUZ('2.3', [s('Fe/O~2~ mol nisbati (grafikdan)', 2, 4.4, '', 10),
    m('Xill reaksiyasi tenglamasi', 2, "2H~2~O + 4[Fe(C~2~O~4~)~3~]^3−^ → O~2~ + 4[Fe(C~2~O~4~)~3~]^4−^ + 4H^+^"),
    s("Standart EYuK, E°", 1, -1.18, 'V', 2), s('ΔG', 2, 257, 'kJ mol^−1^', 3),
    t("Reaksiya o'z-o'zidan boradimi?", 0.5, "o'z-o'zidan boradi|o'z-o'zidan bormaydi", "o'z-o'zidan bormaydi", oz=True)],
    i1="Grafikda yuqori egri chiziqning to'yinish qiymatini o'qing; har bir HbO~2~ bitta O~2~ ga mos.", i2="Jadvaldan temir oksalat komplekslari juftligining potensialini oling va standart bo'lmagan sharoit uchun tuzatma kiriting.")
TUZ('2.4', [t('Past intensivlikda tartib', 0.5, "0|1|2", "1"), t('Yuqori intensivlikda tartib', 0.5, "0|1|2", "0"), s('n(Chl) / n(O~2~)', 2, 2200, '', 5)])
TUZ('2.6', [t(f"{i}-tasdiq", 0.5, "Ha|Yo'q", v, oz=True) for i, v in enumerate(["Ha", "Yo'q", "Ha", "Yo'q", "Yo'q"], 1)],
    i1="4 va 5-savollarda topilgan sonlarni eslang.", i2="Har bir tasdiqni alohida tajriba natijasi bilan solishtiring.")
TUZ('3.1b', t('Unumni oshirish usullari', 3, ["Haroratni qaytar sovutgich yordamida 50 °C gacha oshirish", "Haroratni 60 °C gacha oshirib, asetonni haydab (bug'latib) chiqarish", "Reaksion aralashmaga bir oz etanol qo'shish", "Reaksion aralashmaga bir oz etanal qo'shish"],
    ["Haroratni 60 °C gacha oshirib, asetonni haydab (bug'latib) chiqarish", "Reaksion aralashmaga bir oz etanol qo'shish"]),
    i2="Har bir usul muvozanat ifodasidagi qaysi modda miqdorini o'zgartirishini o'ylang.", kalit=("Qaytar reaksiyada unumni nima oshiradi?", ["Muvozanatni mahsulot tomonga surish", "Katalizator miqdorini oshirish", "Aralashtirishni tezlatish"]))
TUZ('3.2', [m("Tezlik ifodasi: cheklovchi bosqich — gidrid ko'chishi", 2.5, "$r = kK[\\mathrm{A}][\\mathrm{C}]$"),
    m("Tartiblar (A, B, C): gidrid ko'chishi", 1.5, "A bo'yicha 1, B bo'yicha 0, C bo'yicha 1."),
    m("Tezlik ifodasi: cheklovchi bosqich — alkogoliz", 3, "$r = kK_1K_2[\\mathrm{A}][\\mathrm{B}][\\mathrm{C}]$"),
    m("Tartiblar (A, B, C): alkogoliz", 1.5, "A bo'yicha 1, B bo'yicha 1, C bo'yicha 1.")],
    i1="Ikki holatni alohida ko'ring: cheklovchi bosqichdan oldingi bosqichlar muvozanatda.", i2="Cheklovchi bosqich tezligini yozib, oraliq mahsulot konsentratsiyasini muvozanat konstantalari orqali ifodalang.")
TUZ('3.3', t('Barqaror enantiomerlar hosil qiladigan tuzilmalar', 6, "1|2|3|4|5|6", "1|3|4"))
TUZ('3.4', [m('ee~mahsulot~ formulasi (keltirib chiqarish)', 4, "$ee_\\mathrm{mahsulot} = ee_\\mathrm{kat}\\cdot\\dfrac{k-k'}{k+k'}$ (to'liq kinetik hisob yoki unga teng kuchli usul bilan)."), s('ee~mahsulot~', 4, 41, '%', 3)])
TUZ('4.1', [m('X va B', 3, "X — **Ag**, B — **Ag~2~O**."), m('A', 2, "A — **AgNO~3~** (M = 170 g/mol).")])
TUZ('4.2', [m('C ning formulasi', 7, "**[Ag~8~S~3~]SO~4~** (Ag~8~S~3~SO~4~)."),
    m('1-reaksiya (C hosil bo\'lishi)', 2, "16AgNO~3~ + 6Na~2~S~2~O~3~ + 6H~2~O → 2[Ag~8~S~3~]SO~4~ + 4Na~2~SO~4~ + 4NaNO~3~ + 12HNO~3~"),
    m('2-reaksiya (havoda qizdirish)', 1, "[Ag~8~S~3~]SO~4~ + 2O~2~ → 8Ag + 4SO~2~"),
    m('3-reaksiya (vakuumda qizdirish)', 1, "[Ag~8~S~3~]SO~4~ → 2Ag~2~S + 4Ag + 2SO~2~"),
    m('4-reaksiya (gazni yutish)', 1, "SO~2~ + Ca(OH)~2~ → CaSO~3~ + H~2~O (yoki 2SO~2~ + Ca(OH)~2~ → Ca(HSO~3~)~2~)")])
TUZ('4.3', [m('D ning formulasi', 5, "**[Ag~3~S]NO~3~** (M = 418)."), m("D hosil bo'lish tenglamasi", 2, "[Ag~8~S~3~]SO~4~ + AgNO~3~ + 2NaNO~3~ → 3[Ag~3~S]NO~3~ + Na~2~SO~4~")])
TUZ('5.1a', s('Solishtirma sirt', 2, 2590, 'm^2^ g^−1^', 3))
TUZ('5.1b', [s('$m(\\mathrm{N_2})$', 1.5, 0.39, 'g', 3), s('$V(\\mathrm{N_2})$', 1, 0.34, 'dm^3^', 3)])
TUZ('5.2', s('n(CCl~4~), 1 g grafenda', 4, 9.3e-5, 'mol', 5))
TUZ('7.3', [m('a) Umumiy ionli tenglama', 4, "C~4~H~5~O~2~^−^ + 10MnO~4~^−^ + 14OH^−^ + 12Ba^2+^ → 10BaMnO~4~ + CH~3~COO^−^ + 2BaCO~3~ + 8H~2~O"),
    m('b) Dastlab hosil bo\'ladigan kompleks', 2, "[Ag(CN)~2~]^−^"), m("c) Hosil bo'ladigan cho'kma", 2, "AgCN yoki Ag[Ag(CN)~2~]"),
    s('d) $m$(krotonat kislota)', 6, 3.00, 'mg', 3)], i2="Kumush ionining sianid bilan cho'kma hosil bo'lguncha qanday stexiometriyada bog'lanishiga e'tibor bering.")
TUZ('7.5', [m("a) Cho'kish reaksiyasi", 7, "6MnO~4~^−^ + 13Sn(OH)~4~^2−^ + 16H~2~O → 2Mn~3~O~4~ + 13Sn(OH)~6~^2−^ + 6OH^−^"), s('b) $m$(Sn)', 2, 96.4, 'mg', 2)],
    i1="Cho'kmaning ekvivalent molyar massasini tiosulfat sarfidan toping.", i2="Topilgan ekvivalent massani marganes oksidlarining har biri bilan solishtiring.")
TUZ('8.5', [m('C, D, E', 3, "C — C~6~H~14~N~2~O~2~; D — C~12~H~26~N~4~O~3~; E — C~12~H~23~N~3~O~4~"),
    t('E3 ferment reaksiyasi turi', 1, "Oksidlovchi dezaminlanish|Dekarboksillanish|Molekulalararo dezaminlanish|Gidroksillanish|Peptid bog'ining gidrolizi", "Oksidlovchi dezaminlanish")],
    i1="C lizinning izomeri; har bir bosqichda ajraladigan suvni hisobga oling.")
TUZ('8.6', [t("H atomining o'rni", 2, "3-uglerod|4-uglerod|5-uglerod", "3-uglerod", oz=True), t("Me guruhining o'rni", 1, "3-uglerod|4-uglerod|5-uglerod", "4-uglerod", oz=True), t("R o'rinbosarining o'rni", 1, "3-uglerod|4-uglerod|5-uglerod", "5-uglerod", oz=True)],
    i1="Qaysi uglerodlar stereomarkaz ekanidan boshlang.", i2="Halqa azoti qaysi amino guruhdan kelganini halqa o'lchamidan aniqlang.")
TUZ('8.7', [m('C ning tuzilishi', 2.5, "**(3R)-3-metil-D-ornitin**\n\n‹y306›"), m('X ning tuzilishi (R/S bilan)', 2.5, "**Pirrolizin**\n\n‹y18›")],
    i1="8.6 dagi halqali fragmentdan orqaga qarab (X → D → C) boring.", i2="C lizinning izomeri; X α-aminokislota bo'lib qolishi uchun qaysi amino guruh peptid bog' hosil qilganini o'ylang.",
    kalit=("X α-aminokislota bo'lib qolishi uchun D da lizinning qaysi amino guruhi amid bog' hosil qiladi?", ["ε-amino guruh", "α-amino guruh", "Hech qaysisi"]))
TUZ('8.8', [t(f"{a} asoslari soni", 1, "1|2|3|0 yoki 1|1 yoki 2", v) for a, v in zip("ACGU", ["1", "0 yoki 1", "0 yoki 1", "1"])],
    i2="Har bir asosdagi ekzotsiklik NH~2~ va O sonini sanab, yig'indini solishtiring.",
    kalit=("Qaysi asosda ekzotsiklik amino guruh yo'q?", ["Uratsil", "Adenin", "Sitozin"]))
TUZ('8.9a', s('Aminokislotalar soni', 3, 8, ''), yechim=None)
TUZ('8.9b', m('Ketma-ketlik (N → C)', 4, "X – Asn – X – Arg – Asn – Arg – Gly – Sec"), yechim=None)

# 6-masala: rasmiy rasmlar va ballar
TUZ('6.1', m('C ning tuzilishi', 8, "Fridel–Krafts alkillanishi mahsuloti, Ar–CH(Ar′)–CH~2~–CH(CO~2~Me)~2~ (Ar = 4-MeOC~6~H~4~, Ar′ = 2,4-dimetoksifenil):\n\n‹y14›"))
TUZ('6.2', [m('D (stereokimyosi bilan)', 14, "Dimetil cis-2,5-bis(4-metoksifenil)tetragidrofuran-3,3-dikarboksilat:\n\n‹y316›"), m('E (stereokimyosi bilan)', 8, "cis-2,5-bis(4-metoksifenil)tetragidrofuran:\n\n{{smi:COc1ccc(cc1)[C@H]1CC[C@H](O1)c1ccc(OC)cc1|E}}")])
TUZ('6.3', [m('F', 8, "ArCH~2~CH=C(CO~2~Me)~2~ (Ar = 4-MeOC~6~H~4~):\n\n‹y310›"), m('G', 6, "(E)-ArCH=CHCH(CO~2~Me)~2~:\n\n‹y309›"), m('H', 12, "A1 ning cis-siklogeksan dimeri (C~2~ o'qi bor):\n\n‹y311›"),
    m('I', 12, "Tetralin hosilasi:\n\n‹y313›"), m('J', 8, "Metil 1-gidroksi-7-metoksinaftalin-2-karboksilat:\n\n{{smi:COC(=O)c1ccc2ccc(OC)cc2c1O|J}}"),
    m('K (asosiy izomer)', 12, "trans-9,10-digidroantratsen hosilasi:\n\n‹y314›"), m('L', 12, "Indan hosilasi:\n\n‹y315›")],
    i2="Jadvaldagi proton guruhlari va simmetriyadan foydalanib, A1 qaysi ion (B1 yoki B2) kabi qatnashganini aniqlang.")
TUZ('3.1a', [s('Δ~r~G°~298~', 2, -5.6, 'kJ mol^−1^', 3), s('K', 1, 9.6, '', 5), s('Izopropanol : siklogeksanon mol nisbati', 3, 11.2, '', 3), s('Massa nisbati', 1, 6.9, '', 3)],
    i1="Avval jadvaldan reaksiyaning ΔH°, ΔS° va ΔG° qiymatlarini hisoblang.", i2="99 % unumda barcha moddalar miqdorini siklogeksanonning boshlang'ich miqdori orqali ifodalab, muvozanat konstantasiga qo'ying.")
