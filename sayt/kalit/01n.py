MANBA = "Masalalar va yechimlar bitta manbadan — 33-IChO (Mumbay) rasmiy to'plamining o'zbekcha tarjimasidan."
P('1.1', s('$\\lambda_L$', 1.5, 1641, 'Å', 1),
 "He^+^ uchun Ridberg doimiysi vodorodnikidan necha marta katta?", "Eng uzun to'lqin uzunligi n = 3 → n = 2 o'tishiga mos.", ("He⁺ uchun Ridberg doimiysi necha marta katta?", ["4 marta (Z²)", "2 marta", "Bir xil"]), 'kvant kimyosi',
 rub=[(0.5, "He^+^ uchun 1/λ = 4R~H~(1/2^2^ − 1/n^2^)"), (1, "λ~L~ ≈ 1641 Å")])
P('1.2', [m('Formula', 0.5, "$$\\dfrac{1}{\\lambda} = R_H\\left(\\dfrac{1}{1^2} - \\dfrac{1}{n^2}\\right),\\quad n = 2,3,4,\\ldots$$"), s('Asosiy holat energiyasi', 1, -13.6, 'eV', 1)],
 "Eng quyi holatga o'tishlar Lyman seriyasini beradi.", "Atomni ionlash chegarasi n → ∞ o'tishiga mos keladi.", None, 'kvant kimyosi',
 rub=[(0.5, "Seriya formulasi"), (0.5, "E = −hcR~H~"), (0.5, "Son qiymati, ishorasi bilan")])
P('1.3', [s('Eng quyi energiya', 1, -2.82, 'keV', 2), s('Birinchi Bor radiusi', 1, 2.6e-3, 'Å', 3)],
 "Myuonning massasi elektronnikidan 207 marta katta.", "$E \\propto m$, $r \\propto 1/m$.", ("Zarra massasi ortsa, orbita radiusi qanday o'zgaradi?", ["Massaga teskari proporsional kichrayadi", "Massaga proporsional ortadi", "O'zgarmaydi"]), 'kvant kimyosi')
P('1.4', s('Ehtimollik', 2, 5.41e-4, '', 3),
 "Ehtimollik = ehtimollik zichligi × qatlam hajmi.", "r = a~o~ da $|\\psi|^2$ ni hisoblab, $4\\pi a_0^2 \\times 0.001a_0$ ga ko'paytiring.", None, 'kvant kimyosi',
 rub=[(1, "Ehtimollik = |ψ(a~o~)|^2^ 4πa~o~^2^ × 0.001a~o~"), (1, "0.004e^−2^ = 5.41 × 10^−4^")])
P('1.5', [t('Yuqori katak (punktir chiziq)', 0.5, "(i)|(ii)", "(ii)"), t('Pastki katak', 0.5, "(i)|(ii)", "(i)")],
 "Ikki kanalning mahsulotlari turlicha energiyaga ega.", "Ion juftini hosil qilish uchun ko'proq energiya kerakmi yoki ikki neytral atomnimi?", None, 'kvant kimyosi, tuzilish va bog\'lanish')
P('1.6', [s('(i) kanal', 0.5, 4.7, 'eV', 3), s('(ii) kanal', 0.5, 17.6, 'eV', 3)],
 "D~e~ — egri chiziq minimumi bilan mos asimptota orasidagi farq.", "Ikki H atomining energiyasi 1.2 javobidan topiladi; ikkinchi asimptota grafikda yozilgan.", None, 'kvant kimyosi, tuzilish va bog\'lanish')
P('1.7', s('ΔE', 1, 0.7, 'eV', 3),
 "Energiya o'zgarishi = mahsulotlar energiyasi − boshlang'ich energiya.", "H^−^ ning energiyasi grafikdagi (ii) asimptota qiymatidan proton energiyasi (nol) orqali topiladi.", None, 'kvant kimyosi')
P('1.8', s('$Z_{eff}$', 2, 0.7, '', 5),
 "H^−^ ikki elektronli: umumiy energiya ikkala elektron energiyasining yig'indisi.", "Har bir elektron uchun $E = -13.6\\,Z_{eff}^2$ eV; 1.7 natijasidan foydalaning.", None, 'kvant kimyosi',
 rub=[(1, "−13.6 + 27.2 Z~eff~^2^ = 0.7"), (1, "Z~eff~ = 0.7")])

P('2.1', [t("Qo'shma asos", 0.5, "HPO~4~^2−^|H~3~PO~4~|PO~4~^3−^", "HPO~4~^2−^", oz=True), s('pK~b~', 1.5, 6.79, '', 1)],
 "Qo'shma asos proton yo'qotishdan hosil bo'ladi.", "Konjugat juftlik uchun pK~a~ va pK~b~ yig'indisi pK~w~ ga teng; qaysi pK~a~ mosligini aniqlang.", ("Konjugat kislota-asos juftligi uchun qanday munosabat o'rinli?", ["pKa + pKb = 14", "pKa = pKb", "pKa − pKb = 14"]), 'kislota-asos muvozanati',
 rub=[(0.5, "Qo'shma asos HPO~4~^2−^"), (0.5, "pK~2a~ + pK~2b~ = 14"), (1, "pK~2b~ = 6.79")])
P('2.2', s('pH', 4, 2.46, '', 1),
 "Faqat birinchi dissotsilanish bosqichini hisobga oling.", "Avval massa ulushidan molyar konsentratsiyani toping, so'ng K~1a~ uchun kvadrat tenglama tuzing.", None, 'kislota-asos muvozanati',
 rub=[(1, "c(H~3~PO~4~) = 0.0051 M"), (0.5, "K~1a~ = 7.59 × 10^−3^"), (1, "K~1a~ = x^2^/(0.0051 − x)"), (1, "x = 3.49 × 10^−3^"), (0.5, "pH = 2.46")])
P('2.3', [m('Ulushlar ifodalari', 3, "$$f_0 = \\dfrac{[\\mathrm{H_3O^+}]^3}{D},\\ f_1 = \\dfrac{K_{1a}[\\mathrm{H_3O^+}]^2}{D},\\ f_2 = \\dfrac{K_{1a}K_{2a}[\\mathrm{H_3O^+}]}{D},\\ f_3 = \\dfrac{K_{1a}K_{2a}K_{3a}}{D}$$\n\n$D = K_{1a}K_{2a}K_{3a} + K_{1a}K_{2a}[\\mathrm{H_3O^+}] + K_{1a}[\\mathrm{H_3O^+}]^2 + [\\mathrm{H_3O^+}]^3$"),
  s('f~0~ (H~3~PO~4~)', 0.5, 8.15e-6, '', 3), s('f~1~ (H~2~PO~4~^−^)', 0.5, 0.619, '', 2), s('f~2~ (HPO~4~^2−^)', 0.5, 0.381, '', 2), s('f~3~ (PO~4~^3−^)', 0.5, 1.83e-6, '', 3)],
 "Har bir shaklning ulushini umumiy fosfat konsentratsiyasiga nisbatan yozing.", "Har bir [shakl] ni K~a~ lar orqali [H~3~X] bilan ifodalang; ulushlar yig'indisi 1.", None, 'kislota-asos muvozanati',
 rub=[(3, "Ulushlar ifodalari"), (2, "pH 7.00 dagi son qiymatlari (har biri 0.5)")])
P('2.4', [s('f~3~ (pH 7)', 1, 1.83e-6, '', 3), s('[Zn^2+^]', 2, 9.1e-5, 'M', 3), s('[PO~4~^3−^]', 2, 1.10e-10, 'M', 3)],
 "Eruvchanlikni S deb oling: rux va umumiy fosfat konsentratsiyalari S orqali ifodalanadi.", "[PO~4~^3−^] umumiy fosfatning f~3~ ulushiga teng; K~sp~ ifodasiga qo'ying.", None, 'muvozanat, eritmalar',
 rub=[(1, "[Zn^2+^] = 3S"), (1, "[PO~4~^3−^] = f~3~ × 2S"), (1, "f~3~ = 1.83 × 10^−6^"), (2, "Yakuniy konsentratsiyalar")])

P('3.1', t("Entropiya o'zgarishlari", 1, "a|b|c|d", "c"),
 "Gaz kengayganda sistema entropiyasi qanday o'zgaradi?", "Izotermik kengayishda issiqlik qayerdan olinishini o'ylang.", None, 'termodinamika')
SV('3.1', 3)
P('3.2', s('$\\Delta S_{sys}$', 2, 27.4, 'J K^−1^', 1),
 "Entropiya — holat funksiyasi.", "Izotermik qaytar kengayish formulasidan foydalaning.", ("Entropiya holat funksiyasimi?", ["Ha, yo'lga bog'liq emas", "Yo'q", "Faqat qaytar jarayonda"]), 'termodinamika',
 rub=[(1, "ΔS = nR ln(V~f~/V~i~)"), (1, "27.4 J K^−1^")])
P('3.3', s('$\\Delta S_{sur}$', 1.5, -6.94, 'J K^−1^', 2),
 "Jarayon qaytmas: ish o'zgarmas tashqi bosimga qarshi bajariladi.", "Atrofdan olingan issiqlikni toping va uni haroratga bo'ling; ishorasiga e'tibor bering.", None, 'termodinamika',
 rub=[(0.5, "q = p~ext~ΔV"), (1, "ΔS~sur~ = −q/T = −6.94 J K^−1^")])
P('3.4', [s('$\\Delta S_{koinot}$', 0.5, 20.5, 'J K^−1^', 1), t('Ikkinchi qonunga mos keladimi?', 0.5, "Ha|Yo'q", "Ha")],
 "Ikkita entropiya o'zgarishini qo'shing.", "Qaytmas jarayonda koinot entropiyasi qanday bo'lishi kerak?", None, 'termodinamika')
P('3.5', t("Faza o'zgarishi", 0.5, "a|b", "b"),
 "Faza diagrammasida uch nuqta bosimiga e'tibor bering.", "4.0 bar ni uch nuqta bosimi bilan solishtiring.", None, 'termodinamika')
SV('3.5', 2)
P('3.6', t("Faza o'zgarishi", 0.5, "a|b", "a"),
 "Bu safar diagrammada vertikal yo'nalishda harakatlaning.", "10 °C ni uch nuqta va kritik nuqta haroratlari bilan solishtiring.", None, 'termodinamika')
SV('3.6', 1)
P('3.7', [m('Formula', 1, "Klauzius–Klapeyron tenglamasi:\n\n$$\\ln\\dfrac{P_2}{P_1} = \\dfrac{\\Delta\\bar{H}_{sub}}{R}\\left(\\dfrac{1}{T_1}-\\dfrac{1}{T_2}\\right)$$"), s('$\\Delta\\bar{H}_{sub}$', 1, 26.1, 'kJ mol^−1^', 1)],
 "Sublimatsiya egri chizig'ida ikkita nuqta ma'lum.", "Bosimning haroratga bog'liqligini beruvchi tenglamani qo'llang; haroratlar kelvinda.", None, 'termodinamika, muvozanat')
P('3.8', [s('ΔH°', 0.5, 172.45, 'kJ mol^−1^', 1), s('ΔS°', 0.5, 176, 'J K^−1^ mol^−1^', 1), s('ΔG°', 1, 120, 'kJ mol^−1^', 1), t('Demak, K', 0.5, "K < 1|K = 1|K > 1", "K < 1", oz=True)],
 "Reaksiya uchun ΔH° va ΔS° ni jadvaldan hisoblang.", "ΔG° = ΔH° − TΔS°; ishorasi K haqida nima deydi?", ("K va ΔG° qanday bog'langan?", ["ΔG° = −RT ln K", "ΔG° = RT ln K", "ΔG° = −RT/K"]), 'termodinamika, muvozanat',
 rub=[(0.5, "ΔH°"), (0.5, "ΔS°"), (1, "ΔG°"), (0.5, "K < 1 xulosasi")])
P('3.9', s('T', 1, 980, 'K', 1),
 "K = 1 bo'lganda ΔG° nimaga teng?", "ΔH° va ΔS° ni haroratga bog'liq emas deb oling.", None, 'termodinamika',
 rub=[(0.5, "ΔH° = TΔS°"), (0.5, "T = 980 K")])
P('3.10', s('p(CO)', 3, 3.7, 'bar', 2),
 "Dissotsilanish darajasi orqali yoki bevosita parsial bosimlar orqali yozing; ularning yig'indisi 5.0 bar.", "$K_p = \\dfrac{p^2(\\mathrm{CO})}{p(\\mathrm{CO_2})}$.", None, 'muvozanat, gazlar',
 rub=[(0.5, "Miqdorlar: 1 − α va 2α"), (1, "Parsial bosimlar"), (0.5, "K~p~ ifodasi"), (1, "p(CO) = 3.7 bar")])

P('4.1', s('Namuna yoshi', 3, 2.01e9, 'yil', 1),
 "Yemirilgan ^232^Th atomlari soni hosil bo'lgan ^208^Pb atomlari soniga teng.", "Hozirgi nisbat (N~o~ − N)/N ni eksponensial yemirilish qonuni bilan bog'lang.", None, 'yadro kimyosi, kinetika',
 rub=[(1, "(N~o~ − N)/N = e^0.693t/t½^ − 1"), (1, "e^0.693t/t½^ = 1.104"), (1, "t = 2.01 × 10^9^ yil")])
P('4.2', s('$^{206}$Pb/$^{238}$U nisbati', 2, 0.366, '', 3),
 "Xuddi 4.1 dagi kabi yondashing.", "Yosh ma'lum, yarim yemirilish davri boshqacha.", None, 'yadro kimyosi, kinetika')
P('4.3', m('Yadro reaksiyalari', 1, "$$\\mathrm{^{232}Th \\xrightarrow{(n,\\gamma)} {}^{233}Th \\xrightarrow{\\beta^-} {}^{233}Pa \\xrightarrow{\\beta^-} {}^{233}U}$$"),
 "Avval neytron yutiladi: massa soni qanday o'zgaradi?", "Har bir β^−^ yemirilish atom raqamini bittaga oshiradi.", ("β⁻ yemirilishda atom raqami qanday o'zgaradi?", ["Bittaga ortadi", "Bittaga kamayadi", "O'zgarmaydi"]), 'yadro kimyosi')
P('4.4', [s('^101^Mo', 0.5, 2500, 'ta', 1), s('^101^Tc', 1, 1720, 'ta', 3), s('^101^Ru', 0.5, 780, 'ta', 3)],
 "14.6 min — ^101^Mo ning roppa-rosa bitta yarim yemirilish davri.", "^101^Tc uchun ketma-ket birinchi tartibli reaksiyalar formulasini qo'llang; Ru atomlar saqlanishidan topiladi.", None, 'yadro kimyosi, kinetika',
 rub=[(0.5, "N~1~ = 2500"), (1, "N~2~ (formula va son)"), (0.5, "N~3~")])

P('5.1', m('Tenglama', 0.5, "$$\\mathrm{2\\,AgBr(q) \\xrightarrow{h\\nu} 2\\,Ag(q) + Br_2\\ (yoki\\ 2Br^\\bullet)}$$"),
 "Yorug'lik kumush bromidni parchalaydi.", "Ag(I) qaytarilib, metall kumush ajraladi.", None, 'fotokimyo')
P('5.2', m('Tenglama', 1, "$$\\mathrm{AgBr(q) + 2\\,Na_2S_2O_3 \\rightarrow Na_3[Ag(S_2O_3)_2] + NaBr}$$"),
 "Tiosulfat kumush bilan barqaror kompleks hosil qiladi.", "Kompleksda kumushga ikkita tiosulfat birikadi.", ("Nega tiosulfat AgBr ni eritadi?", ["Barqaror kompleks hosil qiladi", "Oksidlaydi", "Qaytaradi"]), 'koordinatsion kimyo')
P('5.3', [m('1-reaksiya (sianid)', 0.5, "$$\\mathrm{[Ag(S_2O_3)_2]^{3-} + 2\\,CN^- \\rightarrow [Ag(CN)_2]^- + 2\\,S_2O_3^{2-}}$$"), m('2-reaksiya (rux)', 1, "$$\\mathrm{2\\,[Ag(CN)_2]^- + Zn \\rightarrow [Zn(CN)_4]^{2-} + 2\\,Ag\\downarrow}$$")],
 "Sianid tiosulfatdan kuchliroq ligand.", "Rux kumushni kompleksidan siqib chiqaradi.", None, 'koordinatsion kimyo, elementlar kimyosi')
P('5.4', [m('ClF~3~: formula va tuzilish', 1.5, "**ClF~3~** — T-simon, Cl da ikkita taqsimlanmagan juft.\n\n‹y6›"), m('BrF~5~: formula va tuzilish', 1, "**BrF~5~** — kvadrat piramida, Br da bitta taqsimlanmagan juft."), m('IF~7~: formula va tuzilish', 1, "**IF~7~** — beshburchakli bipiramida.")],
 "Molekuladagi atomlar soni formulani beradi: bitta markaziy atom va qolganlari ftor.", "Markaziy atomdagi bog'lovchi va taqsimlanmagan juftlar sonini hisoblang.", ("Markaziy galogenda nechta valent elektron bor?", ["7", "5", "8"]), 'tuzilish va bog\'lanish',
 rub=[(0.5, "ClF~3~ formulasi"), (1, "ClF~3~ tuzilishi"), (0.5, "BrF~5~ formulasi"), (0.5, "BrF~5~ tuzilishi"), (0.5, "IF~7~ formulasi"), (0.5, "IF~7~ tuzilishi")])
_z = ["I^35^Cl", "I^37^Cl", "I~2~^35^Cl~5~^37^Cl", "I~2~^37^Cl~6~"]
P('5.5', [t('m/z = 162', 0.5, _z, _z[0], oz=True), t('m/z = 164', 0.5, _z, _z[1], oz=True),
  t('m/z = 466', 0.5, [_z[2], "I~2~^35^Cl~6~", "I~2~^35^Cl~4~^37^Cl~2~", "I^35^Cl~3~"], _z[2], oz=True), t('m/z = 476', 0.5, [_z[3], "I~2~^35^Cl~6~", "I~2~^35^Cl~3~^37^Cl~3~", "I^37^Cl~5~"], _z[3], oz=True),
  m('m/z = 476 zarraning tuzilishi', 1, "Ikkita ko'prik Cl atomli dimer; har bir I atomida ikkita taqsimlanmagan juft.\n\n‹y7›")],
 "Yod bitta izotopli (127), xlorda ikkita izotop bor (35 va 37).", "Og'ir guruhdagi cho'qqilar soni zarrada nechta Cl borligini ko'rsatadi.", None, 'spektroskopiya, tuzilish va bog\'lanish')
P('5.6', m('Tenglama', 1, "$$\\mathrm{4\\,Cl_2 + S_2O_3^{2-} + 5\\,H_2O \\rightarrow 8\\,Cl^- + 2\\,SO_4^{2-} + 10\\,H^+}$$"),
 "Oltingugurtning eng yuqori oksidlanish darajasi +6.", "Elektron balansini tuzing: har bir Cl~2~ ikkita elektron oladi.", None, 'stexiometriya, elementlar kimyosi')
P('5.7', m('Lyuis tuzilishi', 1, "Tetraedrik ion; doiraga olingan — chetki oltingugurt atomi.\n\n‹y8›"),
 "Tuzilish sulfat ioniga o'xshash.", "Bitta kislorod o'rnida oltingugurt turadi.", ("Tiosulfatdagi ikki oltingugurt ekvivalentmi?", ["Yo'q, biri markaziy, biri chetki", "Ha", "Faqat kislotada"]), 'tuzilish va bog\'lanish')
P('5.8', [t('X va Y', 1, ["NaClO~2~ va NaClO~3~", "NaCl va NaClO", "NaClO va NaClO~2~", "NaCl va NaClO~3~"], "NaClO~2~ va NaClO~3~", oz=True), s('ClO~2~ oldidagi koeffitsiyent', 0.5, 2, ''), s('NaOH oldidagi koeffitsiyent', 0.5, 2, '')],
 "Bu — disproporsiyalanish reaksiyasi.", "ClO~2~ dagi xlorning bir qismi oksidlanadi, bir qismi qaytariladi; qo'shni oksidlanish darajalarini tanlang.", None, 'elementlar kimyosi, stexiometriya')
P('5.9', m('Tenglama', 1, "$$\\mathrm{Cl_2 + Ca(OH)_2 \\rightarrow Ca(Cl)(OCl) + H_2O}$$\n\nyoki $\\mathrm{Cl_2 + CaO \\rightarrow Ca(Cl)(OCl)}$, yoki $\\mathrm{Cl_2 + 2\\,OH^- \\rightarrow Cl^- + OCl^- + H_2O}$"),
 "Xlor ishqoriy muhitda disproporsiyalanadi.", "Mahsulotlardan biri oqartiruvchi xossali kislorodli anion.", None, 'elementlar kimyosi')
P('5.10', t('Oksidlanish darajalari', 1, "−1 va +1|0 va +1|−1 va +3|+1 va +5", "−1 va +1", oz=True),
 "Oqartiruvchida ikki xil xlor bor.", "5.9 dagi mahsulot anionlarini eslang.", None, 'elementlar kimyosi')
P('5.11', t('Grafikning gorizontal qismi', 1, "a|b|c", "b"),
 "Kation juda kichik bo'lganda nima bo'ladi?", "Energiya o'zgarmasa, qaysi ionlar orasidagi masofa endi o'zgarmaydi?", None, 'kristallar va qattiq jism')
SV('5.11', 2)
P('5.12', t('Galogenid', 0.5, 'LiBr|NaBr|RbBr', 'RbBr'),
 "Radiuslar nisbati CsCl tuzilishi uchun chegaraga qanchalik yaqin?", "Jadvaldagi nisbatlarni 0.732 bilan solishtiring.", None, 'kristallar va qattiq jism')
P('5.13', s('$r_+/r_-$', 1.5, 0.732, '', 1),
 "Chegaraviy holatda anionlar yacheyka qirrasi bo'ylab bir-biriga tegadi.", "Fazoviy diagonal bo'ylab kation va anion tegishadi.", ("CsCl tuzilishida kation va anion qaysi yo'nalishda tegishadi?", ["Fazoviy diagonal bo'ylab", "Qirra bo'ylab", "Yoq diagonali bo'ylab"]), 'kristallar va qattiq jism',
 rub=[(0.5, "a = 2r~−~"), (0.5, "√3a = 2(r~+~ + r~−~)"), (0.5, "r~+~/r~−~ = √3 − 1 = 0.732")])
P('5.14', s('a', 2, 628, 'pm', 1),
 "Bregg tenglamasidan tekisliklararo masofani toping.", "h^2^ + k^2^ + l^2^ = 4 va fcc qoidasiga mos indekslarni tanlang.", None, 'kristallar va qattiq jism',
 rub=[(0.5, "λ = 2d sin θ"), (0.5, "d~200~ = 314 pm"), (0.5, "d~200~ = a/2"), (0.5, "a = 628 pm")])
P('5.15', [s('2-qo\'shnilar soni', 0.5, 12, 'ta'), t('2-qo\'shnilar zaryadi', 0.5, "+|−", "+"), s('2-qo\'shnilar masofasi', 0.5, 444, 'pm', 1),
  s('3-qo\'shnilar soni', 0.5, 8, 'ta'), t('3-qo\'shnilar zaryadi', 0.5, "+|−", "−"), s('3-qo\'shnilar masofasi', 0.5, 544, 'pm', 1)],
 "NaCl tuzilishida birinchi qo'shnilar — 6 ta qarama-qarshi ion, masofasi a/2.", "Ikkinchi qo'shnilar yoq diagonali, uchinchilari fazoviy diagonal yo'nalishida joylashadi.", None, 'kristallar va qattiq jism')
P('5.16', s('θ', 2, 12.2, '°', 2),
 "Eng kichik burchak eng katta d ga mos keladi.", "fcc da ruxsat etilgan eng kichik indeksli tekislikni toping.", None, 'kristallar va qattiq jism',
 rub=[(0.5, "hkl = (111)"), (0.5, "d = a/√3 = 363 pm"), (0.5, "sin θ = λ/2d = 0.212"), (0.5, "θ = 12.2°")])

P('6.1', t('Funksional guruhlar', 2, "a|b|c|d|e|f|g", "c|d"),
 "FeCl~3~ va 2,4-DNF sinamalari qaysi guruhlarga xos?", "Tollens reaktivi manfiy ekani qaysi karbonil turini istisno qiladi?", ("FeCl₃ bilan rangli reaksiya nimani ko'rsatadi?", ["Fenolni", "Ketonni", "Aldegidni"]), 'organik sintez')
SV('6.1', [3, 4])
P('6.2', [m('(i) Yon zanjir', 1, "CH~2~CH~2~COCH~3~"), m("(ii) Halqadagi o'rinbosarlar", 1, "OH, OCH~3~ (yon zanjirdan tashqari)"), m("(iii) Nisbiy holati", 1, "1, 2, 4")],
 "YaMR dagi har bir signalni protonlar soni bilan bog'lang.", "Monobromlanish va molekula ichidagi vodorod bog'i o'rinbosarlar joylashuvini ko'rsatadi.", None, 'spektroskopiya')
P('6.3', m('Zingeron tuzilishi', 3, "4-(4-gidroksi-3-metoksifenil)butan-2-on:\n\n‹y12›"),
 "6.2 dagi uchta xulosani birlashtiring.", "Halqada uchta o'rinbosar: fenol OH, unga qo'shni alkoksil va ularga nisbatan joylashgan yon zanjir.", None, 'spektroskopiya, organik sintez',
 rub=[(1, "Monobromlashdan xulosa"), (1, "IQ dan xulosa"), (1, "Clemmensen qaytarilishidan xulosa")])
P('6.4', [m('A', 1, "Vanillin:\n\n{{smi:O=Cc1ccc(O)c(OC)c1|A}}"), m('B', 1, "Atseton:\n\n{{smi:CC(C)=O|B}}"), m('C', 1, "{{smi:CC(=O)C=Cc1ccc(O)c(OC)c1|C}}")],
 "Zingeronni teskari yo'nalishda tahlil qiling (retrosintez).", "H~2~ qaysi bog'ni qaytarganini va ishqorda qanday kondensatsiya borishini o'ylang.", None, 'organik sintez',
 rub=[(1, "C ni Zingerondan keltirib chiqarish"), (2, "A va B ni C dan keltirib chiqarish")])
P('6.5', [m('D tuzilishi', 2, "‹y14›"), m('Gingerol tuzilishi', 2, "‹y15›"), m('(R)-Gingerolning Fisher proyeksiyasi', 1, "‹y16›"), m('E tuzilishi', 1, "‹y17›"),
  t("E qanday holda hosil bo'ladi?", 1, "enantiomerlar jufti|diastereomerlar aralashmasi|enantiomerlar jufti va mezo-izomer aralashmasi", "diastereomerlar aralashmasi"), m('Shogaol tuzilishi', 1, "‹y18›")],
 "Trimetilsilil fenol guruhini himoyalaydi; LDA past haroratda qaysi α-uglerodni deprotonlaydi?", "Enolyat geksanalga birikadi (aldol). E boshqa α-ugleroddan hosil bo'lgan enolyatdan olinadi.", None, 'organik sintez, stereokimyo')
P('6.6', [m('Kurkumin (stereokimyosi bilan)', 3, "‹y19›"), m('Enol shakli', 1, "‹y20›"), t('Sariq rang sababi', 1, "fenil halqasi bor|karbonil guruhi bor|kengaygan qo'shbog'lar tizimi (konyugatsiya) bor|gidroksil guruhi bor", "kengaygan qo'shbog'lar tizimi (konyugatsiya) bor")],
 "A ning ikki molekulasi pentan-2,4-dionning ikki chetki metil guruhiga kondensatlanadi.", "J = 16 Hz qo'shbog' geometriyasini ko'rsatadi; rang esa konyugatsiya uzunligiga bog'liq.", None, 'organik sintez, spektroskopiya',
 rub=[(0.5, "COCH~2~CO"), (0.5, "C=C"), (1, "trans stereokimyo"), (1, "dion bilan kondensatsiya"), (1, "Enol shakli"), (1, "Rang sababi")])

P('7.1', t('Geksapeptid uzunligi', 1, "a|b|c|d", "c"),
 "Cho'zilgan zanjirda har bir qoldiq qancha joy egallaydi?", "Bitta qoldiqqa to'g'ri keladigan uzunlikni qoldiqlar soniga ko'paytiring.", None, 'biokimyo, tuzilish va bog\'lanish')
SV('7.1', 3)
P('7.2', m("Vodorod bog'lari", 1, "i → i+4: 1-qoldiq C=O ··· 5-qoldiq N–H; 2-qoldiq C=O ··· 6-qoldiq N–H (istalgan bittasi yoki ikkalasi).\n\n‹y22›"),
 "α-spiralning har bir burilishiga 3.6 qoldiq to'g'ri keladi.", "C=O guruh zanjirda bir necha qoldiq keyin joylashgan N–H bilan bog'lanadi.", ("Bir burilishda taxminan nechta qoldiq bor?", ["3.6", "2", "6"]), 'biokimyo, tuzilish va bog\'lanish')
P('7.3', [m("A dagi ta'sirlar", 1, "Lys ↔ Glu va Ser ↔ Arg"), m("B dagi ta'sirlar", 1, "Lys ↔ Arg va Ser ↔ Glu\n\n‹y23›")],
 "pH 7.0 da qaysi yon zanjirlar zaryadlangan? Fosforillangan serin qanday zaryad oladi?", "α-spiralda i va i+4 qoldiqlar yonma-yon keladi.", None, 'biokimyo')
P('7.4', s('ΔG', 1, -8, 'kJ mol^−1^', 1),
 "Bukilgan va yoyilgan holatlarning ta'sirlashuv energiyalarini alohida hisoblang.", "Yoyilganda uchala qoldiq suv bilan, bukilganda oqsil bilan ta'sirlashadi.", None, 'biokimyo, termodinamika')
P('7.5', s('ΔG', 0.5, 6, 'kJ mol^−1^', 1),
 "Gidrofob qoldiq o'rniga uchinchi qutbli qoldiq qo'ying.", "7.4 dagi kabi: bukilgan holat minus yoyilgan holat.", ("ΔG musbat bo'lsa, bukilish qulaymi?", ["Yo'q, qulay emas", "Ha", "Farqi yo'q"]), 'biokimyo, termodinamika')
P('7.6', s('Minimal molekulyar massa', 1, 30000, 'Da', 2),
 "Oqsilda kamida bitta faol markaz serini bor.", "Bitta serinning massasi oqsil massasining berilgan ulushini tashkil etadi.", None, 'biokimyo, stexiometriya')
P('7.7', t('Qoldiqlar soni', 1, "a|b|c|d", "c"),
 "Bitta aminokislota qoldig'ining o'rtacha massasi qancha?", "Oqsil massasini o'rtacha qoldiq massasiga bo'ling.", None, 'biokimyo')
SV('7.7', 3)
P('7.8', [m('P1', 1, "Phe – Glu – Ser – Met – Leu – Lys"), m('P2', 1, "Glu – Ser – Met – Leu – Lys"), m('P3', 1, "Phe – Glu – Ser – Hms/Met (Hms = 1; Met = 0.5)"), m('P4', 1, "Leu – Lys")],
 "Edman reagenti N-uchdagi qoldiqni ajratadi; CNBr Met dan keyin uzadi.", "Tripsin Lys/Arg dan keyin uzadi, demak Lys P1 ning C-uchida.", None, 'biokimyo')
P('7.9', s('P3 ning molekulyar massasi', 1, 482, 'Da', 0.3),
 "7.8 da topilgan qoldiqlarning massalarini qo'shing.", "Har bir peptid bog'i hosil bo'lishida bir molekula suv ajraladi.", ("Tetrapeptidda nechta peptid bog'i bor?", ["3", "4", "2"]), 'biokimyo, stexiometriya')
P('7.10', s('Effektiv konsentratsiya', 1, 700, 'M', 2),
 "Ferment ichidagi reaksiyani molekulalararo reaksiya bilan solishtiring.", "Ikki tezlik konstantasining nisbatini 1 M ga nisbatan oling.", None, 'kinetika, kataliz, biokimyo')
P('7.11', t('Eng samarali ingibitor', 1, 'A|B|C', 'C'),
 "K~D~ — dissotsilanish konstantasi.", "Qaysi kompleks eng qiyin ajraladi?", None, 'biokimyo, muvozanat')
P('7.12', [m('A (elektrofil)', 1.5, "Atsil-fermentdan Br^−^ ajralib hosil bo'lgan xinon-metid imin (yoki halqali benzazetidin) shakli."), m('B (yakuniy mahsulot)', 1.5, "Elektrofilni faol markazdagi X qoldig'i biriktirib oladi: CH~2~–X, erkin NH, serin efiri saqlanadi — rasmda **B**.\n\n‹y26›")],
 "β-Laktam halqasining ochilishini kuzating.", "Serin hujumidan keyin azot ustidagi elektron jufti benzil holatidagi Br^−^ ni siqib chiqarishi mumkin.", None, 'mexanizm, biokimyo',
 rub=[(1.5, "Elektrofil A"), (1.5, "Yakuniy mahsulot B")])
