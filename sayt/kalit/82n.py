MANBA = "Yechimlar — 14-IChO (Stokgolm, 1982) rasmiy yechimlarining o'zbekcha tarjimasi (A. Sirota to'plami, I qism)."
BALL_RASMIY = False

# 1-masala
def _test(r, i1, i2, kalit, teg, n):
    P(r, t("To'g'ri variant", 1, ["x", "y"], "x"), i1, i2, kalit, teg)
    SV(r, n, nomi="To'g'ri variant")
_test('1.a', "Koordinatsion birikma nomida avval qaysi qism aytiladi va NH~3~ ligand qanday ataladi?",
  "Kompleks kation nomi (ligandlar soni, ligand, metall va uning oksidlanish darajasi), so'ng tashqi sfera anioni.",
  ("Ligand sifatidagi NH~3~ nomi qaysi?", ["ammin", "ammoniy", "amino"]), "koordinatsion kimyo", 3)
_test('1.b', "Asosiy funksional guruhni toping: u raqamlashni boshlab beradi.",
  "Aldegid uglerodi C1 bo'ladi; shundan boshlab OH va Br o'rinlarini sanang.",
  ("Zanjir raqamlashi qaysi ugleroddan boshlanadi?", ["CHO guruhi uglerodidan", "CH~3~ guruhidan", "Br bog'langan ugleroddan"]), "tuzilish va bog'lanish", 2)
_test('1.c', "Bufer pH = pK~a~ atrofida eng yaxshi ishlaydi.",
  "Har bir juftlikdagi kislotaning pK~a~ qiymatini eslang va 9 ga eng yaqinini tanlang.",
  ("Bufer uchun qaysi shart eng muhim?", ["pK~a~ kerakli pH ga yaqin", "Kislota iloji boricha kuchli", "Tuz suvda yomon eriydi"]), "kislota-asos muvozanati", 2)
_test('1.d', "Har bir muhitda sanab o'tilgan ionlar birga eritmada qola oladimi?",
  "Fosfatlarning eruvchanligini va amfoter gidroksidlar hamda ammiakli komplekslarni eslang.",
  ("Qaysi ion amfoter gidroksid hosil qilib, ortiqcha ishqorda eriydi?", ["Al^3+^", "Mg^2+^", "Ba^2+^"]), "eritmalar, elementlar kimyosi", 5)
P('1.e', m("Tenglashtirilgan tenglama", 1, "H~3~AsO~4~ + 4 Zn + 8 H^+^ → AsH~3~ + 4 Zn^2+^ + 4 H~2~O"),
  "Mishyakning oksidlanish darajasi qanchadan qanchaga o'zgaradi?", "Elektron balansini tuzing, so'ng kislorodni suv, vodorodni H^+^ bilan tenglang.",
  ("Bitta As atomi nechta elektron qabul qiladi?", ["8 ta", "5 ta", "3 ta"]), "stexiometriya, elektrokimyo")
_test('1.f', "Kuchsiz kislota uchun protoliz darajasi K~a~ va konsentratsiya orqali topiladi.", "α ≈ √(K~a~/c); natijani foizda ifodalang.",
  ("Qaysi ifoda to'g'ri?", ["α ≈ √(K~a~/c)", "α ≈ K~a~/c", "α ≈ √(K~a~·c)"]), "kislota-asos muvozanati", 3)
_test('1.g', "Yodid konsentratsiyasi bilan Pb^2+^ konsentratsiyasi qanday bog'langan? Berilgan sondagi daraja ko'rsatkichiga ham e'tibor bering (izohni o'qing).",
  "[Pb^2+^] = [I^−^]/2; K~sp~ = [Pb^2+^][I^−^]^2^.",
  ("To'yingan PbI~2~ eritmasida qaysi tenglik o'rinli?", ["[Pb^2+^] = [I^−^]/2", "[Pb^2+^] = [I^−^]", "[Pb^2+^] = 2[I^−^]"]), "muvozanat, eritmalar", 3)
_test('1.h', "Yonish tenglamasini yozing va Gess qonunini qo'llang.", "ΔH = Σ ΔH~f~(mahsulotlar) − Σ ΔH~f~(boshlang'ich moddalar); kislorod uchun ΔH~f~ = 0.",
  ("1 mol CH~3~COOH yonganda nima hosil bo'ladi?", ["2 mol CO~2~ va 2 mol H~2~O", "2 mol CO~2~ va 4 mol H~2~O", "1 mol CO~2~ va 2 mol H~2~O"]), "termodinamika", 2)
_test('1.i', "Har bir gazning muvozanatdagi parsial bosimini x orqali yozing; qattiq modda ifodaga kirmaydi.",
  "Stexiometriya bo'yicha Cl~2~ va COCl~2~ bosimlarini x dan toping.",
  ("Muvozanatda p(Cl~2~) nimaga teng?", ["2x", "x", "x/2"]), "muvozanat, gazlar", 1)
_test('1.k', "Potensiallarni to'g'ridan-to'g'ri qo'shib bo'lmaydi. Qaysi kattalik additiv?",
  "ΔG = −nFE: ikki yarim reaksiyaning nE qiymatlarini qo'shing va umumiy elektron soniga bo'ling.",
  ("Qaysi kattaliklar qo'shiladi?", ["ΔG qiymatlari", "E qiymatlari", "Konsentratsiyalar"]), "elektrokimyo, termodinamika", 4)

# 2-masala
P('2.a', [s("ω(C)", 1, 54.56, "%", foiz=0.5), s("ω(H)", 1, 9.21, "%", foiz=1), s("ω(O)", 1, 36.23, "%", foiz=0.8)],
  "Suv va CO~2~ naychalari massasining ortishidan H va C massalarini toping.", "Namuna massasi ikki tortish farqi; kislorod ulushi qoldiq sifatida topiladi.",
  ("Uglerod massasi qanday topiladi?", ["m(CO~2~)·12/44", "m(CO~2~)·44/12", "m(CO~2~)·32/44"]), "analitik kimyo, stexiometriya")
P('2.b', m("Empirik formula", 1, "C~2~H~4~O"), "Massa ulushlarini mol sonlariga aylantiring.", "Uchala mol sonini eng kichigiga bo'ling.",
  ("Massa ulushidan keyingi qadam nima?", ["Har birini atom massasiga bo'lish", "Har birini atom massasiga ko'paytirish", "Ulushlarni qo'shib 3 ga bo'lish"]), "stexiometriya")
P('2.c', [s("M", 1, 88, "g mol^−1^", foiz=1), m("Molekulyar formula", 1, "C~4~H~8~O~2~")],
  "Ideal gaz holat tenglamasidan foydalaning.", "n = pV/RT, M = m/n; so'ng empirik formula massasi bilan solishtiring.",
  ("Molekulyar formula qanday topiladi?", ["M ni empirik formula massasiga bo'lib, indekslarni shunga ko'paytirib", "M ni 12 ga bo'lib", "M dan empirik formula massasini ayirib"]), "gazlar, stexiometriya")
P('2.d', m("Tuzilishlar (kamida 10 ta)", 1, "1. CH~3~CH~2~CH~2~COOH; 2. (CH~3~)~2~CHCOOH; 3. CH~3~CH~2~COOCH~3~; 4. CH~3~COOCH~2~CH~3~; 5. HCOOCH~2~CH~2~CH~3~; 6. HCOOCH(CH~3~)~2~; 7. CH~3~CH~2~CH(OH)CHO; 8. CH~3~CH(OH)CH~2~CHO; 9. HOCH~2~CH~2~CH~2~CHO; 10. (CH~3~)~2~C(OH)CHO; 11. HOCH~2~CH(CH~3~)CHO; 12. CH~3~OCH~2~CH~2~CHO; 13. CH~3~CH~2~OCH~2~CHO; 14. CH~3~OCH(CH~3~)CHO; 15. CH~3~CH~2~COCH~2~OH; 16. CH~3~CH(OH)COCH~3~; 17. HOCH~2~CH~2~COCH~3~; 18. CH~3~OCH~2~COCH~3~"),
  "Ikki kislorod qaysi funksional guruhlarga taqsimlanishi mumkin?", "Guruhlar: kislotalar, murakkab efirlar, gidroksialdegidlar, alkoksialdegidlar, gidroksiketonlar, alkoksiketonlar.",
  ("To'yinmaganlik darajasi 1 bo'lgan bu formulada halqasiz birikmalarda nima bo'lishi shart?", ["Bitta C=O bog'i", "Bitta C=C bog'i", "Ikkita C=O bog'i"]), "tuzilish va bog'lanish, stereokimyo")
P('2.e', m("Mumkin bo'lgan tuzilishlar", 1, "Murakkab efirlar: CH~3~CH~2~COOCH~3~, CH~3~COOCH~2~CH~3~, HCOOCH~2~CH~2~CH~3~, HCOOCH(CH~3~)~2~ (2.d ro'yxatida 3, 4, 5, 6)."),
  "NaOH bilan qizdirilganda ikkita mahsulot beradigan birikmalar sinfi qaysi?", "Ishqoriy gidroliz spirt va kislota tuzini beradi.",
  ("Qaysi sinf ishqorda spirt va kislota tuziga parchalanadi?", ["Murakkab efirlar", "Karbon kislotalar", "Oddiy efirlar"]), "organik sintez, tuzilish va bog'lanish")
P('2.f', m("C ning tuzilishi", 1, "CH~3~COOCH~2~CH~3~ (etilatsetat)"),
  "Titrlashdan kislotaning molyar massasini toping.", "Bir asosli kislota uchun M = m/(c·V); qaysi efir shu kislotadan hosil bo'lganini aniqlang.",
  ("Kislota molyar massasi qaysi ifodadan topiladi?", ["m/(cV)", "cV/m", "m·c·V"]), "analitik kimyo, stexiometriya")

# 3-masala
P('3.a', [s("n(CH~3~OH), I tajriba", 1, 1.56, "mmol", foiz=0.8), s("n(Cr~2~O~7~^2−^), reaksiyaga kirishgan", 1, 1.55, "mmol", foiz=1.5),
          s("n(CH~3~OH) : n(Cr~2~O~7~^2−^) nisbatida 1 mol metanolga dixromat", 1, 1, "mol"),
          s("n(HCHO), II tajriba", 1, 1.67, "mmol", foiz=0.8), s("n(I~2~), reaksiyaga kirishgan", 1, 1.67, "mmol", foiz=0.8),
          s("1 mol formaldegidga to'g'ri keladigan I~2~", 1, 1, "mol")],
  "Har tajribada avval ortiqcha qolgan oksidlovchi miqdorini titrlash natijasidan toping.", "Sarflangan = olingan − ortib qolgan. 1 mol Cr~2~O~7~^2−^ 6 mol Fe^2+^ bilan, 1 mol I~2~ 2 mol S~2~O~3~^2−^ bilan reaksiyaga kirishadi.",
  ("Ortib qolgan dixromat miqdori qanday topiladi?", ["n(Fe^2+^)/6", "6·n(Fe^2+^)", "n(Fe^2+^)/2"]), "analitik kimyo, stexiometriya",
  yechim="""| Modda | Miqdori, mmol |
|---|---|
| metanol | 1.56 |
| dixromat ionlari (olingan) | 3.00 |
| temir(II) ionlari | 8.70 |
| formaldegid | 1.67 |
| yod (olingan) | 5.00 |
| tiosulfat ionlari | 6.66 |

Metanol/dixromat mol nisbati: 1 mol CH~3~OH ⇒ 1 mol Cr~2~O~7~^2−^

Formaldegid/yod mol nisbati: 1 mol HCHO ⇒ 1 mol I~2~

[Tarjimon izohi: manbada jadvallar birligi «mol» deb berilgan, aslida millimol. Reaksiyaga kirishgan miqdorlar: n(Cr~2~O~7~^2−^) = 3.00 − 8.70/6 = 1.55 mmol; n(I~2~) = 5.00 − 6.66/2 = 1.67 mmol.]""")
P('3.b', m("Barcha reaksiyalar tenglamalari", 1, "CH~3~OH + Cr~2~O~7~^2−^ + 8 H^+^ → CO~2~ + 2 Cr^3+^ + 6 H~2~O; Cr~2~O~7~^2−^ + 6 Fe^2+^ + 14 H^+^ → 2 Cr^3+^ + 6 Fe^3+^ + 7 H~2~O; I~2~ + 2 OH^−^ → IO^−^ + I^−^ + H~2~O; HCHO + IO^−^ + OH^−^ → HCOO^−^ + I^−^ + H~2~O; IO^−^ + I^−^ + 2 H^+^ → I~2~ + H~2~O; I~2~ + 2 S~2~O~3~^2−^ → 2 I^−^ + S~4~O~6~^2−^"),
  "Har tajribadagi ketma-ketlikni kuzating: asosiy oksidlanish, so'ng ortiqchani titrlash.", "Kislotali muhitda dixromat metanolni CO~2~ gacha, ishqoriy muhitda yod formaldegidni formiatgacha oksidlaydi.",
  ("Ishqoriy muhitda yod nimaga aylanadi?", ["IO^−^ va I^−^", "I^−^ va O~2~", "IO~3~^−^ va H~2~"]), "analitik kimyo, elektrokimyo")
P('3.c', [m("Formaldegidning dixromat bilan reaksiyasi", 1, "3 HCHO + 2 Cr~2~O~7~^2−^ + 16 H^+^ → 3 CO~2~ + 4 Cr^3+^ + 11 H~2~O"),
          s("Metanol", 1, 1.9, "g dm^−3^", foiz=3), s("Formaldegid", 1, 10.1, "g dm^−3^", foiz=1)],
  "Dixromat ikkala moddaga, yod esa faqat bittasiga sarflanadi.", "Avval yodometriyadan formaldegidni toping, uning dixromat sarfini umumiy sarfdan ayiring.",
  ("Qaysi tajriba faqat formaldegid miqdorini beradi?", ["Yodli", "Dixromatli", "Ikkalasi ham"]), "analitik kimyo, stexiometriya")

# 4-masala
P('4.a', s("Konfiguratsion izomerlar soni", 1, 2, ""), "Har bir ligandning ikki xil donor atomi bor: N va O.", "Uchta N atomi oktaedrning bitta yog'ida yoki meridian bo'ylab joylashishi mumkin.",
  ("MA~3~B~3~ tipidagi oktaedrik kompleks izomerlari qanday ataladi?", ["fasial va meridional", "faqat sis", "tetraedrik va kvadrat"]), "koordinatsion kimyo, stereokimyo")
P('4.b', m("Qaysi izomerlar va sababi", 1, "Ikkalasi ham (fasial va meridional): uchta bidentat ligandli bunday oktaedrik komplekslarda ko'zgu simmetriyasi yo'q."),
  "Izomerning ko'zgu aksi o'zi bilan ustma-ust tushadimi?", "Simmetriya tekisligi yoki markazi bor-yo'qligini har bir izomer uchun tekshiring.",
  ("Optik izomerlik uchun nima kerak?", ["Ko'zgu aksi bilan ustma-ust tushmaslik", "Ikki xil markaziy atom", "Kompleksning zaryadli bo'lishi"]), "stereokimyo, koordinatsion kimyo")
P('4.c', m("Empirik formula", 1, "CrCl~3~H~12~O~6~"), "Massa ulushlarini mol sonlariga aylantiring.", "Barcha mol sonlarini xromnikiga bo'ling.",
  ("Qaysi element mol soni bo'yicha bo'lish qulay?", ["Cr", "H", "O"]), "stexiometriya, analitik kimyo")
P('4.d', [m("Kompleks formulasi", 1, "[CrCl~2~(H~2~O)~4~]Cl · 2 H~2~O"),
          m("Mol nisbatlari bilan asoslash", 1, "1 mol birikma — 1 mol AgCl (bitta Cl^−^ tashqi sferada); 100 °C da 2 mol H~2~O ajraladi (kristallizatsion suv); muzlash harorati bo'yicha eritmada 2 mol ion.")],
  "Qaysi xlor va qaysi suv kompleks ichida emasligini tajribalar ko'rsatadi.", "AgNO~3~ faqat tashqi sferadagi Cl^−^ ni cho'ktiradi; yumshoq qizdirishda koordinatsiyalanmagan suv ketadi.",
  ("Muzlash haroratidan nima topiladi?", ["Eritmadagi zarrachalar soni", "Kompleksning rangi", "Cr ning oksidlanish darajasi"]), "koordinatsion kimyo, eritmalar")
P('4.e', m("Fazoviy joylashuvlar", 1, "sis- va trans-shakllar: ‹m6›"), "Kompleks ionda ikkita Cl va to'rtta H~2~O ligand bor.", "MA~4~B~2~ tipidagi oktaedrda ikki B ligand yonma-yon yoki qarama-qarshi turadi.",
  ("MA~4~B~2~ oktaedrik kompleksida nechta geometrik izomer bor?", ["2 ta", "3 ta", "4 ta"]), "koordinatsion kimyo, stereokimyo")

# 5-masala
P('5.a', m("Uchta muvozanat tenglamasi", 1, r"$[\mathrm{I_2}] = k_1$; $\dfrac{[\mathrm{I_3^-}]}{[\mathrm{I^-}]} = k_2$; $\dfrac{[\mathrm{I_3^-}]}{[\mathrm{I_2}][\mathrm{I^-}]} = k_3 = \dfrac{k_2}{k_1}$"),
  "Qattiq moddaning faolligi ifodaga qanday kiradi?", "Har reaksiya uchun mahsulot konsentratsiyasini eritmadagi boshlang'ich moddalarnikiga bo'ling.",
  ("Qaysi modda muvozanat ifodasiga kirmaydi?", ["I~2~(s)", "I~2~(aq)", "I^−^(aq)"]), "muvozanat")
P('5.b', m("Grafik", 1, "[I~2~]~tot~ ning [I^−^]~tot~ ga bog'liqligi to'g'ri chiziq: ‹m7›"), "O'qlarga qaysi kattalik qo'yilishini savoldan aniqlang.", "Besh nuqtani belgilang va ular qanday chiziqqa yotishini ko'ring.",
  ("Gorizontal o'qqa nima qo'yiladi?", ["[I^−^]~tot~", "[I~2~]~tot~", "k~3~"]), "muvozanat, eritmalar")
P('5.c', m("Ifoda", 1, r"$[\mathrm{I_2}]_\mathrm{tot} = k_1 + \dfrac{k_2}{1+k_2}\,[\mathrm{I^-}]_\mathrm{tot}$"), "Umumiy yod va umumiy yodid qaysi zarrachalardan iborat?", "[I~2~]~tot~ = [I~2~] + [I~3~^−^], [I^−^]~tot~ = [I^−^] + [I~3~^−^]; muvozanat tenglamalarini qo'ying.",
  ("[I^−^]~tot~ nimaga teng?", ["[I^−^] + [I~3~^−^]", "[I^−^] + 3[I~3~^−^]", "[I^−^] − [I~3~^−^]"]), "muvozanat")
P('5.d', [s("k~1~", 1, 1.04e-3, "mol dm^−3^", foiz=8), s("k~2~", 1, 0.90, "", foiz=2), s("k~3~", 1, 860, "mol^−1^ dm^3^", foiz=8)],
  "Chiziqning kesmasi va qiyaligi nimaga teng?", "Kesma k~1~ ni, qiyalik k~2~/(1 + k~2~) ni beradi; k~3~ uchinchi reaksiyaning birinchi ikkisi bilan bog'lanishidan.",
  ("Qiyalikdan k~2~ qanday topiladi?", ["qiyalik/(1 − qiyalik)", "qiyalik/(1 + qiyalik)", "1/qiyalik"]), "muvozanat, eritmalar")

# 6-masala
P('6.a', [s("M(A)", 1, 103, "g mol^−1^", foiz=1.5), m("A ning tuzilishi", 1, "‹m8›")],
  "Titrlash ekvivalent massani beradi; muzlash harorati esa taxminiy molyar massani.", "Kislota bir asosli emasligini ikki usul natijasini solishtirib aniqlang.",
  ("Ikki usul bir-biriga mos kelishi uchun A necha asosli bo'lishi kerak?", ["Ikki asosli", "Bir asosli", "Uch asosli"]), "analitik kimyo, eritmalar")
P('6.b', [m("Yodoform reaksiyasi", 1, "CH~3~COCH~2~COCH~3~ + 6 I~2~ + 8 OH^−^ → ^−^OOCCH~2~COO^−^ + 2 CHI~3~ + 6 I^−^ + 6 H~2~O"),
          m("Natriy bilan reaksiya", 1, "2 CH~3~COCH~2~COCH~3~ + 2 Na → 2 CH~3~COC^−^HCOCH~3~ + H~2~ + 2 Na^+^")],
  "Yodoform reaksiyasi qaysi guruhga xos va B da u nechta bo'lishi mumkin?", "0.10 g B va 1.5 g yod nisbatini mol larda hisoblang; oksidlanish mahsuloti A.",
  ("1 mol B ga necha mol I~2~ to'g'ri keladi?", ["6 mol", "3 mol", "1 mol"]), "organik sintez, mexanizm",
  yechim="""CH~3~-CO-CH~2~-CO-CH~3~ + 6 I~2~ + 8 OH^−^ → ^−^O-CO-CH~2~-CO-O^−^ + 2 CHI~3~ + 6 I^−^ + 6 H~2~O

[Tarjimon izohi: manbada o'ng tomondagi 6 H~2~O tushib qolgan.]

^−^O-CO-CH~2~-CO-O^−^ + 2 H^+^ → HO-CO-CH~2~-CO-OH

2 CH~3~-CO-CH~2~-CO-CH~3~ + 2 Na → 2 CH~3~-CO-C^−^H-CO-CH~3~ + H~2~ + 2 Na^+^""")
P('6.c', [m("C ning tuzilishi", 1, "H~2~N-CO-NH~2~"), m("Ishqoriy gidroliz", 1, "H~2~N-CO-NH~2~ + 2 OH^−^ → 2 NH~3~ + CO~3~^2−^"),
          m("Kislotali gidroliz", 1, "H~2~N-CO-NH~2~ + 2 H^+^ + H~2~O → 2 NH~4~^+^ + CO~2~")],
  "Ammiak miqdorini teskari titrlashdan toping.", "0.120 g C dan necha mol NH~3~ chiqishini molyar massa oralig'i bilan solishtiring.",
  ("NH~3~ miqdori qanday topiladi?", ["n(HCl) − n(NaOH)", "n(HCl) + n(NaOH)", "n(NaOH) ga teng"]), "analitik kimyo, organik sintez")
P('6.d', [m("D ning tuzilishi (kislotali H * bilan)", 1, "‹m9›")],
  "Massa ulushlaridan empirik formulani toping.", "Malon efiri mochevina bilan asos ishtirokida ikki amid bog'i hosil qilib halqalanadi.",
  ("Qaysi vodorod eng kislotali?", ["Ikki C=O orasidagi CH~2~ vodorodi", "Halqadagi ixtiyoriy C–H", "Etil guruhi vodorodi"]), "organik sintez, kislota-asos muvozanati")

# 7-masala
P('7.a', m("Muvozanat ifodalari", 1, r"$[\mathrm{Ca^{2+}}][\mathrm{C_2O_4^{2-}}] = K_s$; $[\mathrm{H^+}][\mathrm{OH^-}] = K_w$; $\dfrac{[\mathrm{H^+}][\mathrm{HC_2O_4^-}]}{[\mathrm{H_2C_2O_4}]} = K_{a1}$; $\dfrac{[\mathrm{H^+}][\mathrm{C_2O_4^{2-}}]}{[\mathrm{HC_2O_4^-}]} = K_{a2}$"),
  "Eritmada qaysi muvozanatlar bir vaqtda o'rnatiladi?", "Cho'kma erishi, suv dissotsilanishi va oksalat kislotaning ikki bosqichi.",
  ("Nechta mustaqil muvozanat ifodasi kerak?", ["4 ta", "2 ta", "6 ta"]), "muvozanat, kislota-asos muvozanati")
P('7.b', m("Konsentratsion shartlar", 1, r"$s = [\mathrm{Ca^{2+}}] = [\mathrm{C_2O_4^{2-}}] + [\mathrm{HC_2O_4^-}] + [\mathrm{H_2C_2O_4}]$; $C = [\mathrm{H^+}] + [\mathrm{HC_2O_4^-}] + 2[\mathrm{H_2C_2O_4}] - [\mathrm{OH^-}]$ (yoki zaryad balansi: $[\mathrm{H^+}] + 2[\mathrm{Ca^{2+}}] = [\mathrm{HC_2O_4^-}] + 2[\mathrm{C_2O_4^{2-}}] + [\mathrm{OH^-}] + C$)"),
  "Oksalat bo'yicha material balansni va protonlar balansini yozing.", "Erigan har bir mol tuzdan bir mol Ca^2+^ va bir mol oksalat (barcha shakllarda) hosil bo'ladi.",
  ("s nimaga teng?", ["[Ca^2+^]", "[C~2~O~4~^2−^]", "2[Ca^2+^]"]), "muvozanat, eritmalar")
P('7.c', s("Eruvchanlik (pH = 6.5)", 1, 6.7e-3, "g dm^−3^", foiz=1.5),
  "pH = 6.5 da oksalat asosan qaysi shaklda bo'ladi?", "s^2^ = K~s~(1 + [H^+^]/K~a2~ + [H^+^]^2^/(K~a1~K~a2~)); monogidrat molyar massasiga o'ting.",
  ("pH = 6.5 da qaysi shakl ustun?", ["C~2~O~4~^2−^", "HC~2~O~4~^−^", "H~2~C~2~O~4~"]), "muvozanat, kislota-asos muvozanati")
P('7.d', [s("Eruvchanlik", 1, 9.6e-2, "g dm^−3^", foiz=2), s("[H^+^]", 1, 9.3e-3, "mol dm^−3^", foiz=1.5)],
  "H^+^ ning bir qismi oksalatni protonlashga sarflanadi.", "Ketma-ket yaqinlashish: avval [H^+^] = C deb s ni toping, so'ng [H^+^] ni protonlar balansidan tuzating va takrorlang.",
  ("Birinchi yaqinlashuvda [H^+^] nimaga teng olinadi?", ["C (0.010 mol dm^−3^)", "K~a1~", "0"]), "muvozanat, eritmalar")
P('7.e', [s("[Ca^2+^]", 1, 6.6e-4, "mol dm^−3^", foiz=2), s("[C~2~O~4~^2−^]", 1, 3.2e-6, "mol dm^−3^", foiz=3),
          s("[HC~2~O~4~^−^]", 1, 5.7e-4, "mol dm^−3^", foiz=2), s("[H~2~C~2~O~4~]", 1, 9.0e-5, "mol dm^−3^", foiz=3),
          s("[Cl^−^]", 1, 0.010, "mol dm^−3^"), s("[OH^−^]", 1, 1.1e-12, "mol dm^−3^", foiz=4)],
  "d) da topilgan s va [H^+^] dan boshlang.", "K~s~, K~a2~, K~a1~ va K~w~ ni navbatma-navbat qo'llang.",
  ("[C~2~O~4~^2−^] qanday topiladi?", ["K~s~/s", "K~s~·s", "s/K~s~"]), "muvozanat, kislota-asos muvozanati")
