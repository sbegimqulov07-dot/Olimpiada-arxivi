MANBA = "Yechimlar — 28-IChO (Moskva, 1996) rasmiy yechimlarining o'zbekcha tarjimasi (A. Sirota to'plami)."
BALL_RASMIY = False
YOQ = "Manbada rasmiy javob berilmagan."
SIL = "chapga siljiydi|o'ngga siljiydi|siljimaydi"

# 1-masala
P('1.1', [m("I uchun Te : Al : Cl", 1, "2 : 2 : 7"), m("II uchun Te : Al : Cl", 1, "2 : 1 : 4"), m("III uchun Te : Al : Cl", 1, "3 : 1 : 4")],
  "B komponent TeCl~4~ va AlCl~3~ ning 1 : 4 aralashmasi. A ning mol ulushidan Te : B mol nisbatini toping.",
  "Har bir tarkib uchun atomlarni yig'ing; I hosil bo'lganda ajralib chiqadigan TeCl~4~ ni ayirishni unutmang.",
  ("Birinchi qadam qaysi?", ["A ning mol foizidan n(Te) : n(B) butun sonli nisbatini topish", "Molyar massalardan Te massa ulushini hisoblash", "IQ spektridan Te–Te bog' tartibini aniqlash"]),
  "stexiometriya, elementlar kimyosi")
P('1.2', [m("I ning molekulyar formulasi", 1, "Te~4~Al~4~Cl~14~"), m("II ning molekulyar formulasi", 1, "Te~4~Al~2~Cl~8~")],
  "Krioskopiya natijasi molyar massani beradi.", "Eng oddiy formula massasini tajriba qiymati bilan solishtirib, necha marta katta ekanini toping.",
  ("Molekulyar formula qanday topiladi?", ["Eng oddiy formulani tajriba molyar massasiga mos butun songa ko'paytirib", "Eng oddiy formulani uchta ionga bo'lib", "Al atomlari sonini doim bittaga teng deb olib"]),
  "stexiometriya, eritmalar")
P('1.3', [m("I: kation va anion", 1, "[Te~4~]^2+^ va [Al~2~Cl~7~]^−^"), m("II: kation va anion", 1, "[Te~4~]^2+^ va [AlCl~4~]^−^")],
  "Ikkala birikma ham uch ionli elektrolit, rangi bir xil.", "IQ spektriga ko'ra barcha Te atomlari bitta zarrachada, ekvivalent va o'zaro bog'langan; Al atomlari esa bir xil tetraedrik muhitda.",
  ("Uch ionga dissotsilanish nimani anglatadi?", ["Bitta kation va ikkita bir xil anion bor", "Uchta turli kation bor", "Har bir Te alohida ion holida"]),
  "koordinatsion kimyo, tuzilish va bog'lanish")
P('1.4', [m("Kation tuzilishi", 1, "[Te~4~]^2+^ — yassi kvadrat (aromatik halqa, Te–Te bog' uzunliklari teng)."),
          m("I anionining tuzilishi", 1, "[Al~2~Cl~7~]^−^ — umumiy uchga (ko'prik xlor atomiga) ega ikkita tetraedr."),
          m("II anionining tuzilishi", 1, "[AlCl~4~]^−^ — yakka tetraedr.")],
  "Aromatik zarracha qanday geometriyaga ega bo'lishi kerak?", "Al atomlari tetraedrik koordinatsiyalangan: anionda nechta Al borligiga qarab ko'prik xlor kerakmi, hal qiling.",
  ("Aromatiklik kation haqida nimani aytadi?", ["U yassi va halqadagi bog'lari teng uzunlikda", "U tetraedrik", "Unda bitta bog' boshqalaridan ancha uzun"]),
  "tuzilish va bog'lanish, koordinatsion kimyo")
P('1.5', t("Termik barqarorligi yuqori birikma", 1, "I|II", "II"),
  "Qizdirilganda uchuvchan modda ajratishi mumkin bo'lgan birikma kamroq barqaror.", "Ikkala formulani solishtiring: biridan AlCl~3~ ni ayirsa, ikkinchisi chiqadimi?",
  ("Nimani solishtirish kerak?", ["Qaysi birikma AlCl~3~ yo'qotib ikkinchisiga aylana olishini", "Faqat molyar massalarni", "Faqat ranglarini"]),
  "termodinamika, elementlar kimyosi")
P('1.6', m("Reaksiya tenglamasi", 1, r"$\mathrm{Te_4[Al_2Cl_7]_2 = Te_4[AlCl_4]_2 + 2\,AlCl_3}$"),
  "Qaysi birikmada Al ko'proq? Qizdirishda uchuvchan qismi chiqib ketadi.", "Kation o'zgarmaydi, faqat anion parchalanadi.",
  ("Reaksiyada nima ajraladi?", ["AlCl~3~", "TeCl~4~", "Cl~2~"]), "elementlar kimyosi, stexiometriya")

# 2-masala
P('2.1', [m("a) Kation va anion tuzilishlari", 1, "8-gidroksixinoliniy kationi (halqa azoti protonlangan) va [BiI~4~]^−^ anioni:\n\n‹m2›"),
          s("b) Bi ning oksidlanish darajasi", 1, 3, "")],
  "Tuz nomidagi ikki qismni alohida chizing: protonlangan geterotsikl va yodidli kompleks.", "Kation zaryadi +1; yodid ligandlarining zaryadini hisobga oling.",
  ("8-gidroksixinolinda proton qayerga birikadi?", ["Halqa azotiga", "Gidroksil kislorodiga", "Benzol halqasidagi uglerodga"]),
  "koordinatsion kimyo, analitik kimyo")
P('2.2', s("Bi ning eng kichik massasi", 1, 12.1, "mg"),
  "Cho'kmaning bir molida necha mol Bi bor?", "Bi ning cho'kmadagi massa ulushini toping va uni 50.0 mg ga ko'paytiring.",
  ("Hisob nimaga asoslanadi?", ["Cho'kmadagi Bi ning massa ulushiga", "Yodning massa ulushiga", "Tiosulfat hajmiga"]), "stexiometriya, analitik kimyo")
P('2.3', m("Ionli tenglama", 1, r"$\mathrm{Bi^{3+} + [Cr(SCN)_6]^{3-} \rightarrow Bi[Cr(SCN)_6]}$"),
  "Cho'kma kation va kompleks aniondan tuziladi.", "Zaryadlar tengligiga qarab koeffitsientlarni tanlang; K^+^ qatnashmaydi.",
  ("Qaysi ion tomoshabin ion?", ["K^+^", "Bi^3+^", "[Cr(SCN)~6~]^3−^"]), "analitik kimyo, koordinatsion kimyo")
P('2.4', m("Ionli tenglama", 1, "$$\\mathrm{2\\,Bi[Cr(SCN)_6] + 6\\,HCO_3^- \\rightarrow (BiO)_2CO_3 + 2\\,[Cr(SCN)_6]^{3-} + 3\\,H_2O + 5\\,CO_2}$$\n\nyoki\n\n$$\\mathrm{2\\,Bi[Cr(SCN)_6] + HCO_3^- + 5\\,OH^- \\rightarrow (BiO)_2CO_3 + 2\\,[Cr(SCN)_6]^{3-} + 3\\,H_2O}$$\n\n(boshqa to'g'ri variantlar ham bo'lishi mumkin)"),
  "Kompleks anion eritmaga o'zgarmasdan qaytadi.", "Bismut (BiO)~2~CO~3~ ga o'tadi: ikkita Bi uchun kislorod va uglerod manbai HCO~3~^−^.",
  ("Qaysi zarracha o'zgarmaydi?", ["[Cr(SCN)~6~]^3−^", "HCO~3~^−^", "Bi[Cr(SCN)~6~]"]), "analitik kimyo, stexiometriya")
P('2.5', m("Ionli tenglama", 1, r"$\mathrm{[Cr(SCN)_6]^{3-} + 24\,I_2 + 24\,H_2O \rightarrow Cr^{3+} + 6\,SO_4^{2-} + 6\,ICN + 42\,I^- + 48\,H^+}$"),
  "Har bir SCN^−^ dan nima hosil bo'lishini yozing; yod I^−^ gacha qaytariladi.", "Bitta SCN^−^ uchun elektron balansini tuzing (S va I oksidlanadi), so'ng oltiga ko'paytiring.",
  ("Oksidlovchi qaysi zarracha?", ["I~2~", "Cr^3+^", "H~2~O"]), "stexiometriya, analitik kimyo")
P('2.6', m("Ionli tenglama", 1, r"$\mathrm{ICN + I^- + H^+ \rightarrow I_2 + HCN}$"),
  "Sinproporsiyalanishda bir elementning ikki xil oksidlanish darajasi bitta darajaga keladi.", "Kislotali muhitda ICN dagi yod yodid bilan reaksiyaga kirishadi.",
  ("Molekulyar yod qaysi zarrachalardan hosil bo'ladi?", ["ICN va I^−^ dan", "SO~4~^2−^ va I^−^ dan", "Cr^3+^ va ICN dan"]), "analitik kimyo")
P('2.7', [m("a) Yodid oksidlanishi", 1, r"$\mathrm{3\,Br_2 + I^- + 3\,H_2O \rightarrow IO_3^- + 6\,Br^- + 6\,H^+}$"),
          m("b) HCN bilan reaksiya", 1, r"$\mathrm{Br_2 + HCN \rightarrow BrCN + Br^- + H^+}$")],
  "Ekstraksiyadan keyin suvli qatlamda nimalar qolganini sanang.", "2.5 va 2.6 reaksiyalaridan keyin ortiqcha I^−^ va HCN qoladi.",
  ("Suvli qatlamda brom nima bilan reaksiyaga kirishadi?", ["I^−^ va HCN bilan", "Faqat Cr^3+^ bilan", "SO~4~^2−^ bilan"]), "analitik kimyo, stexiometriya")
P('2.8', m("Ionli tenglama", 1, r"$\mathrm{Br_2 + HCOOH \rightarrow 2\,Br^- + CO_2 + 2\,H^+}$"),
  "Chumoli kislota qaytaruvchi.", "Uglerod eng yuqori oksidlanish darajasigacha oksidlanadi.",
  ("HCOOH oksidlanganda nima hosil bo'ladi?", ["CO~2~", "CO", "CH~3~OH"]), "analitik kimyo")
P('2.9', [m("a) IO~3~^−^ bilan", 1, r"$\mathrm{IO_3^- + 5\,I^- + 6\,H^+ \rightarrow 3\,I_2 + 3\,H_2O}$"),
          m("b) BrCN bilan", 1, r"$\mathrm{BrCN + 2\,I^- + H^+ \rightarrow I_2 + HCN + Br^-}$")],
  "Oldingi bosqichlardan keyin eritmada yodni oksidlay oladigan qaysi zarrachalar bor?", "Ikkala oksidlovchi ham I^−^ ni I~2~ gacha oksidlaydi.",
  ("KI bilan nimalar reaksiyaga kirishadi?", ["IO~3~^−^ va BrCN", "Br~2~ va HCOOH", "Cr^3+^ va SO~4~^2−^"]), "analitik kimyo, stexiometriya")
P('2.10', [s("a) 1 mol Bi ga tiosulfat", 1, 228, "mol"), s("b) Bi ning eng kichik massasi", 1, 1.83e-3, "mg")],
  "Reaksiyalar zanjiri bo'ylab 1 mol Bi dan boshlab yod va sianid mollarini kuzating.", "Yakuniy I~2~ ikki manbadan keladi: IO~3~^−^ dan va BrCN dan. I~2~ : S~2~O~3~^2−^ = 1 : 2.",
  ("IO~3~^−^ qaysi yodiddan hosil bo'ladi?", ["2.5 da chiqib, 2.6 da sarflanmay qolgan yodiddan", "7-bosqichda qo'shilgan KI dan", "Faqat ICN dan"]), "stexiometriya, analitik kimyo")
P('2.11', s("Sezgirlik necha marta yuqori", 1, 6600, ""),
  "Ikki usulning aniqlash chegaralarini solishtiring.", "2.2 va 2.10 b) natijalarini bir xil birlikda oling.",
  ("Qaysi nisbat olinadi?", ["Gravimetrik usul chegarasini multiplikativ usulnikiga", "Multiplikativ usul chegarasini gravimetrik usulnikiga", "Molyar massalar nisbati"]), "analitik kimyo")

# 3-masala
P('3.1', m("Oltita yemirilish tenglamasi", 1, "$$\\mathrm{{}^{226}_{88}Ra \\rightarrow {}^{222}_{86}Rn + {}^{4}_{2}He}$$\n\n$$\\mathrm{{}^{222}_{86}Rn \\rightarrow {}^{218}_{84}Po + {}^{4}_{2}He}$$\n\n$$\\mathrm{{}^{218}_{84}Po \\rightarrow {}^{214}_{82}Pb + {}^{4}_{2}He}$$\n\n$$\\mathrm{{}^{214}_{82}Pb \\rightarrow {}^{214}_{83}Bi + e}$$\n\n$$\\mathrm{{}^{214}_{83}Bi \\rightarrow {}^{214}_{84}Po + e}$$\n\n$$\\mathrm{{}^{214}_{84}Po \\rightarrow {}^{210}_{82}Pb + {}^{4}_{2}He}$$"),
  "Sxemada har bir strelka ostida yemirilish turi yozilgan.", "α-yemirilishda massa soni 4 ga, zaryad 2 ga kamayadi; β-yemirilishda zaryad 1 ga ortadi.",
  ("β-yemirilishda nima o'zgaradi?", ["Atom raqami 1 ga ortadi, massa soni o'zgarmaydi", "Massa soni 1 ga kamayadi", "Atom raqami 1 ga kamayadi"]), "yadro kimyosi")
P('3.2', [s("a) Bir Ra atomiga He atomlari", 1, 4, ""), s("b) Jami He atomlari", 1, 1.9e17, "")],
  "Qisqa yashovchi mahsulotlarning hammasi yemirilib ulguradi, RaD dan keyingilari esa yo'q.", "RaD gacha bo'lgan α-yemirilishlarni sanang; Ra faolligi 83 kunda amalda o'zgarmaydi.",
  ("Ra ning yemirilgan atomlari soni qanday topiladi?", ["x·m·t", "x·t/m", "m/(x·t)"]), "yadro kimyosi")
P('3.3', s("Avogadro soni (birinchi baho)", 1, 6.4e23, "mol^−1^"),
  "He atomlari soni va He mollari soni kerak.", "Gaz hajmidan mol sonini n.sh. molyar hajmi orqali toping.",
  ("Qaysi nisbat N~A~ ni beradi?", ["He atomlari soni / He mollari soni", "He mollari soni / He atomlari soni", "Ra massasi / He hajmi"]), "yadro kimyosi, gazlar")
P('3.4', t("Radon atomlari soni grafigi", 1, "A|B|C|D", "C"),
  "Radon uzun yashovchi Ra dan hosil bo'lib turadi va o'zi ham yemiriladi.", "Boshida N~Rn~ = 0; hosil bo'lish tezligi deyarli o'zgarmas, yemirilish tezligi esa N~Rn~ ga proporsional.",
  ("Tajriba boshida N~Rn~ nimaga teng?", ["Nolga, chunki namuna tozalangan", "Ra atomlari soniga", "Maksimal qiymatiga"]), "yadro kimyosi, kinetika")
P('3.5', t("Geliy hajmi grafigi", 1, "E|F|G|H", "F"),
  "He hosil bo'lish tezligi vaqt o'tishi bilan qanday o'zgaradi?", "Boshida α-zarrani faqat Ra chiqaradi, keyinroq mahsulotlari ham qo'shiladi.",
  ("Grafikning qiyaligi nimani bildiradi?", ["He hosil bo'lish tezligini", "He ning umumiy hajmini", "Ra ning yarim yemirilish davrini"]), "yadro kimyosi, kinetika")
P('3.6', t("k va T~1/2~ bog'lanishi", 1, ["*k* = 1 / *T*~1/2~", "*k* = ln 2 / *T*~1/2~", "*k* = ln 2 ·*T*~1/2~", "*k* = π / *T*~1/2~"], "*k* = ln 2 / *T*~1/2~"),
  "Birinchi tartibli kinetikani eslang.", "N = N~0~e^−kt^ da N = N~0~/2 qo'ying.",
  ("Qaysi shart T~1/2~ ni belgilaydi?", ["N(T~1/2~) = N~0~/2", "N(T~1/2~) = 0", "N(T~1/2~) = N~0~/e"]), "kinetika, yadro kimyosi")
P('3.7', [t("a) Bog'lanish", 1, ["*N*′~Rn~ = *k*~1~·*N*~Ra~ / *k*~2~", "*N*′~Rn~ = *k*~2~·*N*~Ra~ / *k*~1~", "*N*′~Rn~ = *k*~1~·*N*~Ra~ / 2*k*~2~", "*N*′~Rn~ = *k*~1~·*N*~Ra~ / 3*k*~2~"], "*N*′~Rn~ = *k*~1~·*N*~Ra~ / *k*~2~"),
          s("b) N′~Rn~", 1, 3.14e15, "")],
  "Grafikdagi tekis qism statsionar holatni bildiradi.", "Radonning hosil bo'lish tezligini yemirilish tezligiga tenglang; k~1~N~Ra~ = x·m.",
  ("Statsionar holatda nima teng?", ["Rn ning hosil bo'lish va yemirilish tezliklari", "Rn va Ra atomlari soni", "k~1~ va k~2~"]), "kinetika, yadro kimyosi")
P('3.8', t("He atomlari soni", 1, ["4*N*′~Rn~", "2*N*′~Rn~", "5*N*′~Rn~", "*N*′~Rn~", "3*N*′~Rn~"], "3*N*′~Rn~"),
  "Sxemada Rn dan RaD gacha bo'lgan qismga qarang.", "Faqat α-yemirilishlarni sanang.",
  ("Qaysi yemirilish He beradi?", ["α", "β", "Ikkalasi ham"]), "yadro kimyosi")
P('3.9', [s("a) He atomlari soni", 1, 1.79e17, ""), s("b) Avogadro soni", 1, 6.09e23, "mol^−1^")],
  "Birinchi bahoda yemirilmay qolgan radon hisobga olinmagan.", "4xmt dan qolgan radon atomlari bera olmagan He atomlarini ayiring.",
  ("Qanday tuzatish kiritiladi?", ["Yemirilmagan radondan chiqmagan α-zarralarni ayirish", "Ularni qo'shish", "Ra ning yemirilishini e'tiborsiz qoldirish"]), "yadro kimyosi")

# 4-masala
P('4.1', [s("a) Muvozanat konstantasi", 1, 3.2e-8, ""), s("b) Muvozanat konstantasi", 1, 4.4e13, "")],
  "So'ralgan reaksiyalarni berilgan K~1~, K~2~ va K~W~ li muvozanatlardan yig'ing.", "Reaksiya teskari yozilsa K teskarilanadi, qo'shilsa ko'paytiriladi, ikkiga ko'paytirilsa kvadratga oshiriladi.",
  ("a) reaksiya qaysi konstantalardan tuziladi?", ["K~W~ va K~1~", "K~2~ va K~1~", "K~W~ va K~2~"]), "muvozanat, kislota-asos muvozanati")
P('4.2', [t("a) KOH", 1, SIL, "o'ngga siljiydi"), t("b) HCl", 1, SIL, "chapga siljiydi"), t("c) BaCl~2~", 1, SIL, "o'ngga siljiydi"), t("d) H~2~O", 1, SIL, "o'ngga siljiydi")],
  "Le Shatelye prinsipini 1b muvozanatidagi har bir zarrachaga qo'llang.", "Ba^2+^ qaysi ionni cho'ktiradi? Suyultirishda eritma pH i qayoqqa intiladi?",
  ("HCl qaysi zarrachaning konsentratsiyasini kamaytiradi?", ["OH^−^", "Cr~2~O~7~^2−^", "H~2~O"]), "muvozanat, eritmalar")
P('4.3', [s("a) pH", 1, 9.25, ""), s("b) pH", 1, 4.20, ""), s("c) pH", 1, 2.87, "")],
  "Har bir eritmada qaysi muvozanat H^+^ yoki OH^−^ ni belgilashini aniqlang.", "b) da avval dixromatning HCrO~4~^−^ ga o'tish muvozanatini yeching; c) da kuchsiz kislotalardan qaysi biri ustun ekanini solishtiring.",
  ("b) eritmada H^+^ asosan qayerdan keladi?", ["HCrO~4~^−^ ning dissotsilanishidan", "Suvning dissotsilanishidan", "K^+^ gidrolizidan"]), "kislota-asos muvozanati, eritmalar")
P('4.4', [s("a) [CrO~4~^2−^]", 1, 3.0e-6, "M"), s("b) [Cr~2~O~7~^2−^]", 1, 3.7e-3, "M", foiz=6)],
  "pH ni sirka kislota belgilaydi.", "Cr bo'yicha moddiy balansni yozing va CrO~4~^2−^, Cr~2~O~7~^2−^ ni [HCrO~4~^−^] orqali ifodalang.",
  ("Moddiy balansda Cr~2~O~7~^2−^ oldidagi koeffitsient nechaga teng?", ["2", "1", "½"]), "muvozanat, kislota-asos muvozanati")
P('4.5', [m("a) Pb^2+^ cho'kadimi?", 1, YOQ), m("b) Ag^+^ cho'kadimi?", 1, YOQ), m("c) Miqdoriy ajratishga erishiladimi?", 1, YOQ)],
  "Teng hajmda aralashtirilganda barcha boshlang'ich konsentratsiyalar ikki marta kamayadi.", "Eritmadagi [CrO~4~^2−^] va [Cr~2~O~7~^2−^] ni toping, so'ng ion ko'paytmalarini K~s~ bilan solishtiring.",
  ("Cho'kma tushish sharti qaysi?", ["Ion ko'paytmasi K~s~ dan katta", "Ion ko'paytmasi K~s~ dan kichik", "Ion konsentratsiyasi 10^−6^ M dan katta"]), "muvozanat, analitik kimyo")

# 5-masala
P('5.1', [m("a) I eritma", 1, r"$E_\mathrm{I} = E^\circ(\mathrm{Fe^{3+}/Fe^{2+}}) + 0.0590 \log \dfrac{[\mathrm{Fe^{3+}}]}{[\mathrm{Fe^{2+}}]}$"),
          m("b) II eritma", 1, r"$E_\mathrm{II} = E^\circ(\mathrm{Fe(CN)_6^{3-}/Fe(CN)_6^{4-}}) + 0.0590 \log \dfrac{[\mathrm{Fe(CN)_6^{3-}}]}{[\mathrm{Fe(CN)_6^{4-}}]}$")],
  "Har bir eritmadagi oksidlangan va qaytarilgan shaklni aniqlang.", "Bir elektronli jarayon; logarifm ostida oksidlangan shakl suratda turadi.",
  ("Logarifm suratida nima turadi?", ["Oksidlangan shakl konsentratsiyasi", "Qaytarilgan shakl konsentratsiyasi", "Ligand konsentratsiyasi"]), "elektrokimyo")
P('5.2', m("0.0590 ko'paytuvchining birligi", 1, "V (volt)"),
  "Logarifm o'lchamsiz.", "Tenglamadagi qolgan hadlarning birligiga qarang.",
  ("Ko'paytuvchi qaysi ifodadan kelib chiqadi?", ["2.303RT/F", "RT", "F/R"]), "elektrokimyo")
P('5.3', s("β[Fe(CN)~6~^3−^] / β[Fe(CN)~6~^4−^]", 1, 8.90e6, ""),
  "Kompleks sistemaning standart potensiali akva-ionniki bilan barqarorlik konstantalari nisbati orqali bog'langan.", "Ikkala eritmada konsentratsiyalar nisbati bir xil, shuning uchun potensiallar farqida logarifmli hadlar qisqaradi.",
  ("E~II~ − E~I~ nimaga teng bo'ladi?", ["Ikki sistemaning standart potensiallari farqiga", "Nolga", "Konsentratsiyalar nisbati logarifmiga"]), "elektrokimyo, koordinatsion kimyo")
P('5.4', [m("a) T ning o'zgarish oralig'i", 1, "0 dan 100 % gacha"), m("b) A ning o'zgarish oralig'i", 1, "0 dan ∞ gacha")],
  "T va A ta'riflarini eslang.", "Yorug'lik umuman yutilmagan va to'la yutilgan chegaraviy hollarni ko'ring.",
  ("A va T qanday bog'langan?", ["A = −log(I/I~0~)", "A = I/I~0~", "A = 1 − T"]), "spektroskopiya")
P('5.5', [m("a) A ning c ga bog'liqligi", 1, "Koordinata boshidan chiqadigan to'g'ri chiziq:\n\n‹m6›"),
          m("b) T ning c ga bog'liqligi", 1, "c = 0 da 100 % dan boshlanib, eksponensial kamayadigan egri chiziq (a bandidagi uchlikning ikkinchisi)."),
          m("c) ε ning c ga bog'liqligi", 1, "c o'qiga parallel to'g'ri chiziq: ε konsentratsiyaga bog'liq emas (a bandidagi uchlikning uchinchisi).")],
  "A = εlc formulasidan boshlang.", "T ni c orqali ifodalang; ε moddaning va to'lqin uzunligining xossasi.",
  ("T konsentratsiyaga qanday bog'liq?", ["Eksponensial", "To'g'ri proporsional", "Bog'liq emas"]), "spektroskopiya")
P('5.6', [s("a) I eritmadagi [Fe^2+^]", 1, 0.183, "M"), s("b) II eritmadagi Fe(III) konsentratsiyasi", 1, 1.76e-3, "M")],
  "O'tkazuvchanlikdan optik zichlikni toping; faqat bitta zarracha yutadi.", "Lambert–Ber qonunidan yutuvchi zarracha konsentratsiyasini, I eritma potensialidan esa [Fe^3+^]/[Fe^2+^] nisbatini toping.",
  ("420 nm da qaysi zarracha yutadi?", ["Fe(CN)~6~^3−^", "Fe(CN)~6~^4−^", "Fe(H~2~O)~6~^2+^"]), "spektroskopiya, elektrokimyo")
P('5.7', [m("Rangli zarracha", 1, YOQ), m("Reaksiya tenglamasi", 1, YOQ)],
  "Temir bir oksidlanish darajasida akva-ion, boshqasida sianidli kompleks holida uchrashganini o'ylang.", "Berlin lazuri tipidagi birikmalarni eslang.",
  ("To'q ko'k rang qanday birikmalarga xos?", ["Turli oksidlanish darajasidagi temirli sianid ko'prikli birikmalarga", "Temir(II) akva-ioniga", "Erkin sianid-ionga"]), "koordinatsion kimyo, analitik kimyo")

# 6-masala
P('6.1', m("Umumiy formula", 1, "C~n~H~2n~"),
  "Massa ulushidan C : H atom nisbatini toping.", "H ulushi 100 % dan C ulushini ayirishga teng.",
  ("Nima hisoblanadi?", ["C va H mollarining nisbati", "Molyar massa", "Bug' zichligi"]), "stexiometriya")
P('6.2', [m("Suvli eritmada", 1, "(CH~3~)~3~CCOOH"), m("Bug' fazasida", 1, "Vodorod bog'lari bilan bog'langan dimer:\n\n‹m7›")],
  "Bug' zichligidan molyar massani toping.", "Topilgan M ni barcha alifatik H lari metil guruhlarida bo'lgan kislota massasi bilan solishtiring.",
  ("Bug' zichligidan M qanday topiladi?", ["Zichlikni 22.4 dm^3^ mol^−1^ ga ko'paytirib", "Zichlikni 22.4 ga bo'lib", "Zichlikni 29 ga bo'lib"]), "tuzilish va bog'lanish, gazlar")
P('6.3', m("C ning formulasi", 1, "(CH~3~)~3~CCHO"),
  "C oksidlanib D ga aylanadi.", "Ozonoliz (qaytaruvchi ishlov bilan) karbonil birikma beradi.",
  ("C qaysi sinfga mansub?", ["Aldegid", "Keton", "Spirt"]), "organik sintez")
P('6.4', [m("A ning tuzilishi", 1, "*sis*-izomer:\n\n‹m8›"), m("B ning tuzilishi", 1, "*trans*-izomer:\n\n‹m9›")],
  "Ikkala uglevodorod ham ozonolizda faqat bitta aldegid beradi: ular simmetrik alkenlar.", "Izomerlar farqi geometrik; qaysi biri KMnO~4~ bilan faolroq reaksiyaga kirishishi shartda aytilgan.",
  ("A va B qanday izomerlar?", ["Geometrik (sis/trans)", "Optik enantiomerlar", "Uglerod skeleti izomerlari"]), "stereokimyo, organik sintez")
P('6.5', [m("a) C va D ga aylanish", 1, "‹m10›"), m("b) A → F", 1, "*sin*-gidroksillanish, mezo-diol:\n\n‹m11›"), m("b) B → G1 + G2", 1, "Rasemik aralashma:\n\n‹m12›")],
  "Ozonoliz qo'sh bog'ni uzadi; sovuq neytral KMnO~4~ esa diol beradi.", "Permanganat ikkala OH ni qo'sh bog'ning bir tomonidan biriktiradi.",
  ("Sovuq neytral KMnO~4~ bilan birikish qanday boradi?", ["sin-birikish", "anti-birikish", "Qo'sh bog' uziladi"]), "mexanizm, stereokimyo")
P('6.6', [m("H1", 1, "‹m13›"), m("H2", 1, "‹m14›")],
  "1,2-diol keton bilan kislotali muhitda siklik mahsulot beradi.", "Besh a'zoli halqada stereomarkazlar konfiguratsiyasi G1 va G2 dagidek saqlanadi.",
  ("Qanday birikma hosil bo'ladi?", ["Siklik ketal (atsetonid)", "Murakkab efir", "Epoksid"]), "organik sintez, stereokimyo")
P('6.7', [m("Mahsulot tuzilishi va hosil bo'lish reaksiyasi", 1, "Mezo-dibromid; *trans*-alken B ga bromning *anti*-birikishidan hosil bo'ladi (uch xil yozuvdan istalgani mumkin):\n\n‹m15›"),
          m("Xiral atomlar konfiguratsiyasi", 1, "Biri *R*, ikkinchisi *S* (mezo-shakl).")],
  "Qutbsiz va optik faol bo'lmagan dibromid qanday simmetriyaga ega bo'lishi kerak?", "Brom anti-birikadi; A va B dan qaysi biri simmetriya markazli konformerga ega mahsulot berishini tekshiring.",
  ("Br~2~ alkenga qanday birikadi?", ["anti-birikish", "sin-birikish", "Faqat allil holatga o'rin olish"]), "stereokimyo, mexanizm")
P('6.8', [t("K optik faolmi?", 1, "Ha|Yo'q", "Yo'q", oz=True), m("K ning tuzilishi", 1, "*sis*-epoksid:\n\n‹m16›"),
          t("L1 va L2 har biri alohida optik faolmi?", 1, "Ha|Yo'q", "Ha", oz=True), m("L1 va L2 ning tuzilishlari", 1, "*trans*-epoksidlar (enantiomerlar):\n\n‹m17›\n\n‹m18›")],
  "Epoksidlanishda o'rinbosarlarning nisbiy joylashuvi saqlanadi.", "Har bir epoksidda simmetriya tekisligi bor-yo'qligini tekshiring; kislorod tekislikning ikkala tomonidan hujum qila oladi.",
  ("Qaysi epoksid mezo-shakl bo'lishi mumkin?", ["sis-alkendan olingani", "trans-alkendan olingani", "Hech biri"]), "stereokimyo")

# 7-masala
P('7.1', m("Asimmetrik uglerod atomlari", 1, "To'rtta: ikkala ko'prik boshi va COOH tutgan ikkala uglerod.\n\n‹m20›"),
  "To'rt xil o'rinbosari bor uglerodlarni qidiring.", "Qo'sh bog' uglerodlari va CH~2~ ko'prigi asimmetrik emas.",
  ("Qaysi uglerod asimmetrik bo'la olmaydi?", ["CH~2~ ko'prigi uglerodi", "COOH tutgan uglerod", "Ko'prik boshi uglerodi"]), "stereokimyo")
P('7.2', [m("X ning stereoizomerlari", 1, "To'rtta stereoizomer (rasmning chap ustuni):\n\n‹m21›"),
          m("Degidratlanish mahsulotlari", 1, "Faqat ikkita *sis*-izomer angidrid beradi, *trans*-izomerlar uchun minus (oldingi maydondagi jadvalning o'ng ustuni).")],
  "COOH guruhlari halqaga nisbatan endo yoki ekzo joylashishi mumkin.", "Siklik angidrid hosil bo'lishi uchun ikkala COOH bir tomonda turishi kerak.",
  ("Qaysi izomerlar angidrid bera oladi?", ["sis-izomerlar", "trans-izomerlar", "Hamma izomerlar"]), "stereokimyo, organik sintez")
P('7.3', [m("X + NaOH", 1, "‹m22›"), m("Y + NaOH", 1, "‹m23›")],
  "Y — angidrid.", "Ikkala reaksiya bir xil dinatriyli tuzga olib keladi; suv mollarini tenglang.",
  ("Angidrid ortiqcha ishqorda nima beradi?", ["Dikarbon kislota tuzini", "Murakkab efirni", "Diolni"]), "organik sintez")
P('7.4', [s("A ning molyar massasi", 1, 308, "g mol^−1^"), m("X1 dan A ga reaksiyalar", 1, "Yodlaktonlanish, so'ng kislotalash:\n\n‹m24›")],
  "Titrlash natijasidan A ning mol sonini toping.", "A da bitta erkin COOH bor; I~2~ qo'sh bog'ga hujum qilganda karboksilat ichki nukleofil bo'ladi.",
  ("I~2~ bilan qanday reaksiya boradi?", ["Yodlaktonlanish", "Qo'sh bog'ga ikkita yod atomi birikishi", "Dekarboksillanish"]), "organik sintez, stexiometriya")
P('7.5', [m("A dan C hosil bo'lishi", 1, "‹m25›"), m("C ning suv bilan reaksiyasi", 1, "‹m26›")],
  "C da yod yo'q va u gidrolizlanadi.", "Erkin COOH yod tutgan uglerodga ichki nukleofil bo'lib hujum qiladi.",
  ("C qanday birikma?", ["Dilakton", "Angidrid", "To'yinmagan kislota"]), "organik sintez, mexanizm")
P('7.6', m("X ning stereokimyoviy formulasi", 1, "*endo*,*endo*-*sis*-izomer:\n\n‹m27›"),
  "X qizdirilganda angidrid beradi va yodlaktonlanadi.", "Lakton halqasi yopilishi uchun karboksil guruhlari qo'sh bog' tomonga qaragan bo'lishi kerak.",
  ("Yodlaktonlanish uchun COOH qanday joylashishi kerak?", ["endo", "ekzo", "Farqi yo'q"]), "stereokimyo, organik sintez")
P('7.7', m("B dan A ga reaksiyalar", 1, "Lakton gidrolizi, so'ng qayta laktonlanish:\n\n‹m28›"),
  "HCl bilan qizdirilganda lakton halqasi qaytar ravishda ochiladi.", "Avval gidroksikislota hosil bo'ladi, so'ng barqarorroq lakton yopiladi.",
  ("Birinchi bosqich qaysi?", ["Lakton halqasining gidrolizi", "Yodning ajralishi", "Dekarboksillanish"]), "mexanizm, organik sintez")
P('7.8', t("A va B diastereomerlarmi?", 1, "Ha|Yo'q", "Yo'q", oz=True),
  "Diastereomerlarda atomlarning bog'lanish tartibi bir xil bo'ladi.", "A va B da lakton kislorodi qaysi uglerodga bog'langanini solishtiring.",
  ("Diastereomer ta'rifi qaysi?", ["Bog'lanish tartibi bir xil, fazoviy joylashuvi farqli, ko'zgu aksi bo'lmagan izomerlar", "Bog'lanish tartibi turlicha izomerlar", "Bir-birining ko'zgu aksi bo'lgan izomerlar"]), "stereokimyo")
