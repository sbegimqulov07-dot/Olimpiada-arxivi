MANBA = "Yechimlar — rasmiy baholash sxemasining (51-IChO, Fransiya) o'zbekcha tarjimasi."
P('1.1', m('Diagrammalar', 4, "Ikkala model uchun ham $E_n = \\dfrac{n^2h^2}{8m_eL^2}$; 1-modelda L = d, 2-modelda L = 3d. Sathlar n^2^ ga proporsional, lekin 2-modelda ular 9 marta zichroq joylashadi."),
 "Energiya qutining uzunligi kvadratiga teskari proporsional.", "L uch marta katta bo'lsa, energiya 9 marta kichik bo'ladi.", ("Quti uzaysa sathlar qanday o'zgaradi?", ["Pastga tushib zichlashadi", "Yuqoriga ko'tariladi", "O'zgarmaydi"]), 'kvant kimyosi', taklif=False)
P('1.2', m('$E^{(1)}$', 4, "Har bir o'rada ikkitadan elektron eng quyi sathda: $E^{(1)} = 2\\times 2E_1 = \\dfrac{h^2}{2m_ed^2}$"),
 "Har bir o'rada ikkita π-elektron bor.", "$E_1 = \\dfrac{h^2}{8m_ed^2}$ ni ikki o'ra uchun ikkitadan elektron bilan qo'shing.", ("Butadienda nechta π-elektron bor?", ["4", "2", "6"]), 'kvant kimyosi', taklif=False,
 rub=[(1, "Har sathda ikkitadan elektron"), (1, "Jami to'rtta elektron"), (1, "Sathlar tartibi"), (1, "Natija")])
P('1.3', m('$E^{(2)}$', 4, "$E^{(2)} = 2E_1 + 2E_2 = \\dfrac{5h^2}{36m_ed^2}$ (L = 3d)"),
 "Bitta uzun o'rada to'rtta elektron ikki sathni to'ldiradi.", "$E_n = \\dfrac{n^2h^2}{8m_e(3d)^2}$.", ("4 ta elektron nechta sathni to'ldiradi?", ["2", "4", "1"]), 'kvant kimyosi', taklif=False,
 rub=[(1, "Elektronlar joylashuvi"), (1, "Jami to'rtta elektron"), (1, "Sathlar tartibi"), (1, "Natija")])
P('1.4', m('$\\Delta E_c$', 2, "$\\Delta E_c = E^{(2)} - E^{(1)} = -\\dfrac{13}{36}\\cdot\\dfrac{h^2}{m_ed^2}$ (manfiy — delokalizatsiya barqarorlashtiradi)"),
 "Konyugatsiya energiyasi ikki modelning farqi.", "Manfiy ishora delokalizatsiyaning foydasini ko'rsatadi.", None, 'kvant kimyosi', rub=[(1, "Ifoda"), (1, "Hisob")], taklif=False)
P('1.5', m('Rezonans strukturalar', 3, "Butadien uchun uchta qo'shimcha rezonans strukturasi: ^−^CH~2~–CH=CH–CH~2~^+^, ^+^CH~2~–CH=CH–CH~2~^−^ va CH~2~=CH^+^–CH^−^–CH~3~ tipidagi zaryadlar ajralgan shakllar (har birida zaryadlar va elektronlar soni to'g'ri bo'lishi kerak)."),
 "π-elektronlarni siljitib, zaryadlar ajralgan shakllarni yozing.", "Umumiy zaryad nolga teng, atomlar soni o'zgarmaydi.", None, 'kvant kimyosi, mexanizm', taklif=False)
P('1.6', t('Tartib', 2, 'E~C~ < E~A~ < E~B~ < E~D~|E~A~ < E~B~ < E~C~ < E~D~|E~D~ < E~B~ < E~A~ < E~C~', 'E~C~ < E~A~ < E~B~ < E~D~'),
 "Tugunlar soni ortgan sari energiya ortadi.", "Tugunsiz orbital eng past energiyaga ega.", ("Energiyani nima belgilaydi?", ["Tugunlar soni", "Orbital o'lchami", "Elektronlar soni"]), 'kvant kimyosi')
P('1.7', t("To'lgan orbitallar", 2, 'A|B|C|D', 'A|C'), "To'rtta elektron ikkita eng past orbitalni to'ldiradi.", "1.6 dagi tartibga qarang.", None, 'kvant kimyosi')
P('1.8', m("$\\psi_n$ qiymatlari", 3, "$\\psi_n(x) = \\sqrt{\\dfrac{2}{L}}\\sin\\dfrac{n\\pi x}{L}$:\n\nn = 1: ψ(0) = 0, ψ(L/4) = $\\sqrt{2/L}\\cdot\\dfrac{\\sqrt2}{2}$ = $\\sqrt{1/L}$, ψ(L/2) = $\\sqrt{2/L}$.\n\nn = 2: ψ(0) = 0, ψ(L/4) = $\\sqrt{2/L}$, ψ(L/2) = 0."),
 "To'lqin funksiyasi sinus ko'rinishida.", "Chegaralarda nolga teng.", ("ψ₂(L/2) nimaga teng?", ["0 (tugun)", "Maksimum", "√(2/L)"]), 'kvant kimyosi', taklif=False)
P('1.9', m('Elektron zichligi', 2.5, "$\\rho(0) = 0$; $\\rho(L/4) = \\dfrac{6}{L}$; $\\rho(L/2) = \\dfrac{4}{L}$"),
 "$\\rho = 2\\psi_1^2 + 2\\psi_2^2$ (har sathda ikkita elektron).", "1.8 dagi qiymatlarni kvadratga ko'tarib qo'shing.", None, 'kvant kimyosi', taklif=False)
P('1.10', m('Grafik', 3, "Zichlik L/2 ga nisbatan simmetrik; chekkalarda nol, L/4 va 3L/4 atrofida maksimumlar, markazda esa biroz pastroq qiymat (4/L)."),
 "1.9 dagi uch nuqtani belgilab, ularni silliq chiziq bilan birlashtiring.", "Molekula simmetrik, demak grafik ham simmetrik.", None, 'kvant kimyosi', taklif=False)
P('1.11', t('Tartib', 3, 'B5 < B1 = B3 < B2 < B4|B1 = B3 < B5 < B2 < B4|B4 < B2 < B1 = B3 < B5', 'B5 < B1 = B3 < B2 < B4'),
 "Bog' tartibi qancha katta bo'lsa, bog' shuncha qisqa.", "Butadienning markaziy bog'i qisman qo'sh bog' xarakteriga ega, shuning uchun etandagidan qisqa.", ("Etendagi C=C etandagi C–C ga nisbatan qanday?", ["Qisqaroq", "Uzunroq", "Bir xil"]), 'kvant kimyosi, stereokimyo')
P('2.1', m('Tenglama', 1, "H~2~O(l) → H~2~(g) + ½O~2~(g)"), "Suv uchun koeffitsient 1 deb berilgan.", "Kislorod uchun ½ koeffitsienti qoladi.", None, 'stexiometriya')
P('2.2', m('Asoslash', 4, "Δ~r~H° = +285.8 kJ/mol; Δ~r~S° = +163.3 J K^−1^ mol^−1^; 298 K da Δ~r~G° = +237.1 kJ/mol > 0 (K° = 2.75·10^−42^) — reaksiya termodinamik jihatdan qulay emas."),
 "ΔG° = ΔH° − TΔS°.", "Musbat ΔG° reaksiyaning o'z-o'zidan bormasligini bildiradi.", ("ΔG° > 0 nimani bildiradi?", ["Reaksiya qulay emas", "Reaksiya tez boradi", "Muvozanat o'ngda"]), 'termodinamika', taklif=False,
 rub=[(1, "Δ~r~H°"), (1, "Δ~r~S°"), (1, "Δ~r~G°"), (1, "Xulosa")])
P('2.3', m('Yarim reaksiyalar', 2, "1-elektrod (katod): 2H^+^ + 2e^−^ → H~2~\n\n2-elektrod (anod): H~2~O → 2H^+^ + ½O~2~ + 2e^−^"),
 "Katodda qaytarilish, anodda oksidlanish.", "Tenglashtirilmagan tenglamaga ball berilmaydi.", None, 'elektrokimyo', rub=[(1, 'Katod'), (1, 'Anod')])
P('2.4', [t('Shart', 1, "E~applied~ = E~th~|E~applied~ > E~th~|E~applied~ < E~th~", "E~applied~ > E~th~"), s('$E_{th}$', 2, 1.229, 'V', 1)],
 "$E_{th} = \\dfrac{\\Delta_rG^\\circ}{2F}$.", "Elektroliz uchun qo'yilgan kuchlanish nazariy qiymatdan katta bo'lishi kerak.", ("n nimaga teng?", ["2", "1", "4"]), 'elektrokimyo')
P('2.5', s('$\\eta_{elec}$', 3, 70, '%', 15), "$\\eta = \\dfrac{E_{th}}{E_{min}}$.", "Eng samarali anod — eng kichik ortiqcha kuchlanishli.", ("FIK qanday hisoblanadi?", ["E(th)/E(min)", "E(min)/E(th)", "E(th)·E(min)"]), 'elektrokimyo', taklif=False)
P('2.6', m('Ulushlar', 6, "$\\lambda = \\dfrac{1240}{E(\\mathrm{eV})}$ nm: TiO~2~ (3.0 eV) → 413 nm; CdS (2.4 eV) → 517 nm; Si (1.1 eV) → 1127 nm. Quyosh spektridan shu to'lqin uzunligidan qisqaroq fotonlar ulushi baholanadi — Si eng katta ulushni, TiO~2~ eng kichigini faollashtiradi."),
 "Fotonning energiyasi taqiqlangan zonadan katta bo'lishi kerak.", "$E = \\dfrac{hc}{\\lambda}$ ni eV va nm da yozing: λ(nm) = 1240/E(eV).", ("Taqiqlangan zona kichik bo'lsa, qancha foton ishlaydi?", ["Ko'proq", "Kamroq", "Bir xil"]), 'fotokimyo, qattiq jism', taklif=False)
P('2.7', m("Yarimo'tkazgichlar", 4, "Suvni parchalash uchun yarimo'tkazgichning o'tkazuvchanlik zonasi H^+^/H~2~ potensialidan yuqorida, valent zonasi esa O~2~/H~2~O potensialidan pastda bo'lishi kerak. 2-rasmdagi ma'lumotlarga ko'ra bu shartlarga TiO~2~, ZnO, ZrO~2~ va CdS javob beradi (har bir to'g'ri javob 1 ball, xato uchun −1)."),
 "Zona chetlarining holati suvning oksidlanish-qaytarilish potensiallari bilan solishtiriladi.", "Ikkala shart bir vaqtda bajarilishi kerak.", ("Katod vazifasi uchun qaysi zona muhim?", ["O'tkazuvchanlik zonasi", "Valent zonasi", "Taqiqlangan zona kengligi"]), 'fotokimyo, elektrokimyo', taklif=False)
P('2.8', t('Yarimo\'tkazgich', 1, 'ZrO~2~|ZnO|TiO~2~|CdS|Si', 'CdS'),
 "Ikkala vazifani ham bajarishi uchun zona chetlari mos bo'lishi va ko'rinadigan nurni yutishi kerak.", "CdS ning taqiqlangan zonasi 2.4 eV — ko'rinadigan nurni yutadi va zona chetlari suvni parchalashga mos.", None, 'fotokimyo')
P('2.9', s('$\\eta_{direct}$', 8, 6.2, '%', 10), "Yorug'likdan olingan energiya: $E = P\\cdot S\\cdot \\Delta t$.", "H~2~ dagi energiya = n(H~2~)·Δ~r~G°; n ni ideal gaz qonunidan toping.", ("H₂ dagi energiya qanday hisoblanadi?", ["n(H₂)·Δ(r)G°", "n(H₂)·RT", "V·p"]), 'fotokimyo, termodinamika',
 rub=[(2, "Yorug'lik energiyasi"), (2, "n(H~2~)"), (2, "H~2~ energiyasi"), (2, "FIK")], taklif=False)
P('2.10', [s('$\\eta_{indirect}$', 1, 13, '%', 10), t("Qaysi usul samaraliroq", 1, "η~direct~ > η~indirect~|η~direct~ ≈ η~indirect~|η~direct~ < η~indirect~", "η~direct~ < η~indirect~")],
 "Bilvosita usulda ikki bosqich samaradorliklari ko'paytiriladi.", "η = 0.65 × 0.20.", None, 'fotokimyo, elektrokimyo')
P('3.1', m('Tenglamalar', 2, "AgNO~3~ va NaCl eritmalari aralashtirilganda: Ag^+^ + Cl^−^ → AgCl(q) — oq cho'kma."),
 "Kumush galogenidlari suvda erimaydi.", "Qisqa ionli tenglama yoziladi.", None, 'analitik kimyo', taklif=False)
P('3.2', m('Izoh', 2, "AgCl yorug'lik ta'sirida qorayadi: 2AgCl → 2Ag + Cl~2~ (fotokimyoviy parchalanish)."),
 "Kumush galogenidlari fotosezgir.", "Metall kumush zarrachalari cho'kmani qoraytiradi.", ("AgCl nega qorayadi?", ["Fotokimyoviy parchalanib Ag beradi", "Oksidlanadi", "Suvni yutadi"]), 'fotokimyo, elementlar kimyosi', taklif=False)
P('3.3', m('Eruvchanlik', 2, "AgCl ning eruvchanligi $s = \\sqrt{K_{s1}}$ ifodasi bilan hisoblanadi."),
 "$K_{s} = [\\mathrm{Ag^+}][\\mathrm{Cl^-}] = s^2$.", "Toza suvda ikkala ion teng konsentratsiyada.", None, 'muvozanat', taklif=False)
P('3.4', m('Ta\'sir', 2, "Ortiqcha xlorid ioni umumiy ion effekti tufayli AgCl ning eruvchanligini kamaytiradi; juda katta ortiqchalikda esa [AgCl~2~]^−^ kompleksi hosil bo'lib eruvchanlik yana ortishi mumkin."),
 "Le Shatelye prinsipi.", "Umumiy ion muvozanatni cho'kma tomonga suradi.", ("Ortiqcha Cl⁻ eruvchanlikka qanday ta'sir qiladi?", ["Kamaytiradi (umumiy ion effekti)", "Oshiradi", "Ta'sir qilmaydi"]), 'muvozanat', taklif=False)
P('3.5', s('n', 4, 2, ''), "Oxirgi zarracha erigan paytda [Ag(NH~3~)~n~^+^] = [Cl^−^] = 0.1 mol/L.", "$K^\\circ = \\dfrac{[\\mathrm{Ag(NH_3)_n^+}][\\mathrm{Cl^-}]}{[\\mathrm{NH_3}]^n}$ ni logarifmlab n ni toping.", ("Kumushning ammiakli kompleksida nechta ligand bor?", ["2", "4", "6"]), 'muvozanat, koordinatsion kimyo')
P('3.6', m('Mor usuli', 2, "Mor usulida xlorid ionlari kumush nitrat bilan titrlanadi, indikator — xromat ioni; ekvivalentlik nuqtasidan keyin g'ishtsimon qizil Ag~2~CrO~4~ cho'kmasi hosil bo'ladi."),
 "Indikator ikkinchi, kamroq eriydigan cho'kmani beradi.", "Ag~2~CrO~4~ ning rangi qizil.", ("Mor usulida indikator nima?", ["Xromat ioni", "Fenolftalein", "Krahmal"]), 'analitik kimyo', taklif=False)
P('3.7', m('Sharoit', 2, "Titrlash neytral yoki biroz ishqoriy muhitda (pH ≈ 6.5–10) olib boriladi: kislotali muhitda xromat dixromatga aylanadi, kuchli ishqoriyda esa Ag~2~O cho'kadi."),
 "Xromat–dixromat muvozanati pH ga bog'liq.", "Juda yuqori pH da kumush gidroksid/oksid cho'kadi.", ("Nega kislotali muhit yaramaydi?", ["CrO₄²⁻ dixromatga aylanadi", "AgCl eriydi", "Indikator rangsiz"]), 'analitik kimyo', taklif=False)
P('3.8', m('Egri chiziq', 2, "Titrlash egri chizig'ida ekvivalentlik nuqtasida pAg keskin o'zgaradi; qo'shilgan kumush hajmiga qarab [Cl^−^] kamayadi."),
 "Ekvivalentlik nuqtasida n(Ag^+^) = n(Cl^−^).", "Keskin sakrash cho'kmaning to'liq hosil bo'lishini ko'rsatadi.", None, 'analitik kimyo', taklif=False)
P('3.9', m('Qattiq moddalar', 2, "Birinchi cho'kma — oq AgCl; ekvivalentlik nuqtasidan keyin g'ishtsimon qizil Ag~2~CrO~4~ hosil bo'ladi."),
 "Qaysi birikmaning eruvchanligi kichikroq?", "AgCl avval cho'kadi, keyin xromat.", None, 'analitik kimyo')
P('3.10', s('$C_{Cl}$', 3, 0.011, 'mol L^-1', 5), "Ekvivalentlik nuqtasida n(Ag^+^) = n(Cl^−^).", "$C_{Cl}\\times20 = 0.05\\times V_{Ag}$, V~Ag~ = 4.3 mL.", None, 'analitik kimyo',
 rub=[(1, "Ekvivalentlik sharti"), (1, "Tenglama"), (1, "Natija")], taklif=False)
P('3.11', m('$V_{Ag(min)}$', 3, "AgCl cho'ka boshlagan paytda $K_{s1} = [\\mathrm{Ag^+}][\\mathrm{Cl^-}]$; $[\\mathrm{Cl^-}] \\approx C_{Cl}$ va $[\\mathrm{Ag^+}] = \\dfrac{0.05V_{Ag(min)}}{20.5+V_{Ag(min)}}$ — bu tenglamadan juda kichik V~Ag(min)~ chiqadi (mikrolitr tartibida)."),
 "Cho'kish shartidan [Ag^+^] ni toping.", "Keyin qo'shilgan kumush hajmini hisoblang.", ("Cho'kish qachon boshlanadi?", ["Q = K(s) bo'lganda", "Q < K(s)", "Har doim"]), 'muvozanat, analitik kimyo', taklif=False)
P('3.12', m("$[\\mathrm{Cl^-}]_{res}$", 4, "Ag~2~CrO~4~ cho'ka boshlagan paytda $[\\mathrm{Ag^+}] = \\sqrt{\\dfrac{K_{s2}}{[\\mathrm{CrO_4^{2-}}]}}$, undan $[\\mathrm{Cl^-}]_{res} = \\dfrac{K_{s1}}{[\\mathrm{Ag^+}]}$ topiladi. Qoldiq konsentratsiya boshlang'ichdan ancha kichik — demak xromat indikatori sifatida mos."),
 "Ikkinchi cho'kma boshlangan paytdagi [Ag^+^] ni toping.", "Keyin K~s1~ orqali qolgan xloridni hisoblang.", ("Indikator mos bo'lishi uchun nima kerak?", ["Qoldiq [Cl⁻] juda kichik bo'lishi", "Rang o'zgarmasligi", "pH past bo'lishi"]), 'analitik kimyo, muvozanat', taklif=False)
P('4.1', m('A va B', 5, "A va B — ishqoriy va ishqoriy-yer metallarining nitratlari (KNO~3~ va Ca(NO~3~)~2~); ularning qizdirilganda ajraladigan kislorod hajmi va qo'shimchalar miqdoriga ko'ra aniqlanadi."),
 "Nitratlarning termik parchalanishida kislorod ajraladi.", "Ajralgan kislorod hajmidan mollarni toping.", None, 'elementlar kimyosi, stexiometriya', taklif=False)
P('4.2', m('E ning tarkibi', 9, "A (KNO~3~) ning massa ulushi 74.5%, B (Ca(NO~3~)~2~) niki 25.5%."),
 "C chegaralovchi reagent; D cho'kadi.", "Qolgan aralashma faqat A va B dan iborat.", None, 'stexiometriya', taklif=False)
P('4.3', m('C va D', 5, "C — K~2~CO~3~ (yoki boshqa kaliy tuzi), D — CaCO~3~(q).\n\nCa(NO~3~)~2~ + K~2~CO~3~ → 2KNO~3~ + CaCO~3~↓"),
 "D cho'kma — kalsiy tuzi.", "X^x−^ anionining molyar massasini hisoblab toping.", ("Kalsiy bilan erimaydigan tuz beradigan anion?", ["CO₃²⁻", "NO₃⁻", "Cl⁻"]), 'elementlar kimyosi', taklif=False)
P('4.4', m('1–5-tenglamalar', 5, "1: 2HI + H~2~SO~4~ → I~2~ + SO~2~ + 2H~2~O\n\n2: 2Cu^2+^ + 4I^−^ → 2CuI + I~2~\n\n3: I~2~ + I^−^ → I~3~^−^\n\n4: IO~3~^−^ + 5I^−^ + 6H^+^ → 3I~2~ + 3H~2~O\n\n5: xuddi shu reagentlardan I~2~ hosil bo'lishi."),
 "Har bir to'plamda yod qaysi oksidlanish darajasidan chiqadi?", "Yodid oksidlanadi yoki yodat yodid bilan komproporsiyalanadi.", ("IO₃⁻ + I⁻ reaksiyasi qanday ataladi?", ["Komproporsiyalanish", "Disproporsiyalanish", "Neytrallanish"]), 'elementlar kimyosi', taklif=False)
P('4.5', m('Moslik', 6, "1–d, 2–a, 3–e, 4–h, 5–g, 6–c, 7–b, 8–f, 9–i"),
 "Ekstraksiya bosqichlarini ketma-ket tasavvur qiling.", "Har bir rasm bitta amalni ko'rsatadi: qo'shish, chayqash, fazalarni ajratish.", None, 'analitik kimyo', taklif=False)
P('4.6', m('Tenglamalar', 2, "2Na~2~S~2~O~3~ + I~2~ → 2NaI + Na~2~S~4~O~6~\n\n2Na~2~S~2~O~3~ + I~3~^−^ → 2NaI + I^−^ + Na~2~S~4~O~6~"),
 "Suvli fazada yod I~3~^−^ holida ham bo'ladi.", "Tiosulfat tetrationatgacha oksidlanadi.", None, 'analitik kimyo', rub=[(1, 'I~2~ bilan'), (1, 'I~3~^−^ bilan')])
P('4.7', s('$m(I_2)$', 2, 0.184, 'g', 3), "Tiosulfat eritmasining konsentratsiyasini massadan toping.", "Ikkala fazada sarflangan tiosulfat hajmini qo'shing: n(I~2~) = n(S~2~O~3~^2−^)/2.", ("1 mol I₂ necha mol tiosulfat sarflaydi?", ["2", "1", "4"]), 'analitik kimyo')
P('4.8', m('$K^\\circ$', 7, "Organik fazadagi tiosulfat hajmidan n(I~2~)~org~ ni, ekstraksiya doimiysidan suvli fazadagi erkin yodni topib, (6) reaksiya (I~2~ + I^−^ ⇌ I~3~^−^) uchun $K^\\circ = \\dfrac{[\\mathrm{I_3^-}]}{[\\mathrm{I_2}][\\mathrm{I^-}]}$ hisoblanadi."),
 "Organik faza faqat erkin I~2~ ni ekstraksiya qiladi.", "Suvli fazadagi umumiy yoddan erkin yodni ayirsangiz, I~3~^−^ qoladi.", ("Organik fazaga qaysi zarracha o'tadi?", ["Faqat I₂", "I₃⁻", "I⁻"]), 'muvozanat, analitik kimyo', taklif=False)
P('5.1', m('Stereoizomerlar', 1, "Azobenzolning *trans*- (E) va *sis*- (Z) izomerlari. *trans*-izomerda fenil halqalari eng uzoqda joylashadi."),
 "N=N qo'sh bog'i atrofida aylanish erkin emas.", "*trans*-izomer barqarorroq.", None, 'stereokimyo')
P('5.2', m('Reagentlar', 4, "**N** va **P**: nitrozolanish (NaNO~2~/kislota) orqali diazoniy tuzi hosil qilinib, so'ngra azobirikish amalga oshiriladi."),
 "Azobenzollar diazoniy tuzidan olinadi.", "Diazoniy tuzi boy elektronli aren bilan birikadi.", ("Diazoniy tuzi qanday olinadi?", ["Birlamchi aromatik amin + NaNO₂/H⁺", "Nitroaren qaytarilishi", "Amin oksidlanishi"]), 'organik sintez', taklif=False)
P('5.3', m('Isbot', 4, "$\\Delta A = \\varepsilon_{CM}L[\\mathrm{CM}] + \\varepsilon_M L[\\mathrm{M}] - \\varepsilon_M L[\\mathrm{M}]_0 = L(\\varepsilon_{CM}-\\varepsilon_M)[\\mathrm{CM_{trans}}]$, demak $\\alpha = L(\\varepsilon_{CM_{trans}} - \\varepsilon_{M_{trans}})$."),
 "Massa balansi: [M]~0~ = [M] + [CM].", "Yutilishlar farqini yozing.", None, 'analitik kimyo, muvozanat', taklif=False,
 rub=[(1, "ΔA ta'rifi"), (1, "Yutilishlar"), (1, "Massa balansi"), (1, "α")])
P('5.4', m('Isbot', 2, "$[\\mathrm{C}] = [\\mathrm{C}]_0 - [\\mathrm{CM_{trans}}]$ va $[\\mathrm{CM_{trans}}] < [\\mathrm{M_{trans}}]_0 \\ll [\\mathrm{C}]_0$, demak $[\\mathrm{C}] \\simeq [\\mathrm{C}]_0$."),
 "Kompleks miqdori mehmon molekulaning umumiy miqdoridan oshmaydi.", "Ortiqcha reagent konsentratsiyasi deyarli o'zgarmaydi.", None, 'muvozanat', taklif=False)
P('5.5', m('Isbot', 3, "$K_t = \\dfrac{[\\mathrm{CM}]}{[\\mathrm{C}][\\mathrm{M}]}$ va massa balansidan $[\\mathrm{CM}] = \\dfrac{K_t[\\mathrm{C}]_0[\\mathrm{M}]_0}{1+K_t[\\mathrm{C}]_0}$; 5.3 dagi ΔA = α[CM] ga qo'ysak, berilgan ifoda chiqadi ($\\beta = K_t[\\mathrm{M_{trans}}]_0$)."),
 "Assotsiatsiya doimiysi va massa balansini birgalikda yozing.", "5.4 dagi yaqinlashuvdan foydalaning.", None, 'muvozanat', taklif=False)
P('5.6', m('$K_t$', 3, "3-rasmdagi ΔA — [C]~0~ egri chizig'i to'yinish ko'rinishida; uning yarim to'yinish nuqtasidagi [C]~0~ qiymati $1/K_t$ ga teng, bundan K~t~ topiladi (rasmiy javobda son qiymat keltirilgan)."),
 "To'yinish egri chizig'ining yarim balandligiga qarang.", "ΔA maksimal qiymatining yarmiga mos [C]~0~ = 1/K~t~.", ("Yarim to'yinish nuqtasida [C]₀ nimaga teng?", ["1/K(t)", "K(t)", "2K(t)"]), 'muvozanat, analitik kimyo', taklif=False)
P('5.7', m('Isbot', 4, "$k_{obs}([\\mathrm{M_{cis}}]+[\\mathrm{CM_{cis}}]) = k_1[\\mathrm{M_{cis}}] + k_2[\\mathrm{CM_{cis}}]$; $K_c$ orqali ifodalab, $k_{obs} = \\dfrac{k_1 + K_ck_2[\\mathrm{C}]}{1+K_c[\\mathrm{C}]}$, demak γ = k~1~, δ = K~c~."),
 "Ikki shakl (erkin va kompleksdagi) parallel izomerlanadi.", "Umumiy tezlikni ikkala shakl konsentratsiyasiga bo'ling.", None, 'kinetika', taklif=False, rub=[(2, "Tezlik balansi"), (1, "γ = k~1~"), (1, "δ = K~c~")])
P('5.8', [m("$t_{1/2}$", 1, "$t_{1/2} = \\dfrac{\\ln 2}{\\gamma}(1+K_c[\\mathrm{C}]_0)$"), t('Shart', 2, "Siklodekstrin ichida M~cis~ ning juda sekin izomerlanishi|Erkin M~cis~ ning juda sekin izomerlanishi|CM~cis~ juda barqaror|CM~trans~ juda barqaror", "Siklodekstrin ichida M~cis~ ning juda sekin izomerlanishi")],
 "Birinchi tartibli jarayon uchun $t_{1/2} = \\ln2/k_{obs}$.", "Berilgan ifoda faqat $k_2 \\simeq 0$ bo'lganda chiqadi.", ("k₂ ≈ 0 nimani bildiradi?", ["Kompleksdagi izomerlanish juda sekin", "Kompleks hosil bo'lmaydi", "k₁ katta"]), 'kinetika', taklif=False)
P('5.9', m('Chiziqli regressiya', 3, "5.8 dagi ifoda bo'yicha $t_{1/2}$ — [C]~0~ bog'liqligi chiziqli: kesma $\\dfrac{\\ln2}{\\gamma}$, qiyalik $\\dfrac{\\ln2}{\\gamma}K_c$. Jadval ma'lumotlaridan K~c~ topiladi (t~1/2~(0) = 3.0 s)."),
 "t~1/2~ ni [C]~0~ ga qarshi chizing.", "Kesma va qiyalik nisbati K~c~ ni beradi.", ("Kesma nimaga teng?", ["ln2/γ", "K(c)", "ln2·K(c)"]), 'kinetika', taklif=False)
P('5.10', t('Shartlar', 2, "K~t~ >> 1|K~t~ >> 1 va K~c~ << 1|K~t~/K~c~ << 1|K~t~ >> 1 va K~c~ >> 1|K~c~ << 1", "K~t~ >> 1 va K~c~ << 1"),
 "*trans* shakl g'ovakni to'sib turishi kerak, *sis* esa chiqib ketishi.", "Demak *trans* kompleks barqaror (K~t~ katta), *sis* kompleks esa beqaror (K~c~ kichik).", ("G'ovak ochilishi uchun nima kerak?", ["sis-kompleks beqaror bo'lishi", "Ikkala kompleks barqaror", "K(t) kichik"]), 'muvozanat, fotokimyo')
P('5.11', s('$\\lambda_1$', 2, 330, 'nm'), "*trans*-azobenzolning π→π* yutilishi UB sohada.", "Nurlantirish *trans* ni *sis* ga aylantiradi va kompleks dissotsiatsiyalanadi.", None, 'fotokimyo')
P('5.12', s('$\\lambda_2$', 2, 550, 'nm'), "Ikkinchi to'lqin uzunligi *sis* ni qaytib *trans* ga o'tkazadi.", "*sis*-azobenzolning n→π* yutilishi ko'rinadigan sohada.", None, 'fotokimyo')
P('6.1', m('Moslik', 4, "^1^H YaMR signallari (a, b, c, d) polimerdagi mos proton guruhlariga — OCH~3~, OC~2~H~4~ va boshqa fragmentlarga — integral qiymatlariga qarab moslashtiriladi."),
 "Integral qiymatlari protonlar soniga proporsional.", "OCH~3~ — 3H, takrorlanuvchi OC~2~H~4~ — 4H.", None, 'spektroskopiya, polimerlar', taklif=False)
P('6.2', m('n', 4, "$n = \\dfrac{A_{\\mathrm{OC_2H_4}}/4}{A_{\\mathrm{OCH_3}}/3}$, bunda $A_{\\mathrm{OC_2H_4}} = A_d - 0.6$."),
 "Har bir signal yuzasini undagi protonlar soniga bo'ling.", "d signalida boshqa protonlar ham bor — ularni ayiring.", ("Yuzani nimaga bo'lish kerak?", ["Shu guruhdagi protonlar soniga", "Molekulyar massaga", "n ga"]), 'spektroskopiya, polimerlar', taklif=False,
 rub=[(3, "Munosabat"), (1, "Hisob")])
P('6.3', m('Oraliq mahsulot va X', 5, "Amin N-karboksiangidridning karbonil uglerodiga hujum qilib, tetraedrik oraliq mahsulotni beradi; halqa ochilgach CO~2~ (**X**) ajraladi va yangi amid bog'i hosil bo'ladi."),
 "Polimerlanish — halqa ochilishi bilan boradigan jarayon.", "Har bir qo'shilishda gaz ajraladi.", ("NCA polimerlanishida qanday gaz ajraladi?", ["CO₂", "CO", "N₂"]), 'polimerlar, mexanizm', taklif=False,
 rub=[(4, "Oraliq mahsulot"), (1, "X = CO~2~")])
P('6.4', m('Moslik', 3, "IQ spektrlari: **1** da faqat efir (C–O) polosalari; **2** da anhidrid ikki polosasi (~1850 va 1780 cm^−1^); **3** da amid I va amid II polosalari (~1650 va 1550 cm^−1^)."),
 "Anhidridda ikkita yuqori chastotali C=O polosasi bor.", "Amid guruh 1650 cm^−1^ atrofida yutadi.", ("Amid I polosasi qayerda?", ["~1650 cm⁻¹", "~1780 cm⁻¹", "~3300 cm⁻¹"]), 'spektroskopiya, polimerlar', taklif=False)
P('6.5', m('Hisob', 10, "Cho'qqilar yuzalaridan (α–ε) blok uzunliklari nisbati va sopolimer tarkibi hisoblanadi: har bir signalni unga mos protonlar soniga bo'lib, blokdagi takrorlanuvchi bo'g'inlar soni topiladi."),
 "Har bir signalni protonlar soniga normallang.", "PEG blokining uzunligi ma'lum — undan foydalanib ikkinchi blokni hisoblang.", None, 'spektroskopiya, polimerlar', taklif=False)
P('6.6', m('Moslik', 2, "SEC signallari molyar massa bo'yicha tartiblanadi: eng uzun zanjirli sopolimer eng kichik elyutsiya hajmida chiqadi (3a, 3b, 3c uchun mos X, Y, Z signallari)."),
 "SEC da katta molekulalar oldin chiqadi.", "Elyutsiya hajmi kichik — massa katta.", ("SEC da qaysi molekula oldin chiqadi?", ["Eng kattasi", "Eng kichigi", "Farqi yo'q"]), 'polimerlar, analitik kimyo', taklif=False)
P('6.7', [s('$V_e$(X)', 3, 6.18, 'mL', 2), m('Ikkinchi blok', 6, "Kalibrlash chizig'i $\\log M = 9.05 - 1.26V_e$ dan X ning molyar massasi topiladi; undan birinchi blok massasini ayirib, ikkinchi blokning polimerlanish darajasi hisoblanadi.")],
 "Standart polimerlar bo'yicha kalibrlash chizig'ini tuzing.", "log M ni V~e~ ga qarshi chizing — chiziqli bog'liqlik.", ("Kalibrlashda nima chiziqli?", ["log M — V(e)", "M — V(e)", "M — 1/V(e)"]), 'polimerlar, analitik kimyo', taklif=False)
P('6.8', m('5, 7, 8', 6, "**5** — kaprolaktonning halqa ochilishi bilan polimerlanishidan hosil bo'lgan blok (chiziqli kislota emas, poliefir).\n\n**7** va **8** — keyingi bosqichlarda hosil bo'ladigan oraliq blok-sopolimerlar."),
 "Kaprolakton halqa ochilishi bilan polimerlanadi.", "Har bir bosqichda yangi blok qo'shiladi.", ("ε-kaprolakton polimerlanganda nima hosil bo'ladi?", ["Poliefir", "Poliamid", "Poliuretan"]), 'polimerlar', taklif=False)
P('6.9', [m("Bloklar xossasi", 3, "A — gidrofil (PEG), B — gidrofob, C — gidrofil/zaryadlangan (pH 7 da ionlangan)."), m('Mitsella', 2, "Uch qavatli (yadro–qobiq–toj) mitsella: gidrofob B bloklari yadroni, gidrofil A va C bloklari esa tashqi qavatlarni hosil qiladi.")],
 "Amfifil sopolimer suvda o'z-o'zidan uyushadi.", "Gidrofob qism ichkarida, gidrofil qism tashqarida.", ("Mitsella yadrosini nima hosil qiladi?", ["Gidrofob blok", "Gidrofil blok", "Suv"]), 'polimerlar', taklif=False)
P('7.1', m('B', 4, "**B** — monodeprotonlangan zarracha (fenolyat): bitta OH deprotonlangan, manfiy zaryad kislorodda; piridin halqasidagi qo'sh bog'lar saqlanadi."),
 "Asos qaysi protonni oladi?", "Fenol guruhi eng kislotali.", None, 'organik sintez, mexanizm', taklif=False)
P('7.2', m('E, F, G', 12, "**E** — monohimoyasizlantirilgan birikma (bitta himoya guruhi olib tashlangan).\n\n**F** — mezillangan (MsO–) hosila.\n\n**G** — F dagi mezilat bromidga almashtirilgan monoalmashingan birikma."),
 "MsCl spirtni yaxshi chiquvchi guruhga aylantiradi.", "LiBr/aseton — S~N~2 bilan bromid kiritadi.", ("MsO⁻ qanday guruh?", ["Yaxshi chiquvchi guruh", "Himoya guruhi", "Nukleofil"]), 'organik sintez', taklif=False,
 rub=[(4, 'E'), (4, 'F'), (4, 'G')])
P('7.3', t('Sharoit', 2, 'H^+^, H~2~O|OH^−^, H~2~O|NaBH~4~, CH~3~OH|H~2~, Pd/C, THF', 'H^+^, H~2~O'),
 "Himoya guruhini olish kerak.", "Asetal/efir himoyasi kislotali gidrolizda ketadi.", None, 'organik sintez')
P('7.4', t('MsCl ning vazifasi', 2, "chiquvchi guruh|himoya guruhi|dezaktivlovchi guruh|yo'naltiruvchi guruh", "chiquvchi guruh"),
 "Keyingi bosqichda nukleofil almashinish boradi.", "OH yomon chiquvchi guruh, OMs — yaxshi.", None, 'organik sintez')
P('7.5', t('Reaksiya turi', 2, "elektrofil aromatik o'rin olish|nukleofil aromatik o'rin olish|S~N~1|S~N~2", 'S~N~2'),
 "Birlamchi uglerodda almashinish.", "Bromid kuchli nukleofil, erituvchi aprot (aseton).", ("Birlamchi alkil mezilat + Br⁻ qanday boradi?", ["S(N)2", "S(N)1", "E2"]), 'mexanizm')
P('7.6', m("O'tish holati", 4, "S~N~2 o'tish holati: uglerod sp^2^ ga yaqin tekis holatda, Br^−^ va ^−^OMs o'qi bo'ylab qarama-qarshi tomonlarda (180°), ikkala bog' qisman — umumiy zaryad (−1) yoki ikkita δ^−^ ko'rsatiladi."),
 "Nukleofil chiquvchi guruhga qarama-qarshi tomondan keladi.", "Uch qolgan o'rinbosar bitta tekislikda turadi.", ("S(N)2 o'tish holatida burchak qancha?", ["180°", "109°", "90°"]), 'mexanizm, stereokimyo', taklif=False)
P('7.7', m('Konfiguratsiyalar', 5, "Cu(0): [Ar]4s^1^3d^10^.\n\nJ kompleksida Cu(I): [Ar]3d^10^.\n\nQaytarilganda (Cu(0) holatida) [Ar]4s^1^3d^10^."),
 "Mis istisno element: 4s^1^3d^10^.", "Cu^+^ da 4s elektroni yo'q.", ("Cu⁺ ning konfiguratsiyasi?", ["[Ar]3d¹⁰", "[Ar]3d⁹4s¹", "[Ar]3d⁸"]), 'kvant kimyosi, koordinatsion kimyo', taklif=False)
P('7.8', [t('Geometriya', 2, 'tetraedrik|kvadrat-tekis|oktaedrik|trigonal-bipiramidal', 'tetraedrik'), s('Maksimal spin S', 1, 0.5, '')],
 "L da mis to'rtta azot bilan bog'langan.", "Cu(II) — d^9^, bitta juftlashmagan elektron.", ("d⁹ uchun maksimal S?", ["½", "1", "0"]), 'koordinatsion kimyo')
P('7.9', t("Mis ionini ajratadi", 4, 'CH~3~CN|NH~4~PF~6~|KCN|tren', 'KCN|tren'),
 "Mis bilan kuchliroq kompleks hosil qiladigan ligand kerak.", "Siyanid va tren (tris(2-aminoetil)amin) mis bilan juda barqaror komplekslar beradi.", ("Nega KCN ishlatiladi?", ["CN⁻ mis bilan juda barqaror kompleks beradi", "KCN kislota", "CN⁻ oksidlovchi"]), 'koordinatsion kimyo')
P('7.10', [s('Cu^I^N~4~ da elektronlar', 2, 18, ''), s('Cu^I^N~5~ da elektronlar', 2, 20, '')],
 "18 elektron qoidasi: metallning d-elektronlari + ligandlardan kelgan juftlar.", "Cu(I) — d^10^; har bir azot ikkita elektron beradi.", ("d¹⁰ + 4 ligand necha elektron beradi?", ["18", "16", "20"]), 'koordinatsion kimyo')
P('7.11', m('Sxema', 5, "Diagrammadagi kataklarga tegishli komplekslar (Cu^I^N~4~, Cu^II^N~4~, Cu^I^N~5~, Cu^II^N~5~) va strelkalarga \"aylanish\", \"+e^−^\", \"−e^−^\" belgilari qo'yiladi: oksidlanish-qaytarilish halqa harakatini boshqaradi."),
 "Cu(I) to'rt koordinatsiyali, Cu(II) besh/olti koordinatsiyali bo'lishni afzal ko'radi.", "Oksidlanish darajasi o'zgarganda halqa siljiydi.", ("Nega halqa harakatlanadi?", ["Cu(I) va Cu(II) turli koordinatsiyani afzal ko'radi", "Issiqlik ta'sirida", "Yorug'lik ta'sirida"]), 'koordinatsion kimyo, elektrokimyo', taklif=False)
P('8.1', m('Inozitol', 2, "Inozitol — siklogeksan-1,2,3,4,5,6-geksaol: olti a'zoli halqa, har bir uglerodda bittadan OH guruhi."),
 "Nomidagi \"geksaol\" nechta OH ni bildiradi?", "Halqa to'yingan.", None, 'organik sintez, stereokimyo')
P('8.2', m('Optik faol stereoizomerlar', 6, "Inozitolning to'qqizta stereoizomeridan faqat bittasi (*xiro*-inozitol) optik faol — uning ikkala enantiomeri 3D tuzilishda chiziladi; qolganlari mezo shakllar."),
 "Mezo shakllarda ichki simmetriya tekisligi bor.", "Faqat ichki tekisligi bo'lmagan izomer optik faol.", ("Nechta stereoizomer optik faol?", ["1 (ikki enantiomer)", "4", "9"]), 'stereokimyo', taklif=False)
P('8.3', t('Formula', 2, 'C~6~H~6~O~6~D~6~|C~6~H~12~O~6~|C~6~H~6~O~6~D~12~|C~6~D~12~O~6~', 'C~6~H~6~O~6~D~6~'),
 "D~2~O da almashinadigan protonlar — OH protonlari.", "Spektrda faqat CH protonlari ko'rinadi.", ("D₂O da qaysi protonlar almashinadi?", ["OH protonlari", "CH protonlari", "Hammasi"]), 'spektroskopiya')
P('8.4', s('Simmetriya tekisliklari soni', 2, 1, ''), "Signallar soni va integrallar ekvivalent protonlar guruhini ko'rsatadi.", "Miyo-inozitolda bitta ichki simmetriya tekisligi bor.", None, 'stereokimyo, spektroskopiya')
P('8.5', m('Konformatsiya', 11, "Miyo-inozitolning eng barqaror konformatsiyasi — beshta OH ekvatorial, bittasi aksial bo'lgan kreslo shakli."),
 "Kreslo konformatsiyasida ekvatorial o'rinbosarlar afzal.", "Eng ko'p OH ekvatorial bo'lgan shakl barqaror.", ("Miyo-inozitolda nechta OH ekvatorial?", ["5", "6", "3"]), 'stereokimyo', taklif=False)
P('8.6', t('Munosabat', 2, 'enantiomerlar|epimerlar|diastereomerlar|atropoizomerlar', 'epimerlar|diastereomerlar'),
 "Faqat bitta stereomarkaz bilan farq qiladi.", "Epimer — diastereomerning xususiy holi.", ("Bitta markaz bilan farq qiluvchi diastereomer?", ["Epimer", "Enantiomer", "Anomer"]), 'stereokimyo')
P('8.7', m('4', 4, "**4** — bromdiolning atseton bilan himoyalangan hosilasi (atsetonid); stereokimyo saqlanadi."),
 "Vitsinal diol atseton bilan nimani beradi?", "Atsetonid — besh a'zoli dioksolan halqasi.", None, 'organik sintez, stereokimyo', taklif=False)
P('8.8', m('Elektron effektlar', 3, "Reaksiya elektron zichligi yuqori bo'lgan qo'sh bog'da boradi: brom −I (induktiv) effekt bilan unga yaqin qo'sh bog'ni kambag'allashtiradi, kislorodli himoya guruhi esa +M effekt bilan boshqa qo'sh bog'ni boyitadi."),
 "Brom va kislorodli guruhlarning effektlarini solishtiring.", "−I — elektron tortish, +M — mezomer berish.", ("Brom qanday effekt ko'rsatadi?", ["−I (induktiv tortish)", "+M", "+I"]), 'mexanizm', taklif=False)
P('8.9', m('5', 4, "**5** — asosiy diastereomer: epoksidlanish (yoki digidroksillanish) kam to'silgan tomondan borib, 3D tuzilishda ko'rsatilgan stereokimyoni beradi."),
 "Reagent kamroq to'silgan tomondan yaqinlashadi.", "Mavjud o'rinbosarlar yondashuvni yo'naltiradi.", None, 'stereokimyo, organik sintez', taklif=False)
P('8.10', m('Stereoizomerlar', 2, "Enantiomer jihatdan toza **1** dan boshlanganda **5** ning faqat ma'lum stereoizomerlari hosil bo'lishi mumkin (reagentning ikki tomondan yaqinlashuvi natijasida ikkita diastereomer)."),
 "Boshlang'ich modda xiral — enantiomerlar hosil bo'lmaydi.", "Faqat diastereomerlar paydo bo'ladi.", None, 'stereokimyo', taklif=False)
P('8.11', m("6'", 6, "**6′** — **6** bilan bir xil molekulyar formulaga ega regio- yoki stereoizomer (halqa ochilishi boshqa uglerodda borgan mahsulot)."),
 "Epoksid halqasi ikki uglerodning birida ochiladi.", "Shuning uchun ikkita izomer mahsulot chiqadi.", ("Epoksid nukleofil bilan qayerda ochiladi?", ["Ikki uglerodning birida (ikki izomer)", "Faqat kislorodda", "Halqa ochilmaydi"]), 'mexanizm, stereokimyo', taklif=False)
P('8.12', m('8 va 9', 8, "**8** va **9** — asosiy diastereomerlar; **9** da benzil (Bn) himoyasi ham olib tashlangan (ikkala tuzilish 3D ko'rinishda, stereokimyosi bilan)."),
 "Har bosqichda qaysi himoya guruhi ketganini kuzating.", "Gidrogenoliz benzil himoyasini oladi.", ("Bn himoyasi nima bilan olinadi?", ["H₂/Pd (gidrogenoliz)", "Kislota", "Asos"]), 'organik sintez, stereokimyo', taklif=False)
P('8.13', m('A sharoitlari', 4, "**2** ni olish uchun qolgan himoya guruhlarini to'liq olib tashlaydigan sharoit kerak (kislotali gidroliz / gidrogenoliz kombinatsiyasi)."),
 "Oxirgi bosqichda barcha OH guruhlari erkin bo'lishi kerak.", "Atsetonid kislotada, benzil esa gidrogenolizda ketadi.", None, 'organik sintez', taklif=False)
P('8.14', m("Qo'shimcha stereoizomer", 2, "Brom bo'lmasa, reagent ikkala tomondan ham yaqinlasha olardi va **2** dan tashqari yana bitta stereoizomer hosil bo'lar edi — demak brom yo'naltiruvchi (sterik) vazifa bajaradi."),
 "Brom hajmli o'rinbosar sifatida bir tomonni to'sadi.", "U stereokimyoni boshqaradi.", ("Bromning vazifasi?", ["Stereokimyoni yo'naltirish", "Elektron berish", "Himoya guruhi"]), 'stereokimyo', taklif=False)
P('8.15', t('Himoyani olish bosqichlari', 4, '1→4|4→5|5→6|6→7|7→8|8→9|9→2', '6→7|8→9|9→2'),
 "Har bir bosqichda molekulyar formuladagi o'zgarishni kuzating.", "Himoya guruhi ketganda massa kamayadi.", None, 'organik sintez')
P('9.1', [t('Konfiguratsiya', 1, '*R*|*S*', '*S*'), m('Ustuvorlik', 1, "NH~2~ > COOH > zanjir (CH~2~...) > H")],
 "CIP qoidasi: azot uglerodan ustun.", "Karboksil guruhi uglerod zanjiridan ustun (O, O, O).", ("Qaysi guruh eng ustun?", ["NH₂", "COOH", "CH₂R"]), 'stereokimyo')
P('9.2', t("To'g'ri bayonot", 2, "Barcha tabiiy L-aminokislotalar levoaylantiruvchi|Tabiiy L-aminokislotalar levoaylantiruvchi yoki dekstroaylantiruvchi bo'lishi mumkin|Barcha tabiiy L-aminokislotalar (S) konfiguratsiyali|Barcha tabiiy L-aminokislotalar (R) konfiguratsiyali",
 "Tabiiy L-aminokislotalar levoaylantiruvchi yoki dekstroaylantiruvchi bo'lishi mumkin"),
 "L old qo'shimchasi nisbiy konfiguratsiyani (glitseraldegidga nisbatan) bildiradi.", "Optik aylantirish belgisi konfiguratsiya bilan bevosita bog'liq emas.", ("L belgisi nimani bildiradi?", ["Nisbiy konfiguratsiyani", "Aylantirish yo'nalishini", "R/S ni"]), 'stereokimyo')
P('9.3', m('Kompleks', 4, "Cu^2+^ ikkita L-lizin bilan ikki tishli (α-NH~2~ va karboksilat orqali) bog'lanib, tekis (*sis* yoki *trans*) yoki tetraedrik bis-xelat kompleks hosil qiladi; ε-NH~2~ guruhi erkin qoladi."),
 "Aminokislota qaysi ikki atom bilan xelat hosil qiladi?", "α-amino azoti va karboksil kislorodi.", ("Lizinning qaysi amin guruhi koordinatsiyalanadi?", ["α-NH₂", "ε-NH₂", "Ikkalasi"]), 'koordinatsion kimyo', taklif=False)
P('9.4', m('A', 3, "**A** — ε-amino guruhi himoyalangan (masalan, Cbz) lizin hosilasi; qo'sh bog' stereokimyosi E yoki Z bo'lishi mumkin."),
 "Mis kompleksi α-amino guruhni vaqtincha himoyalaydi.", "Shuning uchun faqat ε-NH~2~ reaksiyaga kirishadi.", ("Nega mis kompleksi kerak?", ["α-NH₂ ni himoyalash uchun", "Erituvchi sifatida", "Oksidlovchi sifatida"]), 'organik sintez', taklif=False)
P('9.5', t("To'g'ri javob(lar)", 2, "enantioselektiv reaksiya|enantiospetsifik reaksiya|regioselektiv reaksiya", "regioselektiv reaksiya"),
 "Reaksiya ikki amin guruhdan bittasida boradi.", "Stereomarkaz o'zgarmaydi, demak enantioselektivlik haqida gap bormaydi.", ("Ikki o'xshash guruhdan birini tanlash qanday ataladi?", ["Regioselektivlik", "Enantioselektivlik", "Xemoselektivlik"]), 'organik sintez')
P('9.6', m('B–F', 17, "**B** (C~14~H~20~N~2~O~4~) — ε-Cbz himoyalangan lizin hosilasi.\n\n**C** (C~16~H~21~NO~6~) — keyingi bosqich mahsuloti.\n\n**D** — DCC yordamida hosil qilingan laktam (amid bog'i).\n\n**E** va **F** — tozillangan va halqalangan oraliq mahsulotlar (Ts guruhi saqlanadi)."),
 "Molekulyar formulalarni bosqichma-bosqich solishtiring.", "DCC amid bog'ini yopadi, TsCl esa OH ni faollashtiradi.", ("DCC qanday bog' hosil qiladi?", ["Amid", "Efir", "Eter"]), 'organik sintez, stereokimyo', taklif=False)
P('9.7', t('DCC ning roli', 1, "Amino guruh uchun himoya guruhi|Gidroksi guruh uchun himoya guruhi|Amid bog'i hosil bo'lishi uchun faollashtiruvchi agent", "Amid bog'i hosil bo'lishi uchun faollashtiruvchi agent"),
 "DCC karboksil guruhini faollashtiradi.", "Natijada mochevina hosilasi ajraladi.", None, 'organik sintez')
P('9.8', t('TsCl ning vazifasi', 1, "Amino guruhning nukleofil o'rin olishi|Amino guruhning elektrofil o'rin olishi|Gidroksi guruhning nukleofil o'rin olishi|Gidroksi guruhning elektrofil o'rin olishi", "Gidroksi guruhning nukleofil o'rin olishi"),
 "Tozilat — yaxshi chiquvchi guruh.", "U nukleofil almashinishni osonlashtiradi.", None, 'organik sintez')
P('9.9', t('H reagenti', 2, "suyultirilgan H~2~SO~4~|KMnO~4~|suyultirilgan NaOH|SOCl~2~|PCl~5~", "SOCl~2~|PCl~5~"),
 "Karbon kislotani atsilxloridga aylantirish kerak.", "SOCl~2~ va PCl~5~ shu vazifani bajaradi.", ("RCOOH → RCOCl uchun qaysi reagent?", ["SOCl₂", "NaOH", "KMnO₄"]), 'organik sintez')
P('9.10', m('I', 3, "**I** — 2,6-dimetilanilin bilan amid hosil qilish natijasida olingan oraliq mahsulot (levobupivakain skeletining amid qismi)."),
 "Atsilxlorid amin bilan amid beradi.", "Levobupivakainda 2,6-dimetilanilid fragmenti bor.", None, 'organik sintez', taklif=False)
P('9.11', m('J', 3, "**J** — N-himoyasi olib tashlangan ikkilamchi amin (piperidin halqasi erkin NH bilan)."),
 "Himoya guruhi gidrogenoliz yoki kislota bilan ketadi.", "Keyingi bosqichda azot alkillanadi.", None, 'organik sintez', taklif=False)
P('9.12', m('Levobupivakain', 3, "Levobupivakain — (S)-1-butil-N-(2,6-dimetilfenil)piperidin-2-karboksamid; azot butil guruhi bilan alkillangan."),
 "Oxirgi bosqich — N-butillash.", "Stereokimyo L-lizindan meros bo'lib qoladi.", ("Levobupivakain qaysi enantiomer?", ["(S)", "(R)", "Rasemat"]), 'organik sintez, stereokimyo', taklif=False)
P('9.13', m('Xulosa', 2, "Sintez enantiospetsifik: boshlang'ich L-lizinning stereomarkazi butun sintez davomida saqlanib, (S)-levobupivakainni beradi."),
 "Stereomarkaz hech qaysi bosqichda buzilmaydi.", "Shuning uchun mahsulot enantiomer jihatdan toza.", ("Xiral boshlang'ich moddadan toza enantiomer olish qanday ataladi?", ["Xiral manbadan sintez (enantiospetsifik)", "Rasemik sintez", "Ajratish"]), 'stereokimyo', taklif=False)

# ===== 25-dekabr: rasmiy yechim (PDF) bilan qayta solishtirilgan tuzatmalar =====
TUZ('1.1', m("Energiya sathlari", 6, "‹y4›\n\n1-model: ikkita alohida o'ra, har birining kengligi d. 2-model: bitta o'ra, kengligi 3d. $E_n = \\dfrac{n^2h^2}{8m_eL^2}$, shuning uchun 2-modelda sathlar 9 marta zichroq."),
    i1="Qutidagi zarracha energiyasi quti uzunligiga qanday bog'liq?", i2="$E_n = \\dfrac{n^2h^2}{8m_eL^2}$: ikki model uchun L ni alohida qo'ying va $E_2/E_1$, $E_3/E_1$ nisbatlarini solishtiring.")
TUZ('1.5', m("Uchta rezonans struktura", 3, "‹y5›"))
OZ('1.6', '1.11')
TUZ('1.8', m("ψ~1~ va ψ~2~ qiymatlari", 4.5, "ψ~1~(0) = 0; $\\psi_1(L/4) = \\sqrt{1/L}$; $\\psi_1(L/2) = \\sqrt{2/L}$\n\nψ~2~(0) = 0; $\\psi_2(L/4) = \\sqrt{2/L}$; ψ~2~(L/2) = 0"))
TUZ('1.10', m("Zichlik grafigi", 3, "‹y7›\n\nGrafik L/2 ga nisbatan simmetrik; 0 va L da nol, L/4 atrofida 6/L, markazda 4/L."))
TUZ('2.5', [m("η~elec~ ifodasi", 1, "$\\eta_{elec} = \\dfrac{P_{eff}}{P_{applied}} = \\dfrac{E_{th}}{E_{min}}$"), s("Pt va Fe~2~O~3~ uchun η~elec~", 1, 65, "%", 4), m("Eng samarali anod", 1, "IrO~x~ (E~min~ eng kichik)")],
    i1="Quvvat P = E·I. Tok kuchi bir xil bo'lsa, u qisqaradi.", i2="Surat va maxrajga qaysi kuchlanishlar tushishini aniqlang, so'ng jadvaldagi E~min~ ni qo'ying.", kalit=("Tok kuchi bir xil bo'lsa, η~elec~ nimaga teng?", ["$E_{th}/E_{min}$", "$E_{min}/E_{th}$", "$E_{min} - E_{th}$"]))
TUZ('2.6', [s("λ (TiO~2~)", 1, 413, "nm", 2), s("λ (CdS)", 1, 517, "nm", 2), s("λ (Si)", 1, 1127, "nm", 2), s("TiO~2~ ni faollashtiradigan ulush", 1, 1, "%", 150), s("CdS ni faollashtiradigan ulush", 1, 15, "%", 35), s("Si ni faollashtiradigan ulush", 1, 65, "%", 10)],
    i1="Foton energiyasi taqiqlangan zonadan katta bo'lishi kerak.", i2="$\\lambda(\\mathrm{nm}) = \\dfrac{1240}{E(\\mathrm{eV})}$; ulushni 3-rasmdagi shtrixli (kumulyativ) chiziqdan o'qing.")
TUZ('2.7', t("Ham anod, ham katod bo'la oladiganlar", 4, "ZrO~2~|ZnO|TiO~2~|WO~3~|CdS|Fe~2~O~3~|CdSe|Si", "ZrO~2~|ZnO|TiO~2~|CdS"),
    i1="Yarimo'tkazgich zonalari suvning ikkala potensialini ham qamrab olishi kerak.", i2="2-rasmda yuqori uchi H^+^/H~2~ chizig'idan yuqorida, pastki uchi O~2~/H~2~O chizig'idan pastda bo'lganlarni ajrating.")
OZ('2.8')
TUZ('3.1', m("Tenglama", 1, "Ag^+^(aq) + Cl^−^(aq) → AgCl(s)\n\nKuzatuvchi ionlar (NO~3~^−^, H~3~O^+^) bilan yozilgan tenglashtirilgan tenglama ham qabul qilinadi."),
    i1="Iqtibosda qaysi ikki eritma aralashtirilgani aytilgan?", i2="Cho'kmaga tushadigan ionlarnigina qoldirib, qisqa ionli tenglama yozing.", kalit=("AgCl cho'kishida qaysi ionlar ishtirok etadi?", ["Ag⁺ va Cl⁻", "Ag⁺ va NO₃⁻", "H⁺ va Cl⁻"]))
TUZ('3.2', s("s", 3, 1.41e-5, "mol L^−1^", 30), i1="AgCl eriganda har bir moldan nechta Ag^+^ va Cl^−^ hosil bo'ladi?", i2="K~s1~ ni s orqali yozing; pK~s1~ jadvalda berilgan.", kalit=("AgCl uchun K~s~ va s orasidagi bog'lanish?", ["$K_s = s^2$", "$K_s = 4s^3$", "$K_s = 2s$"]))
TUZ('3.3', [t("Chapdagi soha (pCl eng kichik)", 1, "[AgCl~2~]^−^(aq)|AgCl(s)|Ag^+^(aq)", "[AgCl~2~]^−^(aq)", oz=True), t("O'rtadagi soha", 1, "[AgCl~2~]^−^(aq)|AgCl(s)|Ag^+^(aq)", "AgCl(s)", oz=True), t("O'ngdagi soha (pCl eng katta)", 1, "[AgCl~2~]^−^(aq)|AgCl(s)|Ag^+^(aq)", "Ag^+^(aq)", oz=True)],
    i1="pCl kichik degani xlorid konsentratsiyasi katta degani.", i2="Xlorid eng ko'p bo'lgan joyda kumush nechta xloridni biriktiradi, eng kam bo'lgan joyda-chi?", kalit=("pCl ortsa, [Cl⁻] qanday o'zgaradi?", ["Kamayadi", "Ortadi", "O'zgarmaydi"]))
TUZ('3.4', [m("Tenglama", 1, "AgCl(s) + n NH~3~(aq) ⇌ [Ag(NH~3~)~n~]^+^(aq) + Cl^−^(aq)"), s("K", 2, 3.16e-3, "", 10)],
    i1="Bu reaksiya ikki muvozanat yig'indisi: AgCl ning erishi va kompleks hosil bo'lishi.", i2="Reaksiyalar qo'shilsa, konstantalar ko'paytiriladi: $K = K_{s1}\\cdot\\beta_n$.", kalit=("Ikki reaksiya qo'shilganda konstantalar bilan nima qilinadi?", ["Ko'paytiriladi", "Qo'shiladi", "Bo'linadi"]))
TUZ('3.5', s("n", 4, 2, ""), i1="Oxirgi qattiq zarracha yo'qolgan paytda muvozanat hali ham bajariladi.", i2="$K = \\dfrac{[\\mathrm{Ag(NH_3)}_n^+][\\mathrm{Cl^-}]}{[\\mathrm{NH_3}]^n}$ ni logarifmlab, n ni toping.")
TUZ('3.6', m("Tenglama", 2, "[Ag(NH~3~)~2~]^+^(aq) + 2 H^+^(aq) + Cl^−^(aq) → AgCl(s) + 2 NH~4~^+^(aq)"),
    i1="Kislota qo'shilganda ammiakka nima bo'ladi?", i2="NH~3~ protonlanib bog'lanadi, kompleks parchalanadi va eritmadagi xlorid bilan qayta cho'kma beradi.", kalit=("Kislotali muhitda NH₃ nimaga aylanadi?", ["NH₄⁺", "N₂", "NO₃⁻"]))
TUZ('3.7', [m("Tenglama", 3, "4 Ag(s) + 4 Cl^−^(aq) + O~2~(aq) + 2 H~2~O(l) → 4 AgCl(s) + 4 OH^−^(aq)"), s("K", 4, 2.93e35, "", 15)],
    i1="Ikki yarim reaksiya: O~2~ ning OH^−^ gacha qaytarilishi va Ag ning Cl^−^ ishtirokida oksidlanishi.", i2="$E^\\circ(\\mathrm{AgCl/Ag}) = E^\\circ(\\mathrm{Ag^+/Ag}) + 0.06\\log K_{s1}$; so'ng $K = 10^{4\\Delta E/0.06}$.", kalit=("Bu reaksiyada nechta elektron almashinadi (O₂ koeffitsienti 1)?", ["4", "2", "1"]), teg="elektrokimyo, muvozanat")
TUZ('3.8', [m("Ikkita tenglama", 1, "Ag^+^(aq) + Cl^−^(aq) → AgCl(s)\n\n2 Ag^+^(aq) + CrO~4~^2−^(aq) → Ag~2~CrO~4~(s)"), s("K~1~ (AgCl cho'kishi)", 0.5, 5.0e9, "", 5), s("K~2~ (Ag~2~CrO~4~ cho'kishi)", 0.5, 1.0e12, "", 3)],
    i1="Ag^+^ eritmadagi ikki xil anion bilan cho'kma beradi.", i2="Cho'kish konstantasi eruvchanlik ko'paytmasiga teskari: $K = 1/K_s$.", kalit=("Cho'kish reaksiyasining konstantasi nimaga teng?", ["$1/K_s$", "$K_s$", "$K_s^2$"]))
TUZ('3.9', [t("A qattiq modda", 1, "AgCl|Ag~2~CrO~4~|Ag~2~O|AgNO~3~", "AgCl", oz=True), t("B qattiq modda (qizil)", 1, "AgCl|Ag~2~CrO~4~|Ag~2~O|AgNO~3~", "Ag~2~CrO~4~", oz=True)],
    i1="Darhol hosil bo'ladigan cho'kma qaysi tuz bo'lishi mumkin?", i2="Rangiga qarang: ulardan biri oq, ikkinchisi qizil.", kalit=("Qaysi kumush tuzi g'isht-qizil rangli?", ["Kumush xromat", "Kumush xlorid", "Kumush nitrat"]))
TUZ('3.10', s("C~Cl~", 3, 0.011, "mol L^−1^", 4), i1="Qizil cho'kma paydo bo'lganda xloridning hammasi titrlangan deb hisoblanadi.", i2="$C_{Cl}\\cdot V_0 = C_{Ag}\\cdot V_{Ag}$", kalit=("Ekvivalentlik nuqtasida qaysi tenglik bajariladi?", ["n(Ag⁺) = n(Cl⁻)", "n(Ag⁺) = 2n(Cl⁻)", "[Ag⁺] = 0"]))
TUZ('3.11', s("V~Ag(min)~", 4, 7.4e-6, "mL", 15), i1="Cho'kma ionlar ko'paytmasi K~s1~ ga yetganda paydo bo'ladi.", i2="Hajm juda kichik, shuning uchun [Cl^−^] ≈ C~Cl~; umumiy hajm ≈ 20.5 mL.", kalit=("Cho'kish qachon boshlanadi?", ["$[\\mathrm{Ag^+}][\\mathrm{Cl^-}] = K_{s1}$ bo'lganda", "[Ag⁺] = [Cl⁻] bo'lganda", "Birinchi tomchidan oldin"]))
TUZ('3.12', [s("[Cl^−^]~res~", 5, 2.49e-6, "mol L^−1^", 6), m("Nega yaxshi indikator", 1, "[Cl^−^]~res~ ≪ C~Cl~: Ag~2~CrO~4~ cho'ka boshlaganda xloridning deyarli hammasi cho'kib bo'lgan.")],
    i1="Avval Ag~2~CrO~4~ cho'ka boshlaydigan [Ag^+^] ni toping.", i2="$[\\mathrm{Ag^+}] = \\sqrt{K_{s2}/[\\mathrm{CrO_4^{2-}}]}$ (xromatning suyulishini hisobga oling), so'ng $[\\mathrm{Cl^-}] = K_{s1}/[\\mathrm{Ag^+}]$.", kalit=("Ikkala cho'kma birga bo'lganda [Cl⁻] nimadan topiladi?", ["$K_{s1}/[\\mathrm{Ag^+}]$", "$\\sqrt{K_{s1}}$", "$K_{s2}/[\\mathrm{Ag^+}]$"]))
TUZ('4.1', [t("A", 3, "KNO~3~|NaNO~3~|Ca(NO~3~)~2~|LiNO~3~|Mg(NO~3~)~2~", "KNO~3~", oz=True), t("B", 3, "KNO~3~|NaNO~3~|Ca(NO~3~)~2~|LiNO~3~|Mg(NO~3~)~2~", "Ca(NO~3~)~2~", oz=True)],
    i1="Toza nitrat uchun metallning molyar massasini uning massa ulushidan ifodalang.", i2="$M(\\mathrm{M}) = \\dfrac{62m\\,w}{1-w}$ (m — metall valentligi). Qo'shimcha miqdorini ikkala nitrat uchun ham sinab ko'ring.")
TUZ('4.2', [s("A ning massa ulushi", 4.5, 74.5, "%", 2), s("B ning massa ulushi", 4.5, 25.5, "%", 5)],
    i1="E aralashma massasini massaning saqlanish qonunidan toping.", i2="Ikkala nitrat ham qizdirilganda nitrit va O~2~ beradi: n(O~2~) uchun x noma'lumli tenglama tuzing.", kalit=("2 mol KNO₃ qizdirilganda necha mol O₂ ajraladi?", ["1", "2", "0.5"]))
TUZ('4.3', [t("C", 1, "K~2~CO~3~|KCl|K~2~SO~4~|KOH|K~3~PO~4~", "K~2~CO~3~", oz=True), t("D", 1, "CaCO~3~|CaSO~4~|Ca(OH)~2~|CaCl~2~|Ca~3~(PO~4~)~2~", "CaCO~3~", oz=True), m("Tenglama", 2, "Ca(NO~3~)~2~ + K~2~CO~3~ → 2 KNO~3~ + CaCO~3~↓"), m("Hisob: D ning molyar massasi", 4, "n(KNO~3~) = 383.8/101 = 3.8 mol → n(D) = 1.9 mol → M(D) = 190/1.9 = 100 g mol^−1^ → anion 60 g mol^−1^: CO~3~^2−^")],
    i1="D tarkibida kalsiy bor. Uning molini hosil bo'lgan KNO~3~ molidan toping.", i2="M(D) dan kalsiyning molyar massasini ayiring: qolgan massa qaysi anionga mos?")
TUZ('4.4', [m("1-reaksiya", 1, "2 HI + H~2~SO~4~ → I~2~ + SO~2~ + 2 H~2~O"), m("2-reaksiya", 1, "2 Cu + I~2~ → 2 CuI"), m("3-reaksiya", 1, "2 I^−^ + Cl~2~ → 2 Cl^−^ + I~2~"), m("4-reaksiya", 1, "2 NO~3~^−^ + 6 I^−^ + 8 H^+^ → 3 I~2~ + 2 NO + 4 H~2~O\n\nyoki 2 NO~3~^−^ + 2 I^−^ + 4 H^+^ → I~2~ + 2 NO~2~ + 2 H~2~O"), m("5-reaksiya", 1, "IO~3~^−^ + 5 I^−^ + 6 H^+^ → 3 I~2~ + 3 H~2~O")],
    i1="Har reaksiyada yod qaysi oksidlanish darajasidan qaysi biriga o'tyapti?", i2="Oksidlovchilarni matndan toping: H~2~SO~4~, I~2~ (mis uchun), Cl~2~, NO~3~^−^, IO~3~^−^.")
TUZ('4.8', s("K°", 12, 695, "", 6), i1="Organik fazadagi yoddan ekstraksiya konstantasi orqali suvdagi erkin I~2~ ni toping.", i2="Suvli fazani titrlash I~2~ + I~3~^−^ yig'indisini beradi; I^−^ ni esa KI ning umumiy molidan I~3~^−^ ni ayirib topasiz.")
TUZ('5.1', [m("Stereoizomerlar va masofalar", 2, "‹y13›"), t("Taqqoslash", 1, "d~trans~ > d~cis~|d~trans~ = d~cis~|d~trans~ < d~cis~", "d~trans~ > d~cis~", oz=True)])
TUZ('5.5', m("Isbot va β", 5, "$K_t = \\dfrac{[\\mathrm{CM_{trans}}]}{[\\mathrm{C}][\\mathrm{M_{trans}}]}$ va $[\\mathrm{M_{trans}}]_0 = [\\mathrm{CM_{trans}}] + [\\mathrm{M_{trans}}]$ dan $[\\mathrm{CM_{trans}}] = [\\mathrm{M_{trans}}]_0\\dfrac{K_t[\\mathrm{C}]_0}{1+K_t[\\mathrm{C}]_0}$, demak **β = K~t~·[M~trans~]~0~**"))
TUZ('5.6', s("K~t~", 5, 191, "", 20), i1="5.5 dagi ifodaning teskarisini oling: 1/ΔA nimaga chiziqli bog'liq?", i2="$\\dfrac{1}{\\Delta A} = \\dfrac{1}{\\alpha\\beta}\\left(\\dfrac{1}{[\\mathrm{C}]_0} + K_t\\right)$; demak K~t~ = kesma / qiyalik. Grafikdagi Y va Z nuqtalardan foydalaning.", kalit=("1/ΔA – 1/[C]₀ grafigida K~t~ nimaga teng?", ["kesma / qiyalik", "qiyalik / kesma", "qiyalik"]), teg="muvozanat, spektroskopiya")
TUZ('5.8', [t("Zarur shart", 2, "M~cis~ ning siklodekstrin ichida juda sekin izomerlanishi|Erkin M~cis~ ning juda sekin izomerlanishi|CM~cis~ ning juda barqarorligi|CM~trans~ ning juda barqarorligi", "M~cis~ ning siklodekstrin ichida juda sekin izomerlanishi"), m("Asoslash", 1, "$k_{obs} \\simeq \\dfrac{\\gamma}{1+K_c[\\mathrm{C}]}$ bo'lishi uchun γ ≫ δ·k~2~[C]~0~, ya'ni k~2~ ≈ 0. Shunda $t_{1/2} = \\dfrac{\\ln2}{k_{obs}} = \\dfrac{\\ln 2}{\\gamma}(1+K_c[\\mathrm{C}]_0)$.")],
    i1="$t_{1/2} = \\ln2/k_{obs}$. Berilgan ifodada qaysi had yo'qolgan?", i2="5.7 dagi suratda k~2~ bilan boradigan had juda kichik bo'lishi kerak. k~2~ qaysi jarayonning konstantasi?")
TUZ('5.9', [m("Regressiya tenglamasi", 2, "$t_{1/2} = 3.1 + 936[\\mathrm{C}]_0$ (kesma va qiyalik ±20 %)"), s("K~c~", 3, 302, "", 15)],
    i1="5.8 dagi ifoda [C]~0~ ga nisbatan to'g'ri chiziq beradi.", i2="Kesma = ln2/γ, qiyalik = (ln2/γ)·K~c~. K~c~ ni ulardan toping.")
TUZ('6.1', m("Protonlarni belgilash", 4, "‹y20›\n\na — NH~2~; b — OCH~3~; c — NH~2~ ga yaqin ikki CH~2~ (NCH~2~CH~2~); d — polimer zanjiridagi OCH~2~CH~2~."))
TUZ('6.2', [m("n ifodasi", 3, "$n = \\dfrac{A_{OC_2H_4}/4}{A_{OCH_3}/3}$, bunda $A_{OC_2H_4} = A_d - 0.6$"), s("n", 1, 111, "", 2)])
TUZ('6.3', [m("Oraliq mahsulot", 4, "‹y22›\n\nyoki ikkinchi karbonilga hujum qilgan shakl:\n\n‹y23›"), t("G gazi", 1, "CO~2~|CO|N~2~|H~2~|NH~3~", "CO~2~", oz=True)])
TUZ('6.4', [t("Yuqoridagi spektr", 1, "1|2|3", "2"), t("O'rtadagi spektr", 1, "1|2|3", "3"), t("Pastdagi spektr", 1, "1|2|3", "1")],
    i1="Karbonil sohasini (1650–1850 cm^−1^) solishtiring.", i2="1 birikmada C=O umuman yo'q; angidrid va amid karbonillari turli joyda yutadi.")
TUZ('6.5', [m("Tanlangan signallar", 3, "‹y25›\n\nε (4H, OC~2~H~4~) va α, β, γ, δ dan kamida bittasi."), m("Hisob", 5, "χ = 622/(4·111) = 1.4; m = A~β~/(5χ) = 119/(5·1.4) = 17"), s("M~n~", 2, 9.41, "kg mol^−1^", 1.5)],
    i1="Avval YaMR yuzasi bilan protonlar soni orasidagi o'tish koeffitsientini n dan toping.", i2="ε signali bitta OC~2~H~4~ bo'g'inida 4 protonga mos. Oxirgi guruhlar massasini ham qo'shing.")
TUZ('6.6', [t("3a", 0.7, "X|Y|Z", "Z"), t("3b", 0.7, "X|Y|Z", "Y"), t("3c", 0.6, "X|Y|Z", "X")],
    i1="Reaksiya qancha uzoq davom etsa, zanjir shuncha uzun.", i2="SEC da katta molekulalar kolonkadan ertaroq chiqadi (V~e~ kichik).")
TUZ('6.7', [s("V~e~(X)", 1, 6.18, "mL", 0.3), m("Kalibrlash tenglamasi", 4, "‹y28›\n\nlog M = 9.05 − 1.26·V~e~"), s("M~n~(X)", 1, 18.3, "kg mol^−1^", 8), s("m", 3, 51, "", 8)],
    i1="3-rasmdagi standartlar bo'yicha log M – V~e~ chizig'ini tuzing.", i2="X cho'qqisining M~n~ qiymatidan 1 blokning massasini (44n + 75) ayiring va takrorlanuvchi bo'g'in massasiga (262) bo'ling.")
TUZ('6.8', [m("5", 2, "‹y30›\n\n(yuqoridagi tuzilish — ε-kaprolakton; pastdagisi — 7)"), m("7", 2, "Oxirida –NH~2~ guruhi bo'lgan A–B blok-sopolimer: H~3~C–(OC~2~H~4~)~n~–O–[CO(CH~2~)~5~O]~p−1~–CO(CH~2~)~5~–NH~2~"), m("8", 2, "‹y31›")])
TUZ('6.9', [t("A blok", 1, "gidrofob|gidrofil", "gidrofil"), t("B blok", 1, "gidrofob|gidrofil", "gidrofob"), t("C blok", 1, "gidrofob|gidrofil", "gidrofil"), m("Mitsella", 2, "‹y33›\n\nGidrofob B bloklari yadroda, gidrofil A va C tashqarida.")])
TUZ('7.1', m("B", 4, "‹y201›\n\nA (5,5′′-dimetilterpiridin) LDA bilan ikki CH~3~ guruhidan deprotonlanadi: B — dilitiy tuzi, Li–CH~2~–terpiridin–CH~2~–Li."),
    i1="LDA kuchli asos: A dagi eng kislotali C–H bog'lari qaysilar?", i2="LDA dan 2 ekvivalent olingan, demak molekulaning ikki uchida bir xil o'zgarish boradi.", kalit=("LDA (2 ekv.) A bilan nima qiladi?", ["Ikkala CH₃ ni deprotonlaydi", "Piridin azotini metillaydi", "Halqani qaytaradi"]))
TUZ('7.2', [m("E", 4, "‹y36›\n\nTHP himoyasi olib tashlangan diol."), m("F", 4, "‹y37›\n\nDimezilat."), m("G", 4, "‹y38›\n\nDibromid.")])
SV('7.4', 1, nomi="MsCl nima hosil qiladi")
TUZ('7.6', m("O'tish holati", 5, "‹y39›\n\nBr va OMs uglerodning qarama-qarshi tomonlarida (180°), ikkala bog' uzuq chiziq bilan; umumiy zaryad −1."))
TUZ('7.7', [m("Cu(0) konfiguratsiyasi", 2, "[Ar]4s^1^3d^10^"), t("J dagi Cu ning oksidlanish darajasi", 1, "0|+1|+2|+3", "+1", oz=True), m("J dagi Cu ning konfiguratsiyasi", 2, "[Ar]3d^10^")])
TUZ('7.8', [t("L dagi Cu geometriyasi", 2, "oktaedr|tetraedr|kvadrat-tekis|trigonal bipiramida", "tetraedr"), m("d-sathlar va ularning to'ldirilishi", 4, "‹y42›\n\nTetraedrik maydon: pastda 2 ta, yuqorida 3 ta sath; 10 ta elektron hammasini juftlab to'ldiradi."), s("S", 2, 0, "")],
    i1="Cu ning oksidlanish darajasi 7.7 da topilgan: d-elektronlar nechta?", i2="Tetraedrik maydonda d-sathlar 2 (past) va 3 (yuqori) ga ajraladi. Juftlashmagan elektron qoladimi?", kalit=("d¹⁰ ionda nechta juftlashmagan elektron bor?", ["0", "1", "2"]))
TUZ('7.10', [s("Cu^I^N~4~ dagi elektronlar", 2, 18, ""), s("Cu^I^N~5~ dagi elektronlar", 2, 20, ""), t("Cu^I^N~4~ kompleksi Cu^I^N~5~ ga qaraganda", 1, "barqarorroq|kamroq barqaror", "barqarorroq")],
    i1="Har bir N donor atomi metallga 2 ta elektron beradi.", i2="Cu^+^ ning d-elektronlariga ligandlar bergan elektronlarni qo'shing va nodir gaz konfiguratsiyasi bilan solishtiring.")
TUZ('7.11', m("Sxema", 5, "‹y45›"))
TUZ('8.1', m("Inozitol", 2, "‹y47›"))
TUZ('8.2', m("Optik faol stereoizomerlar", 6, "‹y48›"))
OZ('8.3')
TUZ('8.5', m("Eng barqaror konformatsiya va protonlar", 11, "‹y50›\n\nBeshta OH ekvatorial, bittasi aksial."))
TUZ('8.7', m("4", 4, "‹y54›\n\nAsetonid: ikki qo'shni sis-OH atseton bilan himoyalangan."))
TUZ('8.8', m("Qo'sh bog' va elektron effektlar", 3, "Elektron zichligi eng yuqori qo'sh bog' — bromdan uzoqdagisi. Br: −I effekt (strelka Br tomonga) va +M effekt (juft elektronlar halqaga)."),
    i1="Brom bir vaqtda ikki xil elektron ta'sir ko'rsatadi: qaysilar?", i2="−I ta'sir masofaga qarab tez so'nadi. Qaysi qo'sh bog' bromga yaqinroq?")
TUZ('8.9', m("5", 4, "‹y203›"))
TUZ('8.10', s("5 ning stereoizomerlari soni", 2, 2, ""), i1="4 ning mavjud stereomarkazlari o'zgarmaydi.", i2="Epoksid halqa tekislikning nechta tomonidan hosil bo'lishi mumkin?")
TUZ('8.11', [m("6", 3, "‹y204›"), m("6′", 3, "‹y205›")])
TUZ('8.12', [m("8", 4, "‹y206›"), m("9", 4, "‹y207›")])
TUZ('8.13', t("A sharoitlari", 2, "H~2~, Pd/C|K~2~CO~3~, HF|HCOOH, H~2~O|BF~3~·OEt~2~", "H~2~, Pd/C"), i1="9 da faqat bitta himoya guruhi qolgan. Qaysi biri?", i2="Benzil efirlari qanday uziladi?", kalit=("Benzil efiri (OBn) odatda qanday olib tashlanadi?", ["Gidrogenoliz bilan", "Ishqoriy gidroliz bilan", "Ftorid bilan"]))
TUZ('8.14', [m("Qo'shimcha stereoizomer", 4, "‹y55›"), t("2 bilan munosabati", 2, "enantiomerlar|epimerlar|diastereoizomerlar|atropoizomerlar", "enantiomerlar")],
    i1="Brom bo'lmasa, dien simmetrik bo'lib qoladi: epoksidlanish qaysi qo'sh bog'larda borishi mumkin?", i2="Hosil bo'lgan tuzilishning har bir stereomarkazini 2 niki bilan solishtiring.")
SV('9.2', 2)
TUZ('9.3', m("Kompleks", 4, "‹y58›"))
TUZ('9.4', m("A", 3, "‹y60›\n\nε-NH~2~ benzaldegid bilan imin hosil qilgan."))
TUZ('9.6', [m("B va C", 7, "‹y61›"), m("D va E", 6, "‹y62›"), m("F", 4, "‹y63›")])
SV('9.7', 3)
SV('9.8', 3)
SV('9.9', [3, 6])
TUZ('9.9', i1="F dan G ga o'tishda halqa yopiladi: amin tozilat guruhini siqib chiqaradi.", i2="Bu bosqichda reagentning vazifasi — ajralgan kislotani bog'lash. Qaysi reagentlar asos?", kalit=("F → G halqalanishida H reagenti nima vazifani bajaradi?", ["Asos", "Qaytaruvchi", "Oksidlovchi"]))
TUZ('9.10', m("Levobupivakain", 4, "‹y64›\n\n(S)-1-butil-N-(2,6-dimetilfenil)piperidin-2-karboksamid"), i1="G dagi ikkilamchi amin oxirgi bosqichda nima bilan reaksiyaga kirishadi?", i2="1-brombutan aminni alkillaydi; stereomarkazga tegilmaydi.", kalit=("G ning qaysi atomi butillanadi?", ["Piperidin azoti", "Amid azoti", "Karbonil kislorodi"]))
TUZ('9.11', m("Amid", 2, "‹y65›"), i1="Faqat α-NH~2~ hosilaga aylanadi, ε-NH~2~ erkin qoladi.", i2="Ikkala stereomarkazni ham ko'rsating: lizinniki (S) va Mosher kislotasiniki (S).", kalit=("Mosher kislotasi lizin bilan qanday bog' hosil qiladi?", ["Amid", "Murakkab efir", "Imin"]))
TUZ('9.12', t("Mahsulotlar", 2, "Ikkita diastereoizomer|To'rtta diastereoizomer|Ikki enantiomerdan iborat rasemik aralashma|To'rtta birikma: ikkita enantiomer va ikkita diastereoizomer", "Ikkita diastereoizomer"),
    i1="Rasemik lizinda nechta enantiomer bor, kislotada-chi?", i2="(R)-Lys–(S) va (S)-Lys–(S) mahsulotlari bir-birining ko'zgu aksimi?", kalit=("Xiral kislota faqat (S) shaklda bo'lsa, rasemat bilan nechta mahsulot beradi?", ["2", "4", "1"]))
TUZ('9.13', t("Yaroqli usullar", 2, "YaMR spektroskopiyasi|Suyuqlik xromatografiyasi|Mass-spektrometriya|UB-ko'rinadigan spektroskopiya", "YaMR spektroskopiyasi|Suyuqlik xromatografiyasi"),
    i1="Mahsulotlar diastereomerlar: ularning qaysi xossalari farq qiladi?", i2="Massalari bir xil, xromofori ham bir xil. Unda qaysi usullar ularni ajrata oladi?", kalit=("Diastereomerlarning massasi haqida qaysi gap to'g'ri?", ["Bir xil", "Har xil", "Biri ikki barobar katta"]))
TUZ('7.4', i1="Keyingi bosqichda bromid ioni shu uglerodga hujum qiladi. OH guruhi bunga tayyormi?", i2="OH o'rnidan yomon ketadi. Mezil guruhi OH ga ulangach, uning ketishi osonlashadimi yoki qiyinlashadimi?", kalit=("OH guruhi S~N~2 da nega yomon ketadi?", ["OH⁻ kuchli asos", "OH⁻ juda katta", "OH⁻ oksidlovchi"]))
TUZ('7.10', kalit=("Cu⁺ ning nechta d-elektroni bor?", ["10", "9", "8"]))
