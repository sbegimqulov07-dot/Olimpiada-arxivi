MANBA = "Yechimlar — 41-IChO (Kembrij, 2009) rasmiy yechimlarining o'zbekcha tarjimasi (A. Sirota, IUVENTA to'plami)."

# 1-masala
P('1.a', [m('Elementar yacheyka chizmasi', 2, "Yoqlari markazlashgan kubik yacheyka: ‹y1›"), s('Yacheykadagi Au atomlari soni', 2, 4, '')],
  "Kubning uchidagi va yog'idagi atom bir nechta qo'shni yacheyka orasida bo'linadi.", "8 ta uch va 6 ta yoqdagi atomning har biri yacheykaga qanday ulush bilan kirishini aniqlang.",
  ("Yacheykadagi atomlar qanday sanaladi?", ["Har bir atom qo'shni yacheykalarga bo'linish ulushi bilan", "Chizmadagi barcha 14 atom to'liq sanaladi", "Faqat kub ichidagi atomlar sanaladi"]), 'kristallar va qattiq jism')
P('1.b', [s('Hajm $V$', 2, 6.79e-29, 'm^3^'), s('Massa $m$', 2, 1.31e-24, 'kg')],
  "Kub hajmi va zichlik ta'rifi kerak.", r"Qirra uzunligini metrga o'tkazib kubga ko'taring, so'ng $m=\rho V$.", ("Birinchi qadam qaysi?", ["Qirrani kubga ko'tarib hajmni topish", "Molyar massani zichlikka bo'lish", "Atom radiusidan shar hajmini topish"]), 'kristallar va qattiq jism, stexiometriya')
P('1.c', [s('Au atomining massasi', 2, 3.28e-25, 'kg'), s(r'$N_\mathrm{A}$', 2, 6.01e23, 'mol^−1^')],
  "Yacheyka massasi undagi atomlar o'rtasida teng taqsimlanadi.", r"Bitta atom massasini toping, so'ng molyar massani unga bo'ling (birliklarni moslang).", ("Avogadro doimiysi qanday topiladi?", ["Molyar massani bitta atom massasiga bo'lib", "Molyar massani yacheyka hajmiga bo'lib", "Atom massasini molyar massaga bo'lib"]), 'stexiometriya, kristallar va qattiq jism')
ALFA = ['^226^Ra → ^222^Rn', '^222^Rn → ^218^Po', '^218^Po → ^214^Pb', '^214^Pb → ^214^Bi', '^214^Bi → ^214^Po', '^214^Po → ^210^Pb', '^210^Pb → ^210^Bi', '^210^Bi → ^210^Po', '^210^Po → ^206^Pb']
P('1.d', t("α-yemirilishlarni belgilang (qolganlari β-yemirilish)", 2, ALFA, [ALFA[0], ALFA[1], ALFA[2], ALFA[5], ALFA[8]], oz=True),
  "α va β yemirilishda massa soni bilan tartib raqami qanday o'zgarishini eslang.", "Har bir o'tishda massa soni o'zgaradimi-yo'qmi, tekshiring.", ("α-yemirilishni qanday tanish mumkin?", ["Massa soni 4 ga kamayadi", "Massa soni o'zgarmaydi", "Massa soni 1 ga kamayadi"]), 'yadro kimyosi')
P('1.e', t("Statsionar holatga erishmagan birinchi izotop", 1, ['^222^Rn', '^218^Po', '^214^Pb', '^210^Pb', '^210^Po'], '^210^Pb', oz=True),
  "Statsionar holat uchun kuzatuv vaqti izotopning yarim yemirilish davridan ancha katta bo'lishi kerak.", "Qatordagi har bir yarim yemirilish davrini 40 sutka bilan tartib bo'yicha solishtiring.",
  ("Nima bilan solishtirish kerak?", ["Yarim yemirilish davrini 40 sutka bilan", "Massa sonlarini o'zaro", "Namuna massasini molyar massa bilan"]), 'yadro kimyosi, kinetika')
P('1.f', s('α-zarralar soni', 2, 3.90e17, ''),
  "Statsionar holatda umumiy α-yemirilish tezligi 163 sutka davomida amalda o'zgarmaydi.", "Zarralar soni = tezlik × vaqt; sutkani sekundga o'tkazing.", ("Zarralar soni qanday topiladi?", ["Umumiy α-tezlikni sekunddagi vaqtga ko'paytirib", "Tezlikni yarim yemirilish davriga bo'lib", "Ra atomlari sonini 2 ga bo'lib"]), 'yadro kimyosi')
P('1.g', s(r'$N_\mathrm{A}$', 3, 8.4e23, 'mol^−1^'),
  "Har bir α-zarra oxirida bitta geliy atomiga aylanadi; geliy uchun ideal gaz qonunini qo'llang.", "$n=pV/RT$ bilan He modda miqdorini toping (mm^3^ ni m^3^ ga o'tkazing).", ("Birinchi qadam qaysi?", ["He ning modda miqdorini pV = nRT dan topish", "He ning massasini zichlikdan topish", "Ra ning modda miqdorini yarim yemirilishdan topish"]), 'yadro kimyosi, gazlar')
P('1.h', [s(r'$n_\mathrm{Ra}$ (atomlar soni)', 2, 5.11e20, ''), s('λ', 2, 1.36e-11, 's^−1^'), s('$t$ (yarim yemirilish davri)', 2, 1620, 'yil')],
  "Birinchi tartibli yemirilish: faollik = λN. O'lchangan tezlik bir nechta izotopning α-yemirilishidan yig'iladi.", "Statsionar holatda ^210^Pb gacha nechta α-yemiriluvchi a'zo borligini sanab, ^226^Ra ulushini ajrating.",
  ("27.7 GBq dan ^226^Ra faolligi qanday olinadi?", ["α-yemiriluvchi a'zolar soniga bo'lib", "Qatordagi barcha yemirilishlar soniga ko'paytirib", "O'zgarishsiz olinadi"]), 'yadro kimyosi, kinetika')
P('1.i', [s('$m$', 1.5, 4.81e-17, 'kg'), s(r'$m_\mathrm{H_2O}$', 1, 3.99e-17, 'kg'), s('$m^*$', 1.5, 8.3e-18, 'kg')],
  "Sharning hajmi, zichlik va Arximed qonuni kerak.", r"Avval $V=\frac{4}{3}\pi r^3$ ni hisoblang.", ("Effektiv massa nimaga teng?", ["Zarracha massasi minus siqib chiqarilgan suv massasi", "Zarracha massasi plus suv massasi", "Suv massasi bo'lingan zarracha massasiga"]), 'eritmalar')
P('1.j', m('Gradiyent ifodasi', 3, r"gradiyent $= -\dfrac{m^* N_\mathrm{A}\,g}{RT}$"),
  "Potensial energiya balandlikka chiziqli bog'liq; effektiv massani ishlating.", r"Bir mol zarracha uchun $E_h - E_{h_0}$ ni $m^*$, $N_\mathrm{A}$, $g$ va balandliklar farqi orqali yozing.",
  ("Bir mol zarrachaning energiya farqi qaysi?", [r"$N_\mathrm{A} m^* g (h-h_0)$", r"$m^* g (h-h_0)$", r"$N_\mathrm{A} m g h_0$"]), 'termodinamika')
P('1.k', s(r'$N_\mathrm{A}$', 3, 6.9e23, 'mol^−1^', 12),
  "Grafik qiyaligini oldingi punktdagi ifodaga tenglashtiring.", "Qiyalikni grafikdan o'qing va µm^−1^ dan m^−1^ ga o'tkazing; T kelvinda.", ("Birinchi qadam qaysi?", ["Grafik qiyaligini aniqlash", "Grafikning kesishish nuqtasini aniqlash", "Jadvaldagi zarrachalar sonlarining o'rtachasini olish"]), 'termodinamika')

# 2-masala
P('2.a', s('Adsorbsiyalanish tezligi', 2, 1.4e-4, 's^−1^'),
  "Adsorbsiya gaz fazasidagi H atomlari zichligiga nisbatan birinchi tartibli.", r"Tezlik $=k_\mathrm{a}[\mathrm{H}]$.", ("Adsorbsiya tezligi ifodasi qaysi?", [r"$k_\mathrm{a}[\mathrm{H}]$", r"$k_\mathrm{a}[\mathrm{H}]^2$", r"$k_\mathrm{d}[\mathrm{H}]$"]), 'kinetika')
P('2.b', s('$N$', 2, 7.4e-2, ''),
  "Statsionar holat: adsorbsiya tezligi desorbsiya tezligiga teng.", r"$k_\mathrm{a}[\mathrm{H}] = k_\mathrm{d}N$ tenglamasini yozing.", ("Statsionar holat sharti qaysi?", ["Adsorbsiya tezligi = desorbsiya tezligi", "N = 0", "Adsorbsiya tezligi = reaksiya tezligi konstantasi"]), 'kinetika, yuza va nanokimyo')
P('2.c', [m('dN/dt tenglamasi', 2, r"$\dfrac{dN}{dt} = k_\mathrm{a}[\mathrm{H}] - k_\mathrm{d}N - k_\mathrm{r}N^2 = 0$; $N = \dfrac{-k_\mathrm{d} + \sqrt{k_\mathrm{d}^2 + 4k_\mathrm{r}k_\mathrm{a}[\mathrm{H}]}}{2k_\mathrm{r}}$"), s('$N$', 2, 5.2e-5, '')],
  "Uchta jarayonning har biri N ni oshiradimi yoki kamaytiradimi, aniqlang.", "dN/dt = 0 deb kvadrat tenglama hosil qiling va musbat ildizini oling.", ("Qanday tenglama hosil bo'ladi?", ["N ga nisbatan kvadrat tenglama", "N ga nisbatan chiziqli tenglama", "Eksponensial tenglama"]), 'kinetika, yuza va nanokimyo')
P('2.d', s('H~2~ hosil bo\'lish tezligi', 2, 7.0e-5, 's^−1^'),
  "Atomlar sarflanish tezligi bilan molekulalar hosil bo'lish tezligini farqlang.", "Bitta H~2~ uchun nechta H atomi sarflanishini hisobga oling.", ("Nimani unutmaslik kerak?", ["Ikkita H atomidan bitta H~2~ hosil bo'lishini", "Desorbsiya konstantasiga bo'lishni", "Gaz fazasi zichligiga ko'paytirishni"]), 'kinetika')
P('2.e', [m('d$x_0$/dt', 2, r"$-k_\mathrm{a}[\mathrm{H}]x_0 + k_\mathrm{d}x_1 + k_\mathrm{r}x_2$"), m('d$x_1$/dt', 2, r"$k_\mathrm{a}[\mathrm{H}]x_0 - (k_\mathrm{a}[\mathrm{H}] + k_\mathrm{d})x_1 + 2k_\mathrm{d}x_2$"), m('d$x_2$/dt', 2, r"$k_\mathrm{a}[\mathrm{H}]x_1 - (2k_\mathrm{d} + k_\mathrm{r})x_2$")],
  "Har bir holatga kiruvchi va undan chiquvchi barcha strelkalarni hisobga oling.", "m = 1 va m = 2 uchun desorbsiya va reaksiya tezliklaridagi ko'paytuvchilarni berilgan umumiy formulalardan oling.", ("2-holatdan desorbsiya tezligi qaysi?", [r"$2k_\mathrm{d}x_2$", r"$k_\mathrm{d}x_2$", r"$k_\mathrm{d}x_2^2$"]), 'kinetika')
P('2.f', [m('$x_2/x_1$ ifodasi', 1.5, r"$\dfrac{x_2}{x_1} = \dfrac{k_\mathrm{a}[\mathrm{H}]}{2k_\mathrm{d} + k_\mathrm{r}}$"), s('$x_2/x_1$', 1.5, 2.7e-9, ''), m('$x_1/x_0$ ifodasi', 1.5, r"$\dfrac{x_1}{x_0} = \dfrac{k_\mathrm{a}[\mathrm{H}](2k_\mathrm{d} + k_\mathrm{r})}{k_\mathrm{d}(2k_\mathrm{d} + k_\mathrm{r}) + k_\mathrm{r}k_\mathrm{a}[\mathrm{H}]}$"), s('$x_1/x_0$', 1.5, 6.9e-2, '')],
  "Har uchala hosilani nolga tenglang; eng sodda tenglamadan boshlang.", r"$dx_2/dt = 0$ dan $x_2/x_1$ ni toping, so'ng uni $dx_0/dt = 0$ ga qo'ying.", ("Qaysi tenglamadan boshlash qulay?", [r"$dx_2/dt = 0$", r"$dx_1/dt = 0$", r"$x_0 = x_1 = x_2$"]), 'kinetika')
P('2.g', [s('$x_0$', 1, 0.94, ''), s('$x_1$', 1, 0.064, '', 2), s('$x_2$', 1, 1.8e-10, '', 3)],
  "Ulushlar yig'indisi birga teng.", r"$x_1$ va $x_2$ ni $x_0$ orqali nisbatlar yordamida yozib, yig'indiga qo'ying.", ("Qo'shimcha qaysi shart kerak?", [r"$x_0 + x_1 + x_2 = 1$", r"$x_0 = 1$", r"$x_1 = 2x_2$"]), 'kinetika')
P('2.h', s('H~2~ hosil bo\'lish tezligi', 2, 9.0e-6, 's^−1^'),
  "H~2~ faqat ikki atomli zarrada hosil bo'ladi.", "m = 2 uchun reaksiya tezligi formulasini yozing.", ("Qaysi ulush tezlikni belgilaydi?", [r"$x_2$", r"$x_1$", r"$x_0$"]), 'kinetika')
ABN = ['A modeli', 'B modeli', 'Hech bir model']
P('2.i', [t("Tezlikni belgilovchi bosqich — H atomlarining adsorbsiyasi: A modeliga tegishlimi?", 1, "Ha|Yo'q", "Ha", oz=True),
          t("Tezlikni belgilovchi bosqich — H~2~ molekulalarining desorbsiyasi", 1, ABN, 'Hech bir model', kop=True),
          t("Tezlikni belgilovchi bosqich — H atomlarining sirtdagi bimolekulyar reaksiyasi", 1, ABN, 'Hech bir model', kop=True),
          t("Tezlikni belgilovchi bosqich — ikkinchi H atomining adsorbsiyasi", 1, ABN, 'B modeli', kop=True),
          t("Adsorbsiyalangan atomlar sonidan qat'i nazar reaksiya borishi mumkin degan yashirin faraz sezilarli xatoga (kamida ikki baravar) olib keladi", 1, ABN, 'A modeli', kop=True),
          t("Zarradagi adsorbsiyalangan atomlar sonini 2 bilan cheklash sezilarli xatoga (kamida ikki baravar) olib keladi", 1, ABN, 'Hech bir model', kop=True)],
  "Hisoblangan uchta tezlikni (ikki model va simulyatsiya) va tezlik konstantalarini solishtiring.", "H~2~ hosil bo'lish tezligini adsorbsiya tezligi bilan hamda N ning qiymatini solishtiring.", ("Nimani solishtirish kerak?", ["Model tezliklarini simulyatsiya qiymati bilan", "Faqat tezlik konstantalarining birliklarini", "Zarraning o'lchamini gaz zichligi bilan"]), 'kinetika, yuza va nanokimyo',
  yechim="""| Mulohaza | A modeli | B modeli | Hech bir model |
|---|---|---|---|
| Tezlikni belgilovchi bosqich — H atomlarining adsorbsiyasi. | ✓ | (✓) | |
| Tezlikni belgilovchi bosqich — H~2~ molekulalarining desorbsiyasi. | | | ✓ |
| Tezlikni belgilovchi bosqich — H atomlarining sirtdagi bimolekulyar reaksiyasi. | | | ✓ |
| Tezlikni belgilovchi bosqich — ikkinchi H atomining adsorbsiyasi. | | ✓ | |
| Adsorbsiyalangan atomlar sonidan qat'i nazar reaksiya borishi mumkin degan yashirin faraz sezilarli xatoga (kamida ikki baravar) olib keladi. | ✓ | | |
| Zarradagi adsorbsiyalangan atomlar sonini 2 bilan cheklash sezilarli xatoga (kamida ikki baravar) olib keladi. | | | ✓ |

Birinchi mulohazada B modeli ustuni qavs ichidagi (✓) bilan berilgan, shuning uchun bu yerda faqat A modeli tekshiriladi.""")

# 3-masala
TS = [58, 60, 62, 64, 66]
P('3.a', [s(f'$x$ ({T} °C)', 0.5, v, '', 3) for T, v in zip(TS, [0.27, 0.41, 0.59, 0.73, 0.86])],
  "Signal ikki tur molekula hissalarining yig'indisi.", "F = 21(1 − x) + 43x ko'rinishida yozing.", ("x qanday ifodalanadi?", ["(F − 21)/(43 − 21)", "F/43", "(43 − F)/21"]), 'muvozanat, spektroskopiya')
P('3.b', [m('$K$ ifodasi', 1, "$K = x/(1-x)$")] + [s(f'$K$ ({T} °C)', 0.5, v, '', 5) for T, v in zip(TS, [0.38, 0.69, 1.4, 2.7, 6.3])],
  "Muvozanat konstantasi mahsulot va boshlang'ich modda konsentratsiyalari nisbati.", "Yoyilgan va buklangan shakl ulushlarini x orqali yozing.", ("K ifodasi qaysi?", ["x/(1 − x)", "(1 − x)/x", "x(1 − x)"]), 'muvozanat, biokimyo')
P('3.c', s('$T_m$', 1, 61, '°C', 1),
  "Suyuqlanish temperaturasida molekulalarning yarmi yoyilgan.", "K = 1 qaysi ikki temperatura orasida bo'lishini toping.", ("T~m~ da nima to'g'ri?", ["K = 1", "K = 0", "K = 0.5"]), 'muvozanat, biokimyo')
P('3.d', [m('Grafik', 2, "ln K ning 1/T ga bog'liqligi — to'g'ri chiziq: ‹y2›"), s('Δ*H*°', 2, 330, 'kJ mol^−1^', 3), s('Δ*S*°', 2, 980, 'J mol^−1^ K^−1^', 3)],
  "Vant-Goff tenglamasi: ln K ni 1/T ga qarshi chizing.", "Qiyalik −ΔH°/R ga teng; ΔS° ni kesishmadan yoki K = 1 bo'ladigan temperaturadan toping.", ("Qaysi grafik to'g'ri chiziq beradi?", ["ln K — 1/T", "K — T", "ln K — T"]), 'termodinamika, muvozanat')
P('3.e', s('$K$ (25 °C)', 2, 6.9e-7, '', 66),
  r"$\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ$ va $\Delta G^\circ = -RT\ln K$ bog'lanishlari kerak.", "Avval 298 K dagi ΔG° ni hisoblang; eksponenta yaxlitlashga juda sezgir.", ("Birinchi qadam qaysi?", ["298 K da ΔG° ni hisoblash", "58 °C dagi K ni interpolyatsiyalash", "ΔS° ni R ga bo'lib K deb olish"]), 'termodinamika, muvozanat',
  yechim=r"""Δ*H*° = 330000 J mol^−1^ va Δ*S*° = 980 J mol^−1^ K^−1^ bo'lsa, 25 °C da Δ*G*° = 35000 J mol^−1^, demak *K* = 6.9·10^−7^.

[Tarjimon izohi: Δ*G*° = 35000 J mol^−1^ qiymati yaxlitlanmagan Δ*H*° va Δ*S*° (grafik tenglamasidan) bilan chiqadi va *K* ≈ 7.4·10^−7^ beradi; yaxlitlangan 330 kJ mol^−1^ va 980 J mol^−1^ K^−1^ bilan hisoblansa, Δ*G*° taxminan 38000 J mol^−1^, *K* ≈ 2.4·10^−7^ bo'ladi.]""")
P('3.f', [m('Grafik', 2, "ln[yoyilgan oqsil] ning vaqtga bog'liqligi — to'g'ri chiziq: ‹y3›"), s('$k_f$', 2, 50, 's^−1^', 3)],
  "Birinchi tartibli reaksiyaning integral tenglamasi kerak.", "ln c ni vaqtga qarshi chizing; vaqt millisekundda ekanini unutmang.", ("Birinchi tartibda nima chiziqli?", ["ln c — t", "1/c — t", "c — t"]), 'kinetika, biokimyo')
P('3.g', s('$k_u$', 2, 3.5e-5, 's^−1^', 66),
  "Muvozanatda to'g'ri va teskari reaksiya tezliklari teng.", "K = k~u~/k~f~ bog'lanishidan foydalaning.", ("Qaysi bog'lanish to'g'ri?", ["K = k~u~/k~f~", "K = k~f~/k~u~", "K = k~u~ · k~f~"]), 'kinetika, muvozanat')
P('3.h', s('Aktivlanish energiyasi', 2, 61, 'kJ mol^−1^', 2),
  "Arrenius tenglamasini ikki temperatura uchun yozing.", r"$\ln(k_2/k_1) = -\frac{E_a}{R}(1/T_2 - 1/T_1)$, 20 va 25 °C qiymatlari bilan.", ("Qaysi tenglama kerak?", ["Arrenius tenglamasi", "Nernst tenglamasi", "Mixaelis–Menten tenglamasi"]), 'kinetika')

# 4-masala
P('4.a', [m('A', 4, "(*S*)-tetragidrofuran-3-ol. Barcha oraliq mahsulotlar: ‹y4›"), m('B', 3, "(*S*)-tetragidrofuran-3-il xlorformiat"),
          m('C', 2, "(*S*)-tetragidrofuran-3-il va *N*-gidroksisuksinimidning aralash karbonati (N-suksinimidil karbonat), C~9~H~11~NO~6~"),
          m('W', 3, "Boc bilan himoyalangan aminospirt; ikkinchi azotda izobutil guruhi (NH–CH~2~CH(CH~3~)~2~)"), m('X', 3, "W ning 4-nitrobenzolsulfonamidi"),
          m('Y', 2, "X dan Boc himoyasi olib tashlangan erkin amin"), m('Z', 3, "Y va C dan hosil bo'lgan karbamat (nitro guruhi saqlangan)")],
  "Gidroborlash–oksidlash, epoksidning amin bilan ochilishi va himoya guruhlari kimyosi kerak.", "Xiral boran digidrofuranga suv elementlarini qayerga biriktirishini aniqlang; epoksidda amin kam to'silgan uglerodga hujum qiladi.",
  ("Izobutilamin epoksidning qayeriga hujum qiladi?", ["Kam to'silgan chekka CH~2~ uglerodiga", "Ko'proq to'silgan CH uglerodiga", "Karbamat karboniliga"]), 'organik sintez, stereokimyo')
P('4.b', m('Amprenavir', 3, "Z dagi nitro guruhi amino guruhga qaytarilgan: ‹y5›"),
  "H~2~/Pd–C qaysi funksional guruhga ta'sir qilishini o'ylang.", "Z tuzilishida katalitik gidrogenlashga moyil guruhni toping; stereomarkazlar o'zgarmaydi.", ("H~2~/Pd–C bu yerda nimani o'zgartiradi?", ["Nitro guruhini", "Benzol halqasini", "Sulfonamid bog'ini"]), 'organik sintez')

# 5-masala
P('5.a', [m('A', 2, "Allil xlorid (3-xlorpropen): ‹y6›"), m('B', 2, "1,3-dixlorpropan-2-ol va/yoki 2,3-dixlorpropan-1-ol")],
  "Yorug'likda xlorlash radikal mexanizmda boradi; HOCl esa qo'sh bog'ga birikadi.", "Radikal sharoitda propenning qaysi C–H bog'i eng oson uzilishini aniqlang.", ("Cl~2~, hν sharoitida propen bilan nima bo'ladi?", ["Allil holatda radikal o'rin olish", "Qo'sh bog'ga birikish", "Polimerlanish"]), 'organik sintez, mexanizm')
P('5.b', m('Reagent', 1, "NaOH yoki boshqa mos asos"),
  "Galogengidrindan epoksid hosil bo'lishi — ichki molekulyar nukleofil almashinish.", "OH guruhini alkoksidga aylantiradigan reagent tanlang.", ("Galogengidrindan epoksid qanday olinadi?", ["Asos ta'sirida", "Kislota ta'sirida", "Qaytaruvchi ta'sirida"]), 'organik sintez')
P('5.c', [m('D', 2, "Izopropilbenzol (kumol). D, E, F: ‹y7›"), m('E', 2, "1,4-diizopropilbenzol"), m('F', 2, "1,2-diizopropilbenzol")],
  "Fridel–Krafts alkillash; ^13^C signallari soni molekula simmetriyasini ko'rsatadi.", "Element tarkibidan formulalarni toping, so'ng izomerlardagi turlicha uglerodlarni sanang.", ("E va F ni nima ajratadi?", ["Simmetriya, ya'ni ^13^C signallari soni", "Element tarkibi", "Molyar massa"]), 'organik sintez, spektroskopiya')
P('5.d', m('G', 3, "Kumol gidroperoksidi, C~6~H~5~C(CH~3~)~2~OOH: ‹y8›"),
  "Kraxmal-yodid qog'ozining ko'karishi oksidlovchi borligini bildiradi.", "D ning qaysi C–H bog'i kislorod bilan eng oson reaksiyaga kirishishini o'ylang.", ("Ko'k rang nimani bildiradi?", ["Modda yodidni yodgacha oksidlaydi", "Modda kuchli asos", "Modda qaytaruvchi"]), 'organik sintez, spektroskopiya')
P('5.e', m('H', 3, "Bisfenol A, 2,2-bis(4-gidroksifenil)propan: ‹y9›"),
  "Kislotali sharoitda keton fenol halqasini elektrofil sifatida alkillaydi; spektrlar simmetriyani ko'rsatadi.", "Aromatik sohadagi ikkita dublet halqada o'rinbosarlar qanday joylashganini aytadi.", ("Ikkita aromatik dublet nimani ko'rsatadi?", ["Para-almashingan benzol halqasini", "Orto-almashingan halqani", "Monoalmashingan halqani"]), 'organik sintez, spektroskopiya')
P('5.f', m('Rezonans tuzilishi', 1, "Kislorodda musbat zaryad (C=O^+^H), para-uglerodda manfiy zaryad: ‹y10›"),
  "OH guruhining bo'linmagan elektron jufti halqaga delokallashadi.", "Para-uglerodda manfiy zaryad bo'ladigan tuzilishni chizing.", ("OH guruhi qaysi holatlarni faollashtiradi?", ["Orto va para", "Faqat meta", "Hech birini"]), 'mexanizm')
P('5.g', m('I', 2, "2-[2-(4-gidroksifenil)propan-2-il]fenol (*orto, para*-izomer). *meta, para*-izomer ham berilgan ma'lumotlarga mos keladi: ‹y11›"),
  "I — H ning izomeri, lekin simmetriyasi pastroq.", "12 ta uglerod signali ikkala halqa turlicha ekanini ko'rsatadi; fenolning boshqa faol holatini o'ylang.", ("Nega I da signallar ko'proq?", ["Ikki halqa turlicha almashingan", "Molekulada xlor bor", "Molekula ikki marta og'irroq"]), 'spektroskopiya, organik sintez')
P('5.h', [m('J', 2, "1-fenoksi-3-xlorpropan-2-ol. J, K, L: ‹y12›"), m('K', 2, "2-(fenoksimetil)oksiran"), m('L', 2, "1,3-difenoksipropan-2-ol")],
  "Fenoksid nukleofil sifatida epoksid halqasini ochadi.", "Berilgan molekulyar formulalarni ketma-ket solishtiring: qayerda HCl ajraladi, qayerda yana bir fenol qo'shiladi?", ("J dan K ga o'tishda nima bo'ladi?", ["HCl ajralib, epoksid qayta yopiladi", "Ikkinchi fenol birikadi", "Suv birikadi"]), 'organik sintez, mexanizm')
P('5.i', m('M', 2, "Bisfenol A diglitsidil efiri: ‹y13›"),
  "H ikkita fenol guruhiga ega.", "Har bir fenol guruhi ortiqcha C bilan qanday reaksiyaga kirishishini 5.h dan oling.", ("Ortiqcha C bilan nechta OH guruhi reaksiyaga kirishadi?", ["Ikkalasi ham", "Faqat bittasi", "Hech biri"]), 'organik sintez, polimerlar')
P('5.j', m('N', 4, "Ikki uchida epoksid halqasi bor oligomer; takrorlanuvchi bo'g'in –O–C~6~H~4~–C(CH~3~)~2~–C~6~H~4~–O–CH~2~CH(OH)CH~2~–: ‹y14›"),
  "H ham, C ham ikki funksiyali — zanjir o'sishi mumkin.", "C oz ortiqcha bo'lganda zanjirning ikkala uchi qaysi guruh bilan tugashini aniqlang.", ("Zanjir uchlarida nima bo'ladi?", ["Epoksid halqalari", "Fenol OH guruhlari", "Xlor atomlari"]), 'polimerlar, organik sintez')
P('5.k', m('O ning takrorlanuvchi bo\'g\'ini', 3, "M ning ikkala epoksid halqasi etan-1,2-diaminning azotlari bilan ochiladi (–CH~2~CH(OH)CH~2~–NH–CH~2~CH~2~–NH–CH~2~CH(OH)CH~2~–): ‹y15›"),
  "Amin epoksid halqasini nukleofil sifatida ochadi.", "Bitta M va bitta diamin bo'g'inini kam to'silgan uglerod orqali ulang.", ("Ochilishda qanday guruh hosil bo'ladi?", ["Ikkilamchi spirt va amin", "Efir va amid", "Keton va amin"]), 'polimerlar, organik sintez')

# 6-masala
VI = ['1', '2', '3', '4', '1 (bitta ∗)', '2 (bitta ∗)', '3 (bitta ∗)', '4 (bitta ∗)']
JAD = {'MA~5~B': ('1', '1', '1'), 'MA~4~B~2~': ('3', '3*', '2'), 'MA~3~B~3~': ('3', '3*', '2'), 'MA~4~(C—C)': ('1', '2', '1'), 'MA~2~(C—C)~2~': ('2', '4*', '2*'), 'M(C—C)~3~': ('1', '2', '1*')}
P('6.a', [t(f'{k}: {g}', 1, VI, v.replace('*', ' (bitta ∗)'), oz=True) for k, vs in JAD.items() for g, v in zip(('X', 'Y', 'Z'), vs)],
  "Simmetriya amallari bilan ustma-ust tushadigan joylashuvlarni bitta deb sanang.", "Avval B ligandlar (yoki bidentat ko'priklar) juftining barcha turlicha joylashuvlarini yozing, so'ng har birining ko'zgu aksini tekshiring.",
  ("Qachon yulduzcha qo'yiladi?", ["Izomer ko'zgu aksi bilan ustma-ust tushmasa", "Izomerda bidentat ligand bo'lsa", "Ikki B ligand qarama-qarshi tursa"]), 'koordinatsion kimyo, stereokimyo')
P('6.b', [m('Oktaedrik maydon', 2.5, "Yuqorida d~x²−y²~, d~z²~; pastda d~xy~, d~xz~, d~yz~. Ikkala sxema: ‹y16›"), m('Trigonal prizmatik maydon', 2.5, "Yuqoridan pastga: d~xz~, d~yz~; d~z²~; d~x²−y²~, d~xy~")],
  "Orbitallar ligandlarga qanchalik yaqin yo'nalgan bo'lsa, energiyasi shuncha yuqori.", "Rasmdagi koordinata o'qlariga nisbatan ligandlar joylashuvini va guruhdagi orbitallar sonini solishtiring.", ("Oktaedrda qaysi orbitallar ligandlarga qaragan?", ["d~x²−y²~ va d~z²~", "d~xy~ va d~xz~", "d~yz~ va d~xy~"]), 'koordinatsion kimyo')
P('6.c', [m('[Mn(H~2~O)~6~]^2+^', 2, "Yuqori spinli: pastki uchta orbitalda 3 ta va yuqorigi ikkitasida 2 ta juftlashmagan elektron. Ikkala diagramma: ‹y17›"), m('[Mn(CN)~6~]^2−^', 2, "Pastki uchta orbitalda 3 ta juftlashmagan elektron")],
  "Metallning oksidlanish darajasi va d elektronlar sonini toping; magnit momenti toq elektronlar sonini beradi.", r"$\mu = \sqrt{n(n+2)}$ formulasidan har bir moment uchun n ni toping.", ("Birinchi qadam qaysi?", ["Har bir kompleksda Mn ning d elektronlari sonini topish", "Ligandlar massasini hisoblash", "ΔE ni nanometrda hisoblash"]), 'koordinatsion kimyo')
P('6.d', [m('A', 3, "Trigonal prizmatik: pastki sathda bitta elektron jufti va bitta toq elektron. Ikkala diagramma: ‹y18›"), m('B', 3, "Oktaedrik: pastki sathda bitta elektron jufti va ikkita toq elektron")],
  "Ligandlarning zaryadidan Re ning oksidlanish darajasini, ligandlar geometriyasidan maydon turini aniqlang.", "Har bir kompleksdagi d elektronlar sonini sanab, mos ajralish sxemasiga joylashtiring.", ("Nimadan boshlanadi?", ["Re ning oksidlanish darajasi va geometriyani aniqlashdan", "Fenil guruhlarini sanashdan", "Kompleksning rangini aniqlashdan"]), 'koordinatsion kimyo')
P('6.e', [m('C', 1, "[Co(NH~3~)~6~]Cl~3~. C va D: ‹y19›"), m('D', 1, "[Co(NH~3~)~5~Cl]Cl~2~"), m('E', 1, "*sis*-[Co(NH~3~)~4~Cl~2~]Cl (E va F o'rni almashishi mumkin): ‹y20›"), m('F', 1, "*trans*-[Co(NH~3~)~4~Cl~2~]Cl"), m('G', 1, "[Co(NH~3~)~3~Cl~3~] (*mer*- yoki *fas*-izomer): ‹y21›")],
  "O'tkazuvchanlik eritmadagi ionlar soniga, AgNO~3~ bilan cho'kma esa tashqi sferadagi xloridga bog'liq.", "G elektr o'tkazmaydi — shundan boshlab, har bir keyingi birikmada tashqi sferadagi Cl^−^ sonini aniqlang.", ("AgNO~3~ qaysi xlorni cho'ktiradi?", ["Tashqi sferadagi Cl^−^ ionlarini", "Kobaltga bog'langan Cl ni", "Barcha Cl ni bir xil"]), 'koordinatsion kimyo, stereokimyo')
P('6.f', s('Cl ning massa ulushi', 2, 28.1, '%', 1),
  "Argentometrik titrlashda Ag^+^ va Cl^−^ 1:1 reaksiyaga kirishadi.", "Sarflangan AgNO~3~ modda miqdorini hisoblang.", ("Birinchi qadam qaysi?", ["n(Ag^+^) = c·V ni topish", "H ning molyar massasini taxmin qilish", "AgCl ning eruvchanligini hisoblash"]), 'analitik kimyo, stexiometriya')
P('6.g', s('NH~3~ ning massa ulushi', 3, 27.1, '%', 1),
  "Bu teskari titrlash.", "Dastlabki HCl miqdoridan KOH sarflagan miqdorni ayiring.", ("Ammiak miqdori qanday topiladi?", ["Dastlabki HCl − KOH bilan neytrallangan HCl", "KOH miqdoriga teng deb", "HCl va KOH miqdorlarini qo'shib"]), 'analitik kimyo, stexiometriya')
P('6.h', m('Tenglama', 2, "Co~2~O~3~ + 2KI + 6HCl → 2CoCl~2~ + I~2~ + 3H~2~O + 2KCl"),
  "Co(III) kislotali muhitda yodidni oksidlaydi.", "Avval Co va I ning oksidlanish darajasi o'zgarishini yozib, elektron balansini tuzing.", ("Kobalt qanday holatga o'tadi?", ["Co(II) gacha qaytariladi", "Co(III) holida qoladi", "Co metaligacha qaytariladi"]), 'elementlar kimyosi, analitik kimyo')
P('6.i', s('Co ning massa ulushi', 4, 31.2, '%', 1),
  "Yodometriya: tiosulfat → yod → kobalt zanjiri bo'yicha stexiometriya.", "Tiosulfat miqdoridan I~2~ miqdorini toping.", ("I~2~ va tiosulfat nisbati qaysi?", ["1 : 2", "1 : 1", "2 : 1"]), 'analitik kimyo, stexiometriya')
P('6.j', [t('Kislorodli zarra', 4, ['H~2~O', 'HO^−^', 'O^2−^'], 'HO^−^')],
  "Uchala massa ulushidan qolgan massani toping va zaryadlar balansini tekshiring.", "100 g namuna uchun Co, NH~3~ va Cl mol nisbatini hisoblang.", ("Zarrani qaysi mulohaza aniq ajratadi?", ["Zaryadlar balansi", "Molyar massaning o'zi", "Kompleksning rangi"]), 'stexiometriya, koordinatsion kimyo')
P('6.k', m('Empirik formula', 2, "Co~2~N~6~H~21~O~3~Cl~3~"),
  "Oldingi punktdagi mol nisbatlarini butun sonlarga keltiring.", "Co, N, Cl va kislorodli zarra nisbatini yozib, vodorodlarni jamlang.", ("Empirik formula nima?", ["Atomlarning eng kichik butun sonli nisbati", "Molekulaning haqiqiy tarkibi", "Faqat ichki sfera tarkibi"]), 'stexiometriya')
P('6.l', m('H ning tuzilishi', 6, "[Co{(μ-OH)~2~Co(NH~3~)~4~}~3~]Cl~6~ (geksol tuzi): ‹y22›"),
  "Barcha xlorid tashqi sferada, har bir kobalt oktaedrik; gidroksid ko'prik bo'la oladi.", "Empirik formulani ikkilantiring: markaziy kobaltga uchta bir xil bidentat bo'lak bog'lanishini o'ylang.", ("Xiralikni nima ta'minlaydi?", ["Uchta bidentat ligandli oktaedr", "Uglerod stereomarkazi", "Tashqi sferadagi xlorid"]), 'koordinatsion kimyo, stereokimyo')
