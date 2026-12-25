MANBA = "Yechimlar — 10-IChO (Torun, 1978) rasmiy yechimlarining o'zbekcha tarjimasi."
BALL_RASMIY = False

P('1.1', m("Stexiometrik va ionli tenglamalar", 1, "MgCO~3~ + 2 HCl → MgCl~2~ + CO~2~ + H~2~O (MgCO~3~ + 2 H^+^ → Mg^2+^ + CO~2~ + H~2~O); CaSiO~3~ + 2 HCl → CaCl~2~ + SiO~2~ + H~2~O (CaSiO~3~ + 2 H^+^ → Ca^2+^ + SiO~2~ + H~2~O)"),
  "Shartga ko'ra xrom birikmalari kislota bilan reaksiyaga kirishmaydi.", "Qolgan ikki tuz — karbonat va silikat — kuchli kislota bilan nima berishini yozing.",
  ("Silikat tuzidan kislota ta'sirida nima ajralib qoladi?", ["SiO~2~", "Si", "SiH~4~"]), "stexiometriya")
P('1.2', [s("Fe(CrO~2~)~2~ massa ulushi", 1, 22.37, "%", foiz=0.6), s("Mg(CrO~2~)~2~ massa ulushi", 1, 38.47, "%", foiz=0.6),
          s("MgCO~3~ massa ulushi", 1, 16.86, "%", foiz=0.8), s("CaSiO~3~ massa ulushi", 1, 22.30, "%", foiz=0.8),
          s("n(Fe(CrO~2~)~2~) 1 kg rudada", 1, 1, "mol", foiz=2), s("n(Mg(CrO~2~)~2~) 1 kg rudada", 1, 2, "mol", foiz=2),
          s("n(MgCO~3~) 1 kg rudada", 1, 2, "mol", foiz=2), s("n(CaSiO~3~) 1 kg rudada", 1, 2, "mol", foiz=2)],
  "Temir faqat bitta birikmada bor — shundan boshlang.", "Cr~2~O~3~ va MgO balanslaridan ketma-ket Mg(CrO~2~)~2~ va MgCO~3~ ni toping; CaSiO~3~ — 100 % gacha qoldiq.",
  ("Fe~2~O~3~ ning 1 moliga necha mol Fe(CrO~2~)~2~ mos keladi?", ["2 mol", "1 mol", "3 mol"]), "stexiometriya, analitik kimyo")
P('1.3', s("Qoldiqdagi Cr~2~O~3~ massa ulushi", 1, 63.0, "%", foiz=0.8),
  "Kislotada nima eriydi va nima qattiq qoladi? SiO~2~ ni unutmang.", "Eritmaga MgCO~3~ to'liq, CaSiO~3~ dan esa faqat CaO qismi o'tadi; Cr~2~O~3~ massasi o'zgarmaydi.",
  ("CaSiO~3~ dan qoldiqda nima qoladi?", ["SiO~2~", "CaO", "Hech narsa"]), "stexiometriya")
P('1.4', s("Nayning reaksiyadan keyingi massasi (1 kg ruda uchun)", 1, 500.0, "g", foiz=0.1),
  "CaO bilan to'ldirilgan nay qaysi gazni yutadi?", "Gaz faqat karbonatdan ajraladi; uning massasini 1.2-punktdagi mol miqdordan toping va nay massasiga qo'shing.",
  ("HCl bilan reaksiyada qaysi gaz ajraladi?", ["CO~2~", "H~2~", "Cl~2~"]), "stexiometriya, gazlar")

P('2.1', s("n(Fe^2+^) : n(Ca^2+^) (bir songa nisbatan)", 1, 1.0, "", foiz=1),
  "Qizdirilgan qo'ng'ir cho'kma qaysi oksid ekanini aniqlang va 10 dm^3^ ga qayta hisoblang.", "Fe^2+^ miqdorini FeO ekvivalentida qattiqlik gradusiga o'tkazing; qolgan qattiqlik CaO ga tegishli.",
  ("Ammiak bilan cho'ktirib qizdirilganda temirdan qanday suvsiz mahsulot olinadi?", ["Fe~2~O~3~", "FeO", "Fe(OH)~2~"]), "analitik kimyo, stexiometriya")
P('2.2', s("Cho'kma massasi", 1, 2.42, "g", foiz=0.6),
  "Temirning yarmi Fe^2+^, yarmi Fe^3+^ holida cho'kadi.", "Ikki xil fosfatning formulasini yozib, har birining massasini temir mollaridan toping.",
  ("Na~3~PO~4~ Fe^2+^ va Fe^3+^ bilan qanday tuzlar beradi?", ["Fe~3~(PO~4~)~2~ va FePO~4~", "FePO~4~ va Fe~2~(PO~4~)~3~", "Fe(PO~4~)~2~ va Fe~3~PO~4~"]), "stexiometriya, eritmalar")

P('3.1', s("Xromga sarflangan zaryad ulushi", 1, 14.0, "%", foiz=1),
  "O'tgan umumiy zaryadni Faradey sonlarida toping.", "Xrom(VI) dan metallgacha nechta elektron kerakligini hisobga oling.",
  ("CrO~3~ dan 1 mol Cr olish uchun necha mol elektron kerak?", ["6", "3", "2"]), "elektrokimyo")
P('3.2.a', s("V(katod gazi) : V(anod gazi) (eng oddiy farazda)", 1, 1.720, "", foiz=0.6),
  "Eng oddiy faraz: katodda qolgan zaryad bitta gazga, anodda esa butun zaryad boshqa gazga sarflanadi.", "Faradey qonuni bo'yicha har bir gazning molini toping (1 mol gaz uchun elektronlar soni har xil).",
  ("Anodda butun zaryad qaysi gaz ajralishiga sarflanadi deb faraz qilinadi?", ["O~2~", "H~2~", "Cl~2~"]), "elektrokimyo, gazlar")
P('3.2.b', [s("Katodda H~2~ bo'yicha tok unumi", 1, 56.5, "%", foiz=0.8), s("Anodda O~2~ bo'yicha tok unumi", 1, 70.5, "%", foiz=0.8),
            m("Nomuvofiqlikni tushuntirish va tenglama", 1, "Zaryadning 29.5 % i ko'rinadigan natijasiz sarflanadi: siklik jarayon boradi (masalan, CrO~4~^2−^ + 8 H^+^ + 3 e^−^ ⇌ Cr^3+^ + 4 H~2~O, katodda qaytarilib anodda qayta oksidlanadi). Asosiy jarayon: CrO~3~ → Cr + 3/2 O~2~; yonaki: 2 H~2~O → 2 H~2~ + O~2~.")],
  "Hisoblangan nisbat shartdagi 1.603 ga mos keladimi? Anodda gazga aylanmaydigan zaryad ham bo'lishi mumkin.", "Katodda H~2~ unumi η~2~ bo'lsin; anoddagi O~2~ esa Cr cho'ktirish va suv elektrolizidan yig'iladi. Gazlar nisbatidan η~2~ ni toping.",
  ("O~2~ ning miqdori qaysi unumlarga proporsional?", ["η~1~ + η~2~", "Faqat η~2~", "η~2~ − η~1~"]), "elektrokimyo")

P('4.1', [s("p' (500 K)", 1, 168.71, "kPa", foiz=0.3), s("p' (800 K)", 1, 269.93, "kPa", foiz=0.3), s("p' (1000 K)", 1, 337.41, "kPa", foiz=0.3)],
  "Idish hajmi va modda miqdori o'zgarmaydi.", "Parchalanish bo'lmaganda bosim absolyut haroratga proporsional.",
  ("Izoxorik sharoitda ideal gaz uchun qaysi nisbat o'zgarmas?", ["p/T", "p·T", "p/T²"]), "gazlar")
P('4.2', m("Farqni tushuntirish", 1, "Yuqori haroratda p > p': gaz molekulalari (mollari) soni ortadi — etan termik parchalanadi."),
  "p va p' qaysi haroratlarda ajralib ketadi?", "O'zgarmas hajm va haroratda bosim ortiqligi nimaning o'zgarishini bildiradi?",
  ("Bosim ideal qiymatdan katta bo'lsa, nima ortgan?", ["Gaz mollari soni", "Molekulalar massasi", "Idish hajmi"]), "gazlar, muvozanat")
P('4.3', m("Reaksiya tenglamasi", 1, "C~2~H~6~ ⇌ C~2~H~4~ + H~2~"),
  "Alkanlar qizdirilganda qanday turdagi reaksiyaga uchraydi?", "Mollar sonini oshiradigan va to'yinmagan uglevodorod beradigan jarayonni yozing.",
  ("Etanning termik parchalanishi qanday reaksiya?", ["Degidrogenlanish", "Gidrogenlanish", "Polimerlanish"]), "organik sintez, muvozanat")
P('4.4', [s("α (800 K)", 1, 0.023, "", foiz=4), s("α (1000 K)", 1, 0.484, "", foiz=1.5),
          s("K~p~ (800 K)", 1, 0.146, "kPa", foiz=6), s("K~p~ (1000 K)", 1, 153.18, "kPa", foiz=2)],
  "p = (1 + α)p' munosabatini keltirib chiqaring.", "Parsial bosimlarni p' va α orqali yozib, K~p~ ifodasiga qo'ying.",
  ("1 mol etandan α ulush parchalansa, jami necha mol gaz bo'ladi?", ["1 + α", "1 − α", "2α"]), "muvozanat, gazlar")
P('4.5', s("O'rtacha reaksiya issiqligi ΔH", 1, 231.36, "kJ mol^−1^", foiz=1.5),
  "Ikki haroratdagi K~p~ qiymatlaridan foydalaning.", "Vant-Goff tenglamasini ΔH ga nisbatan yeching; ishoralar va 1/T farqiga e'tibor bering.",
  ("Harorat ortganda K ortsa, reaksiya qanday?", ["Endotermik", "Ekzotermik", "Issiqlik effektisiz"]), "termodinamika, muvozanat")
P('4.6', [t("Harorat ortganda etan konversiyasi", 1, "ortadi|kamayadi|o'zgarmaydi", "ortadi", oz=True),
          t("Bosim ortganda etan konversiyasi", 1, "ortadi|kamayadi|o'zgarmaydi", "kamayadi", oz=True)],
  "Le Shatelye prinsipini qo'llang.", "Reaksiyaning issiqlik effekti ishorasi va gaz mollari sonining o'zgarishiga qarang.",
  ("Bosim oshirilganda muvozanat qaysi tomonga siljiydi?", ["Gaz mollari kam tomonga", "Gaz mollari ko'p tomonga", "Har doim mahsulot tomonga"]), "muvozanat")

P('5.1', m("X ning molekulyar formulasi", 1, "C~8~H~10~"),
  "Yonish mahsulotlaridan C va H miqdorini toping.", "Eng oddiy formulani toping va bug' zichligidan (azotga nisbatan) molyar massani aniqlang.",
  ("Molyar massa qanday topiladi?", ["Azotga nisbiy zichlikni 28 ga ko'paytirib", "Zichlikni 29 ga bo'lib", "Zichlikni 2 ga ko'paytirib"]), "stexiometriya, gazlar")
P('5.2', m("A, B, C hosil bo'lish tenglamalari (moddalar nomi bilan)", 1, "X: o-ksilol → A: ftal kislota → B: ftal angidrid ‹m1›\n\nA yoki B + ortiqcha 1-butanol (H^+^, qizdirish) → C: dibutilftalat ‹m2›"),
  "Oksidlanishda kislota hosil bo'ladi va qizdirilganda suv yo'qotadi.", "Qizdirilganda oson angidrid beradigan aromatik dikarbon kislotada guruhlar qanday joylashgan bo'lishi kerak?",
  ("Qaysi dikarbon kislota oson siklik angidrid beradi?", ["Orto-izomer", "Meta-izomer", "Para-izomer"]), "organik sintez")
P('5.3', [m("Y ning nomi va sintez tenglamasi", 1, "Fenolftalein: ftal angidrid + 2 fenol (H~2~SO~4~ yoki ZnCl~2~) → fenolftalein + H~2~O ‹m3›"),
          m("Kislotali va ishqoriy muhitdagi tuzilishi va rangi", 1, "Kislotali muhitda rangsiz (lakton shakli), ishqoriy muhitda qirmizi-qizil (xinoid anion) ‹m4›")],
  "Ftal angidrid va fenoldan keng tanilgan indikator olinadi.", "Bir molekula angidridga ikki molekula fenol kondensatsiyalanadi; ishqorda lakton halqasi ochiladi.",
  ("Kondensatsiyada angidridga necha molekula fenol qo'shiladi?", ["2", "1", "4"]), "organik sintez, kislota-asos muvozanati")
P('5.4', m("Ikkita rasmiy (Kekule) va hozirgi tuzilish formulasi", 1, "Ikkita Kekule strukturasi ‹m5›; hozirgi yozuv (delokallashgan π-bog'lar) ‹m6›"),
  "Qo'sh bog'lar halqada ikki xil joylashishi mumkin.", "Metil guruhlari orasidagi C−C bog' qo'sh yoki oddiy bo'lgan ikki variantni chizing, so'ng delokallashgan shaklni yozing.",
  ("Kekule shakllarida nima farq qiladi?", ["Qo'sh bog'larning o'rni", "Metil guruhlari soni", "Vodorodlar soni"]), "tuzilish va bog'lanish")
P('5.5', m("Ozonoliz tenglamasi va 3 : 2 : 1 nisbatni tushuntirish", 1, "Ikki Kekule strukturasidan 1 : 1 nisbatda ikki xil triozonid hosil bo'ladi; gidroliz D (glioksal), E (metilglioksal), F (diasetil) ni 3 : 2 : 1 nisbatda beradi ‹m7› ‹m8›"),
  "Ikkala rasmiy strukturani alohida ozonolizlang.", "Har bir strukturada qo'sh bog'lar uziladi; mahsulotlarni ikkalasidan yig'ib sanang.",
  ("Ozonoliz nimani uzadi?", ["C=C qo'sh bog'larini", "C−H bog'larini", "C−CH~3~ bog'larini"]), "mexanizm, organik sintez")
P('5.6', m("G, H, I hosil bo'lish tenglamalari (nomlari bilan)", 1, "D (glioksal) → glioksil kislota → G: oksalat kislota ‹m9›; E (metilglioksal) → H: piruvat kislota ‹m10›; F (diasetil) + H~2~O~2~ → I: sirka kislota ‹m11›"),
  "Yumshoq oksidlovchi aldegid guruhlarini oksidlaydi; diketon esa bardoshli.", "G ning KMnO~4~ titrlashidan uning molyar massasini tekshiring.",
  ("Qaysi mahsulot yumshoq oksidlashda o'zgarmaydi?", ["Aldegid guruhi bo'lmagan diketon", "Dialdegid", "Ketoaldegid"]), "organik sintez, analitik kimyo")
P('5.7', [m("Ikki rasmiy va zamonaviy formula", 1, "Benzol: Kekule formulalari ‹m12› va zamonaviy yozuv ‹m13›"),
          t("Asosiy birikma formulasi bilan bog'liq kimyogar", 1, "Kekule|Dyuar|Ladenburg|Berselius", "Kekule", oz=True),
          m("Ozonoliz mahsulotlari", 1, "Triozonid gidrolizlanganda glioksal (3 mol) va H~2~O~2~ (3 mol) hosil bo'ladi ‹m14›")],
  "o-Ksilol qaysi oddiyroq aromatik uglevodorodning hosilasi?", "Uning halqali formulasi 1865-yilda taklif qilingan; ozonolizda barcha qo'sh bog'lar uziladi.",
  ("Asosiy birikma qaysi?", ["Benzol", "Toluol", "Naftalin"]), "tuzilish va bog'lanish, organik sintez")
