MANBA = "Masalalar va yechimlar bitta manbadan — 39-IChO (Moskva) rasmiy to'plamining o'zbekcha tarjimasidan."
P('1.1.1', m('Propandial va izomerlari', 3, "Qisqartirilgan formula: **O=CH–CH~2~–CH=O**.\n\nMuvozanatdagi ikki izomer — **yenol** shakllari (Z- va E-), tuzilishlar rasmiy yechim rasmida (har biri 1 ball)."),
 "Malon aldegidi yenollanishga moyil.", "Yenol shaklida molekula ichida vodorod bog'i hosil bo'ladi.", ("Propandialda qaysi vodorod eng harakatchan?", ["CH₂ guruhidagi", "CHO dagi", "Yo'q"]), 'organik kimyo', taklif=False)
P('1.1.2', m('Kislotalilik sababi', 3, "Kislotali vodorod — **CH~2~ guruhida** (yenol shakllarda esa OH da).\n\nSabab: karbanion ikkita karbonil guruh bilan qo'shmalanish (konjugatsiya) hisobiga barqarorlashadi."),
 "Deprotonlanishdan keyingi zarrachaning barqarorligiga qarang.", "Ikki karbonil guruh orasidagi uglerod eng kislotali.", ("Nega CH₂ kislotali?", ["Karbanion ikki karbonil bilan barqarorlashadi", "U aromatik", "U kichik"]), 'organik kimyo', taklif=False)
P('1.2.1', m('Ikki minimum', 2, "Ikki minimum — protonning ikki kislorod orasidagi ikki holatiga mos **Z-yenol** shakllari. Tunnellanish faqat Z-yenolda sodir bo'ladi (E-shaklda kislorodlar bir-biridan uzoq)."),
 "Tunnellanish uchun proton ikki kislorod orasida yaqin bo'lishi kerak.", "Molekula ichidagi vodorod bog'i faqat Z-shaklda hosil bo'ladi.", ("Tunnellanish qaysi izomerda bo'ladi?", ["Z-yenolda", "E-yenolda", "Dialdegidda"]), 'kvant kimyosi, organik kimyo', taklif=False)
P('1.3.1', m('Ehtimollik zichligi', 4.5, "$t = 0$ da: $\\Psi^2 = \\Psi_L^2$ (zichlik chap chuqurda).\n\n$t = \\pi/(2\\omega)$ da: ikki chuqur orasida teng taqsimlangan.\n\n$t = \\pi/\\omega$ da: $\\Psi^2 = \\Psi_R^2$ (zichlik o'ng chuqurda). Grafiklar rasmiy yechim rasmida."),
 "Kosinus ko'paytuvchisining qiymatini har bir vaqt uchun hisoblang.", "$\\cos(\\omega t)$ = 1, 0 va −1 bo'ladi.", None, 'kvant kimyosi', taklif=False)
P('1.3.2', s("Chap o'rada topish ehtimolligi", 2, 0.5, '', 1),
 "$t = \\pi/(2\\omega)$ da interferensiya hadi nolga aylanadi.", "Zichlik ikki o'ra orasida teng taqsimlanadi.", ("cos(π/2) nimaga teng?", ["0", "1", "−1"]), 'kvant kimyosi')
P('1.3.3', [s('t', 2, 4.85e-12, 's', 2), s('Proton tezligi', 2, 12, 'm s^-1', 5)],
 "O'tish vaqti $t = \\pi/\\omega$.", "Tezlik = masofa (0.06 nm) / vaqt.", None, 'kvant kimyosi')
P('1.3.4', m('Tio-analoglar', 2, "Vodorod bog'i hosil qiladigan protonning holatini ko'rsatadigan ionlangan tuzilishlar; **bittasida C=S bog' bo'lgan uchta to'g'ri tuzilish** uchun to'liq ball (C=S bog'siz uchta tuzilish uchun qisman ball)."),
 "Oltingugurt kislorodga nisbatan kuchsizroq vodorod bog'i beradi.", "C=S bog'li tuzilishlar ustunlik qiladi.", None, 'organik kimyo', taklif=False)
P('2.1.1', s('K', 1, 6.88e-3, '', 3),
 "$\\Delta_rG^\\circ_{500}$ ni hosil bo'lish Gibbs energiyalaridan toping.", "$K = e^{-\\Delta_rG^\\circ/RT}$, ΔG° = 20.7 kJ/mol.", None, 'termodinamika')
P('2.1.2', [s('$K(1, r_a = 10^{-8}$ m$)$', 1, 7.22e-3, '', 3), s('$K(1, r_a = 10^{-9}$ m$)$', 1, 11.4e-3, '', 3)],
 "Sirt energiyasi nanozarracha uchun Gibbs energiyasini oshiradi.", "$\\Delta_rG^\\circ(1, r_a) = \\Delta_rG^\\circ(1) - \\dfrac{2\\sigma}{r_a}V$ tipidagi tuzatma.", ("Zarracha kichraysa, uning kimyoviy faolligi qanday bo'ladi?", ["Ortadi", "Kamayadi", "O'zgarmaydi"]), 'termodinamika, nanokimyo', taklif=False)
P('2.2.1', [s("Massiv Co uchun H~2~O ulushi", 2, 21.8, '%', 2), s("Nanozarrachalar ($r_a = 10^{-9}$ m) uchun", 2, 13.2, '%', 2)],
 "Muvozanat konstantasi $p(\\mathrm{H_2O})/p(\\mathrm{H_2})$ nisbatini beradi.", "Umumiy bosim 1 bar deb olinadi.", None, 'termodinamika', taklif=False)
P('2.2.2', t("To'g'ri javob", 2, '(a) $r_a$ ni kattalashtirish kerak|(b) $r_a$ ni kichraytirish kerak|(c) O\'zgartirmaslik kerak', '(a) $r_a$ ni kattalashtirish kerak'),
 "Kichik zarrachalar oson oksidlanadi.", "Himoya qilish uchun zarrachani kattalashtirish kerak.", None, 'termodinamika, nanokimyo')
P('2.3.1', m('CoO uchun ifoda', 1, "$$G^0_{sph}(\\mathrm{CoO}, r_b) = G^\\circ(\\mathrm{CoO,s}) + \\dfrac{2\\sigma_{\\mathrm{CoO\\text{-}gaz}}}{r_b}V(\\mathrm{CoO})$$"),
 "Laplas bosimi qo'shimcha hadni beradi.", "$\\Delta p = 2\\sigma/r$.", None, 'termodinamika', taklif=False)
P('2.3.2', m('Co uchun ifoda', 5, "$$G^0(\\mathrm{Co}, r_a) = G^\\circ(\\mathrm{Co,s}) + V(\\mathrm{Co})\\left(\\dfrac{2\\sigma_{\\mathrm{CoO\\text{-}gaz}}}{r_b} + \\dfrac{2\\sigma_{\\mathrm{CoO\\text{-}Co}}}{r_a}\\right)$$\n\nQavs ichidagi ifoda ichki qavatdagi qo'shimcha bosimni beradi."),
 "Ichki yadroga ikki chegara bosimi ta'sir qiladi.", "Tashqi (CoO–gaz) va ichki (CoO–Co) chegaralarni qo'shing.", None, 'termodinamika', taklif=False)
P('2.3.3', m('Reaksiya Gibbs energiyasi', 2, "$$\\Delta_rG^0(1, r_a) = \\Delta_rG^\\circ(1) + \\dfrac{2\\sigma_{\\mathrm{CoO\\text{-}gaz}}}{r_b}(V(\\mathrm{CoO}) - V(\\mathrm{Co})) - \\dfrac{2\\sigma_{\\mathrm{CoO\\text{-}Co}}}{r_a}V(\\mathrm{Co})$$"),
 "Oldingi ikki ifodani ayiring.", "Hajmlar farqi muhim rol o'ynaydi.", None, 'termodinamika', taklif=False)
P('2.3.4', [t("To'g'ri grafik", 1, '(a)|(b)|(c)|(d)', '(a)'), m('Hajmlar farqi', 2, "$$V(\\mathrm{CoO}) - \\tfrac32 V(\\mathrm{Co}) = 6.56\\times10^{-6}\\ \\mathrm{m^3}$$\n\n$\\Delta_rG^0(1, r_0)$ $1/r_0$ ga to'g'ri proporsional.")],
 "Ifodada $r_0$ maxrajda turadi.", "Demak bog'liqlik giperbolik.", None, 'termodinamika', taklif=False)
P('2.3.5', m('Shart', 3, "O'z-o'zidan oksidlanish $\\Delta_rG(1, r_0) \\le 0$ bo'lganda boradi:\n\n$$\\Delta_rG^\\circ(1) + \\dfrac{2\\sigma_{\\mathrm{CoO\\text{-}gaz}}}{r_0}\\left(V(\\mathrm{CoO}) - \\tfrac32V(\\mathrm{Co})\\right) \\le RT\\ln\\dfrac{p_{\\mathrm{H_2O}}}{p_{\\mathrm{H_2}}}$$"),
 "Oksidlanish shartini tengsizlik ko'rinishida yozing.", "Chap tomon $1/r_0$ ga bog'liq.", None, 'termodinamika', taklif=False)
P('3.1.1', m('Umumiy tenglama va kinetika', 2, "Umumiy reaksiya: **B + D → P**\n\n$$\\dfrac{d[\\mathrm{X}]}{dt} = k_1[\\mathrm{B}][\\mathrm{X}]^2 - k_2[\\mathrm{D}][\\mathrm{X}]$$"),
 "Oraliq mahsulot X umumiy tenglamada qatnashmaydi.", "Ikki bosqichni qo'shing.", None, 'kinetika', taklif=False)
P('3.1.2', [m('Tezlik tenglamasi', 3, "$$\\dfrac{d[\\mathrm{P}]}{dt} = \\dfrac{k_2^2[\\mathrm{D}]^2}{k_1[\\mathrm{B}]}$$"), m('Tartiblar', 1.5, "D bo'yicha **2**, B bo'yicha **−1**, umumiy tartib **1**.")],
 "X uchun statsionar holat shartini yozing.", "$[\\mathrm{X}] = \\dfrac{k_2[\\mathrm{D}]}{k_1[\\mathrm{B}]}$.", ("B bo'yicha manfiy tartib nimani bildiradi?", ["B ortganda tezlik kamayadi", "B katalizator", "B sarflanmaydi"]), 'kinetika', taklif=False)
P('3.2.1', m('Kinetik egri chiziq', 4, "Agar boshlang'ich shart $k_1[\\mathrm{B}][\\mathrm{X}]_0 < k_2[\\mathrm{D}]$ bo'lsa, istalgan vaqtda $d[\\mathrm{X}]/dt < 0$ — X konsentratsiyasi **monoton kamayadi** (grafik rasmiy yechimda)."),
 "Tezlik ifodasining ishorasini boshlang'ich shartda tekshiring.", "Ikki hadni solishtiring.", None, 'kinetika', taklif=False)
P('3.2.2', m('Kinetik egri chiziq', 3, "X avval **maksimumga** chiqadi, so'ng asimptotik ravishda boshlang'ich qiymatga qaytadi, chunki ikkinchi reaksiya qaytmas (grafik rasmiy yechimda)."),
 "Boshida birinchi bosqich ustun, keyin ikkinchisi.", "Yopiq idishda D sarflangani sayin tezlik o'zgaradi.", None, 'kinetika', taklif=False)
P('3.3.1', m('X, Y, P', 3, "Etan oksidlanishi sxemasida: **X** va **Y** — C~2~H~6~O~2~ tipidagi oraliq mahsulotlar, **P** — mahsulot.\n\nTo'ldirilgan tenglamalar:\n\nC~2~H~6~O~2~ + C~2~H~4~O → 2C~2~H~4~O + **H~2~O**\n\nC~2~H~6~ + C~2~H~4~O + **H~2~O** → 2C~2~H~6~O"),
 "Har bir bosqichda atomlar balansini tekshiring.", "Bo'sh joylarga kichik molekulalar (H~2~O) tushadi.", None, 'kinetika', taklif=False)
P('3.4.1', s('Maksimal harorat', 3, 354, 'K', 1),
 "Tebranma rejim ikki bosqich tezliklari teng bo'lganda yo'qoladi.", "$A_1e^{-E_{A,1}/RT} = A_2e^{-E_{A,2}/RT}$ dan T ni toping.", None, 'kinetika')
P('4.1', m('Tenglama', 1, "I~2~ + SO~2~ + 2H~2~O + 4Py = 2PyHI + (PyH)~2~SO~4~"),
 "Metanolsiz muhitda sulfat kislota hosil bo'ladi.", "Piridin barcha kislotalarni bog'laydi.", ("Metanol bo'lmasa qancha suv sarflanadi?", ["2 mol", "1 mol", "Suv kerak emas"]), 'analitik kimyo', taklif=False)
P('4.2.1', s('T', 1.25, 17.36, 'mg mL^-1', 1),
 "Natriy tartrat digidratidagi kristallizatsion suvni hisoblang.", "m(H~2~O) = 1.3520 × 36.04 / 230.05 = 0.2118 g.", None, 'analitik kimyo')
P('4.2.2', s('T', 1.75, 9.86, 'mg mL^-1', 1),
 "Metanolning o'zidagi suv (bo'sh sinov) ni ayirish kerak.", "$T = \\dfrac{21.537\\cdot10^{-2}\\cdot10^3}{22.70 - 0.86}$.", ("Nega bo'sh sinov ayiriladi?", ["Metanolning o'zida suv bor", "Titrant buziladi", "Harorat o'zgaradi"]), 'analitik kimyo')
P('4.2.3', s('T', 2.25, 10.09, 'mg mL^-1', 2),
 "Metanol bilan suyultirishda hajm additiv emas.", "0.994 koeffitsientini hisobga oling (hisobga olinmasa 10.10 chiqadi).", None, 'analitik kimyo', taklif=False)
P('4.3', m('Tenglamalar', 1, "CaO Fischer reaktivi bilan reaksiyaga kirishadi, shuning uchun suvni to'g'ridan-to'g'ri aniqlab bo'lmaydi:\n\nCaO + SO~2~ = CaSO~3~\n\n2CaO + 2I~2~ = CaI~2~ + Ca(OI)~2~\n\n6CaO + 6I~2~ = 5CaI~2~ + Ca(IO~3~)~2~"),
 "CaO asosli oksid — u kislotali komponentlar bilan reaksiyaga kirishadi.", "Yod ishqoriy muhitda disproporsiyalanadi.", None, 'analitik kimyo', taklif=False)
P('4.4.1', m('Tenglamalar', 2, "Fe~2~(SO~4~)~3~ + 2HI = 2FeSO~4~ + **I~2~** + H~2~SO~4~\n\nFe~2~(SO~4~)~3~ + **H~2~O** + SO~2~ + CH~3~OH = 2FeSO~4~ + CH~3~OHSO~3~ + H~2~SO~4~"),
 "Temir(III) yodid ionini oksidlaydi.", "Shu sababli titrlash natijasi buziladi.", None, 'analitik kimyo', taklif=False)
P('4.4.2', m('Umumiy tenglama', 1, "Fe~2~(SO~4~)~3~·xH~2~O + (**x − 1**)I~2~ + xSO~2~ + xCH~3~OH = 2FeSO~4~ + xCH~3~OHSO~3~ + H~2~SO~4~ + 2(x − 1)HI"),
 "Oldingi ikki reaksiyani birlashtiring.", "Yod miqdori suvdan bitta kam bo'ladi.", None, 'analitik kimyo', taklif=False)
P('4.4.3', s('x', 2.25, 9, '', 5),
 "Titrlash natijasini $\\dfrac{x}{x-1}$ koeffitsienti bilan tuzating.", "0.1637·(399.9 + 18.02x) = 11.51x − 11.51.", ("Topilgan gidrat qanday?", ["Fe₂(SO₄)₃·9H₂O", "Fe₂(SO₄)₃·7H₂O", "Fe₂(SO₄)₃·H₂O"]), 'analitik kimyo, stexiometriya')
P('5.1.1', m('D ning tuzilishi', 5, "**D** — **etil etanoat (etilatsetat)**, CH~3~COOC~2~H~5~."),
 "Qaytar sovutgich ostida kislota va spirt aralashmasi nima beradi?", "Eterifikatsiya mahsuloti.", ("Sirka kislota + etanol nima beradi?", ["Etilatsetat", "Atseton", "Dietil efir"]), 'organik kimyo', taklif=False)
P('5.1.2', t('D ning sinfi', 5, "ketonlar|oddiy efirlar|atsetallar|murakkab efirlar|spirtlar|aldegidlar|glikollar", "murakkab efirlar"),
 "Molekulada –COO– fragmenti bor.", "Bu — karbon kislota efiri.", None, 'organik kimyo')
P('5.1.3', s('Unum', 10, 67, '%', 2),
 "Muvozanat konstantasini berilgan unumdan toping.", "$K = \\dfrac{(0.85)^2}{0.15\\cdot1.15} = 4.2$; 1:1 aralashma uchun qayta hisoblang.", ("Qaytar sovutgichda qaynatish vaqtini ikki baravar oshirish unumni oshiradimi?", ["Yo'q, muvozanat allaqachon o'rnatilgan", "Ha, ikki barobar", "Ha, biroz"]), 'muvozanat, organik kimyo')
P('5.2.1', m('A, B, C', 30, "**A** — etoksiatsetilen (etinil etil efiri); **B** va **C** — dietil malonat va unga aloqador birikmalar (har bir tuzilish 10 ball; tuzilish o'rniga sistematik nom berilsa 5 ball)."),
 "Aralashmadagi birikmalarning gidroliz mahsulotlariga qarang.", "Uchlamchi bog'li efirlar o'ziga xos gidroliz beradi.", None, 'organik kimyo', taklif=False)
P('5.2.2', m('Gidroliz mahsulotlari', 10, "**C** ning kislotali gidrolizi va **B** ning asosli gidrolizi mahsulotlari rasmiy yechimda keltirilgan.\n\nMuhim: uchlamchi bog'ning gidrolizlanib **gidroksiatsetilen** berishi (yoki keten, diketen kabi shakllar) **mumkin emas** — bunday javob 0 ball oladi."),
 "Vinil/etinil efirlarning gidrolizi karbonil birikma beradi.", "Gidroksiatsetilen barqaror emas.", None, 'organik mexanizm', taklif=False)
P('5.3.1', m('Senetsio kislota', 10, "**Senetsio kislota** — 3-metilbut-2-en kislota (CH~3~)~2~C=CH–COOH.\n\nAtsetondan natriyli tuzigacha bo'lgan sxema aldol-tipidagi kondensatsiyani o'z ichiga oladi (rasmiy yechim rasmida)."),
 "C~5~H~8~O~2~ tarkibli to'yinmagan kislotani ko'rib chiqing.", "Atseton + atsetat birikmasi aldol kondensatsiyasiga kirishadi.", None, 'organik sintez', taklif=False)
P('5.3.2', m('E', 5, "**E** — **yodoform** (triyodmetan), CHI~3~."),
 "Metil keton yod va ishqor bilan nima beradi?", "Sariq cho'kma — yodoform sinamasi.", ("Yodoform sinamasida qanday cho'kma tushadi?", ["Sariq CHI₃", "Oq AgI", "Qizil Cu₂O"]), 'organik kimyo', taklif=False)
P('6.1.1', m('Tenglama', 3, "Havodagi CO~2~ ta'sirida suyuq shisha (natriy silikat) parchalanadi:\n\nSiO~3~^2−^ + CO~2~ + H~2~O → \"H~2~SiO~3~\"↓ + CO~3~^2−^"),
 "Karbonat kislota silikat kislotadan kuchliroq.", "Shuning uchun silikat kislota cho'kadi.", ("Nega LGL havoda qotadi?", ["CO₂ silikat kislotani siqib chiqaradi", "Suv bug'lanadi", "Harorat ta'siri"]), 'elementlar kimyosi', taklif=False)
P('6.1.2', m('Jadval', 9, "Kondensatsiya reaksiyasi:\n\n2SiO~2~(OH)~2~^2−^ + H~2~O = [O–Si(OH)~2~–O–Si(OH)~2~–O]^2−^ + 2OH^−^ — **Ha** (boradi)\n\nQolgan jarayonlar uchun javoblar rasmiy yechim jadvalida (har bir reaksiya 2 ball, har bir tanlov 1 ball)."),
 "Silikat anionlari kondensatsiyalanib polimer zanjir hosil qiladi.", "Har bir bog' hosil bo'lishida suv yoki OH^−^ ajraladi.", None, 'elementlar kimyosi', taklif=False)
P('6.2.1', s('n', 2, 6, ''),
 "Kremniyning oksidlanish darajasi +4, kislorodniki −2.", "Zaryadlar yig'indisini hisoblang.", None, 'kristallokimyo')
P('6.2.2', m("Ko'prik kislorodlar soni", 2, "Qo'shni tetraedrlarni bog'laydigan (ko'prik) kislorod atomlari soni tetraedrlar soni va anion zaryadidan hisoblanadi — rasmiy yechimda hisob keltirilgan."),
 "Har bir ko'prik kislorod ikkita tetraedrga tegishli.", "Umumiy kislorod soni va zaryaddan foydalaning.", None, 'kristallokimyo', taklif=False)
P('6.2.3', m('Tuzilish', 3, "Bir nechta tetraedr uchlari orqali birlashib **halqa (siklik)** anion hosil qiladi — tuzilish rasmiy yechim rasmida."),
 "Tetraedrlar faqat uchlari orqali birlashadi.", "Yopiq halqa hosil bo'ladi.", None, 'kristallokimyo', taklif=False)
P('6.2.4', m('16 ta tetraedr', 5, "O'sha yondashuv bilan 16 ta tetraedrdan hosil bo'ladigan tuzilish — **halqa/zanjirli** tuzilish (uchlar orqali bog'langan; 3D to'r yoki 1D zanjir deb javob berilsa ball ayiriladi)."),
 "Bog'lanish turini oldingi bandga mos saqlang.", "Yuz yoki qirra orqali emas, faqat uch orqali.", None, 'kristallokimyo', taklif=False)
P('6.3.1', s('pH', 5, 4, '', 10),
 "Cu^2+^ akvakompleksi gidrolizlanadi.", "Cu(H~2~O)~4~^2+^ + H~2~O = Cu(OH)(H~2~O)~3~^+^ + H~3~O^+^; $[\\mathrm{H^+}] \\approx \\sqrt{cK_a}$.", ("Mis(II) sulfat eritmasi qanday muhit beradi?", ["Kislotali", "Ishqoriy", "Neytral"]), 'kislota-asos muvozanati')
P('6.3.2', m('Reaksiya', 3, "CuSO~4~ va natriy metasilikat eritmalari aralashtirilganda **ikkita cho'kma** hosil bo'ladi: Cu(OH)~2~↓ va \"H~2~SiO~3~\"↓; eritma pH i 7 dan kichik bo'ladi."),
 "Ikkala ion ham gidrolizlanadi va bir-birining gidrolizini kuchaytiradi.", "Bu — o'zaro kuchaytiruvchi (birgalikdagi) gidroliz.", ("Ikki gidrolizlanuvchi tuz aralashsa nima bo'ladi?", ["Gidroliz to'liq boradi", "To'xtaydi", "Hech narsa"]), 'muvozanat', taklif=False)
P('7.1.1', m('E1 va E3 reaksiya turlari', 7, "**E2–E4** bir xil (va faqat bitta) turdagi reaksiyani katalizlaydi — ketma-ket uch marta amalga oshirilishi mumkin bo'lgan yagona reaksiya **monofosforillanish**dir.\n\nE1 va E3 uchun to'g'ri variantlar rasmiy javob varaqasida belgilangan."),
 "IPP da pirofosfat guruhi bor — u bosqichma-bosqich hosil bo'ladi.", "Ketma-ket uch marta takrorlanadigan reaksiyani toping.", ("Qaysi reaksiya uch marta ketma-ket bo'la oladi?", ["Monofosforillanish", "Dekarboksillanish", "Gidroliz"]), 'biokimyo', taklif=False)
P('7.1.2', m('X ning tuzilishi', 12, "**X** — stereokimyosi ko'rsatilgan oraliq mahsulot; **R-izomer** (to'g'ri tuzilish 8 ball, to'g'ri stereokimyo 4 ball)."),
 "Mevalonat yo'lidagi oraliq mahsulotni eslang.", "Stereomarkaz fermentativ qaytarilishda hosil bo'ladi.", None, 'biokimyo, stereokimyo', taklif=False)
P('7.2.1', m('Ozonoliz mahsulotlari', 5, "Dimetil sulfid qaytaruvchi sifatida ishlatilganda DAP ning ozonolizi karbonil birikmalar beradi — mahsulotlar rasmiy yechim rasmida (har biri 1.5 ball, tenglama koeffitsientlari 0.5 ball)."),
 "Qaytaruvchi ozonoliz aldegid/keton beradi.", "Qo'sh bog' qayerda uzilishini aniqlang.", ("Qaytaruvchi ozonoliz mahsuloti?", ["Aldegid/keton", "Karbon kislota", "Spirt"]), 'organik kimyo', taklif=False)
P('7.2.2', m('Y ning formulasi', 12, "$$n(\\mathrm{H}) = 2n(\\mathrm{C}) + 2 - 2n_{\\mathrm{C=C}} = 30\\cdot2 + 2 - 6\\cdot2 = 50$$\n\n**Y = C~30~H~50~** (skvalen)."),
 "Y da nechta qo'sh bog' borligini ozonoliz mahsulotlaridan aniqlang.", "To'yinmaganlik darajasi formulani beradi.", ("C₃₀ skeletda 6 ta qo'sh bog' bo'lsa, nechta vodorod bor?", ["50", "62", "48"]), 'organik kimyo, stexiometriya', taklif=False)
P('7.2.3', [s('DAP molekulalari soni', 3.5, 2, ''), s('IPP molekulalari soni', 3.5, 4, '')],
 "Y — C~30~, har bir pirofosfat C~5~.", "Jami 6 ta birlik: ikkitasi DAP, to'rttasi IPP.", None, 'biokimyo, stexiometriya')
P('7.2.4', m('Birikish reaksiyasi', 5, "IPP ning DAP bilan birikishi — **prenillanish**: DAP dan pirofosfat ketib allil kationi hosil bo'ladi, IPP ning qo'sh bog'i unga hujum qiladi va C~10~ birikma (geranil pirofosfat) hosil bo'ladi (mahsulot ozonolizi atseton va 5 uglerodli birikma berishi kerak)."),
 "Pirofosfat — yaxshi ketuvchi guruh.", "Hosil bo'lgan kation qo'sh bog' bilan reaksiyaga kirishadi.", None, 'biokimyo, organik mexanizm', taklif=False)
P('7.2.5', m('Y va Y4', 16, "**Y** — **skvalen** (to'g'ri tuzilish 5 ball, stereokimyo 2 ball); **Y4** — undan oldingi oraliq mahsulot (tuzilish 6.5 ball, stereokimyo 2.5 ball). Skvalendagi qo'sh bog'lar qaytarilmagan bo'lishi kerak."),
 "Skvalen — ikkita C~15~ birlikning \"dum-dumga\" birikishi.", "Markazda simmetriya bor.", ("Skvalen xolesterin biosintezida qanday rol o'ynaydi?", ["U xolesterin prekursori", "U mahsuloti", "U katalizator"]), 'biokimyo, stereokimyo', taklif=False)
P('8.1.1', m('Tezlik ifodalari', 8, "$v_{act} = k_{act}\\cdot[\\mathrm{RHal}]\\cdot[\\mathrm{CuHal(Ligand)_k}]$\n\n$v_{deact} = k_{deact}\\cdot[\\mathrm{R^\\bullet}]\\cdot[\\mathrm{CuHal_2(Ligand)_k}]$\n\n$v_p = k_p\\cdot[\\mathrm{R^\\bullet}]\\cdot[\\mathrm{M}]$\n\n$v_t = 2k_t\\cdot[\\mathrm{R^\\bullet}]^2$"),
 "Har bir bosqich uchun ishtirokchilarni aniqlang.", "Uzilish (termination) — ikki radikalning rekombinatsiyasi.", None, 'kinetika, polimerlar kimyosi', taklif=False)
P('8.1.2', m('Tengsizliklar', 9, "Zanjirlar soni initsiator molekulalari soniga teng bo'lishi uchun:\n\n$v_{deact} \\gg v_{act}$, $v_{deact} \\gg v_p$, $v_{deact} \\gg v_t$ (har biri 3 ball)."),
 "Dezaktivlanish tez bo'lsa, radikal konsentratsiyasi past qoladi.", "Past radikal konsentratsiyasi uzilishni kamaytiradi.", ("ATRP da nazorat nimaga asoslanadi?", ["Tez dezaktivlanishga", "Tez initsiatsiyaga", "Yuqori haroratga"]), 'kinetika, polimerlar kimyosi', taklif=False)
P('8.2.1', s('m', 5, 1.03, 'g', 2),
 "Sarflangan monomer miqdorini farqdan toping: 31 − 20.8 = 10.2 mmol.", "$m = \\Delta n\\cdot M(\\mathrm{MMA})$, M = 100.1 g/mol.", None, 'polimerlar kimyosi')
P('8.2.2', s('DP', 11, 182.5, '', 2),
 "Ikki bosqichda jami 21.9 mmol monomer polimerlangan.", "$DP = 21.9/0.12$ (initsiator miqdori).", ("Polimerlanish darajasi qanday hisoblanadi?", ["Monomer/initsiator nisbati", "Massa nisbati", "Hajm nisbati"]), 'polimerlar kimyosi')
P('8.2.3', m('Blok tuzilishi', 12, "Olingan polimer — **blok-sopolimer**: birinchi blok faqat A (MMA) zvenolaridan, ikkinchi blok esa A va B (HEMA-TMS) zvenolarining **statistik** aralashmasidan iborat; ikkinchi blokda A va B ulushlari teng. Har bir blokning DP si va oxirgi guruhlar rasmiy yechimda ko'rsatilgan."),
 "Monomerlar ketma-ket qo'shilgan.", "Ikkinchi bosqichda ikkala monomer birga bo'lgan.", None, 'polimerlar kimyosi', taklif=False)
P('8.3.1', m('YaMR signallari', 16.5, "Har bir signal tegishli tuzilish fragmentiga biriktiriladi (a–f); taqsimot rasmiy yechim rasmida (a, b — 3×1.5 ball; c — 2; d — 2; e — 4; f — 4 ball)."),
 "Kimyoviy siljish va integral intensivlikdan foydalaning.", "Oxirgi guruhlar signallari eng kichik intensivlikka ega.", None, 'YaMR, polimerlar kimyosi', taklif=False)
P('8.3.2', [s('$M(\\mathrm{P1})$', 2, 4240, 'g mol^-1', 1), s('$M(\\mathrm{P2})$', 2, 4967, 'g mol^-1', 1), s('n(C) va n(D)', 2, 20.5, '%', 2)],
 "Har bir zveno massasini zvenolar soniga ko'paytiring.", "Oxirgi guruhlar (CH~3~, Cl) massasini ham qo'shing.", None, 'polimerlar kimyosi', taklif=False)
P('8.3.3', m('Aktivlanish reaksiyalari', 8, "P1 va P2 sintezidagi barcha mumkin bo'lgan aktivlanish reaksiyalari rasmiy yechim rasmida; bu yerda R — bir yoki bir necha p-xlormetilstirol zvenosi birikkan makroinitsiator fragmenti."),
 "Har bir C–Cl bog'i aktivlanish markazi bo'la oladi.", "Makroinitsiatorda bir nechta shunday markaz bor.", None, 'polimerlar kimyosi', taklif=False)
P('8.3.4', m('Tuzilish', 6, "Poli(etilen oksid) zanjiri to'lqinsimon chiziq bilan, sopolimer zvenolari esa qavs ichida ko'rsatilgan tuzilish — rasmiy yechim rasmida."),
 "Makroinitsiatorning asosiy zanjiri PEO.", "Unga yon zanjirlar o'sib chiqadi.", None, 'polimerlar kimyosi', taklif=False)
