MANBA = "Yechimlar — rasmiy baholash sxemasining (46-IChO, Hanoy) o'zbekcha tarjimasi."
P('1.1', s('λ', 3, 260.0, 'nm', 1), "Oktatetraenda nechta qo'sh bog' bor?", "k = 4 ni $\\lambda = B(k+2)^2/(2k+1)$ ga qo'ying.", ("Oktatetraen CH₂=CH–(CH=CH)₂–CH=CH₂ da k nechaga teng?", ["4", "3", "8"]), 'kvant kimyosi')
P('1.2', s('$B_{hisob}$', 7, 64.62, 'nm', 1),
 "HOMO n = k+1, LUMO n = k+2 sathlariga mos keladi (k — qo'sh bog'lar soni).", "Qutining uzunligini $L = (2k+1)\\cdot l$ deb oling va $\\lambda = hc/\\Delta E$ dan B ni chiqaring.", ("Qutida nechta π-elektron bor?", ["2k ta", "k ta", "4k ta"]), 'kvant kimyosi', taklif=False)
P('1.3', [s('k', 4, 15, '', 0), m('Polien formulasi', 2, "**CH~2~=CH–(CH=CH)~13~–CH=CH~2~** (k = 15)")],
 "λ = 600 nm ni 1-tenglamaga qo'ying.", "Kvadrat tenglama hosil bo'ladi: $k^2 - 14.57k - 5.285 = 0$.", None, 'kvant kimyosi', taklif=False)
P('1.4', s('ΔE', 4, 199, 'kJ mol^-1', 2), "$\\Delta E = hc/\\lambda$, keyin Avogadro soniga ko'paytiring.", "$\\Delta E = 1851\\cdot\\dfrac{2k+1}{(k+2)^2}$ kJ/mol.", None, 'kvant kimyosi')
P('1.5.1', m('Uchta eng past energiya', 3, "Kub uchun $L_x = L_y = L_z = L$:\n\n$E_{111} = \\dfrac{3h^2}{8mL^2}$, $E_{211} = E_{121} = E_{112} = \\dfrac{6h^2}{8mL^2}$, $E_{221} = E_{212} = E_{122} = \\dfrac{9h^2}{8mL^2}$."),
 "Kubda uch yo'nalish teng, shuning uchun energiya $n_x^2+n_y^2+n_z^2$ yig'indisiga bog'liq.", "Eng kichik yig'indilar: 3, 6, 9.", ("Eng past sath qaysi kvant sonlarga mos?", ["(1,1,1)", "(0,0,0)", "(1,1,2)"]), 'kvant kimyosi', taklif=False,
 yechim="Kub uchun $L_x = L_y = L_z = L$ va $E = \\dfrac{h^2}{8mL^2}(n_x^2+n_y^2+n_z^2)$.\n\nEng kichik uchta yig'indi 3, 6 va 9:\n\n$$E_1 = \\frac{3h^2}{8mL^2},\\qquad E_2 = \\frac{6h^2}{8mL^2},\\qquad E_3 = \\frac{9h^2}{8mL^2}$$\n\n*[Bu punktning rasmiy yechimi arxivdagi manbada matn ko'rinishida yo'q — javob model asosida keltirildi.]*")
P('1.5.2', m('Aynish darajalari', 3, "$E_{111}$ — aynimagan (1 holat); $E_{211}$ — uch karra aynigan; $E_{221}$ — uch karra aynigan. Umuman, bir xil $n_x^2+n_y^2+n_z^2$ beradigan kvant sonlar kombinatsiyalari soni aynish darajasini beradi."),
 "Bir xil energiya beradigan (n~x~, n~y~, n~z~) to'plamlarini sanang.", "(2,1,1), (1,2,1), (1,1,2) — bir xil energiya.", None, 'kvant kimyosi', taklif=False,
 yechim="$E_{111}$ — aynimagan (g = 1).\n\n$E_{211}$: (2,1,1), (1,2,1), (1,1,2) — uch karra aynigan (g = 3).\n\n$E_{221}$: (2,2,1), (2,1,2), (1,2,2) — uch karra aynigan (g = 3).\n\n*[Bu punktning rasmiy yechimi arxivdagi manbada matn ko'rinishida yo'q — javob model asosida keltirildi.]*")
P('2.1a', [s('x', 4, 0.174, 'mol', 2), s('ΔG°(298 K)', 4, 4.72, 'kJ mol^-1', 2)],
 "Muvozanatdagi umumiy mol sonini PV = nRT dan toping.", "$n_{jami} = 1 + x$; keyin parsial bosimlardan K ni va $\\Delta G^\\circ = -RT\\ln K$ ni hisoblang.", ("1 mol N₂O₄ dan x mol dissotsilanganda jami necha mol gaz bo'ladi?", ["1 + x", "1 − x", "2x"]), 'termodinamika, muvozanat')
P('2.1b', [s('ΔS°', 4, 0.176, 'kJ mol^-1 K^-1', 3), s('ΔH°', 4, 57.2, 'kJ mol^-1', 2)],
 "348 K uchun ham xuddi shunday hisoblab, ΔG°(348) = −4.07 kJ/mol ni oling.", "Ikki haroratdagi $\\Delta G^\\circ = \\Delta H^\\circ - T\\Delta S^\\circ$ tenglamalarini birgalikda yeching.", None, 'termodinamika')
P('2.2', m('$w$(havo)', 3, "$\\Delta U = q + w$; adiabatik jarayonda q = 0, shuning uchun turbina bajargan ish $w(\\mathrm{havo}) = -\\Delta U = C_{v,m}(\\mathrm{havo})(T_3 - T_4)$."),
 "Adiabatik jarayonda issiqlik almashinuvi yo'q.", "Ish ichki energiya o'zgarishiga teng.", ("Adiabatik kengayishda q nimaga teng?", ["0", "ΔH", "nRT"]), 'termodinamika', taklif=False)
P('2.3', s("Ish nisbati $w_{N_2O_4}/w_{havo}$", 4, 1.92, '', 3),
 "N~2~O~4~ aralashmasi kengayishda qisman dissotsilanadi, shuning uchun mol soni ortadi.", "Ikkala holat uchun $C_v$ va mol sonini solishtiring.", ("Nega N₂O₄ ko'proq ish bajaradi?", ["Kengayishda mol soni ortadi", "Issiqroq", "Zichroq"]), 'termodinamika')
P('3.1a', t('Magnit xossasi', 1, 'Diamagnit|Paramagnit', 'Paramagnit'),
 "Ag^II^ ning elektron konfiguratsiyasi d^9^.", "Toq elektron bor.", ("Ag²⁺ da nechta d-elektron bor?", ["9", "10", "8"]), 'kompleks birikmalar')
P('3.1b', m('Oksidlanish darajalari', 2, "Ag1: **+1**, Ag2: **+3** (ya'ni A aslida Ag^I^Ag^III^O~2~)"),
 "Ikki xil koordinatsion muhit ikki xil oksidlanish darajasini bildiradi.", "Chiziqli muhit — Ag^I^, kvadrat-tekis muhit — Ag^III^.", ("Chiziqli koordinatsiya qaysi oksidlanish darajasiga xos?", ["Ag(I)", "Ag(II)", "Ag(III)"]), 'kompleks birikmalar, kristallokimyo', taklif=False)
P('3.1c', s('O atomining koordinatsion soni', 1, 3, ''), "Har bir O atomi nechta kumush bilan bog'langan?", "Stexiometriyadan: AgO da Ag : O = 1 : 1.", None, 'kristallokimyo')
P('3.1d', m('Nechta Ag', 2, "Ag^I^ soni = **1**, Ag^III^ soni = **2**"),
 "Jami koordinatsion son 3 ga teng.", "Ag^I^ ning koordinatsion soni 2, Ag^III^ niki 4 — balansni tekshiring.", None, 'kristallokimyo', taklif=False)
P('3.1e', t('A ning magnit xossasi', 1, 'Diamagnit|Paramagnit', 'Diamagnit'),
 "A = Ag^I^Ag^III^O~2~.", "Ag^I^ — d^10^, Ag^III^ — kvadrat-tekis d^8^.", ("Kvadrat-tekis d⁸ kompleks qanday bo'ladi?", ["Diamagnit", "Paramagnit", "Ferromagnit"]), 'kompleks birikmalar')
P('3.1f', m('Tenglama', 1, "S~2~O~8~^2−^(aq) + 2Ag^+^(aq) + 2H~2~O(l) → 2SO~4~^2−^(aq) + Ag^I^Ag^III^O~2~(s) + 4H^+^(aq)"),
 "Peroksidisulfat kuchli oksidlovchi.", "Ikki kumushdan biri +3 gacha oksidlanadi.", None, 'elementlar kimyosi', taklif=False)
P('3.2a', m('$U_{lat}$', 10, "Kapustinskiy tipidagi $U_{lat} = C\\cdot V_m^{-1/3}$ munosabatidan foydalaniladi; berilgan $V_m$ qiymatlari bilan Ag^I^Ag^III^O~2~ va Cu^II^O uchun panjara energiyalari hisoblanadi (rasmiy yechimda 9409.9 va 3600 kJ·mol^−1^ atrofida)."),
 "Panjara energiyasi molyar hajm orqali baholanadi.", "$U_{lat} \\propto V_m^{-1/3}$.", None, 'kristallokimyo, termodinamika', taklif=False)
P('3.2b', s('$U_{lat}$(Ag^II^O)', 3, 3733.6, 'kJ mol^-1', 1),
 "Ag^II^O ning molyar hajmi berilgan oksidlar hajmlari ayirmasidan topiladi.", "$V_m = V_m(\\mathrm{Ag^{II}Ag^{III}_2O_4}) - V_m(\\mathrm{Ag^{III}_2O_3}) = 0.02803$ nm³.", None, 'kristallokimyo, termodinamika', taklif=False)
P('3.2c', s('$\\Delta H_{rxn}$', 4, -655.7, 'kJ mol^-1', 2),
 "Born–Haber tipidagi sikl tuzing: panjaralarni buzing, ionlanishni o'zgartiring, qayta yig'ing.", "$\\Delta H = 2U_{lat}(\\mathrm{Ag^{II}O}) + IE_3 - IE_2 - U_{lat}(\\mathrm{Ag^IAg^{III}O_2})$.", None, 'termodinamika', taklif=False)
P('3.2d', t('Barqarorroq birikma', 1, 'Ag^II^O|Ag^I^Ag^III^O~2~', 'Ag^I^Ag^III^O~2~'),
 "Reaksiya entalpiyasining ishorasiga qarang.", "ΔH manfiy — mahsulot barqarorroq.", None, 'termodinamika')
P('3.3', m("B va C hosil bo'lishi", 2, "B: Ag^I^Ag^III^O~2~(s) + 4HClO~4~(aq) → 2Ag(ClO~4~)~2~(aq) + 2H~2~O(l)\n\nC: 4Ag(ClO~4~)~2~(aq) + 2H~2~O(l) → 4AgClO~4~(aq) + 4HClO~4~(aq) + O~2~(g)"),
 "Paramagnit B — Ag^II^ tuzi.", "Ag^II^ suvni oksidlab, O~2~ ajratadi va Ag^I^ ga qaytadi.", ("Paramagnit B dagi kumushning oksidlanish darajasi?", ["+2", "+1", "+3"]), 'elementlar kimyosi', taklif=False)
P('3.4a', [m('Empirik formula', 2, "**C~20~H~20~AgN~4~O~8~S~2~** (ya'ni [Ag(Py)~4~]S~2~O~8~)"), s('Unum', 1, 94.7, '%', 1)],
 "Tahlil ma'lumotlaridan element nisbatlarini toping.", "Ag : SO~4~ : C : H : N = 1 : 2 : 20 : 20 : 4.", None, 'analitik kimyo, kompleks birikmalar', taklif=False)
P('3.4b', m('Z ning formulasi', 3, "$\\mu_{eff} = \\sqrt{n(n+2)} = 1.78$ → n = 1 juftlashmagan elektron → Ag^II^ (d^9^).\n\nZ = **[Ag^II^(Py)~4~](S~2~O~8~)**"),
 "Magnit momentdan juftlashmagan elektronlar sonini toping.", "n = 1 faqat Ag^II^ ga mos keladi.", ("μ_eff = 1.78 nechta toq elektronga mos?", ["1", "2", "0"]), 'kompleks birikmalar', taklif=False)
P('3.4c', m('Tenglamalar', 4, "Z hosil bo'lishi: 2AgNO~3~ + 2K~2~S~2~O~8~ + 8Py → 2[Ag(Py)~4~]S~2~O~8~ + 2KNO~3~ + K~2~SO~4~ tipidagi tenglama (rasmiy yechimda to'liq keltirilgan).\n\nZ ning NH~3~ bilan buzilishi, D va E (BaSO~4~) hosil bo'lishi: Ba^2+^(aq) + SO~4~^2−^(aq) → BaSO~4~(s)"),
 "Peroksidisulfat ishqoriy muhitda sulfatga aylanadi.", "Sulfat bariy bilan cho'kma beradi.", None, 'analitik kimyo', taklif=False)
P('4.1a', m('Tenglamalar', 4, "K~2~[PtCl~4~] + C~2~H~4~ → K[PtCl~3~C~2~H~4~] + KCl\n\nK~2~[PtCl~6~] + 2C~2~H~5~OH → K[PtCl~3~C~2~H~4~] + CH~3~CHO + KCl + 2HCl + H~2~O"),
 "Etilen bitta xlorid ionining o'rnini egallaydi.", "Spirtli usulda etanol degidratlanib etilen beradi.", None, 'kompleks birikmalar', taklif=False)
P('4.1b', s('Eng past massa soni', 1, 328, ''), "Eng yengil izotoplar emas, eng ko'p uchraydiganlarini emas — eng past massali cho'qqini hisoblang.", "195 + 3×35 + 2×12 + 4×1 = ?", ("Qaysi izotoplar eng past massani beradi?", ["¹⁹⁵Pt, ³⁵Cl, ¹²C, ¹H", "¹⁹⁸Pt, ³⁷Cl", "¹⁹²Pt, ³⁷Cl"]), 'mass-spektrometriya', taklif=False)
P('4.2a', m('YaMR muhitlari', 10, "| Tuzilma | H muhitlari | C muhitlari |\n|---|---|---|\n| Z1 | 2 | 2 |\n| Z2 | 2 | 2 |\n| Z3 | 2 | 2 |\n| Z4 | 1 | 1 |\n| Z5 | 2 | 1 |\n\nFaqat Z4 bitta ^1^H va bitta ^13^C signalini beradi — shuning uchun Zeyze tuzi anioni Z4 tuzilishiga ega."),
 "Simmetriya ekvivalent atomlarni bitta signalga birlashtiradi.", "Z4 da ikkala uglerod ham, to'rtala vodorod ham ekvivalent.", ("Zeyze tuzi anionida nechta ¹H signali kuzatiladi?", ["1", "2", "4"]), 'YaMR, stereokimyo', taklif=False)
P('4.3a', m('A ning tuzilishi', 2, "A — simmetriya markaziga ega, Pt–Pt bog'i yo'q, ko'prikli xlorid ligandlari bo'lgan dimer: [PtCl~2~(C~2~H~4~)]~2~ — ya'ni ikki Pt markazi ikkita μ-Cl ko'prigi bilan bog'langan, har birida terminal Cl va etilen."),
 "Dimerda ko'prik hosil qiladigan ligand — xlorid.", "Simmetriya markazi ligandlarni trans-joylashuvga majbur qiladi.", ("Dimerda qaysi ligand ko'prik hosil qiladi?", ["Cl⁻", "C₂H₄", "K⁺"]), 'kompleks birikmalar', taklif=False)
P('4.3b', m('B–G', 6, "B–G — Zeyze tuzi va uning dimeridan ligand almashinish reaksiyalari mahsulotlari; tuzilishlar rasmiy yechim rasmida (har biri 1 ball)."),
 "Trans-ta'sir qatori qaysi ligand qaysi o'rinni egallashini belgilaydi.", "Kuchli trans-ta'sirli ligand o'ziga trans joylashgan ligandni chiqaradi.", None, 'kompleks birikmalar', taklif=False)
P('4.3c', m('Harakatlantiruvchi kuchlar', 4, "D uchun: **i**; F uchun: **iii va iv**"),
 "Reaksiyaning yo'nalishini trans-ta'sir va cho'kma hosil bo'lishi belgilaydi.", "Har bir mahsulot uchun qaysi omil hal qiluvchi ekanini ayting.", None, 'kompleks birikmalar', taklif=False)
P('5.1', [s('[HA]', 2, 0.053, 'M', 3), s('[HB]', 2, 0.167, 'M', 3)],
 "Titrlash umumiy kislota miqdorini beradi.", "pH dan ikkinchi tenglamani oling va sistemani yeching.", ("Titrlash nimani o'lchaydi?", ["Kislotalarning umumiy miqdorini", "Faqat kuchli kislotani", "pH ni"]), 'kislota-asos muvozanati')
P('5.2', s('pH', 5, 9.90, '', 1), "NaA va NaB — kuchsiz kislotalarning tuzlari, ya'ni asoslar.", "$[\\mathrm{OH^-}]^2 = K_{b,A}C_A + K_{b,B}C_B$.", ("Kuchsiz kislota tuzining eritmasi qanday muhit beradi?", ["Ishqoriy", "Kislotali", "Neytral"]), 'kislota-asos muvozanati')
P('5.3', m('Dissotsilanish foizlari', 2, "Cheksiz suyultirishda [H^+^] = 10^−7^ M deb olinadi va $\\dfrac{10^{-7}\\alpha}{1-\\alpha} = K$ dan α topiladi.\n\nHA: ≈ 63.5 % (manbada 65.5 % deb yozilgan), HB: 57.3 %.\n\n*[Izoh: manbadagi HA qiymati o'z hisobiga zid; α = 0.635 to'g'ri natija.]*"),
 "Juda suyultirilgan eritmada vodorod ionlari asosan suvdan keladi.", "[H^+^] ni 10^−7^ M deb oling.", ("Cheksiz suyultirishda dissotsilanish darajasi qanday o'zgaradi?", ["Ortadi", "Kamayadi", "O'zgarmaydi"]), 'kislota-asos muvozanati', taklif=False)
P('5.4', s("M(OH)~2~ ning eruvchanligi", 2, 5.10e-2, 'M', 3),
 "A^−^ va B^−^ metall ioni bilan kompleks hosil qiladi, bu eruvchanlikni oshiradi.", "Eritmadagi barcha metall saqlovchi zarrachalar konsentratsiyalarini qo'shing.", ("Nega eruvchanlik ortadi?", ["Metall A⁻ va B⁻ bilan kompleks beradi", "pH pasayadi", "Harorat ortadi"]), 'muvozanat, kompleks birikmalar', taklif=False)
P('6a', m('Reaksiya tartiblari', 6, "[ArCl] bo'yicha **1**, [NiLL'] bo'yicha **1**, [L'] bo'yicha **−1**."),
 "Boshlang'ich tezliklar grafigining qiyaligidan tartib topiladi.", "L' konsentratsiyasi ortganda tezlik kamayadi.", ("Tezlik L' ortganda kamaysa, tartib qanday?", ["Manfiy", "Nol", "Musbat"]), 'kinetika', taklif=False)
P('6b', m('Zarrachalar', 4, "Statsionar holatda katalitik siklning asosiy zarrachalari NiLL' va NiL bo'ladi (mexanizmning 1-muvozanati); qolgan oraliq komplekslar kam miqdorda."),
 "Tezlikni belgilovchi bosqichdan oldingi muvozanatga qarang.", "Eng ko'p to'planadigan zarracha — eng barqaror kompleks.", None, 'kinetika, kataliz', taklif=False)
P('6c', m('Tartiblar', 6, "[NaO^t^Bu] bo'yicha **0**, [RNH~2~] bo'yicha **0** — bu reagentlar tezlikni belgilovchi bosqichdan keyin ishtirok etadi."),
 "Tezlikni belgilovchi bosqichdan keyingi reagentlar tezlikka ta'sir qilmaydi.", "Tajriba ham ularga nisbatan nol tartibni ko'rsatadi.", ("Tezlik belgilovchi bosqichdan keyingi reagentning tartibi?", ["0", "1", "−1"]), 'kinetika, kataliz', taklif=False)
P('6d', m('Tezlik tenglamasi', 4, "Statsionar holat va material balansdan:\n\n$$\\dfrac{d[\\mathrm{ArNHR}]}{dt} = \\dfrac{k_1k_2k_3k_4[\\mathrm{ArCl}][\\mathrm{NiLL'}]_0[\\mathrm{NaO^tBu}][\\mathrm{NH_2R}]}{k_{-1}k_3k_4[\\mathrm{NH_2R}][\\mathrm{NaO^tBu}][\\mathrm{L'}] + k_1k_3k_4[\\mathrm{NaO^tBu}][\\mathrm{NH_2R}] + k_1k_2k_4[\\mathrm{ArCl}] + k_1k_2k_3[\\mathrm{ArCl}][\\mathrm{NH_2R}][\\mathrm{NaO^tBu}]}$$"),
 "Har bir oraliq zarracha uchun statsionarlik shartini yozing.", "Katalizatorning umumiy miqdori [NiLL']~0~ ga teng.", None, 'kinetika, kataliz', taklif=False)
P('6e', m('Soddalashtirilgan tenglama', 2, "$k_1$ juda kichik bo'lganda maxrajning birinchi hadi ustunlik qiladi:\n\n$$\\dfrac{d[\\mathrm{ArNHR}]}{dt} = \\dfrac{k_1k_2[\\mathrm{ArCl}][\\mathrm{NiLL'}]_0}{k_{-1}[\\mathrm{L'}]}$$\n\nBu 6a dagi tajriba tartiblariga (1, 1, −1) to'liq mos keladi."),
 "Maxrajdagi qaysi had eng katta bo'ladi?", "Natija tajribadagi tartiblar bilan mos kelishi kerak.", ("Soddalashtirilgan tenglama nimani tasdiqlaydi?", ["Tajribadagi tartiblarni", "Haroratni", "Katalizator miqdorini"]), 'kinetika, kataliz', taklif=False)
P('7a', m('A–C', 9, "A–C — artemizinin sintezining dastlabki oraliq mahsulotlari (stereokimyosi bilan); tuzilishlar rasmiy yechim rasmida."),
 "Har bosqichda reagentning vazifasini aniqlang.", "Yodlaktonlanish halqa yopilishiga olib keladi.", None, 'organik sintez, stereokimyo', taklif=False)
P('7b', m('D va E', 6, "D va E — faqat C~3~ dagi stereokimyosi bilan farq qiladigan diastereomerlar (yodlaktonlanish mahsulotlari)."),
 "Ular bir xil bog'lanish tartibiga ega.", "Farq faqat bitta stereomarkazda.", ("D va E qanday izomerlar?", ["Diastereomerlar", "Enantiomerlar", "Konstitutsion izomerlar"]), 'stereokimyo', taklif=False)
P('7c', m('H va X', 6, "X — radikal qaytarilish reagenti (TTMSS/AIBN sistemasi bilan ishlatiladigan), H — C~10~H~16~O~2~ tarkibli qaytarilgan mahsulot; tuzilishlar rasmiy yechimda."),
 "TTMSS va AIBN radikal reaksiyani boshlaydi.", "Molekulyar formula C~10~H~16~O~2~ qaysi guruhlar qolganini ko'rsatadi.", None, 'organik sintez', taklif=False)
P('7d', m('I va J', 6, "I — ketonning tioketal bilan himoyalangan mahsuloti; J da tioketal guruh qo'shni metil guruhga nisbatan halqaning qarama-qarshi tomonida joylashgan."),
 "HSCH~2~CH~2~SH va BF~3~ ketonni himoyalaydi.", "Stereokimyoni metil guruhga nisbatan ko'rsating.", ("1,2-etanditiol keton bilan nima hosil qiladi?", ["Tioketal", "Asetal", "Enol efir"]), 'organik sintez, stereokimyo', taklif=False)
P('7e', m('K va L', 6, "K — gidroliz va metillash mahsuloti (metil efir), L — PCC bilan oksidlangan keton; tuzilishlar rasmiy yechimda."),
 "CH~2~N~2~ karbon kislotani metil efirga aylantiradi.", "PCC spirtni ketonga oksidlaydi.", ("CH₂N₂ nima qiladi?", ["Kislotani metil efirga aylantiradi", "Oksidlaydi", "Qaytaradi"]), 'organik sintez', taklif=False)
P('7f', m('M va N', 12, "M — Wittig reaksiyasi mahsuloti, metil vinil efir (Ph~3~P(Cl)CH~2~OCH~3~ / KHMDS bilan); N — tioketal guruh HgCl~2~/CaCO~3~ bilan himoyadan chiqarilgan oraliq mahsulot."),
 "Wittig reaktivi ketonni alkenga aylantiradi.", "HgCl~2~ tioketalni ketonga qaytaradi.", ("Ph₃P(Cl)CH₂OCH₃ qanday reaksiya beradi?", ["Wittig (alken hosil qiladi)", "Grignard", "Aldol"]), 'organik sintez', taklif=False)
P('8a', m('Y1 va Y2', 8, "Y1 va Y2 — anetolga nitroz birikishidan hosil bo'ladigan mahsulotlar; A da faqat bitta etilen vodorodi qolgani ularning tuzilishini belgilaydi (rasmiy yechim rasmida)."),
 "Anetol — 4-metoksipropenilbenzol.", "Faqat bitta etilen protoni qolishi qo'sh bog'ning bir tomonida o'rin olishini bildiradi.", None, 'organik sintez', taklif=False)
P('8b', m('Farqlar', 4, "^1^H YaMR spektrida aromatik bo'lmagan C=C qo'sh bog' signallari yo'q va anetolga xos ikkita *trans* etilen protoni ko'rinmaydi — demak qo'sh bog' reaksiyaga kirishgan va E anetolning N~2~O~3~ bilan birikish mahsulotidir (ya'ni **ii**, **iv** va **v** tasdiqlari).\n\n*[Izoh: rasmiy javob katakchasi manbada belgilanmagan; tanlov YaMR ma'lumotidan kelib chiqib asoslangan.]*"),
 "Spektrda qaysi signallar yo'qligiga e'tibor bering.", "Qo'sh bog' saqlansa, etilen protonlari ko'rinardi.", ("Anetoldagi etilen protonlari spektrda yo'q bo'lsa, nima sodir bo'lgan?", ["Qo'sh bog' reaksiyaga kirgan", "Aromatik halqa buzilgan", "Metoksi guruh ketgan"]), 'YaMR, organik sintez', taklif=False)
P('8c', m('E, F, G', 6, "E, F va G — uch a'zoli halqasiz tuzilmalar; metil protonlarining siljishlari (CH~3~–C: 2.3 → 2.6 ppm) F va G da metil guruh elektron-akseptor muhitga tushganini ko'rsatadi. Tuzilishlar rasmiy yechimda."),
 "Kimyoviy siljishning o'zgarishi atrof-muhit o'zgarganini bildiradi.", "150 °C da qayta guruhlanish boradi.", None, 'YaMR, organik sintez', taklif=False)
P('8d', m('H, I, J, K', 9, "H — qaytarilgan amin; I — C~7~H~9~N~2~O tarkibli gidrazin hosilasi; J — tiazolidin-4-on halqasi (2-metoksi-5-R-fenil); K — 4-R-7-metoksi-2-fenil-1H-indol (Fisher indol sintezi)."),
 "NaNO~2~/HCl va SnCl~2~ ketma-ketligi aril gidrazinni beradi.", "Aril gidrazin keton bilan Fisher indol sintezini beradi.", ("ArNHNH₂ + MeCOPh + ZnCl₂ nima beradi?", ["Indol (Fisher sintezi)", "Pirrol", "Oksazol"]), 'organik sintez', taklif=False)
P('9a', m('A, B, C', 8, "A — 4-R-benzoy kislota hosilasi; B — benzogidrazid (R–C~6~H~4~–CONHNH~2~); C — 5-[4-(3,3-dimetiltioureido)fenil]-1,3,4-oksadiazol-2-tiol (C~11~H~12~N~4~OS~2~).\n\n*[Izoh: manba rasmida B uchun «CO~2~NHNH~2~» bosmaxato — to'g'risi CONHNH~2~.]*"),
 "Gidrazin efir bilan gidrazid beradi.", "Gidrazid CS~2~ bilan oksadiazol-tiol halqasini yopadi.", ("Efir + N₂H₄ nima beradi?", ["Gidrazid", "Amid", "Nitril"]), 'organik sintez, geterotsikllar', taklif=False)
P('9b', m('Tuzilish', 4, "Oksadiazol-2-tiol halqasining tiol–tion tautomeriyasi va uning hosilalari; tuzilish rasmiy yechimda."),
 "Tiol va tion shakllari muvozanatda bo'ladi.", "Halqada N–C(=S) fragmenti barqarorroq.", None, 'geterotsikllar', taklif=False)
P('9c', m('Tuzilish', 6, "Tiomochevina hosilalarining halqalanish mahsuloti; tuzilish rasmiy yechimda."),
 "Tiomochevina geterotsikl hosil qilishda oltingugurt yoki azot orqali yopiladi.", "Qaysi atom nukleofil ekanini aniqlang.", None, 'geterotsikllar', taklif=False)
P('9d', m("D' ning tuzilishi", 4, "D' = R–C~6~H~4~–NH–C(=S)–NH–NH–C(=S)–NH–C~6~H~4~–R — 1,2-bis(tiokarbamoil)gidrazin (R~2~C~14~H~12~N~4~S~2~)."),
 "Gidrazinning ikkala azoti ham izotiosianat bilan reaksiyaga kirishi mumkin.", "Simmetrik mahsulot hosil bo'ladi.", ("Gidrazin + 2 ArNCS nima beradi?", ["Bis(tiokarbamoil)gidrazin", "Tiazol", "Triazin"]), 'organik sintez, geterotsikllar', taklif=False)
P('9e', m('G ning tuzilishi', 2, "G = R–C~6~H~4~–NH–C(=S)–NH–CH~2~CH~2~–OH — N-(4-R-fenil)-N'-(2-gidroksietil)tiomochevina."),
 "Etanolamin izotiosianat bilan qo'shilish reaksiyasiga kirishadi.", "Amin guruhi hujum qiladi, gidroksil guruh saqlanib qoladi.", None, 'organik sintez', taklif=False)
P('9f', m("Besh a'zoli mahsulotlar", 9, "G ni p-toluolsulfokislota ishtirokida qizdirish bir nechta besh a'zoli geterotsikllarni beradi: tiazolidin-2-imin, 2-aminotiazolin va oksazolidin-2-tion tipidagi halqalar. Rasmiy yechimda H1–H7 sifatida belgilangan:\n\ni) turli molekulyar formulali ikkita tuzilish (masalan H1 va H3);\n\nii) konstitutsion izomerlar (H1 va H5);\n\niii) stereoizomerlar (H5 va H7)."),
 "Gidroksil ham, tiokarbonil oltingugurti ham halqa yopishi mumkin.", "Suv ajralishi bilan boradigan halqalanishni ko'rib chiqing.", None, 'geterotsikllar, stereokimyo', taklif=False)

# ---- Tekshiruv tuzatmalari (rasmiy inglizcha yechim PDF bo'yicha) ----
TUZ('1.5.1', yechim=None)
TUZ('1.5.2', [m('Sathlar chizmasi va aynish darajalari', 4, "E~111~ (1 ta holat), E~112~ (3 ta), E~122~ (3 ta), E~222~ (1 ta) — pastdan yuqoriga:\n\n‹y1›")],
    i1="n~x~, n~y~, n~z~ ning har biri 1 yoki 2 bo'lgan barcha kombinatsiyalarni sanang.", i2="Jami 2³ ta holat bo'ladi; ularni energiyasi bo'yicha guruhlang.", yechim=None)
TUZ('2.1a', [s('x (dissotsilangan N~2~O~4~)', 4, 0.174, 'mol', 1), s('ΔG°(298 K)', 4, 4.72, 'kJ mol^−1^', 2),
             s("ΔG°(348 K) — rasmiy sxemada shu punktga kiradi", 4, -4.07, 'kJ mol^−1^', 2)], yechim=None)
TUZ('2.3', [s('K(440 K)', 3, 255.2, '', 2), s('x (440 K da)', 3, 0.92, 'mol', 1), s('$w(\\mathrm{N_2O_4})/w(\\mathrm{havo})$', 4, 1.92, '', 1)])

TUZ('3.2a', [s('$U_{lat}$(Ag^I^Ag^III^O~2~)', 3, 9409.9, 'kJ mol^−1^', 0.3), s('$U_{lat}$(Cu^II^O)', 3, 4157.5, 'kJ mol^−1^', 0.3)],
    i1="Born–Haber sikli: gaz fazasidagi ionlar hosil bo'lish entalpiyasidan birikmaning hosil bo'lish entalpiyasini ayiring.",
    i2=r"Avval $\Delta H_{lat}$ ni toping, keyin $U_{lat} = \Delta H_{lat} - nRT$.")
TUZ('3.2b', i1="Cu^II^O va Ag^II^O bir xil panjara turiga ega, demak C bir xil.", i2="Ikki oksid uchun $U_{lat} = C\\,V_m^{-1/3}$ nisbatini yozing.")
TUZ('3.4b', [s('Juftlashmagan elektronlar soni', 1, 1, ''), m('Z ning molekulyar formulasi', 2, "**[Ag^II^(Py)~4~](S~2~O~8~)**")])
TUZ('3.4c', [m('Z ning hosil bo\'lishi', 2, "2Ag^+^ + 8Py + 3S~2~O~8~^2−^ → 2[Ag(Py)~4~](S~2~O~8~)↓ + 2SO~4~^2−^"),
             m('Z ning NH~3~ bilan buzilishi', 2, "[Ag(Py)~4~](S~2~O~8~) + 6NH~3~ → [Ag(NH~3~)~2~]^+^ + ½N~2~ + 2SO~4~^2−^ + 3NH~4~^+^ + 4Py"),
             m("D hosil bo'lishi", 1, "[Ag(NH~3~)~2~]^+^ + 2H^+^ + Cl^−^ → AgCl↓ + 2NH~4~^+^"),
             m("E hosil bo'lishi", 1, "Ba^2+^ + SO~4~^2−^ → BaSO~4~↓")])

TUZ('4.1a', [m('Tenglamalar (barcha uch usul)', 4, "PtCl~4~ + 2C~2~H~5~OH → H[PtCl~3~C~2~H~4~] + CH~3~CHO + HCl + H~2~O\n\nH[PtCl~3~C~2~H~4~] + KCl → K[PtCl~3~C~2~H~4~] + HCl\n\nK~2~[PtCl~6~] + 2C~2~H~5~OH → K[PtCl~3~C~2~H~4~] + CH~3~CHO + KCl + 2HCl + H~2~O\n\nK~2~[PtCl~4~] + C~2~H~4~ → K[PtCl~3~C~2~H~4~] + KCl")])
TUZ('4.1b', [s('Massa soni', 1, 328, '')], i1="Har bir element uchun eng ko'p tarqalgan izotopni tanlang.", i2="Anion tarkibi: 1 ta Pt, 3 ta Cl, 2 ta C, 4 ta H.",
    kalit=('Pt uchun qaysi izotop olinadi?', ['¹⁹⁵Pt', '¹⁹⁸Pt', '¹⁹²Pt']))
TUZ('4.2a', [s(f'{z}: {a} muhitlari soni', 1, v, '') for z, h, c in (('Z1', 2, 2), ('Z2', 2, 2), ('Z3', 2, 2), ('Z4', 1, 1), ('Z5', 2, 1)) for a, v in (('H', h), ('C', c))])
TUZ('4.3a', [m('A ning tuzilishi', 2, "Ikki xlorid ko'prikli trans-dimer:\n\n‹y201›")])
TUZ('4.3b', [m('B–G', 6, "‹y5›")])
_kuch = ['i) gaz hosil bo\'lishi', 'ii) suyuqlik hosil bo\'lishi', 'iii) trans-ta\'sir', 'iv) xelat effekti']
TUZ('4.3c', [t('D uchun', 2, _kuch, [_kuch[0]], kop=True), t('F uchun', 2, _kuch, _kuch[2:])],
    i1="Har bir reaksiyada mahsulot hosil bo'lishini nima qulaylashtirishini o'ylang.", i2="Kiruvchi va chiquvchi zarrachalarning tabiatiga hamda ligandning dentantligiga qarang.")

TUZ('5.1', [s('[HA]', 3, 0.053, 'M', 3), s('[HB]', 3, 0.167, 'M', 3)])
TUZ('5.2', [s('pH', 4, 9.90, '', 1)])
TUZ('5.3', [s('HA dissotsilanish foizi', 2, 63.5, '%', 1), s('HB dissotsilanish foizi', 2, 57.3, '%', 1)],
    yechim=None)
TUZ('5.4', [s("M(OH)~2~ ning eruvchanligi", 6, 5.10e-2, 'M', 3)])

TUZ('6a', [s("[ArCl] bo'yicha tartib", 2, 1, ''), s("[NiLL'] bo'yicha tartib", 2, 1, ''), s("[L'] bo'yicha tartib", 2, -1, '')])
TUZ('6b', [m('Tezlik tenglamasi', 8, r"$$\text{tezlik} = \dfrac{k_1k_2[\mathrm{NiLL'}][\mathrm{ArCl}]}{k_{-1}[\mathrm{L'}]+k_2[\mathrm{ArCl}]}$$")],
    i1="NiL oraliq zarracha — unga statsionar holat shartini qo'llang.", i2="d[NiL]/dt = 0 dan [NiL] ni toping va 2-bosqich tezligiga qo'ying.",
    kalit=('Qaysi zarrachaga statsionarlik sharti qo\'llanadi?', ['NiL', 'ArCl', "L'"]), rub=[(4, "[NiL] ifodasi"), (4, "Yakuniy tezlik tenglamasi")])
TUZ('6c', [s("[NaO^t^Bu] bo'yicha tartib", 2, 0, ''), s("[RNH~2~] bo'yicha tartib", 2, 0, '')],
    i1="Konsentratsiya o'zgarganda tezlik qanday o'zgarishiga qarang.", i2="Har bir jadvalda eng kichik va eng katta konsentratsiyadagi tezliklarni solishtiring.",
    kalit=("Konsentratsiya ortsa-yu tezlik o'zgarmasa, tartib qanday?", ['0', '1', '−1']))
_o = K['6d']['maydonlar'][0]['kutilgan_md']
TUZ('6d', [m('Tezlik qonuni', 12, _o)], rub=[(1, "NiL uchun statsionarlik tenglamasi"), (1, "[NiL(Ar)Cl] ifodasi"), (1, "[NiL(Ar)NHR] ifodasi"), (2, "Katalizator bo'yicha moddiy balans"), (3, "[NiLL']~0~ ni [NiL] orqali ifodalash"), (4, "Yakuniy tezlik qonuni")])

TUZ('7a', [m('A, B, C', 12, "‹y202›")], rub=[(4, 'A (stereokimyo noto\'g\'ri bo\'lsa 2)'), (4, 'B'), (4, 'C')])
TUZ('7b', [m('D va E', 8, "C~3~ bo'yicha epimerlar:\n\n‹y203›")], rub=[(4, 'D'), (4, 'E')])
TUZ('7c', [m('X va H', 8, "X — metilvinilketon; H — D ning qaytarilgan (yodsiz) mahsuloti:\n\n‹y204›")], rub=[(2, 'X'), (6, 'H')],
    i1="F tuzilishida D dan kelmagan uglerod bo'lagini ajrating.", i2="H — D dagi C–I bog'i C–H ga almashgan mahsulot.")
TUZ('7d', [m('I va J', 12, "‹y205›")], rub=[(6, 'I'), (6, 'J')])
TUZ('7e', [m('K va L', 12, "‹y206›")], rub=[(6, 'K'), (6, 'L')])
TUZ('7f', [m('M va N', 12, "‹y207›")], rub=[(6, 'M'), (6, 'N')])

TUZ('8a', [m('Y1, Y2, Y3', 4, "‹y209›\n\nY~3~ = CH~3~OH"),
           m('A, B, C, D', 11, "A: {{smi:OC(=O)C1=CC(O)C(O)C(O)C1|A — C7H10O5}}\n\nB (ikki shakli ham qabul qilinadi):\n\n‹y210›\n\nC (chapda) va D (o\'ngda):\n\n‹y18›")],
    i1="Yakuniy bo'laklardan orqaga qarab boring: HIO~4~ qaysi bog'ni uzgan?", i2="D dagi asetalni gidrolizlash CH~3~OH ni bo'shatadi; A da karboksil guruhi va bitta halqa ichidagi C=C bor.", kalit=None)
_v = ["i) E tarkibida cis-C=C etilen bog'i bor, anetolda esa trans", "ii) E tarkibida aromatik bo'lmagan C=C bog' bo'lishi mumkin emas", "iii) E — anetol va N~2~O~2~ ning birikish mahsuloti", "iv) E — anetol va N~2~O~3~ ning birikish mahsuloti", "v) E da anetoldagidek ikkita trans etilen protoni yo'q"]
TUZ('8b', [t("¹H YaMR ma'lumotlaridan kelib chiqadigan bitta tasdiq", 2, _v, [_v[4]])],
    i1="Faqat ¹H YaMR dan bevosita ko'rinadigan narsani tanlang.", i2="Signallarning integrallarini anetol protonlari bilan solishtiring.")
TUZ('8c', [m('E, F, G', 12, "E va F — furazan N-oksidining ikki izomeri, G — furazan:\n\n‹y211›")], rub=[(4, 'E'), (4, 'F'), (4, 'G')])
TUZ('8d', [m('H, I, J, K', 10, "‹y212›")], rub=[(2, 'H'), (2, 'I'), (3, 'J'), (3, 'K')])

TUZ('9a', [m('A, B, C', 8, "‹y214›\n\n*[Izoh: rasmdagi B uchun «CO~2~NHNH~2~» yozuvi bosmaxato — to'g'risi CONHNH~2~.]*")], rub=[(2, 'A'), (2, 'B'), (4, 'C')])
TUZ('9b', [m("B'' tuzilishi va mexanizm", 4, "‹y26›")], i1="B' dagi amid guruhi enol shakliga o'tishi mumkin.", i2="Kislorod izotiosianat uglerodiga hujum qiladi.")
TUZ('9c', [m('E va F', 6, "‹y215›")], rub=[(2, 'E'), (4, 'F')])
TUZ('9d', [m("D' ning tuzilishi", 4, "‹y28›")])
TUZ('9e', [m('G ning tuzilishi', 2, "‹y216›")])
TUZ('9f', [m('i) Turli molekulyar formulali 2 tuzilish', 3, "Masalan H~1~ va H~3~ (quyidagi rasmda):\n\n‹y29›"),
           m('ii) Konstitutsion izomerlar (2 ta)', 3, "Masalan H~1~ va H~5~"),
           m('iii) Stereoizomerlar (2 ta)', 3, "Masalan H~5~ va H~7~")])
TUZ('1.1', rub=[(3, "λ = 260.0 nm")])
TUZ('1.2', rub=[(5, "Ifodani keltirib chiqarish"), (2, "B ning son qiymati")])
TUZ('1.3', rub=[(4, "k ni topish"), (2, "Polien tuzilishi")])
TUZ('1.4', [s('ΔE', 4, 199, 'kJ mol^−1^', 2)], rub=[(4, "ΔE ni hisoblash")])
