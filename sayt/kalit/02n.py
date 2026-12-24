MANBA = "Masalalar va yechimlar bitta manbadan — 34-IChO (Groningen) rasmiy to'plamining o'zbekcha tarjimasidan."
P('1.1', s('ΔG° farqi', 15, 23, 'kJ mol^-1', 3),
 "$K = e^{-\\Delta G^\\circ/RT}$ munosabatidan boshlang.", "$\\Delta G^\\circ_2 - \\Delta G^\\circ_1 = RT\\ln(K_1/K_2)$, $K_1/K_2 = 10^4$.", ("K₁ K₂ dan 10000 marta katta bo'lsa, ΔG° lar farqi qanday?", ["RT·ln(10⁴)", "10⁴·RT", "Nol"]), 'termodinamika, muvozanat')
P('1.2', [s('Hb 1-turi', 10, 3.2, 'mol', 5), s('Hb 2-turi', 5, 1.6, 'mol', 5), s('Hb 3-turi', 5, 2.9, 'mol', 5)],
 "Grafikdan o'pka va mushakdagi to'yinish ulushlarini o'qing.", "Farqni 4 ga ko'paytiring (har bir Hb to'rtta O~2~ biriktiradi).", ("Nega 4 ga ko'paytiriladi?", ["Har bir Hb 4 ta O₂ biriktiradi", "To'rtta zanjir bor", "Tasodifiy"]), 'biokimyo')
P('1.3', t('Nuqsonning sababi', 15, "O~2~ bilan bog'lanish juda kuchsiz|O~2~ bilan bog'lanish juda kuchli|Maksimal kislorod sig'imi juda past|Nuqson uglerod monooksiddan zaharlanish tufayli", "O~2~ bilan bog'lanish juda kuchli"),
 "3-turdagi Hb o'pkada ham to'liq to'yinmaydi, lekin mushakda kislorodni bermaydi.", "Bog'lanish juda kuchli bo'lsa, kislorod to'qimaga o'tmaydi.", None, 'biokimyo')
P('1.4', s('Qoladigan kislorod', 15, 2.72e-3, 'mol s^-1', 2),
 "Qon oqimi 4×10^−4^ m^3^/s, gemoglobin konsentratsiyasi 340 kg/m^3^.", "1.2 dagi natijani (3.2 mol O~2~/mol Hb) ishlating, M(Hb) = 64 kg/mol.", None, 'biokimyo, stexiometriya')
P('1.5', s('Maksimal quvvat', 10, 1088, 'W', 2),
 "Har bir mol kislorodga 400 kJ energiya to'g'ri keladi.", "Quvvat = kislorod oqimi × energiya.", None, 'biokimyo, termokimyo')
P('2.1', m('Oksidlanish darajalari', 15, "| NH~3~ | NO~2~^−^ | NO~3~^−^ |\n|---|---|---|\n| **−3** | **+3** | **+5** |"),
 "Kislorodning darajasi −2, vodorodniki +1.", "Zaryadlar yig'indisi ion zaryadiga teng.", None, 'elementlar kimyosi', taklif=False)
P('2.2', t("O'lchash maksimal yutilishda o'tkazilishining sababi", 15, "Qo'shimchalar xalaqit bermaydi|Sochilgan yorug'likning ulushi bo'lmaydi|O'lchash aniqligi optimal bo'ladi|Bu mulohazalarning hech biri emas", "O'lchash aniqligi optimal bo'ladi"),
 "Maksimum atrofida yutilish to'lqin uzunligiga kam bog'liq.", "Shu sababli kichik to'lqin uzunligi xatosi natijaga kam ta'sir qiladi.", None, 'spektroskopiya')
P('2.3', s('A', 15, 0.50, '', 2),
 "Asbobga 5 % sochilgan yorug'lik tushadi: $I_s = 0.05I_0$.", "$A = \\log\\dfrac{I_0}{I + I_s}$, bunda $I = 0.95I_0\\cdot10^{-\\varepsilon cl}$.", ("Sochilgan yorug'lik o'lchangan optik zichlikni qanday o'zgartiradi?", ["Kamaytiradi", "Oshiradi", "Ta'sir qilmaydi"]), 'spektroskopiya')
P('2.4', [s('m (qiyalik)', 10, 0.176, '', 2), s('b (kesma)', 5, 0.003, '', 20)],
 "Kalibrlash grafigini chizing.", "Eng kichik kvadratlar: tuzatilgan A = 0.1769c + 0.0015.", None, 'analitik kimyo')
P('2.5', s('Nitrit azoti', 15, 1.55, 'ppm', 3),
 "2.000 cm li kyuvetadagi o'rtacha optik zichlik 0.558.", "Uni 1.000 cm ga keltirib, kalibrlash tenglamasiga qo'ying.", None, 'analitik kimyo')
P('3.1', m('Gidroliz mahsulotlari', 15, "Inulinning kislotali gidrolizida glikozid bog'lar uziladi va **fruktoza** (hamda zanjir oxiridagi glyukoza) hosil bo'ladi — tuzilishlar rasmiy yechim rasmida."),
 "Inulin — fruktoza qoldiqlaridan tuzilgan polisaxarid.", "Glikozid bog' kislota ta'sirida gidrolizlanadi.", ("Inulin qaysi monosaxariddan tuzilgan?", ["Fruktoza", "Glyukoza", "Galaktoza"]), 'biokimyo, organik kimyo', taklif=False)
P('3.2', t("Eng mos nishonlangan suv", 15, "H~2~^17^O|^2^H~2~O|^2^H~2~^17^O|Ularning hech biri", "H~2~^17^O"),
 "Gidrolizda kislorod atomi qaysi mahsulotga o'tishini kuzatish kerak.", "Vodorod nishoni almashinish tufayli yo'qoladi, kislorod esa qoladi.", ("Nega ²H₂O yaramaydi?", ["Vodorod tez almashinadi", "U qimmat", "U radioaktiv"]), 'biokimyo, izotoplar')
P('3.3', m('Fischer proyeksiyalari', 30, "Fruktoza (**F**), sorbit (**S**) va mannit (**M**) ning Fischer proyeksiyalari rasmiy yechim rasmida. Fruktozani gidrogenlashda **mannit : sorbit = 7 : 3** selektivlik kuzatiladi."),
 "Fruktozaning C-2 keto guruhi qaytarilganda yangi stereomarkaz hosil bo'ladi.", "Shuning uchun ikki epimer spirt — mannit va sorbit — hosil bo'ladi.", None, 'stereokimyo, biokimyo', taklif=False)
P('3.4', [s('Mannit (M)', 5, 7.00, 'mol', 1), s('Sorbit (S)', 5, 3.00, 'mol', 35)],
 "10 mol fruktozadan boshlang.", "Selektivlik 7 : 3.", None, 'stexiometriya')
P('3.5', s("Cho'kmaga tushadigan M", 30, 6.27, 'mol', 2),
 "Mannitning bir qismi eritmada qoladi.", "$M_{cho'kkan} = 7.00 - 0.73 = 6.27$ mol (reaksiyaga sarflangan suv ham hisobga olinadi).", None, 'muvozanat, stexiometriya', taklif=False,
 yechim="Eritmada qolgan mannit miqdori uning eruvchanligidan hisoblanadi: reaksiyaga sarflangan suvni ham hisobga olib, eritmada 0.73 mol mannit qoladi.\n\n$$M_{\\text{cho'kkan}} = 7.00 - 0.73 = 6.27\\ \\mathrm{mol}$$\n\n**30 ball** (reaksiyaga sarflangan suv e'tiborga olinmasa, −25 ball).\n\n*[Bu bandning yechimi manbada oldingi band matni ichida berilgan.]*")
P('4.1', [s('n[CO, β]', 8, 1500, 'mol s^-1', 1), s('n[H~2~, β]', 7, 4500, 'mol s^-1', 1)],
 "Metanol hosil bo'lish reaksiyasining stexiometriyasidan boshlang.", "$n[\\mathrm{CO}, \\beta] = \\tfrac32 n[\\mathrm{CH_3OH}, \\gamma]$; H~2~ undan uch marta ko'p.", None, 'stexiometriya')
P('4.2', [s('n[CO, γ]', 10, 500, 'mol s^-1', 1), s('n[H~2~, γ]', 10, 2500, 'mol s^-1', 1)],
 "γ nuqtada reaksiyaga kirishmagan gazlar qoladi.", "CO: 1500 − 1000; H~2~: 4500 − 2×1000.", None, 'stexiometriya')
P('4.3', [s('n[CH~4~, α]', 8, 1500, 'mol s^-1', 1), s('n[H~2~O, α]', 7, 1500, 'mol s^-1', 1)],
 "Metanning suv bug'i bilan riforming reaksiyasini yozing.", "CH~4~ + H~2~O → CO + 3H~2~.", None, 'stexiometriya')
P('4.4', m('Parsial bosimlar', 10, "$$p_i = p\\,\\dfrac{n_i}{n_{jami}}$$\n\nγ nuqtadagi oqimlardan (CO 500, H~2~ 2500, CH~3~OH 1000 mol/s) har bir komponentning parsial bosimi hisoblanadi."),
 "Dalton qonunini qo'llang.", "Mol ulushini umumiy bosimga ko'paytiring.", None, 'gaz qonunlari', taklif=False)
P('4.5', [s('$K_p$', 15, 5.12e-4, '', 3), s('T', 10, 630, 'K', 3)],
 "$K_p = \\dfrac{p(\\mathrm{CH_3OH})}{p(\\mathrm{CO})\\,p(\\mathrm{H_2})^2}$.", "Hisoblangan $K_p$ ni grafikdan harorat o'qiga ko'chiring.", None, 'muvozanat, termodinamika')
P('5.1', m('Varaqlar tuzilishi', 20, "PPTA zanjirlari **vodorod bog'lari** orqali tekis varaqlar hosil qiladi (uchta zanjir chizilsa yetarli); tuzilish rasmiy yechim rasmida.\n\nMuvozanat: C + A ⇌ Am + H~2~O, bunda C — istalgan –CO~2~H guruhi, A — istalgan –NH~2~ guruhi, Am — amid guruhi."),
 "Amid guruhlari orasida qanday o'zaro ta'sir bor?", "N–H···O=C vodorod bog'lari zanjirlarni bog'laydi.", ("Aramid zanjirlarini nima bog'laydi?", ["Vodorod bog'lari", "Kovalent bog'lar", "Ion bog'lar"]), 'polimerlar kimyosi', taklif=False)
P('5.2', s('Konversiya darajasi p', 30, 0.998, '', 0.2),
 "Carothers tenglamasi: $\\overline{P}_n = \\dfrac{1}{1-p}$.", "$500 = \\dfrac{1}{1-p}$.", None, 'polimerlar kimyosi')
P('5.3', m('Sintez varianti', 25, "To'g'ri variantlar: **b** (2-reaksiya — dikislota xlorangidridi, 15 ball) va **c** (3-reaksiya — dimetil efiri, 10 ball)."),
 "Polikondensatsiyada yuqori molekulyar massa olish uchun reaksiya to'liq borishi kerak.", "Kislota xlorangidridi eng faol atsillovchi vosita.", ("Qaysi hosila eng faol atsillovchi?", ["Kislota xlorangidridi", "Efir", "Amid"]), 'polimerlar kimyosi', taklif=False)
P('5.4', m('Aramid va zanjir uzunligi', 20, "**(a)** 4-aminobenzoy kislotadan hosil bo'ladigan aramidning tuzilishi (n = 4) rasmiy yechim rasmida — 10 ball.\n\n**(b)** Muvozanatdagi o'rtacha zanjir uzunligi hisobi rasmiy yechimda keltirilgan."),
 "Bu — AB tipidagi monomer: bir molekulada ham amin, ham kislota guruhi bor.", "Shuning uchun stexiometrik nisbat avtomatik ta'minlanadi.", None, 'polimerlar kimyosi', taklif=False)
P('6.1', [s('A uchun stereoizomerlar soni', 10, 2, ''), m('B uchun', 10, "**B** trialkilfosfat uchun stereoizomerlar soni rasmiy yechimda (R = n-C~17~H~35~ bo'lgan tuzilish bilan birga) keltirilgan.")],
 "Molekuladagi stereomarkazlarni sanang.", "Bitta stereomarkaz ikkita stereoizomer beradi.", ("Bitta stereomarkazli molekulada nechta stereoizomer bor?", ["2", "4", "1"]), 'stereokimyo', taklif=False)
P('6.2', s('H~c~ protoniga mos signal raqami', 20, 1, ''),
 "Kimyoviy siljishlar jadvalidan foydalaning.", "H~c~ eng kuchsiz maydonda (eng katta δ) rezonanslanadi.", None, 'YaMR')
P('6.3', s('$a_0$(min)', 10, 0.213, 'nm^2', 2),
 "Juda katta n da dumlararo o'zaro ta'sirlar bosh guruhlarning itarilishidan ustun keladi.", "$a_0(\\mathrm{min}) = V/l_c$.", None, 'kolloid kimyosi')
P('6.4', m('Grafik', 20, "$k_1$ ning [DDAC] ga bog'liqligi: cvc (kritik vezikula konsentratsiyasi) gacha deyarli o'zgarmaydi, so'ng keskin ortadi va $c_1$ dan yuqorida **o'zgarmas** bo'lib qoladi (egri chiziq rasmiy yechim rasmida).\n\n(cvc ko'rsatilmasa −5; $c_1$ dan yuqorida o'zgarmas bo'lmasa −15 ball.)"),
 "Vezikulalar faqat ma'lum konsentratsiyadan keyin hosil bo'ladi.", "Barcha substrat bog'langandan keyin tezlik to'yinadi.", ("cvc nimani bildiradi?", ["Kritik vezikula konsentratsiyasini", "Konsentratsiya chegarasini", "Hajmni"]), 'kolloid kimyosi, kinetika', taklif=False)
P('6.5', t('Kataliz sababi', 20, "Dekarboksillanishni vezikula sirtiga bog'langan Cl^−^ ionlari katalizlaydi|Vezikulaga bog'langan 6-NBIC ning o'tish holati barqarorlashadi|Organik mahsulot vezikulalarga kuchliroq bog'lanadi|Hech biri",
 "Vezikulaga bog'langan 6-NBIC ning o'tish holati barqarorlashadi"),
 "Kataliz o'tish holati energiyasini pasaytiradi.", "Vezikula sirti qutbli o'tish holatini barqarorlashtiradi.", None, 'kataliz, kolloid kimyosi')
P('7.1', [s("GSH dagi aminokislota qoldiqlari soni", 10, 3, ''), m('Aminokislotalar', 12, "**Glutamat (Glu), sistein (Cys) va glitsin (Gly)**; xiral markazlar yulduzcha bilan belgilanadi (glitsinda xiral markaz yo'q). Tuzilishlar rasmiy yechim rasmida.")],
 "GSH — tripeptid.", "Uning nomi γ-glutamilsisteinilglitsin.", ("Glutationda nechta aminokislota bor?", ["3", "2", "4"]), 'biokimyo', taklif=False)
P('7.2', [m('YaMR signallari', 18, "| Signal | 1 | 2 | 3 | 4/5 | 6 | 7 |\n|---|---|---|---|---|---|---|\n| Proton | OH | NH | CH | CH~2~ | CH~2~ | CH~3~ |"), s("Proton bilan bog'lanmagan uglerodlar soni", 8, 3, ''), m('A ning tuzilishi', 20, "**A** — akrilonitrilning glutation bilan birikishidan hosil bo'lgan merkapturat kislota (atsetillangan sistein hosilasi, yon zanjirda –CH~2~CH~2~CN); tuzilish rasmiy yechim rasmida.")],
 "Eng kuchsiz maydondagi signallar almashinuvchi protonlarga (OH, NH) tegishli.", "Karbonil va nitril uglerodlarida proton yo'q.", ("Nitril uglerodida proton bormi?", ["Yo'q", "Bitta", "Ikkita"]), 'YaMR, biokimyo', taklif=False)
P('7.3', t("Yangi mevalarning foydasi sababi", 15, "chunki C vitamini GSH bilan kompleks hosil qiladi|chunki C vitamini elektrofil birikmalar bilan reaksiyaga kirishadi|chunki C vitamini oksidlangan glutationni qayta tiklaydi|hech biri",
 "chunki C vitamini oksidlangan glutationni qayta tiklaydi"),
 "Askorbin kislota oksidlovchilar bilan reaksiyaga kirishib degidroaskorbin kislotaga aylanadi.", "Demak u qaytaruvchi vazifasini bajaradi.", None, 'biokimyo')
P('8.1', m('Termokimyoviy sikl', 10, "$$\\mathrm{(CeBr_3)_{panjara}} \\xrightarrow{-H_l} \\mathrm{Ce^{3+} + 3Br^-} \\xrightarrow{+H_e} \\mathrm{(CeBr_3)_{molekula}}$$\n\nDemak $H_s = -H_l + H_e$."),
 "Sublimatsiyani ikki bosqichga ajrating.", "Avval panjarani buzing, so'ng molekula hosil qiling.", None, 'termokimyo', taklif=False)
P('8.2', s('$H_s$(CeBr~3~)', 20, 718, 'kJ mol^-1', 1),
 "Panjara energiyasini Kapustinskiy tipidagi formuladan hisoblang.", "$H_l = -\\dfrac{139\\cdot3\\cdot1\\cdot2.985}{0.297}\\cdot\\ldots$", None, 'termokimyo', taklif=False)
P('8.3', m('Sikl bosqichlari', 25, "1-bosqich: (CsCeBr~4~)~panjara~ → Cs^+^ + CeBr~4~^−^\n\n2-bosqich: CeBr~4~^−^ → Ce^3+^ + 4Br^−^\n\n3-bosqich: Ce^3+^ + 3Br^−^ → (CeBr~3~)~molekula~\n\n4-bosqich: Cs^+^ + Br^−^ → (CsBr)~molekula~\n\nJami: (CsCeBr~4~)~panjara~ → (CeBr~3~)~molekula~ + (CsBr)~molekula~"),
 "Kompleks anionni ionlarga ajrating, so'ng molekulalarni yig'ing.", "Bosqichlar tartibi almashishi mumkin.", None, 'termokimyo', taklif=False)
P('8.4', [s('$H_1$', 8, 358, 'kJ mol^-1', 2), s('$H_{jami}$', 17, 461, 'kJ mol^-1', 2)],
 "Har bir bosqich entalpiyasini alohida hisoblang.", "$H_{jami} = 358 + 3543 - 3092 - 348$.", None, 'termokimyo', taklif=False)
P('8.5', t('Xulosa', 5, "CsBr qo'shish teskari natija beradi|CsBr qo'shish hech qanday ta'sir ko'rsatmaydi|CsBr qo'shish foydali|Bu ma'lumotlardan aniq javob berib bo'lmaydi", "CsBr qo'shish foydali"),
 "CsCeBr~4~ ning sublimatsiya entalpiyasi CeBr~3~ nikidan kichikroq.", "Demak bug' bosimi ortadi — lampa yaxshiroq ishlaydi.", None, 'termokimyo')
P('9.1', m('Yoqut spektri', 20, "Yoqutning yutilish spektri — ko'k va sariq-yashil sohada ikkita keng yutilish polosasi bo'lgan, qizil sohada esa o'tkazuvchan spektr (rasmiy yechim rasmida belgilangan)."),
 "Yoqut qizil rangda ko'rinadi.", "Demak qizil nur yutilmaydi, ko'k va yashil yutiladi.", ("Qizil ko'rinadigan modda qaysi nurni yutadi?", ["Ko'k va yashil", "Qizil", "Infraqizil"]), 'spektroskopiya', taklif=False)
P('9.2', s('Cr^3+^ ionlari soni', 20, 3.68e20, 'ion', 3),
 "Sterjen hajmi $\\pi r^2 l$ = 15.79 cm^3^.", "Zichlik va Cr~2~O~3~ ulushidan mollarni toping.", None, 'stexiometriya')
P('9.3', m('Orbitallar taqsimoti', 20, "| d~x²−y²~ | d~yz~ | d~z²~ | d~xz~ | d~xy~ |\n|---|---|---|---|---|\n| e~g~ | t~2g~ | e~g~ | t~2g~ | t~2g~ |"),
 "Oktaedrik maydonda ligandlar o'qlar bo'ylab yaqinlashadi.", "O'qlar bo'ylab yo'nalgan orbitallar kuchliroq itariladi — ular e~g~.", ("Qaysi orbitallar e_g ga kiradi?", ["d(z²) va d(x²−y²)", "d(xy), d(yz), d(xz)", "Hammasi"]), 'kompleks birikmalar', taklif=False)
P('9.4', m('Elektronlar taqsimoti', 20, "Cr^3+^ (d^3^) uchun: uchala t~2g~ orbitalda bittadan elektron, **spinlari parallel** (Hund qoidasi); e~g~ orbitallari bo'sh."),
 "Cr^3+^ da nechta d-elektron bor?", "Hund qoidasiga ko'ra avval har bir orbitalga bittadan.", ("Cr³⁺ da nechta d-elektron bor?", ["3", "6", "4"]), 'kompleks birikmalar', taklif=False)
P('9.5', t('Magnit ta\'siri', 20, "Magnit yoqutni tortadi (yoqut pastga siljiydi)|Magnit yoqutga ta'sir qilmaydi|Magnit yoqutni itaradi|Tebratuvchi ta'sir", "Magnit yoqutni tortadi (yoqut pastga siljiydi)"),
 "Cr^3+^ da uchta juftlashmagan elektron bor.", "Juftlashmagan elektronli modda paramagnit.", ("Paramagnit modda magnitga qanday ta'sir qiladi?", ["Tortiladi", "Itariladi", "Befarq"]), 'magnit xossalari')
P('10.1', m('Elektrod reaksiyalari', 25, "Manfiy elektrod: Pb(q) + HSO~4~^−^ → PbSO~4~(q) + H^+^ + 2e^−^\n\nMusbat elektrod: PbO~2~(q) + 3H^+^ + HSO~4~^−^ + 2e^−^ → PbSO~4~(q) + 2H~2~O"),
 "Ikkala elektrodda ham PbSO~4~ hosil bo'ladi.", "Elektrolit — sulfat kislota.", None, 'elektrokimyo', taklif=False)
P('10.2', m('Elektrod reaksiyalari', 25, "Manfiy elektrod: Li(q) → Li^+^ + e^−^\n\nMusbat elektrod: Li^+^ + e^−^ + LiMn~2~O~4~(q) → Li~2~Mn~2~O~4~(q)"),
 "Litiy ioni musbat elektrodga kiritiladi (interkalatsiya).", "Shpinel tuzilishi litiyni qabul qiladi.", ("Razryadlanishda Li⁺ qayerga boradi?", ["Musbat elektrodga", "Elektrolitga", "Manfiy elektrodga"]), 'elektrokimyo', taklif=False)
P('10.3', [s('Li ionlari soni', 10, 4, ''), s('Mn ionlari soni', 10, 6, '')],
 "Shpinel tuzilishida kationlar tetraedrik va oktaedrik bo'shliqlarni egallaydi.", "Elementar yacheykadagi tugunlarni sanang.", None, 'kristallokimyo')
P('10.4', s("Qo'rg'oshin-kislotali akkumulyatorli avtomobilning qo'shimcha og'irligi", 20, 1063.2, 'kg', 2),
 "Benzinli avtomobil 500 km yurish uchun 50 kWh ekvivalent energiya sarflaydi.", "Shu energiyani beradigan akkumulyator massasini hisoblang va benzin baki massasini ayiring.", None, 'elektrokimyo, stexiometriya', taklif=False)

# ---- tekshiruv tuzatmalari ----
TUZ('1.1', [s('ΔG° farqi', 25, 23, 'kJ mol^−1^', 3)], rub=[(10, "K va ΔG° orasidagi bog'lanish ikkala reaksiya uchun yozilgan"), (10, "ΔG° farqi RT ln(K~1~/K~2~) ko'rinishida"), (5, "Son: 23 kJ mol^−1^")])
TUZ('1.2', [s('Hb 1-turi', 15, 3.2, 'mol', 5), s('Hb 2-turi', 5, 1.6, 'mol', 5), s('Hb 3-turi', 5, 2.9, 'mol', 5)],
    rub=[(10, "4 ko'paytuvchisi to'g'ri"), (5, "1-tur uchun to'g'ri ulush"), (5, "2-tur uchun to'g'ri ulush"), (5, "3-tur uchun to'g'ri ulush")])
SV('1.3', 2)
TUZ('1.3', i1="2-egri chiziqni mushakdagi kislorod bosimida (2 kPa) 1-egri chiziq bilan solishtiring.", i2="Gemoglobin kislorodni faqat olishi emas, to'qimada berishi ham kerak.")
TUZ('1.4', [s("Qoladigan kislorod", 25, 2.72e-3, 'mol s^−1^', 2)], rub=[(25, "To'liq hisob; har bir tushirib qoldirilgan ko'paytuvchi uchun −10 ball")])

SV('2.2', 3)
TUZ('2.3', [s('A', 20, 0.50, '')], rub=[(5, "I~s~ = 0.05 I~0~"), (5, "A = log[I~0~/(I + I~s~)]"), (5, "I = 0.95 I~0~ · 10^−εcl^"), (5, "Yakuniy qiymat")])
TUZ('2.4', [s('m (qiyalik)', 15, 0.176, 'ppm^−1^', 1), s('b (kesma)', 10, 0.003, '')],
    i2="Avval ikkala standart qiymatidan nazorat eritma qiymatini ayiring, so'ng qiyalik ΔA/Δc ni toping.",
    rub=[(5, "Qiyalik formulasi"), (5, "Tuzatilgan optik zichliklar to'g'ri"), (5, "m hisoblangan"), (10, "b hisoblangan")])
TUZ('2.5', [s('Nitrit azoti, ppm', 20, 1.55, 'ppm', 1), s('Nitrit azoti, μg mL^−1^', 5, 1.55, 'μg mL^−1^', 1)],
    rub=[(5, "2.000 cm li kyuvetadagi o'rtacha optik zichlik"), (5, "1.000 cm ga o'tkazilgan"), (10, "c (ppm) hisoblangan"), (5, "μg mL^−1^ dagi qiymat")])

TUZ('3.1', [t("Eng ehtimolli uzilish", 15, "A|B|C|D", "B")], i1="Glikozid bog'ning qaysi C–O bog'i uzilsa, barqarorroq karbokation hosil bo'ladi?", i2="Anomer uglerodda hosil bo'ladigan musbat zaryadni halqadagi kislorod barqarorlashtiradi.",
    kalit=("Qaysi karbokation barqarorroq?", ["Qo'shni kislorod rezonans bilan barqarorlashtiradigan", "Birlamchi CH~2~^+^", "Zaryadi hech narsa bilan barqarorlanmagan"]),
    yechim="‹y32 b44›\n\n**To'g'ri javob: B** — **15 ball**")
TUZ('3.3', [m("Fruktoza (F)", 10, "Fruktoza (chapdagi **F**): C2 da C=O; C3 — HO chapda; C4, C5 — OH o'ngda."),
            m("Sorbit (S)", 10, "Sorbit (**S**): C2 — OH o'ngda, C3 — chapda, C4 va C5 — o'ngda."),
            m("Mannit (M)", 10, "Mannit (**M**): C2 va C3 — OH chapda, C4 va C5 — o'ngda. Uchala proyeksiya (F → S + M):\n\n‹y33 b45›")])
TUZ('3.4', [s('Mannit (M)', 5, 7.0, 'mol'), s('Sorbit (S)', 5, 4.0, 'mol')], i1="Inulindan necha mol fruktoza va necha mol glyukoza chiqishini sanang.", i2="Glyukoza ham gidrogenlanadi — uning mahsulotini hisobdan tashlab qo'ymang.")
TUZ('3.5', i2="Gidrolizga sarflangan suvni 2.00 kg dan ayiring, so'ng eritmada qoladigan mannitni eruvchanlikdan toping.")

TUZ('4.4', [s('p(CH~3~OH)', 15, 2.5, 'MPa', 1), s('p(CO)', 5, 1.25, 'MPa', 1), s('p(H~2~)', 5, 6.25, 'MPa', 1)])
TUZ('4.5', [s('$K_p$', 15, 5.12e-4, '', 2), s('T', 10, 630, 'K', 1.6)])

TUZ('5.1', [m('Varaqlar tuzilishi', 20, "Uchta parallel zanjir; qo'shni zanjirlar N–H···O=C vodorod bog'lari bilan bog'langan.\n\n‹y37 b50›")],
    rub=[(20, "To'liq tuzilish; faqat 2 ta zanjir −10, faqat bitta vodorod bog' −10, vodorod bog' azotga chizilsa — ballning yarmi")])
TUZ('5.3', [t('Amalga oshadigan reaksiyalar', 25, ["1-reaksiya (dikislota, 25 °C, dietil efir)", "2-reaksiya (dixlorangidrid, asos)", "3-reaksiya (dimetil efir, 120 °C)", "4-reaksiya (di-tert-butil efir, 30 °C)"],
    ["2-reaksiya (dixlorangidrid, asos)", "3-reaksiya (dimetil efir, 120 °C)"])], rub=[(15, "2-reaksiya belgilangan"), (10, "3-reaksiya belgilangan")])
TUZ('5.4', [m('(a) Aramid tuzilishi (n = 4)', 10, "‹y39 b52›"), s('(b) O\'rtacha zanjir uzunligi', 15, 25, '')], rub=[(10, "(a) tuzilish"), (10, "(b) K ifodasi to'g'ri"), (5, "(b) P~n~ to'g'ri")])

TUZ('6.1', [s('(a) A uchun stereoizomerlar soni', 10, 2, ''), s('(b) B uchun stereoizomerlar soni', 10, 4, '')], i1="Har bir molekuladagi stereomarkazlarni sanang; fosfor atomiga ham e'tibor bering.", i2="B da fosfordagi to'rtta guruhni solishtiring.",
    kalit=("To'rt xil guruhli fosfat fosfori stereomarkaz bo'la oladimi?", ["Ha", "Yo'q, faqat uglerod bo'la oladi", "Faqat zaryadlangan bo'lsa"]))
TUZ('6.3', [s('$a_0$(min)', 20, 0.213, 'nm^2^', 2)], rub=[(10, "a~0~ = V/l~c~ va n → katta chegarasi"), (10, "Javob 0.213 nm^2^")])
TUZ('6.4', [m('Grafik', 20, "k~1~ cvc gacha past qiymatda (suvdagidek) turadi, cvc dan c~1~ gacha ortadi, c~1~ dan yuqorida o'zgarmas (logarifmik shkala).\n\n‹y45 b55›")],
    rub=[(20, "To'g'ri grafik; cvc ko'rsatilmasa −5, c~1~ dan yuqorida o'zgarmas bo'lmasa −15")])
SV('6.5', 2, ball=20)
TUZ('6.5', i1="Suvda yaxshi solvatlangan karboksilat bilan qutbsiz muhitga yaqin joydagi karboksilatni solishtiring.", i2="Boshlang'ich anionni nima barqarorlashtirishi va vezikulada bu barqarorlik nima bo'lishini o'ylang.")

TUZ('7.1', [s('(a) Aminokislota qoldiqlari soni', 10, 3, ''), m('(b) Aminokislotalar tuzilishi', 24, "Glitsin, sistein va glutamin kislota; sistein va glutamin kislotaning α-uglerodi xiral (*).\n\n‹y47 b57›")],
    kalit=("Glutationda glutamin kislota qaysi karboksil guruhi orqali bog'langan?", ["Yon zanjirdagi (γ) karboksil", "α-karboksil", "Bog'lanmagan, tuz hosil qilgan"]), i2="Amid bog'larini gidrolizlab, bo'laklarni alohida yozing.")
TUZ('7.2', [m('(a) YaMR signallari', 18, "| Signal | 1 | 2 | 3 | 4/5 | 6 | 7 |\n|---|---|---|---|---|---|---|\n| Proton | OH | NH | CH | CH~2~ | CH~2~ | CH~3~ |"),
            s('(b) Protonsiz uglerod atomlari soni', 8, 3, ''), m('(c) A ning tuzilishi', 25, "N-atsetil-S-(2-sianetil)sistein.\n\n‹y49 b58›")],
    rub=[(18, "(a) har bir to'g'ri signal uchun 3 ball"), (8, "(b) 8 yoki 0"), (25, "(c) tuzilish; atsetil yoki –CH~2~CH~2~CN bo'lmasa jarima")])
SV('7.3', 3)
TUZ('7.3', yechim="‹y50 b59›\n\n**To'g'ri javob:** C vitamini oksidlovchilarni yo'qotadi va GSH ning nomaqbul darajada kamayib ketishining oldini oladi.\n\n**15 ball** [Tarjimon izohi: yechim betida \"20 yoki 0\" deb yozilgan, ball jadvalida esa 15 ball.]", i1="Vitamin C bu sxemada oksidlovchimi yoki qaytaruvchimi?", i2="Oksidlovchilar GSH bilan ham reaksiyaga kirishishini eslang.")

TUZ('8.2', [s('$H_s$(CeBr~3~)', 25, 718, 'kJ mol^−1^', 1)], i1="Panjara energiyasini va gaz holatidagi molekula energiyasini Born–Landé formulasidan alohida hisoblang.", i2="Molekulada Ce–Br tortishishlari bilan birga uchta Br–Br itarilishi ham bor.",
    rub=[(8, "H~l~"), (14, "H~e~"), (3, "H~s~; har bir xato uchun −3 ball")])
TUZ('8.4', [s('$H_1$', 8, 358, 'kJ mol^−1^', 1), s('$H_2$', 12, 3543, 'kJ mol^−1^', 1), s('$H_3$', 5, -3092, 'kJ mol^−1^', 1), s('$H_4$', 5, -348, 'kJ mol^−1^', 1), s('$H_{jami}$', 5, 461, 'kJ mol^−1^', 1)],
    i2="Tetraedrda markazdan uchgacha masofa Ce–Br radiuslari yig'indisiga teng; Br–Br qirrasini 1.633 nisbatdan toping.")
SV('8.5', 3)
TUZ('8.5', i1="Ikki modda uchun hisoblangan sublimatsiya entalpiyalarini solishtiring.", i2="Kichikroq sublimatsiya entalpiyasi bug' bosimiga qanday ta'sir qilishini kirish matnidan eslang.")

TUZ('9.1', [t('Yoqut spektri', 20, ["(1)", "(2)", "(3)", "(4)"], "(4)")], yechim="‹y52 b64›\n\n**Javob: (4)** — **20 ball**")
TUZ('9.3', [t("e~g~ guruhiga kiradigan orbitallar (qolganlari t~2g~)", 20, ["d~z²~", "d~xy~", "d~yz~", "d~x²−y²~", "d~xz~"], ["d~z²~", "d~x²−y²~"])],
    kalit=("Oktaedrda ligandlar qayerda joylashadi?", ["Koordinata o'qlari bo'ylab", "O'qlar orasida", "Faqat xy tekisligida"]))
TUZ('9.4', [m('Elektronlar taqsimoti', 20, "Uchala t~2g~ orbitalda bittadan elektron, spinlari parallel; e~g~ bo'sh.\n\n‹y54 b65›")], rub=[(10, "To'g'ri holat"), (10, "To'g'ri spin")])
SV('9.5', 1)

TUZ('10.1', [m('Manfiy elektrod', 10, "Pb(q) + HSO~4~^−^ → PbSO~4~(q) + H^+^ + 2e^−^"), m('Musbat elektrod', 15, "PbO~2~(q) + 3H^+^ + HSO~4~^−^ + 2e^−^ → PbSO~4~(q) + 2H~2~O")])
TUZ('10.2', [m('Manfiy elektrod', 10, "Li(q) → Li^+^ + e^−^"), m('Musbat elektrod', 15, "Li^+^ + e^−^ + LiMn~2~O~4~(q) → Li~2~Mn~2~O~4~(q)")])
TUZ('10.3', [s('Li^+^ ionlarining koordinatsion soni', 10, 4, ''), s('Mn ionlarining koordinatsion soni', 10, 6, '')])
TUZ('10.4', [s("(a) Qo'rg'oshin-kislotali akkumulyator: qo'shimcha og'irlik", 20, 1063.2, 'kg', 2), s("(b) Litiyli akkumulyator: qo'shimcha og'irlik", 10, 322.2, 'kg', 2)],
    i2="Akkumulyator massasini energiya zichligidan toping va bak bilan yoqilg'i massasini ayiring; litiyli akkumulyator uch marta yengil.")

# teglar ruxsat etilgan ro'yxatdan
for r, tg in {'8.1': 'termodinamika, kristallar va qattiq jism', '8.2': 'termodinamika, kristallar va qattiq jism', '8.3': 'termodinamika', '8.4': 'termodinamika, kristallar va qattiq jism', '8.5': 'termodinamika',
              '9.1': 'spektroskopiya, koordinatsion kimyo', '9.3': 'koordinatsion kimyo', '9.4': 'koordinatsion kimyo', '9.5': 'koordinatsion kimyo', '10.3': 'kristallar va qattiq jism', '10.4': 'elektrokimyo, stexiometriya'}.items():
    TUZ(r, teg=tg)

TUZ('2.1', [s("NH~3~ da N ning oksidlanish darajasi", 5, -3, ''), s("NO~2~^−^ da N ning oksidlanish darajasi", 5, 3, ''), s("NO~3~^−^ da N ning oksidlanish darajasi", 5, 5, '')])
TUZ('2.3', s('A', 20, 0.54, '', 10))
