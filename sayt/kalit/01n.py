MANBA = "Masalalar va yechimlar bitta manbadan — 33-IChO (Mumbay) rasmiy to'plamining o'zbekcha tarjimasidan."
P('1.1', s('$\\lambda_L$', 1.5, 1641, 'Å', 2),
 "He^+^ uchun Ridberg doimiysi $4R_H$ ga teng.", "Eng uzun to'lqin uzunligi n = 3 → n = 2 o'tishiga mos.", ("He⁺ uchun Ridberg doimiysi necha marta katta?", ["4 marta (Z²)", "2 marta", "Bir xil"]), 'kvant kimyosi', taklif=False)
P('1.2', [m('Formula', 0.5, "$$\\dfrac{1}{\\lambda} = R_H\\left(\\dfrac{1}{1^2} - \\dfrac{1}{n^2}\\right),\\quad n = 2,3,4,\\ldots$$ (Lyman seriyasi)"), s('E', 1, -13.6, 'eV', 1)],
 "Eng quyi holatga o'tishlar Lyman seriyasini beradi.", "$E = -hcR_H$.", None, 'kvant kimyosi', taklif=False)
P('1.3', [s('Eng quyi energiya', 1, -2.82, 'keV', 2), s('Birinchi Bor radiusi', 1, 2.6e-3, 'Å', 5)],
 "Myuonning massasi elektronnikidan 207 marta katta.", "$E \\propto m$, $r \\propto 1/m$.", ("Myuon massasi 207 marta katta bo'lsa, radius qanday o'zgaradi?", ["207 marta kichrayadi", "207 marta ortadi", "O'zgarmaydi"]), 'kvant kimyosi')
P('1.4', s('Ehtimollik', 2, 5.41e-4, '', 3),
 "Sferik qatlamning hajmi $4\\pi a_0^2 \\times 0.001a_0$.", "Ehtimollik = $|\\psi(a_0)|^2 \\times$ hajm = 0.004e^−2^.", None, 'kvant kimyosi')
P('1.5', m('Kanal belgilari', 1, "Har bir jarayon uchun mos kanal — (i) yoki (ii) — rasmiy javob varaqasida belgilangan: atomlarga dissotsilanish (i), ionlarga dissotsilanish (ii)."),
 "Ikki kanal dissotsilanish mahsulotlari bilan farq qiladi.", "Energiya qiymatlariga qarang: 4.7 eV va 17.6 eV.", None, 'kvant kimyosi', taklif=False)
P('1.6', [s('(i) kanal', 0.5, 4.7, 'eV', 3), s('(ii) kanal', 0.5, 17.6, 'eV', 3)],
 "Atomlarga dissotsilanish kamroq energiya talab qiladi.", "Ionlarga ajralish uchun ionlanish energiyasi ham qo'shiladi.", None, 'termokimyo')
P('1.7', s("Elektronga moyillik", 1, 0.7, 'eV', 5),
 "H^−^ → H + e^−^ jarayonini ko'rib chiqing.", "$-13.6 - (-14.3) = 0.7$ eV.", None, 'kvant kimyosi')
P('1.8', s('$Z_{eff}$', 2, 0.7, '', 5),
 "H^−^ — ikki elektronli sistema.", "$-13.6 + 27.2Z_{eff}^2 = 0.7$ tenglamasini yeching.", None, 'kvant kimyosi', taklif=False)
P('2.1', s('$pK_{2b}$', 2, 6.79, '', 1),
 "HPO~4~^2−^ ning asos sifatidagi dissotsilanishini yozing.", "$pK_{2a} + pK_{2b} = pK_w = 14$.", ("Konjugat kislota-asos juftligi uchun qanday munosabat o'rinli?", ["pKa + pKb = 14", "pKa = pKb", "pKa − pKb = 14"]), 'kislota-asos muvozanati')
P('2.2', s('pH', 4, 2.46, '', 1),
 "Faqat birinchi dissotsilanish bosqichini hisobga oling.", "$K_{1a} = \\dfrac{x^2}{0.0051 - x}$, $x = 3.49\\times10^{-3}$ M.", None, 'kislota-asos muvozanati')
P('2.3', m('Ulushlar ifodasi', 5, "$$f_1 = \\dfrac{K_{1a}[\\mathrm{H_3O^+}]^2}{D},\\quad f_3 = \\dfrac{K_{1a}K_{2a}K_{3a}}{D}$$\n\nbunda $D = K_{1a}K_{2a}K_{3a} + K_{1a}K_{2a}[\\mathrm{H_3O^+}] + K_{1a}[\\mathrm{H_3O^+}]^2 + [\\mathrm{H_3O^+}]^3$."),
 "Har bir shaklning ulushini umumiy fosfat miqdoriga nisbatan yozing.", "Maxraj barcha to'rtta shaklning yig'indisi.", None, 'kislota-asos muvozanati', taklif=False)
P('2.4', [s('pH = 7 da $f_3$', 1, 1.83e-6, '', 3), m('$K_{sp}$', 4, "$$K_{sp} = [\\mathrm{Zn^{2+}}]^3[\\mathrm{PO_4^{3-}}]^2$$\n\n$[\\mathrm{PO_4^{3-}}] = f_3 \\cdot c_{jami}$ orqali hisoblanadi.")],
 "Ruxning eruvchanligi fosfat ioni konsentratsiyasiga bog'liq.", "pH = 7 da fosfatning asosiy shakli H~2~PO~4~^−^.", None, 'muvozanat', taklif=False)
P('3.1', t('Entropiya o\'zgarishlari', 1, "(a) ΔS~sys~ > 0, ΔS~sur~ = 0|(b) ΔS~sys~ < 0, ΔS~sur~ > 0|(c) ΔS~sys~ > 0, ΔS~sur~ < 0|(d) ΔS~sys~ = 0, ΔS~sur~ = 0", "(c) ΔS~sys~ > 0, ΔS~sur~ < 0"),
 "Gaz kengayganda sistema entropiyasi ortadi.", "Kengayish uchun issiqlik atrof-muhitdan olinadi.", None, 'termodinamika')
P('3.2', s('$\\Delta S_{sys}$', 2, 27.4, 'J K^-1', 2),
 "Entropiya — holat funksiyasi.", "$\\Delta S = nR\\ln(V_f/V_i)$.", ("Entropiya holat funksiyasimi?", ["Ha, yo'ldan bog'liq emas", "Yo'q", "Faqat qaytar jarayonda"]), 'termodinamika')
P('3.3', s('$\\Delta S_{sur}$', 1.5, -6.94, 'J K^-1', 2),
 "Qaytmas kengayishda $q = p_{tashqi}\\Delta V$.", "$\\Delta S_{sur} = -q/T$.", None, 'termodinamika')
P('3.4', [s('$\\Delta S_{koinot}$', 0.5, 20.5, 'J K^-1', 2), t('Ikkinchi qonunga mos keladimi?', 0.5, "Ha|Yo'q", "Ha")],
 "Ikkita entropiya o'zgarishini qo'shing.", "Qaytmas jarayonda koinot entropiyasi ortishi kerak.", None, 'termodinamika')
P('3.5', t('Faza o\'zgarishi', 0.5, "(a) avval suyuq, so'ng qattiq fazaga o'tadi|(b) suyuq fazadan o'tmasdan qattiq fazaga o'tadi", "(b) suyuq fazadan o'tmasdan qattiq fazaga o'tadi"),
 "Faza diagrammasida uch nuqta bosimiga e'tibor bering.", "4.0 bar uch nuqta bosimidan past.", ("CO₂ ning uch nuqta bosimi qancha?", ["5.1 bar atrofida", "1 bar", "0.006 bar"]), 'termodinamika')
P('3.6', t('Faza o\'zgarishi', 0.5, "(a) avval suyuq, so'ng qattiq fazaga o'tadi|(b) suyuq fazadan o'tmasdan qattiq fazaga o'tadi", "(a) avval suyuq, so'ng qattiq fazaga o'tadi"),
 "Bu safar boshqa yo'l bo'ylab harakatlaning.", "Yo'l suyuqlik sohasidan o'tadi.", None, 'termodinamika')
P('3.7', s('$\\Delta\\bar{H}_{sub}$', 2, 26.1, 'kJ mol^-1', 2),
 "Klauzius–Klapeyron tenglamasini qo'llang.", "$\\ln\\dfrac{P_2}{P_1} = \\dfrac{\\Delta H}{R}\\left(\\dfrac{1}{T_1}-\\dfrac{1}{T_2}\\right)$.", None, 'termodinamika')
P('3.8', [s('ΔH°', 0.5, 172.45, 'kJ mol^-1', 1), s('ΔS°', 0.5, 176, 'J K^-1 mol^-1', 2), s('ΔG°', 1.5, 120, 'kJ mol^-1', 2)],
 "Buduar reaksiyasi: CO~2~ + C → 2CO.", "ΔG° > 0 bo'lishi K < 1 ekanini bildiradi.", ("ΔG° > 0 bo'lsa, K qanday bo'ladi?", ["K < 1", "K > 1", "K = 1"]), 'termodinamika')
P('3.9', s('T', 1, 980, 'K', 2),
 "K = 1 bo'lganda ΔG° = 0.", "$T = \\Delta H^\\circ/\\Delta S^\\circ$.", None, 'termodinamika')
P('3.10', s('p(CO)', 3, 3.7, 'bar', 3),
 "Dissotsilanish darajasi α orqali parsial bosimlarni yozing.", "$K_p = \\dfrac{p^2(\\mathrm{CO})}{p(\\mathrm{CO_2})}$.", None, 'muvozanat')
P('4.1', s('Namuna yoshi', 3, 2.01e9, 'yil', 2),
 "Yemirilgan ^232^Th atomlari soni hosil bo'lgan ^208^Pb atomlari soniga teng.", "$\\dfrac{N_0 - N}{N} = 0.104$, $t_{1/2} = 1.41\\times10^{10}$ yil.", None, 'yadro kimyosi')
P('4.2', m('$^{206}$Pb/$^{238}$U nisbati', 2, "$$x = e^{+0.693t/t_{1/2}} - 1$$\n\nbunda t = 2×10^9^ yil (monatsit yoshi), $t_{1/2}$(^238^U) = 4.5×10^9^ yil.\n\n*[Son qiymati manbada ko'rsatilmagan; formuladan x ≈ 0.36 chiqadi.]*"),
 "Xuddi 4.1 dagi kabi yondashing.", "Faqat yarim yemirilish davri boshqacha.", None, 'yadro kimyosi', taklif=False)
P('4.3', m('Yadro reaksiyalari', 1, "$$\\mathrm{^{232}Th \\xrightarrow{(n,\\gamma)} {}^{233}Th \\xrightarrow{\\beta^-} {}^{233}Pa \\xrightarrow{\\beta^-} {}^{233}U}$$"),
 "Fertil izotop neytron yutib, bo'linuvchi izotopga aylanadi.", "Ikki marta β^−^-yemirilish boradi.", ("²³²Th dan qaysi bo'linuvchi izotop hosil bo'ladi?", ["²³³U", "²³⁵U", "²³⁹Pu"]), 'yadro kimyosi', taklif=False)
P('4.4', m('Yemirilish konstantalari', 2, "$$\\lambda_1 = \\dfrac{0.693}{14.6}\\ \\mathrm{min^{-1}},\\qquad \\lambda_2 = \\dfrac{0.693}{14.3}\\ \\mathrm{min^{-1}}$$\n\nIkkala yarim yemirilish davri deyarli teng bo'lgani uchun ketma-ket yemirilish tenglamasi maxsus holga keladi."),
 "^101^Mo → ^101^Tc → ^101^Ru ketma-ketligini yozing.", "$\\lambda = \\ln 2/t_{1/2}$.", None, 'yadro kimyosi', taklif=False)
P('5.1', m('Tenglama', 0.5, "$$\\mathrm{2\\,AgBr(q) \\xrightarrow{h\\nu} 2\\,Ag(q) + Br_2\\ (yoki\\ 2Br^\\bullet)}$$"),
 "Yorug'lik kumush bromidni parchalaydi.", "Metall kumush ajraladi.", None, 'fotokimyo', taklif=False)
P('5.2', m('Tenglama', 1, "$$\\mathrm{AgBr(q) + 2\\,Na_2S_2O_3 \\rightarrow Na_3[Ag(S_2O_3)_2] + NaBr}$$"),
 "Tiosulfat kumush bilan barqaror kompleks hosil qiladi.", "Shu sababli u fiksaj (mustahkamlovchi) vazifasini bajaradi.", ("Nega tiosulfat AgBr ni eritadi?", ["Barqaror kompleks hosil qiladi", "Oksidlaydi", "Qaytaradi"]), 'kompleks birikmalar', taklif=False)
P('5.3', m('Tenglamalar', 1.5, "$$\\mathrm{[Ag(S_2O_3)_2]^{3-} + 2\\,CN^- \\rightarrow [Ag(CN)_2]^- + 2\\,S_2O_3^{2-}}$$\n\n$$\\mathrm{2\\,[Ag(CN)_2]^- + Zn \\rightarrow [Zn(CN)_4]^{2-} + 2\\,Ag\\downarrow}$$"),
 "Siyanid tiosulfatdan kuchliroq ligand.", "Rux kumushni siqib chiqaradi.", None, 'kompleks birikmalar', taklif=False)
P('5.4', m('VSEPR tuzilishlari', 3.5, "**ClF~3~** — T-simon (AX~3~E~2~); **BrF~5~** — kvadrat piramida (AX~5~E); **IF~7~** — beshburchak bipiramida (AX~7~). Tuzilishlar rasmiy yechim rasmida."),
 "Markaziy atomdagi elektron juftlari sonini hisoblang.", "Taqsimlanmagan juftlar geometriyani buzadi.", ("ClF₃ qanday geometriyaga ega?", ["T-simon", "Tekis uchburchak", "Piramidal"]), 'kimyoviy bog\'lanish', taklif=False)
P('5.5', m('Molekulyar zarrachalar', 3, "m/z = 162, 164 — **ICl** ning izotopik cho'qqilari; m/z = 466, 476 — **I~2~Cl~6~** (ikkita ko'prik Cl atomi bilan, har bir I atomida ikkita taqsimlanmagan juft). Tuzilish rasmiy yechim rasmida."),
 "Xlorning ikki izotopi (^35^Cl va ^37^Cl) cho'qqilar juftini beradi.", "Og'ir cho'qqilar dimerga tegishli.", None, 'mass-spektrometriya', taklif=False)
P('5.6', m('Tenglama', 1, "$$\\mathrm{4\\,Cl_2 + S_2O_3^{2-} + 5\\,H_2O \\rightarrow 8\\,Cl^- + 2\\,SO_4^{2-} + 10\\,H^+}$$"),
 "Xlor tiosulfatni sulfatgacha oksidlaydi.", "Oltingugurtning oksidlanish darajasi +2 dan +6 ga o'tadi.", None, 'elektrokimyo', taklif=False)
P('5.7', m('Lyuis tuzilishi', 1, "Tiosulfat ioni S~2~O~3~^2−^ — markaziy oltingugurt atomiga uchta kislorod va bitta oltingugurt atomi birikkan tetraedrik zarracha; oksidlanish darajalari: markaziy S **+6**, terminal S **−2** (rasmiy yechim rasmida)."),
 "Tuzilish sulfat ioniga o'xshash.", "Bitta kislorod o'rnida oltingugurt turadi.", ("Tiosulfatdagi ikki oltingugurt ekvivalentmi?", ["Yo'q, oksidlanish darajalari har xil", "Ha", "Faqat kislotada"]), 'kimyoviy bog\'lanish', taklif=False)
P('5.8', m('Tenglama', 2, "**2**ClO~2~ + **2**NaOH → **NaClO~2~** [X] + **NaClO~3~** [Y] + H~2~O"),
 "Bu — disproporsiyalanish reaksiyasi.", "Xlorning darajasi +4 dan +3 va +5 ga ajraladi.", ("ClO₂ ishqorda qanday reaksiyaga kirishadi?", ["Disproporsiyalanadi", "Oksidlanadi", "Qaytariladi"]), 'elementlar kimyosi', taklif=False)
P('5.9', m('Tenglama', 1, "$$\\mathrm{Cl_2 + 2\\,OH^- \\rightarrow Cl^- + OCl^- + H_2O}$$ yoki $$\\mathrm{Cl_2 + CaO \\rightarrow Ca(Cl)(OCl)}$$"),
 "Oqartiruvchi modda — kalsiy gipoxlorit-xlorid.", "Xlor ishqorda disproporsiyalanadi.", None, 'elementlar kimyosi', taklif=False)
P('5.10', m('Oksidlanish darajalari', 1, "**−1 va +1** (xlorid va gipoxlorit)."),
 "Oqartiruvchida ikki xil xlor bor.", "Disproporsiyalanish mahsulotlarini eslang.", None, 'elementlar kimyosi', taklif=False)
P('5.11', t('Grafikning gorizontal qismi', 1, "(a) yacheyka yog'i bo'ylab kation–anion tegishishi|(b) yoq diagonali bo'ylab anion–anion tegishishi|(c) yacheyka qirrasi bo'ylab kation–anion tegishishi", "(b) yoq diagonali bo'ylab anion–anion tegishishi"),
 "Kation juda kichik bo'lganda nima bo'ladi?", "Anionlar bir-biriga tegib, panjarani \"tiraydi\".", None, 'kristallokimyo')
P('5.12', t('Eng ko\'p chetlanadigan galogenid', 0.5, 'LiBr|NaBr|RbBr', 'RbBr'),
 "Radiuslar nisbati chegaradan chiqqanda tuzilish turi o'zgaradi.", "Eng katta kation eng ko'p chetlanish beradi.", None, 'kristallokimyo')
P('5.13', s('$r_+/r_-$', 1.5, 0.732, '', 1),
 "CsCl tuzilishida anionlar yoq bo'ylab tegishadi: $a = 2r_-$.", "Fazoviy diagonal: $\\sqrt{3}a = 2(r_+ + r_-)$.", ("CsCl tipidagi tuzilish uchun chegaraviy nisbat?", ["0.732", "0.414", "0.225"]), 'kristallokimyo')
P('5.14', s('a', 2, 628, 'pm', 1),
 "Bregg tenglamasidan $d_{200}$ ni toping (314 pm).", "$d_{200} = a/2$.", None, 'kristallokimyo')
P('5.15', m("Yaqin qo'shnilar", 3, "| | Soni | Zaryad ishorasi | Masofa (pm) |\n|---|---|---|---|\n| 2-yaqin qo'shnilar | 12 | + | 444 |\n| 3-yaqin qo'shnilar | 8 | − | 544 |"),
 "NaCl tuzilishida birinchi qo'shnilar — 6 ta qarama-qarshi ion.", "Ikkinchi qo'shnilar yoq diagonali bo'ylab, uchinchilari fazoviy diagonal bo'ylab joylashadi.", None, 'kristallokimyo', taklif=False)
P('5.16', s('$\\theta_{111}$', 2, 12.2, '°', 3),
 "Eng kichik burchak eng katta $d$ ga mos keladi.", "$d_{111} = a/\\sqrt{3}$ = 363 pm; $\\sin\\theta = \\lambda/2d$.", None, 'kristallokimyo')
P('6.1', m('Funksional guruhlar', 2, "Zingeronda **keton karbonili** va **fenol gidroksili** bor (FeCl~3~ fenolga, 2,4-DNF esa karbonilga sinama beradi)."),
 "FeCl~3~ bilan rangli reaksiya fenolni ko'rsatadi.", "2,4-DNF karbonil guruhga sinama.", ("FeCl₃ bilan rangli reaksiya nimani ko'rsatadi?", ["Fenolni", "Ketonni", "Aldegidni"]), 'organik kimyo', taklif=False)
P('6.2', m('Xulosalar', 3, "i. Yon zanjir: **–CH~2~CH~2~COCH~3~**\n\nii. Aromatik halqadagi o'rinbosarlar: **OH, OCH~3~**\n\niii. O'rinbosarlarning nisbiy holati: **1, 2, 4**"),
 "Monobromlanish mahsulotlari soni o'rinbosarlar joylashuvini ko'rsatadi.", "IQ va Klemmensen qaytarilishi yon zanjirni aniqlaydi.", None, 'organik kimyo, spektroskopiya', taklif=False)
P('6.3', m('Zingeron tuzilishi', 3, "**Zingeron** — 4-(4-gidroksi-3-metoksifenil)butan-2-on; tuzilish rasmiy yechim rasmida."),
 "Oldingi bandlardagi xulosalarni birlashtiring.", "Vanillin skeletiga butanon yon zanjiri biriktirilgan.", None, 'organik kimyo', taklif=False)
P('6.4', m('A, B, C', 3, "**C** — zingerondan olinadigan oraliq mahsulot; **A** va **B** — undan oldingi bosqichlar (vanillin va atseton kondensatsiyasi yo'li). Tuzilishlar rasmiy yechim rasmida."),
 "Zingeronni teskari yo'nalishda tahlil qiling (retrosintez).", "Aldol kondensatsiyasi va keyin qaytarilish.", ("Vanillin + atseton nima beradi?", ["Aldol kondensatsiya mahsulotini", "Efirni", "Kislotani"]), 'organik sintez', taklif=False)
P('6.5', m('Degidratlanish', 1, "Sintezning oxirgi bosqichida **asosli muhitda degidratlanish** boradi (tuzilish rasmiy yechim rasmida)."),
 "Aldol mahsuloti suv ajratib, to'yinmagan keton beradi.", "Asos enolat hosil qiladi.", None, 'organik sintez', taklif=False)
P('6.6', t('Kurkuminning rangli bo\'lish sababi', 1, "(a) fenil halqasi bor|(b) karbonil guruhi bor|(c) kengaygan qo'shbog'lar tizimi (konyugatsiya) bor|(d) gidroksil guruhi bor", "(c) kengaygan qo'shbog'lar tizimi (konyugatsiya) bor"),
 "Rang yutilish to'lqin uzunligiga bog'liq.", "Uzun konyugatsiya HOMO–LUMO oralig'ini kamaytiradi.", None, 'spektroskopiya')
P('7.1', t('Geksapeptid uzunligi', 1, "(a) 10 Å|(b) 15 Å|(c) 20 Å|(d) 25 Å", "(c) 20 Å"),
 "Har bir aminokislota qoldig'i cho'zilgan zanjirda ≈3.5 Å joy egallaydi.", "6 × 3.5 ≈ 20 Å.", None, 'biokimyo')
P('7.2', m("Vodorod bog'lari", 1, "α-spiralda vodorod bog'lari **i → i+4** sxemasi bo'yicha hosil bo'ladi:\n\n1-qoldiq C=O ··· 5-qoldiq N–H va 2-qoldiq C=O ··· 6-qoldiq N–H."),
 "α-spiralda har bir burilishga 3.6 qoldiq to'g'ri keladi.", "C=O guruh to'rt qoldiq keyingi N–H bilan bog'lanadi.", ("α-spiralda vodorod bog'i qaysi qoldiqlar orasida?", ["i va i+4", "i va i+1", "i va i+2"]), 'biokimyo', taklif=False)
P('7.3', m("O'zaro ta'sirlar", 2, "**A** peptidida: Lys↔Glu va Ser↔Arg; **B** peptidida: Lys↔Arg va Ser↔Glu o'zaro ta'sirlari (rasmiy yechim rasmida strelkalar bilan ko'rsatilgan)."),
 "pH 7.0 da Lys va Arg musbat, Glu manfiy zaryadlangan.", "Qarama-qarshi zaryadlar tortishadi.", None, 'biokimyo', taklif=False)
P('7.4', s('ΔG', 1, -8, 'kJ mol^-1', 5),
 "Har bir o'zaro ta'sir uchun berilgan energiyalarni qo'shing.", "ΔG = −8 − (−16×2) + (−4×1) + (−14×2).", None, 'biokimyo, termodinamika')
P('7.5', s('ΔG', 0.5, 6, 'kJ mol^-1', 5),
 "Uchala qoldiq qutbli bo'lsa, gidrofob ta'sir yo'qoladi.", "ΔG = −(14×3) − (−16×3).", ("ΔG musbat bo'lsa, bukilish bo'ladimi?", ["Yo'q, qulay emas", "Ha", "Farqi yo'q"]), 'biokimyo, termodinamika')
P('7.6', s('Minimal molekulyar massa', 1, 30000, 'Da', 2),
 "Oqsilda kamida bitta shunday qoldiq bo'lishi kerak.", "$\\dfrac{105 \\times 100}{0.35}$.", None, 'biokimyo')
P('7.7', t('Aminokislota qoldiqlari soni', 1, "(a) 100|(b) 150|(c) 275|(d) 375", "(c) 275"),
 "O'rtacha qoldiq massasi ≈110 Da.", "30000/110 ≈ 275.", None, 'biokimyo')
P('7.8', m('Peptid bo\'laklari', 4, "| P1 | ... – Leu – Lys |\n|---|---|\n| P2 | Glu – Ser – Met – Leu – Lys |\n| P3 | Phe – Glu – Ser – Hms/Met |\n| P4 | Leu – Lys |\n\n(Hms = 1; Met = 0.5 nisbatda.)"),
 "Har bir ferment ma'lum bog'ni uzadi.", "Bo'laklarni ustma-ust qo'yib ketma-ketlikni tiklang.", None, 'biokimyo', taklif=False)
P('7.9', s('P3 ning molekulyar massasi', 1, 482, 'Da', 1),
 "Qoldiqlar massalarini qo'shing: 165 + 147 + 105 + 119.", "Peptid bog'lari hosil bo'lishida 3H~2~O ajraladi (−54).", ("Tetrapeptidda nechta suv molekulasi ajraladi?", ["3", "4", "2"]), 'biokimyo')
P('7.10', s('Effektiv konsentratsiya', 1, 700, 'M', 2),
 "Ichki molekulyar reaksiya tezligini molekulalararo reaksiya bilan solishtiring.", "Nisbat effektiv konsentratsiyani beradi.", None, 'kataliz, biokimyo')
P('7.11', t('Eng samarali himoyalovchi guruh', 1, 'A|B|C', 'C'),
 "Faol markazga eng mustahkam bog'lanadigan tuzilishni tanlang.", "Sterik to'siq ham muhim.", None, 'biokimyo')
P('7.12', m('Ingibitorlanish mexanizmi', 3, "Ingibitor faol markazdagi serin OH guruhi bilan reaksiyaga kirishib, avval **elektrofil oraliq mahsulot (A)** hosil qiladi, so'ng u barqaror **yakuniy mahsulot (B)** ga aylanadi — ferment qaytmas ravishda ingibitorlanadi (rasmiy yechim rasmida)."),
 "β-Laktam halqasining ochilishini kuzating.", "Serin nukleofil sifatida hujum qiladi.", ("Bunday ingibitorlanish qanday ataladi?", ["Qaytmas (suitsid) ingibitorlanish", "Raqobatli", "Allosterik"]), 'biokimyo, kataliz', taklif=False)
