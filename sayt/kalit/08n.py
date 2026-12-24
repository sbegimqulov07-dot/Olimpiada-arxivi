MANBA = "Masalalar va yechimlar bitta manbadan — 40-IChO (Budapesht, 2008) rasmiy to'plamining o'zbekcha tarjimasidan."

P('1.a', m("To'rtta kislota formulasi", 4, "Masalan: **HCl, HBr, HI, HNO~3~** (HClO~4~ ham). Har qanday bir asosli kuchli kislota qabul qilinadi, HF qabul qilinmaydi."),
 "O'n marta suyultirishda pH roppa-rosa bir birlikka o'zgarishi [H⁺] bilan umumiy konsentratsiya orasidagi qanday bog'lanishni bildiradi?", "pH = −lg c bo'ladigan kislotalar qanday xossaga ega ekanini o'ylang.",
 ("Qaysi shartda pH = −lg c bo'ladi?", ["Kislota bitta proton beradi va to'liq dissotsilanadi", "Kislota kuchsiz va kam dissotsilanadi", "Kislota ikkala protonini ham to'liq beradi"]), 'kislota-asos muvozanati')
P('1.b', t("Sulfat kislota bo'lishi mumkinmi?", 2, "Ha|Yo'q", "Yo'q"),
 "Sulfat kislotaning birinchi dissotsilanish bosqichi suvda qanday boradi?", "[H⁺] ni kislotaning umumiy konsentratsiyasi bilan solishtiring — ikkinchi bosqich ham hissa qo'shadi.", None, 'kislota-asos muvozanati')
P('1.c', [t("Sirka kislota bo'lishi mumkinmi?", 1, "Ha|Yo'q", "Ha"), s('pH', 7, 6.25, '', 2)],
 "[H⁺] = c sharti kuchsiz kislotada qaysi holda bajarilishi mumkin? Suvning dissotsilanishini unutmang.", "Material va zaryad balansini yozib, [HA] ni boshqa ion konsentratsiyasi bilan bog'lang.",
 ("Juda suyultirilgan kuchsiz kislota eritmasida yana qaysi muvozanat hisobga olinadi?", ["Suvning avtoprotolizi", "Kislotaning bug'lanishi", "Sirka kislotaning dimerlanishi"]), 'kislota-asos muvozanati',
 rub=[(1, "\"Ha\" belgilangan"), (4, "c = [HA] + [A⁻] = [H⁺], zaryad balansi, [HA] = [OH⁻] va K ifodasi"), (3, "pH = 6.25 (6–7 oralig'idagi mantiqiy taxminning o'zi 1 ball)")])
P('1.d', [t("EDTA bo'lishi mumkinmi?", 1, "Ha|Yo'q", "Ha"), s('$c_{\\mathrm{EDTA}}$', 7, 0.0071, 'mol dm^-3^', 3)],
 "Eritma ancha kislotali deb faraz qiling: qaysi dissotsilanish bosqichlarini tashlab yuborish mumkin?", "[H⁺] = c shartini material va zaryad balansiga qo'ying, so'ng H₄A va H₂A²⁻ ni solishtiring.", None, 'kislota-asos muvozanati',
 rub=[(1, "\"Ha\" belgilangan"), (1, "3- va 4-bosqichlar e'tiborga olinmaydi"), (3, "Material balans, zaryad balansi va [H₄A] = [H₂A²⁻]"), (2, "[H⁺]² = K₁K₂"), (1, "c = 0.0071 mol/dm³")])

P('2.a', m('A–H tuzilishlari', 18, "‹y4›\n\n**A** naftalin, **B** dekalin, **C** dekalin-4a-ol, **D** Δ^9,10^-oktalin, **E** siklodekan-1,6-dion, **F** bisiklik to'yinmagan keton, **G** bisiklik spirt, **H** azulen."),
 "A — tanish aromatik uglevodorod. C natriy bilan gaz ajratadi, ammo oksidlanmaydi: u qanday spirt?", "D → E ozonolizida halqalar orasidagi qo'sh bog' uziladi; E → F esa ichki aldol kondensatsiyasi.",
 ("C xrom kislota bilan reaksiyaga kirishmasligi nimani ko'rsatadi?", ["C — uchlamchi spirt", "C — birlamchi spirt", "C — oddiy efir"]), 'organik sintez',
 rub=[(2, "A"), (2, "B"), (2, "C"), (2, "D"), (2, "E"), (4, "F"), (2, "G"), (2, "H")])

P('3.a', m('A va B (vinpocetin) tuzilishlari', 4, "‹y6›\n\nChapda **A** (metil apovinkaminat), o'ngda **B** (vinpocetin — etil apovinkaminat)."),
 "Konsentrlangan H₂SO₄ uchlamchi spirtdan nimani tortib oladi?", "NaOH va C₂H₅Br ketma-ketligi efir guruhini boshqasiga almashtiradi.", None, 'organik sintez')
P('3.b', m('C, D, E, F tuzilishlari', 8, "‹y7›\n\n**C** apovinkamin kislota; **D** etil vinkaminat (ikkala stereoizomer ham qabul qilinadi); **E** 10-gidroksivinpocetin (OH ning istalgan aromatik holati qabul qilinadi); **F** vinpocetin N-oksidi."),
 "C va D gidroliz yoki gidratlanish mahsulotlari, E va F oksidlanish mahsulotlari. Kislotalilik tartibidan funksional guruhlarni toping.", "Stereoizomerlar soni yangi xiral markaz paydo bo'lgan-bo'lmaganini ko'rsatadi; F esa svitter-ion.",
 ("F ning svitter-ion ekani va kislotali vodorodi yo'qligi qaysi guruhga mos?", ["N-oksid", "Karboksil guruh", "Fenol gidroksili"]), 'biokimyo, organik sintez',
 rub=[(2, "C"), (2, "D"), (2, "E"), (2, "F")])
P('3.c', m('Rezonans tuzilish', 2, "‹y8›\n\nN^+^=C bog' va qo'shni CH da manfiy zaryad: proton CH ga, OH esa efir guruhi turgan uglerodga birikadi."),
 "Enamin tizimida azotning erkin elektron jufti qayerga siljishi mumkin?", "Zaryadlar ajralgan shaklni chizing va proton qaysi uglerodga birikishini aniqlang.", None, 'mexanizm, stereokimyo')

P('4.a', m('Reaktiv va ikkala mahsulot', 6, "‹y9›\n\n(i) H^+^: 2-metoksi-2-metilpropan-1-ol; (ii) NaOCH~3~: 1-metoksi-2-metilpropan-2-ol."),
 "Kislota va asos katalizida halqaning qaysi C–O bog'i uzilishi kirish matnida aytilgan.", "Kislotada barqarorroq karbeniy ionga, asosda esa sterik ochiqroq uglerodga qarang.",
 ("Asos katalizida nukleofil qaysi uglerodga hujum qiladi?", ["Kamroq to'silgan uglerodga", "Ko'proq o'rinbosarli uglerodga", "Metil guruh uglerodiga"]), 'mexanizm')
P('4.b', m('Mahsulot (stereokimyosi bilan)', 2, "‹y12›\n\nRS^−^ allil uglerodiga hujum qiladi (konfiguratsiya teskarisiga o'zgaradi), qo'shni uglerodda OH."),
 "Epoksidning ikki uglerodidan qaysi biri qo'sh bog'lar tizimiga qo'shni?", "Nukleofil epoksid kislorodiga teskari tomondan hujum qiladi.", None, 'mexanizm, stereokimyo')
P('4.c', m('Reaktiv va mahsulot (stereokimyosi bilan)', 6, "‹y11›"),
 "Ikki molekula epoksid bir-birining halqasini ochib, olti a'zoli halqa hosil qiladi.", "Qaysi uglerodga hujum bo'lishini va stereomarkazdagi bog'lar uzilish-uzilmasligini tekshiring.", None, 'stereokimyo, mexanizm',
 rub=[(2, "Reaktiv tuzilishi"), (2, "Mahsulot — 2,5-dimetil-1,4-dioksan"), (2, "Mahsulot stereokimyosi (2S,5S)")])
P('4.d', m('Reaktiv va 1,4-dioksan stereoizomerlari', 8, "‹y13›\n\nReaktiv (yuqorida) va mahsulotlar: **R,R**, **S,S**, **R,S (mezo)**."),
 "Bu epoksidda bitta uglerod uchlamchi: kislota katalizida u orqali qanday zarracha hosil bo'ladi?", "Mahsulotda ikkita stereomarkaz bor; ularning barcha turli kombinatsiyalarini sanang.",
 ("Tekis karbeniy ion orqali borgan reaksiyada stereomarkaz bilan nima bo'lishi mumkin?", ["Ikkala konfiguratsiya ham hosil bo'ladi", "Faqat dastlabki konfiguratsiya qoladi", "Stereomarkaz yo'qoladi va mahsulotda qayta paydo bo'lmaydi"]), 'stereokimyo',
 rub=[(2, "Reaktiv tuzilishi"), (2, "R,R izomer"), (2, "S,S izomer"), (2, "R,S (mezo) izomer")])
P('4.e', m('1,4-dioksan stereoizomerlari', 6, "‹y14›\n\n**R,R**, **S,S** va **R,S (mezo)**."),
 "Endi boshlang'ich moddada ikkala enantiomer ham bor.", "Ikkita stereomarkazli, bir xil o'rinbosarli dioksanning nechta stereoizomeri bo'lishi mumkin?", None, 'stereokimyo')

P('5.a', [m('A', 8, "Ba(NO~2~)~2~"), m('B', 8, "(NH~4~)~2~SO~4~"), m('C', 4, "BaSO~4~"), m('D', 4, "BaO"), m('E', 4, "BaCO~3~"), m('F', 14, "BaO~2~"),
  m("Bonus: A ham, B ham to'g'ri bo'lsa", 25, "A = Ba(NO~2~)~2~ va B = (NH~4~)~2~SO~4~ ikkalasi ham to'g'ri aniqlangan bo'lsa, 25 ball.")],
 "D suv bilan eritma, eritma esa havoda oq cho'kma beradi: D qanday birikma? E va F massalari nisbatidan metallni toping.", "C ning massasidan A va B ning ekvivalent massalarini hisoblang; B eritmasi D bilan hid chiqaradi.",
 ("B va D reaksiyasidagi o'ziga xos hid B tarkibida qaysi ion borligini ko'rsatadi?", ["Ammoniy ioni", "Sulfid ioni", "Atsetat ioni"]), 'analitik kimyo, elementlar kimyosi, stexiometriya')
P('5.b', m('Barcha reaksiya tenglamalari', 33, "Ba(NO~2~)~2~ = BaO + NO + NO~2~\n\nBa^2+^ + SO~4~^2−^ = BaSO~4~\n\n2NO~2~^−^ + 2I^−^ + 4H^+^ = 2NO + I~2~ + 2H~2~O\n\nNH~4~^+^ + NO~2~^−^ = N~2~ + 2H~2~O\n\nBaO + H~2~O = Ba^2+^ + 2OH^−^\n\nBa^2+^ + 2OH^−^ + CO~2~ = BaCO~3~ + H~2~O\n\nBaO + CO~2~ = BaCO~3~\n\n2BaO + O~2~ = 2BaO~2~\n\nBaO~2~ + 2I^−^ + 4H^+^ = Ba^2+^ + I~2~ + 2H~2~O\n\nBaCO~3~ = BaO + CO~2~\n\nNH~4~^+^ + OH^−^ = NH~3~ + H~2~O"),
 "Matnni gapma-gap o'qib, har bir o'zgarishga bitta tenglama yozing; filtratni qaynatish ham reaksiya.", "Filtratda qoldiqsiz bug'lanadigan tuz bor; kislotali KI bilan nitrit va peroksid reaksiyaga kirishadi.", None, 'elementlar kimyosi, stexiometriya',
 rub=[(6, "A ning parchalanishi"), (2, "BaSO₄ cho'kishi"), (4, "Nitrit + yodid"), (8, "Ammoniy nitritning parchalanishi"), (3, "BaO + suv, eritma + CO₂, BaO + CO₂ (har biri 1)"), (4, "BaO₂ hosil bo'lishi"), (4, "BaO₂ + yodid"), (2, "BaCO₃ parchalanishi va NH₄⁺ + OH⁻ (har biri 1)")])

P('6.a', s("A turdagi bo'shliqlar soni", 3, 2, ''), "A bo'shliq — dodekaedrning ichi. Yacheykada dodekaedrlar qanday joylashgan?", "Hajmi markazlashgan kubda uchlar va markazdagi obyektlarning ulushlarini qo'shing.", None, 'kristallar va qattiq jism')
P('6.b', s('Suv molekulalari soni', 5, 46, ''),
 "Dodekaedrlardagi va yoqlardagi molekulalarni alohida sanang.", "Yoqdagi molekula ikkita yacheykaga tegishli.", None, 'kristallar va qattiq jism')
P('6.c', s('Suv : mehmon nisbati', 3, 5.75, '', 1),
 "Bo'shliqlarning ikkala turini ham hisobga oling.", "Har bir bo'shliqda bitta mehmon molekula; suv soni b) punktda topilgan.", None, 'kristallar va qattiq jism, stexiometriya')
P('6.d', s('Metan gidratining zichligi', 6, 0.962, 'g cm^-3^', 2),
 "Zichlik = yacheykadagi molekulalar massasi / yacheyka hajmi.", "Qirra uzunligidan hajmni toping; yacheykada nechta metan va nechta suv borligini oldingi punktlardan oling.", None, 'kristallar va qattiq jism')
P('6.e', [s("Suv : xlor molekulasi nisbati", 3, 7.68, '', 2), t("Qaysi bo'shliqlar to'lgan?", 3, ["Ba'zi A", "Ba'zi B", "Barcha A", "Barcha B"], "Barcha B")],
 "Zichlikdan yacheykaning massasini toping va undan suv massasini ayiring.", "Chiqqan Cl₂ molekulalari sonini har bir turdagi bo'shliqlar soni bilan solishtiring.", None, 'kristallar va qattiq jism, stexiometriya')
P('6.f', [s('r(A) uchun quyi chegara', 2, 234, 'pm', 1), s('r(A) uchun yuqori chegara', 2, 279, 'pm', 1), s('r(B) uchun quyi chegara', 2, 279, 'pm', 1),
  m('Mulohaza: mehmon molekulalar radiuslari', 6, "Metan: 37 + 77 + 120 = 234 pm, ikkala bo'shliqqa sig'adi (3 ball). Xlor: 99 + 180 = 279 pm, faqat **B** ga sig'adi (3 ball).")],
 "Mehmon molekulaning radiusi: markazdan atomgacha kovalent masofa va atomning bog'lanmagan radiusi.", "Metan qaysi bo'shliqlarga sig'adi, xlor qaysilariga sig'maydi — shundan chegaralar chiqadi.",
 ("Molekulaning tashqi o'lchamini baholashda eng chetki atomning qaysi radiusi olinadi?", ["Bog'lanmagan (van-der-Vaals) radiusi", "Kovalent radiusi", "Ion radiusi"]), 'tuzilish va bog\'lanish, kristallar va qattiq jism')
P('6.g', [t(n, b, "–|0|+", v) for n, b, v in (('ΔG~m~(1)', 1, '+'), ('ΔG~m~(2)', 1, '–'), ('ΔH~m~(1)', 1, '–'), ('ΔH~m~(2)', 1, '–'), ('ΔS~m~(1)', 1, '–'), ('ΔS~m~(2)', 1, '–'), ('ΔS~m~(2) − ΔS~m~(1)', 1, '–'), ('ΔH~m~(2) − ΔH~m~(1)', 3, '–'))],
 "4 °C da muz va metan gidratining qaysi biri o'z-o'zidan hosil bo'ladi?", "Entalpiyalar farqi uchun ΔG = ΔH − TΔS ni ikkala jarayonga yozib, tengsizlik tuzing.",
 ("Gaz molekulasi qattiq karkasga kirganda entropiya qanday o'zgaradi?", ["Kamayadi", "Ortadi", "O'zgarmaydi"]), 'termodinamika')

P('7.a', [m('Ditionat hosil bo\'lishi', 1, "MnO~2~ + 2SO~2~ → Mn^2+^ + S~2~O~6~^2−^"), m('Sulfat hosil bo\'lishi', 1, "MnO~2~ + SO~2~ → Mn^2+^ + SO~4~^2−^")],
 "MnO₂ oksidlovchi: marganes qaysi ionga aylanadi?", "Ikki mahsulotda oltingugurtning oksidlanish darajasi har xil; elektron balansini tuzing.", None, 'elementlar kimyosi, stexiometriya')
P('7.b', m('Tenglama', 1, "MnS~2~O~6~ + Na~2~CO~3~ → Na~2~S~2~O~6~ + MnCO~3~"),
 "Ba(OH)₂ qo'shilgandan keyin eritmada qaysi kation va anion qoladi?", "Ion almashinish reaksiyasida kam eriydigan modda cho'kadi.", None, 'elementlar kimyosi')
P('7.c', [m('Kristallar tarkibi', 2, "Na~2~S~2~O~6~·2H~2~O"), m('130 °C dagi tenglama', 1, "Na~2~S~2~O~6~·2H~2~O → Na~2~S~2~O~6~ + 2H~2~O"), m('300 °C dagi tenglama', 1, "Na~2~S~2~O~6~ → Na~2~SO~4~ + SO~2~")],
 "130 °C dagi qoldiq BaCl₂ bilan cho'kma bermaydi: anion hali o'zgarmagan.", "Massa kamayishi foizidan har bir bosqichda ajralgan moddaning molyar massasini hisoblang.",
 ("300 °C dagi qoldiqning BaCl₂ bilan oq cho'kma berishi nimani ko'rsatadi?", ["Sulfat ioni hosil bo'lgan", "Xlorid ioni hosil bo'lgan", "Ditionat o'zgarmagan"]), 'elementlar kimyosi, stexiometriya')
P('7.d', m('Tenglama', 2, "S~2~O~6~^2−^ + Br~2~ + 2H~2~O → 2SO~4~^2−^ + 2Br^−^ + 4H^+^"),
 "Brom qaytariladi, oltingugurt esa eng yuqori oksidlanish darajasiga o'tadi.", "Zaryad va kislorod balansi uchun H₂O va H⁺ dan foydalaning.", None, 'elementlar kimyosi')
P('7.e', [s("Br~2~ bo'yicha tartib", 2, 0, ''), s("H^+^ bo'yicha tartib", 2, 1, ''), s("S~2~O~6~^2−^ bo'yicha tartib", 2, 1, ''), m('Tezlik tenglamasi', 1, "$v = k[\\mathrm{S_2O_6^{2-}}][\\mathrm{H^+}]$"), s('k', 1, 2.56e-5, 'dm^3^ mol^−1^ s^−1^', 3)],
 "Jadvalda bir vaqtda faqat bitta konsentratsiya o'zgargan qatorlarni solishtiring.", "Tartiblar aniqlangach, k = v₀ dan konsentratsiyalar ko'paytmasiga bo'lib topiladi; nanomolni molga o'tkazing.", None, 'kinetika')
P('7.f', [m('Zarra formulasi', 3, "SO~2~ (yoki H~2~SO~3~). HSO~3~^−^ yoki SO~3~^2−^ uchun 2 ball."), m('Reaksiya tenglamasi', 2, "S~2~O~6~^2−^ + H^+^ → HSO~4~^−^ + SO~2~")],
 "Mahsulotlardan biri gidrosulfat; u 275 nm da nur yutmaydi.", "Oksidlovchisiz bitta oltingugurt oksidlansa, ikkinchisi qaytariladi.", None, 'kinetika, spektroskopiya')
P('7.g', [s('$k_{obs}$ (psevdo birinchi tartib)', 2, 1.79e-5, 's^−1^', 3), s('k (ikkinchi tartib)', 2, 2.56e-5, 'dm^3^ mol^−1^ s^−1^', 3), m('Tezlikni belgilovchi bosqich', 4, "S~2~O~6~^2−^ + H^+^ → HSO~4~^−^ + SO~2~")],
 "Yarim o'zgarish vaqtini sekundga o'tkazing.", "Psevdo birinchi tartibli konstantada ortiqcha olingan modda konsentratsiyasi yashiringan.",
 ("Barcha oksidlovchilar uchun k bir xil chiqishi nimani bildiradi?", ["Sekin bosqichda oksidlovchi qatnashmaydi", "Barcha oksidlovchilar bir xil kuchga ega", "Oksidlovchi katalizator vazifasini bajaradi"]), 'kinetika, mexanizm')
P('7.h', [m('Optik zichlik ortadigan soha', 2, "2H~4~IO~6~^−^ + 7S~2~O~6~^2−^ + 2H~2~O + 2H^+^ → 14HSO~4~^−^ + I~2~"), m('Optik zichlik kamayadigan soha', 2, "I~2~ + S~2~O~6~^2−^ + 2H~2~O → 2HSO~4~^−^ + 2I^−^ + 2H^+^"),
  s('$t_{max}$', 5, 1900, 's', 3), s("Kamayish qiyaligi : ortish qiyaligi (ishorasi bilan)", 3, -7, '', 3)],
 "Ikkala sohada ham ditionat bir xil tezlikda parchalanadi; hosil bo'lgan SO₂ avval periodatni, keyin yodni qaytaradi.", "Yod hosil bo'lishi va sarflanishida 1 mol I₂ ga necha mol ditionat to'g'ri kelishini solishtiring.", None, 'kinetika, analitik kimyo')

P('8.a', m('[Cl⁻] formulasi', 3, "$[\\mathrm{Cl^-}] = 10^{-(E + 32.2)/59.1}$ mol dm^−3^ (E — mV da)"),
 "Elektrod potensiali lg c ga chiziqli bog'liq.", "Ikki kalibrlash nuqtasidan qiyalik va 1 mol/dm³ dagi potensialni toping.", None, 'elektrokimyo, analitik kimyo')
P('8.b', m('[Ce³⁺] formulasi', 3, "$[\\mathrm{Ce^{3+}}] = A_{295}/35.2$ mol dm^−3^"),
 "Buger–Lambert–Ber qonunini yozing.", "Yo'l uzunligi va molyar yutilish koeffitsienti berilgan.", None, 'spektroskopiya')
P('8.c', [s('$A_{295}$', 2, 0.352, '', 2), s('E', 2, 19.2, 'mV', 3)],
 "Eritmadagi Cl⁻ ikki manbadan keladi.", "Avval umumiy [Cl⁻] ni toping, so'ng a) formulasini teskarisiga yeching.", None, 'analitik kimyo, elektrokimyo')
P('8.d', m('Ikkita gaz', 2, "**HCl** va **Cl~2~** (O~3~, ClO~2~ ham): indikator rangi o'zgarmagan va o'chmagan."),
 "Metil oranj ham kislota-asos, ham oksidlanish-qaytarilish indikatori.", "Qaysi gazlar uning rangini o'zgartirgan yoki o'chirgan bo'lardi?", None, 'fotokimyo, elementlar kimyosi')
P('8.e', [t("d[" + i + "]/dt", 1, ["Manfiy (sezilarli kamayadi)", "Nol", "Musbat (sezilarli ortadi)"], "Nol", oz=True) for i in ('Ce^3+^', 'Cl^−^', 'H^+^')],
 "Jadvaldagi o'zgarishlarni o'lchov noaniqligi bilan solishtiring.", "H⁺ uchun eritmaning elektroneytralligidan foydalaning.", None, 'analitik kimyo')
P('8.f', s('Yutilgan nur ulushi', 2, 100, '%', 1),
 "Avval 254 nm dagi optik zichlikni hisoblang.", "O'tgan nur ulushi 10 ning −A darajasiga teng.", None, 'spektroskopiya, fotokimyo')
P('8.g', [s('Gaz miqdori', 2, 3.3e-4, 'mol', 3), m('Gazlar formulalari', 4, "H~2~ va O~2~"), m('Yoritishdagi reaksiya', 1, "$\\mathrm{2\\,H_2O \\xrightarrow{h\\nu} 2\\,H_2 + O_2}$")],
 "Bosim ortishi faqat yig'ilgan gazga tegishli.", "O't oldirilgandan keyin bosim deyarli dastlabki qiymatga qaytdi: qanday aralashma butunlay yo'qoladi?",
 ("Quritilgan gaz o't olib, bosim keskin kamayishi nimani ko'rsatadi?", ["Aralashma yonib suyuq mahsulot beradi", "Gaz kamera devorida yutiladi", "Argon kondensatlanadi"]), 'gazlar, fotokimyo')
P('8.h', s('Oxirgi bosim', 3, 104740, 'Pa', 0.5),
 "O't oldirilgandan keyin kamerada nimalar qoladi?", "Qoldiq bosimning argondan ortiq qismi yig'ilgan gaz miqdoriga bog'liqmi?", None, 'gazlar')
P('8.i', s("Kvant unumi (O~2~ hosil bo'lishi bo'yicha)", 5, 0.016, '', 7),
 "Kvant unumi = hosil bo'lgan mahsulot moli / yutilgan fotonlar moli.", "Bitta fotonning energiyasi va lampa quvvatidan 18 soatdagi fotonlar sonini toping; gaz aralashmasida O₂ ulushini oling.", None, 'fotokimyo')

P('9.a', [s('$E^\\circ_4$', 6, 1.26, 'V', 1), s('$E^\\circ_5$', 6, 0.550, 'V', 1)],
 "Elektronlar soni har xil yarim reaksiyalarning potensiallarini to'g'ridan-to'g'ri qo'shib bo'lmaydi.", "Birinchisi uchun ΔG° = −nFE° orqali qo'shing; ikkinchisida K₁ ni logarifm orqali kiriting.",
 ("Yarim reaksiyalarni birlashtirishda qaysi kattalik additiv?", ["ΔG°", "E°", "K"]), 'elektrokimyo, termodinamika')
P('9.b', [m('Barcha empirik formulalar', 5, "TlI, TlI~3~, TlI~5~, TlI~7~, TlI~9~"), m('Ikki birikmaga mos formula', 4, "TlI~3~: Tl^3+^(I^−^)~3~ yoki Tl^+^(I~3~^−^)"),
  t('Barqarorroq izomer', 6, ["Tl^3+^(I^−^)~3~", "Tl^+^(I~3~^−^)"], "Tl^+^(I~3~^−^)", oz=True), m('Izomerlanish reaksiyasi', 6, "Tl^3+^ + 3I^−^ = Tl^+^ + I~3~^−^")],
 "Talliy +1 yoki +3, anionlar I⁻ yoki I₃⁻; elektroneytrallikni saqlang.", "Barqarorlikni aniqlash uchun E°₄ ni yod tizimlarining potensiali bilan solishtiring: kim kimni oksidlaydi?", None, 'elementlar kimyosi, elektrokimyo')
P('9.c', [m('Reaksiya tenglamasi', 3, "Tl^+^ + I~3~^−^ + I^−^ → TlI~4~^−^"), s('Muvozanat konstantasi K', 12, 4.96e11, '', 5)],
 "Ortiqcha yodid kompleks hosil qilib, talliyning qaysi oksidlanish darajasini barqarorlashtiradi?", "Jarayonni uchta bosqichga bo'ling: talliyning oksidlanishi, triyodidning qaytarilishi, kompleks hosil bo'lishi. ΔG° larni qo'shing.", None, 'muvozanat, elektrokimyo, koordinatsion kimyo',
 rub=[(3, "Reaksiya tenglamasi"), (3, "ΔG°₄ = +243.1 kJ/mol"), (3, "ΔG°₅ = −106.1 kJ/mol"), (3, "ΔG°₆ = −203.8 kJ/mol"), (3, "K = 4.96·10¹¹")])
P('9.d', [m('Hisob-kitob (anionni aniqlash)', 4, "Tl~a~X~b~: $\\dfrac{204.4a}{204.4a + bM_X} = 0.895$. Faqat a = 2, b = 3 da M~X~ = 16.0 g/mol — X kislorod."), m('Empirik formula', 2, "Tl~2~O~3~"), m("Hosil bo'lish tenglamasi", 3, "2TlI~3~ + 6OH^−^ → Tl~2~O~3~ + 6I^−^ + 3H~2~O (o'ng tomonda H^+^ yoki H~3~O^+^ yozilsa 2 ball)")],
 "Massa ulushidan noma'lum anionning molyar massasini ifodalang.", "Talliy va anion sonlarining kichik butun qiymatlarini sinab, real element chiqadiganini tanlang.", None, 'stexiometriya, elementlar kimyosi')
