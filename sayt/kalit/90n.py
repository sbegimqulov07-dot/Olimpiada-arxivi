MANBA = "Yechimlar — 22-IChO (Parij, 1990) rasmiy yechimlarining o'zbekcha tarjimasi (A. Sirota, IUVENTA to'plami)."
BALL_RASMIY = False

# 1-masala
P('1.1', m("Reaksiya tenglamalari", 5, "Ca~3~(PO~4~)~2~ + 4 H~3~PO~4~ → Ca(H~2~PO~4~)~2~ + 2 HF\n\nCaCO~3~ + 2 H~3~PO~4~ → Ca(H~2~PO~4~)~2~ + CO~2~↑ + H~2~O\n\nCa~3~(PO~4~)~2~ + 2 H~2~SO~4~ + 4 H~2~O → 2 CaSO~4~⋅2 H~2~O + Ca(H~2~PO~4~)~2~\n\nCaF~2~ + H~2~SO~4~ + 2 H~2~O → CaSO~4~⋅2 H~2~O + 2 HF↑\n\nCaCO~3~ + H~2~SO~4~ + H~2~O → CaSO~4~⋅2 H~2~O + CO~2~↑\n\n(Manbada birinchi tenglama noto'g'ri; to'g'risi tarjimon izohida. Baholash o'zingizga: tenglamalaringiz izohdagi to'g'ri variantga mos kelsa, to'liq ball qo'ying.)"),
  "Apatitdagi har bir komponent (Ca~3~(PO~4~)~2~, CaF~2~, CaCO~3~) qaysi kislota bilan reaksiyaga kirishadi?", "Fosfat kislota Ca(H~2~PO~4~)~2~ hosil qiladi, sulfat kislota esa gips CaSO~4~⋅2H~2~O beradi; ftor HF, karbonat CO~2~ sifatida chiqib ketadi.",
  ("Ca~3~(PO~4~)~2~ ga H~3~PO~4~ ta'sir qilsa nima hosil bo'ladi?", ["Ca(H~2~PO~4~)~2~", "CaHPO~4~ va H~2~O", "P~2~O~5~ va CaO"]), "stexiometriya, eritmalar")
P('1.2', s("Apatit massasi m~0~", 5, 2.79, "g", 2),
  "1 g apatitdagi har bir komponent molini analiz foizlaridan toping.", "Mavjud 50 cm^3^ aralashmadagi H~3~PO~4~ va H~2~SO~4~ miqdorini alohida-alohida sarflaydigan apatit massasini hisoblang va qo'shing.",
  ("Apatit massasi qanday topiladi?", ["Har bir kislotani sarflaydigan apatit massalarini qo'shib", "Faqat fosfat kislota bo'yicha", "Qoldiq massasi bo'yicha"]), "stexiometriya")
P('1.3', s("Nazariy qoldiq massasi m~th~", 5, 5.39, "g", 1),
  "Qoldiq tarkibiga nimalar kiradi: Ca(H~2~PO~4~)~2~, hosil bo'lgan gips, avvalgi CaSO~4~ va SiO~2~.", "Har bir komponentning molini 2.79 g apatitga qayta hisoblang va molyar massalarga ko'paytiring.",
  ("Qoldiq massasi nimalarning yig'indisi?", ["Ca(H~2~PO~4~)~2~ + gips + avvalgi CaSO~4~ (gips ko'rinishida) + SiO~2~", "Faqat Ca(H~2~PO~4~)~2~", "Apatit massasi + kislotalar massasi"]), "stexiometriya")
P('1.4', m("Kutilmagan mahsulotlardan ikkitasi", 5, "Qoldiqdagi suv va reaksiyaga kirishmagan CaF~2~ (0.1 g farqni tushuntiradi)."),
  "Nazariy massa bilan tajriba massasi o'rtasidagi farq qaysi tomonga ketgan?", "Suvsizlantirish to'liq bo'lmasa va qiyin eriydigan tuzlar to'liq reaksiyaga kirishmasa, qoldiqda nima ortiqcha bo'ladi?",
  ("Tajriba massasi nazariydan katta bo'lsa, sababi nima?", ["Qoldiqda qo'shimcha moddalar (suv, reaksiyaga kirishmagan tuz) bor", "Apatit kam olingan", "Mahsulot bug'lanib ketgan"]), "stexiometriya, analitik kimyo")
P('1.5', s("r~exp~", 5, 111, "%", 2),
  "n~2~ ni filtratdagi eruvchan mahsulot massasidan toping.", "n~1~ ni P~2~O~5~ hisobida, n~0~ ni apatitdagi fosfat bo'yicha oling.",
  ("n~2~ qanday topiladi?", ["Eruvchan mahsulot massasini Ca(H~2~PO~4~)~2~ ning molyar massasiga bo'lib", "Qoldiq massasini apatit massasiga bo'lib", "Gips massasini 172 ga bo'lib"]), "stexiometriya")
P('1.6', s("r (haqiqiy unumga yaqinroq qiymat)", 5, 96, "%", 2),
  "Filtrdagi qoldiq gipsning bir qismi suvda erib ketgan.", "50 cm^3^ suvda 2.3 g dm^−3^ eruvchanlik bo'yicha qancha gips erishini hisoblab, eruvchan mahsulot massasidan ayiring.",
  ("Nega tajribaviy unum 100 % dan yuqori chiqdi?", ["Gipsning bir qismi erib, eruvchan mahsulotga qo'shilib qolgan", "Fosfat kislota ortiqcha olingan", "Apatit tarkibi noto'g'ri berilgan"]), "stexiometriya, eritmalar")

# 2-masala
P('2.1', m("Konyugat asos hosil bo'lish tenglamasi", 1, "[Cu(H~2~O)~4~]^2+^ + H~2~O → H~3~O^+^ + [Cu(OH)(H~2~O)~3~]^+^"),
  "Gidratlangan ion kislota sifatida suv bilan qanday ta'sirlashadi?", "Kislota proton beradi; konyugat asos — protonini yo'qotgan zarra.",
  ("Konyugat asos qaysi?", ["[Cu(OH)(H~2~O)~3~]^+^", "[Cu(H~2~O)~5~]^2+^", "Cu(OH)~2~"]), "kislota-asos muvozanati, koordinatsion kimyo")
P('2.2', s("pK~a~", 1, 7.30, "", 2),
  "K~a~ ni pH dan [H~3~O^+^] topib hisoblang.", "[H~3~O^+^] = [konyugat asos] deb oling, kislota konsentratsiyasi 1.00×10^−2^ M.",
  ("K~a~ ifodasida [H~3~O^+^] va [konyugat asos] haqida nima deyish mumkin?", ["Ular teng", "Konyugat asos ancha ko'p", "[H~3~O^+^] 10^−7^ ga teng"]), "kislota-asos muvozanati")
P('2.3', [s("Cu(OH)~2~ cho'kadigan pH", 1, 5, "", 5), m("Konyugat asosning arzimasligi", 1, "[Cu(OH)(H~2~O)~3~^+^] : [Cu(H~2~O)~4~^2+^] = K~a~ : 10^−pH^ = 10^−7.3^ : 10^−5^ = 1 : 200 — konyugat asos arzimas.")],
  "Cho'kish boshlanishi uchun [Cu^2+^][OH^−^]^2^ qanday qiymatga yetishi kerak?", "[OH^−^] dan pOH, undan pH ni toping; so'ng shu pH da K~a~ yordamida kislota va asos nisbatini hisoblang.",
  ("Cho'kish sharti qaysi?", ["[Cu^2+^][OH^−^]^2^ = K~sp~", "[Cu^2+^][OH^−^] = K~sp~", "[Cu^2+^]^2^[OH^−^] = K~sp~"]), "eritmalar, muvozanat")
P('2.4', [m("Disproporsiyalanish tenglamasi", 1, "2 Cu^+^ → Cu^2+^ + Cu"), s("Muvozanat konstantasi K", 1, 1e6, "", 35)],
  "Disproporsiyada Cu^+^ ham oksidlanadi, ham qaytariladi.", "ΔE = E~1~^0^ − E~2~^0^ ni Nernst tenglamasidagi log K ga bog'lang.",
  ("Qaysi ifoda to'g'ri?", ["E~1~^0^ − E~2~^0^ = 0.059 log K", "E~1~^0^ + E~2~^0^ = 0.059 log K", "E~1~^0^ · E~2~^0^ = log K"]), "elektrokimyo, muvozanat")
P('2.5', [s("[Cu^+^]", 1, 7.07e-5, "mol dm^−3^", 3), s("[Cu^2+^]", 1, 4.96e-3, "mol dm^−3^", 3)],
  "Mis balansi va muvozanat konstantasi — ikkita tenglama, ikkita noma'lum.", "[Cu^2+^] ni K·[Cu^+^]^2^ orqali ifodalab, mis balansiga qo'ying.",
  ("Mis balansi qanday yoziladi?", ["[Cu^+^] + [Cu^2+^] + (hosil bo'lgan Cu) = jami; Cu^2+^ ning har bir moli ikki Cu^+^ ga mos", "[Cu^+^] = [Cu^2+^]", "[Cu^+^] + [Cu^2+^] = 1×10^−2^ faqat Cu^+^ uchun"]), "eritmalar, muvozanat")
P('2.6', m("Disproporsiyalanadigan yana ikkita zarra, tenglamalar va sharoit", 1, "2 H~2~O~2~ → 2 H~2~O + O~2~ (KMnO~4~, Fe^3+^ va boshqalar katalizlaydi);\n\nCl~2~ + 2 OH^−^ → Cl^−^ + ClO^−^ + H~2~O (asosli sharoit)."),
  "Bir element ham oksidlovchi, ham qaytaruvchi vazifasini bajaradigan zarralarni o'ylang.", "Peroksidning kislorodi −1 oksidlanish darajasida; galogenlar ishqorda nima hosil qiladi?",
  ("Disproporsiyalanish nima?", ["Bir zarra ham oksidlanib, ham qaytarilishi", "Ikki zarra o'rtasida elektron almashinuvi", "Zarra faqat oksidlanishi"]), "elementlar kimyosi, elektrokimyo")
P('2.7', [m("Cu~2~O barqaror bo'ladigan pH", 1, "pH > 2.4 (manbadagi javob; E~2~ > E~1~, ya'ni 0.42 < 0.177 pH).\n\nTarjimon izohi bo'yicha to'g'ri hisob pH ≈ 3 beradi; o'zingiz hisoblab, har ikkala qiymatni solishtiring."),
          m("Cu~2~O cho'kishini kuzatish tajribasi", 1, "Cu^2+^ ni kislotali yoki asosli muhitda qaytarib Cu~2~O olish mumkin, masalan Fehling eritmasi yoki qaytaruvchi qandlar yordamida.")],
  "Cu~2~O barqaror bo'lishi uchun uning Cu^2+^ dan hosil bo'lish potensiali Cu ga qaytarilish potensialidan katta bo'lishi kerak.", "[Cu^+^] ni K~sp~/[OH^−^] orqali ifodalab, ikkala yarim reaksiya potensialini pH ning funksiyasi sifatida yozing.",
  ("Cu~2~O barqaror bo'lish sharti qaysi?", ["E(Cu^2+^ → Cu~2~O) > E(Cu~2~O → Cu)", "E(Cu~2~O → Cu) > E(Cu^2+^ → Cu~2~O)", "E(Cu^2+^/Cu^+^) = 0"]), "elektrokimyo, eritmalar")
P('2.8', s("E^0^([Cu(NH~3~)~2~]^+^/Cu)", 1, -0.14, "V", 10),
  "Cu^+^/Cu juftining potensialini Cu^+^ konsentratsiyasi kompleks hisobiga o'zgargan holda yozing.", "[Cu^+^] = K~D~[kompleks]/[NH~3~]^2^ ni Nernst tenglamasiga qo'ying; standart holatda kompleks va NH~3~ birlik konsentratsiyada.",
  ("Kompleks hosil bo'lganda potensial qanday o'zgaradi?", ["Kamayadi (Cu^+^ konsentratsiyasi pasayadi)", "Ortadi", "O'zgarmaydi"]), "elektrokimyo, koordinatsion kimyo")
P('2.9', s("pK~D~ ([Cu(NH~3~)~4~]^2+^), K~D~ = 10^−pK~D~", 1, 12, "", 3),
  "Avval Cu^2+^/Cu juftining standart potensialini ikkita berilgan juftdan toping.", "E~3~^0^ = E^0^(Cu^2+^/Cu) − (0.059/2) pK~D~.",
  ("Cu^2+^/Cu standart potensiali qanday topiladi?", ["Ikki juftning elektronlar soni bo'yicha o'rtachasi sifatida: (E~1~^0^ + E~2~^0^)/2", "E~1~^0^ − E~2~^0^", "E~1~^0^ · E~2~^0^"]), "elektrokimyo, koordinatsion kimyo")
P('2.10', [s("E^0^([Cu(NH~3~)~4~]^2+^/[Cu(NH~3~)~2~]^+^)", 1, 0.10, "V", 15), t("[Cu(NH~3~)~2~]^+^ disproporsiyalanadimi", 1, "Ha, disproporsiyalanadi|Yo'q, disproporsiyalanmaydi", "Yo'q, disproporsiyalanmaydi", oz=True)],
  "Standart Gibbs energiyalari additiv: ΔG^0^ = −nFE^0^.", "Disproporsiya uchun qaytarilish potensiali oksidlanish potensialidan katta bo'lishi kerak.",
  ("Qaysi shart disproporsiyaga olib keladi?", ["E(qaytarilish) > E(oksidlanish)", "E(qaytarilish) < E(oksidlanish)", "E(qaytarilish) = 0"]), "elektrokimyo")

# 3-masala
P('3.1', m("Sintez sxemasi", 3, "‹m3›\n\n(benzol → xlorbenzol → 4-bromxlorbenzol → Grinyar reaktivi → 4-xlorbenzoy kislota → metil 4-xlorbenzoat)"),
  "Xlorbenzolda ikkinchi o'rinbosar qaysi holatga kiradi?", "Karboksil guruhi Grinyar reaktivi va CO~2~ orqali kiritiladi; esterlashda diazometan ishlatiladi.",
  ("Diazometan karboksil kislotani nimaga aylantiradi?", ["Metil efirga", "Aldegidga", "Amidga"]), "organik sintez")
P('3.2', m("J → K", 1, "‹m4›"),
  "Lakton — halqali murakkab efir; uni ochish uchun nima kerak?", "Ishqor bilan gidroliz, so'ng kislota bilan protonlash.",
  ("Laktonni ochish usuli qaysi?", ["Ishqoriy gidroliz, so'ng kislota bilan protonlash", "Qaytarish LiAlH~4~ bilan", "Oksidlash"]), "organik sintez")
P('3.3', m("K → L", 1, "‹m4›"),
  "Karboksil guruhi ham, spirt guruhi ham xlorga almashadi.", "Spirt va kislota gidroksillarini birgalikda xlorga almashtiradigan reagent.",
  ("Qaysi reagent bir vaqtda –OH va –COOH ni xlorga aylantiradi?", ["Fosfor(III) xlorid yoki shunga o'xshash xlorlovchi reagent", "Suvli NaCl", "Suyultirilgan HCl"]), "organik sintez")
P('3.4', [m("M, N va O tuzilishlari", 3, "‹m5›"), m("M hosil bo'lish mexanizmi (Grinyar reaksiyasi)", 2, "‹m6›")],
  "Efirga ortiqcha Grinyar reaktivi qo'shilsa, karbonil uglerodiga necha marta birikadi?", "HBr peroksid ishtirokida alkenga qarama-qarshi (radikal) yo'nalishda birikadi.",
  ("HBr + peroksid + vinil guruhi", ["Antimarkovnikov birikishi", "Markovnikov birikishi", "Gidrogenlanish"]), "organik sintez, mexanizm")
P('3.5', m("P tuzilishi va mexanizmi", 3, "‹m7›"),
  "AlCl~3~ ishtirokida atsilxloriddan qanday elektrofil hosil bo'ladi?", "Ftorbenzolda o'rinbosar F ga nisbatan qaysi holatda kiradi?",
  ("Reaksiya turi qaysi?", ["Friedel–Krafts atsillanishi", "Nukleofil o'rin olish", "Radikal birikish"]), "organik sintez, mexanizm")
P('3.6', m("Karbonil guruhini aniqlash usullari", 2, "Kimyoviy: fenilgidrazinlar bilan aniq suyuqlanish haroratiga ega fenilgidrazonlar hosil bo'lishi.\n\nFizikaviy: IQ spektrida 1740 cm^−1^ da yutilish.\n\nAldegid emasligini Tollens sinovi (kumush ko'zgu) bilan tekshirish: ketonlar kumush ionlarini qaytarmaydi, aldegidlar qaytaradi."),
  "Karbonil guruhi bilan reaksiyaga kirishib, kristall hosila beradigan reagentni o'ylang.", "Aldegidlar yengil oksidlanadi, ketonlar esa yo'q.",
  ("Aldegidni ketondan qaysi sinov ajratadi?", ["Tollens sinovi", "Fenilgidrazin bilan sinov", "IQ yutilishi"]), "analitik kimyo, spektroskopiya")
P('3.7', m("Galoperidol tuzilishi", 2, "‹m8›"),
  "P ning xlorli uchi O ning NH guruhi bilan qanday ta'sirlashadi?", "Reaksiya asosli muhitda 1 : 1 mol nisbatda, HCl ajraladi.",
  ("Qanday bog' hosil bo'ladi?", ["C–N bog'i (aminning alkillanishi)", "C–O bog'i", "C=C bog'i"]), "organik sintez")
P('3.8', [t("1-proton (HO–)", 1, "singlet|dublet|triplet|kvartet|kvintet", "singlet", oz=True), t("2-proton (HO–CH~2~)", 1, "singlet|dublet|triplet|kvartet|kvintet", "triplet", oz=True),
          t("3-proton (o'rtadagi CH~2~)", 1, "singlet|dublet|triplet|kvartet|kvintet", "kvintet", oz=True), t("4-proton (CH~2~–CO)", 1, "singlet|dublet|triplet|kvartet|kvintet", "triplet", oz=True),
          t("5-proton (COOH)", 1, "singlet|dublet|triplet|kvartet|kvintet", "singlet", oz=True)],
  "Signal multipletligi qo'shni uglerodlardagi protonlar soniga bog'liq (n + 1 qoidasi).", "Spirt va kislota protonlari almashinuvi tufayli qo'shni proton bilan ajralmaydi.",
  ("n + 1 qoidasida n nima?", ["Qo'shni uglerodlardagi ekvivalent protonlar soni", "Shu uglerodning protonlari soni", "Molekuladagi barcha protonlar soni"]), "spektroskopiya",
  yechim="Proton raqamlari: 1 — OH, 2 — HOCH~2~, 3 — o'rtadagi CH~2~, 4 — CH~2~CO, 5 — COOH.\n\n‹m9›")

# 4-masala
P('4.1', m("Issiqlik balansi", 2, r"Ajralgan issiqlik 1 mol ZnS, 1.5 mol O~2~ va 6 mol N~2~ ni qizdiradi: $293.3\,(T-298) = 448\,980$ J mol^−1^, T ≈ 1830 K > 1350 K, demak reaksiya o'z-o'zini ta'minlaydi."),
  "Reagentlarni 1350 K gacha qizdirish uchun qancha issiqlik kerak va reaksiya qancha beradi?", "Havoda kislorod : azot = 1 : 4 — 1.5 mol O~2~ bilan qancha N~2~ keladi?",
  ("Qizdirilishi kerak bo'lgan komponentlar qaysilar?", ["ZnS, O~2~ va havo azoti", "Faqat ZnS", "Faqat O~2~"]), "termodinamika")
P('4.2', [s("Aralashmaning maksimal harorati", 2, 1830, "K", 2), t("Reaksiya o'z-o'zini ta'minlaydimi", 1, "Ha|Yo'q", "Ha")],
  "Issiqlik ΔH ni ishtirok etuvchi barcha moddalarning issiqlik sig'imlari yig'indisiga bo'ling.", "Natijani 1350 K bilan solishtiring.",
  ("Yig'indi issiqlik sig'imiga nimalar kiradi?", ["1 mol ZnS + 1.5 mol O~2~ + 6 mol N~2~", "Faqat mahsulotlar (ZnO va SO~2~)", "Faqat ZnS"]), "termodinamika")
P('4.3', s("Minimal ZnS miqdori (100 g rux aldamasida)", 3, 46.9, "g", 2),
  "SiO~2~ ning issiqlik sig'imi ham issiqlikni yutadi.", "ΔH = (293.3 + 72.5 n)(1350 − 298), n — 1 mol ZnS ga to'g'ri keladigan SiO~2~ mol soni.",
  ("Nimani izlash kerak?", ["Eng ko'p SiO~2~ (n) ga yo'l qo'yiladigan holatni, so'ng uni massa ulushiga aylantirish", "Faqat ZnS ning issiqlik sig'imini", "SiO~2~ ning reaksiyada ishtirok etishini"]), "termodinamika, stexiometriya")

# 5-masala
P('5.1', t("Bufer eritmada ko'rinma tartib", 1, "nol|birinchi|ikkinchi|uchinchi", "birinchi", oz=True),
  "Bufer eritmada [H~3~O^+^] o'zgarmaydi.", "Tezlik qonunidagi k/[H~3~O^+^] ni yangi doimiy deb oling.",
  ("[H~3~O^+^] o'zgarmas bo'lsa, tezlik qonuni qanday ko'rinishga keladi?", ["v = k'[NO~2~NH~2~]", "v = k'", "v = k'[NO~2~NH~2~]^2^"]), "kinetika")
P('5.2', t("Eng mos mexanizm", 2, "1-mexanizm|2-mexanizm|3-mexanizm", "3-mexanizm"),
  "Har bir mexanizm uchun tezlik qonunini tez muvozanat va sekin bosqichdan keltirib chiqaring.", "Qaysi mexanizmda tezlik [H~3~O^+^] ga teskari proporsional bo'ladi?",
  ("Tezlik [H~3~O^+^] ga teskari bog'liq bo'lishi uchun nima kerak?", ["Sekin bosqichdan oldin protonni ajratadigan tez muvozanat", "Protonni biriktiradigan tez muvozanat", "Protonsiz bir bosqichli parchalanish"]), "kinetika, mexanizm")
P('5.3', m("Tajribaviy k bilan mexanizm konstantalari orasidagi bog'lanish", 2, r"$k = \dfrac{k_5 k_4}{k_{-4}}$"),
  "Tez muvozanat konstantasini k~4~/k~−4~ sifatida yozing.", "Tezlik = k~5~[NO~2~NH^−^].",
  ("[NO~2~NH^−^] qanday ifodalanadi?", ["K·[NO~2~NH~2~]/[H~3~O^+^]", "K·[NO~2~NH~2~][H~3~O^+^]", "K·[H~3~O^+^]"]), "kinetika, mexanizm")
P('5.4', m("OH^−^ ning katalitik roli", 2, r"[H~3~O^+^] = K~e~/[OH^−^] dan $v = \dfrac{k}{K_e}[\mathrm{NO_2NH_2}][\mathrm{OH^-}]$ — tezlik [OH^−^] ga to'g'ri proporsional."),
  "Suvning ion ko'paytmasi K~e~ = [H~3~O^+^][OH^−^].", "[H~3~O^+^] ni tezlik qonuniga qo'ying.",
  ("Katalizator tezlik qonunida qanday ko'rinadi?", ["Tezlikka kiruvchi, lekin stexiometrik tenglamada yo'q zarra", "Mahsulot sifatida", "Hech qanday"]), "kinetika, kataliz")
P('5.5', m("p ning t va k' ga bog'liqligi", 3, r"$p = p_\infty\,(1 - e^{-k't})$, ya'ni $e^{-k't} = 1 - p/p_\infty$"),
  "N~2~O bosimini [N~2~O] bilan pV = nRT orqali bog'lang.", "Ko'rinma birinchi tartibli reaksiya uchun dp/dt = k'(p~∞~ − p).",
  ("Differensial tenglama qaysi?", ["dp/dt = k'(p~∞~ − p)", "dp/dt = k'p", "dp/dt = k'p^2^"]), "kinetika")
P('5.6', m("Grafik tekshiruv", 2, "ln(1 − p/p~∞~) ning t ga bog'liqligi to'g'ri chiziq beradi (qiyaligi −k'):\n\n‹m10›"),
  "Integral tenglamani chiziqli ko'rinishga keltiring.", "Y o'qida ln(1 − p/p~∞~), X o'qida t.",
  ("Qanday grafik to'g'ri chiziq beradi?", ["ln(1 − p/p~∞~) — t", "p — t", "1/p — t"]), "kinetika")
P('5.7', s("k'", 2, 3.7e-2, "min^−1^", 3),
  "Grafik qiyaligini yoki bitta nuqtadan k' = −ln(1 − p/p~∞~)/t ni hisoblang.", "p~∞~ = 40000 Pa.",
  ("k' ning birligi nima?", ["min^−1^", "mol dm^−3^ min^−1^", "dm^3^ mol^−1^ min^−1^"]), "kinetika")

# 6-masala
P('6.1', [s("Stereoizomerlar soni", 1, 3, ""), m("Optik faol izomerlar va ular orasidagi munosabat", 2, "I va II — treo enantiomerlar (optik faol); III — mezo shakl (optik nofaol). Treo shakl va mezo shakl — diastereomerlar."),
          m("Fischer va Newman tuzilishlari; eng barqaror konformatsiya", 3, "Katalitik deyterlash — sin-deyterlash. Fischer va Newman proyeksiyalari:\n\n‹m18›\n\nEng barqaror konformatsiya — anti shakl (COO^−^ guruhlari orasidagi masofa eng katta):\n\n‹m19›")],
  "Sin-deyterlashda ikkala D alkenning bir tomonidan birikadi.", "Fumar va malein kislotalar bir-biriga nisbatan sis-trans izomerlar: bunda D ning joylashuvi turlicha bo'ladi.",
  ("Sin-birikish nimani anglatadi?", ["Ikkala atom qo'sh bog'ning bir tomonidan birikadi", "Atomlar qarama-qarshi tomonlardan birikadi", "Qo'sh bog' uziladi"]), "stereokimyo, biokimyo")
P('6.2', [s("Sin-degidrogenlash, I va II (fumar kislotadan) — dideyterlangan fumarat", 1, 50, "%"), s("Anti-degidrogenlash, I va II — dideyterlangan fumarat", 1, 0, "%"),
          s("Sin-degidrogenlash, mezo shakl (malein kislotadan) — dideyterlangan fumarat", 1, 0, "%"), s("Anti-degidrogenlash, mezo shakl — dideyterlangan fumarat", 1, 50, "%")],
  "Newman proyeksiyasida qaysi atomlar sin yoki anti holatda ajralishini ko'ring.", "Dideyterlangan fumarat faqat ikkala D yo'qolmasdan qolganda hosil bo'ladi.",
  ("Anti-eliminatsiyada qaysi atomlar ajraladi?", ["Qarama-qarshi tomonda turgan (anti) atomlar", "Bir tomonda turgan atomlar", "Qo'shni uglerodlardagi D lar"]), "stereokimyo, biokimyo")
P('6.3', t("Fermentativ degidrogenlash stereokimyosi", 1, "sin|anti", "anti", oz=True),
  "Tajribada dideyterlangan fumarat ulushi (4 % va 48.5 %) qaysi hisobga mos?", "6.2 dagi jadval bilan solishtiring.",
  ("Tajriba natijasi nimani ko'rsatadi?", ["Anti-eliminatsiya", "Sin-eliminatsiya", "Radikal mexanizm"]), "stereokimyo, biokimyo")
P('6.4', [t("Suv birikish stereokimyosi", 1, "sin|anti", "anti", oz=True), m("Stereokimyoviy yo'l", 2, "‹m21›\n\n‹m22›\n\n‹m23›")],
  "Sin-birikish qanday (2R,3S) / (2S,3R) beradi, anti-birikish-chi?", "Mahsulot (2S,3S) bo'lishi uchun suv va D qaysi tomondan birikishi kerak?",
  ("Anti-birikishda H va OH qanday birikadi?", ["Qo'sh bog'ning qarama-qarshi tomonlaridan", "Bir tomondan", "Bog' uzilgandan keyin"]), "stereokimyo, biokimyo")
P('6.5', m("Mexanizm bosqichlari", 3, "‹m24›"),
  "Asos efir bilan reaksiyaga kirishib nima hosil qiladi?", "Karbanion aldegid karbonil uglerodiga birikadi.",
  ("Asos efirning qaysi qismidan proton oladi?", ["α-uglerod (karbonil yonidagi)", "Alkoksi guruhidan", "Karbonil kislorodidan"]), "mexanizm, organik sintez")
P('6.6', m("Ishlatiladigan ferment", 1, "Fumaraza (savol shartida 6.4 dagi suv birikish reaksiyasiga teskari reaksiya).\n\nManbadagi javob matni: «Agar ferment enantiospetsifik birikishni amalga oshirmaganida, (2R)(3R) hosil bo'lar edi. Demak: enantiospetsifik anti-birikish.» — bu matn aslida 6.4 ga tegishli."),
  "Qaysi ferment fumarat va malat orasidagi suv birikish/ajralish reaksiyasini katalizlaydi?", "Krebs siklidagi oldingi qadamda xuddi shu ferment ishlatilgan.",
  ("Ferment nomi?", ["Fumaraza", "Malatsintetaza", "Suksinatdegidrogenaza"]), "biokimyo")
P('6.7', m("(S)-Malatning ikkita Fischer proyeksiyasi", 3, "‹m25›"),
  "R-konfiguratsiyali CHDT guruhidagi H, D, T joylashuvini fermentativ reaksiyada saqlanishini hisobga oling.", "Tritiy (Y = T) uglerod bilan birikib qoladi; X — H yoki D.",
  ("Qaysi izotop yo'qolmaydi?", ["Tritiy (T)", "Vodorod (H)", "Faqat deyteriy"]), "stereokimyo, biokimyo")
P('6.8', m("S-konfiguratsiyali nishonlangan atsetil guruhidan olinadigan mahsulotlar", 3, "‹m26›"),
  "Konfiguratsiya 3-uglerodda teskarilanadi.", "6.7 dagi tuzilishlar bilan solishtiring.",
  ("Konfiguratsiya teskarilansa nima o'zgaradi?", ["3-uglerod konfiguratsiyasi qarama-qarshiga o'tadi", "2-uglerod konfiguratsiyasi o'zgaradi", "Hech narsa o'zgarmaydi"]), "stereokimyo, biokimyo")

# 7-masala
P('7.1', [s("Maksimal o'rtacha unum uchun p", 2, 0.95, "", 2), s("Y ning maksimal qiymati", 2, 0.99, "", 1)],
  "Aralashtirishli reaktorda sharoit hamma nuqtada bir xil, shuning uchun o'rtacha unum differensial unumga teng.", "3-rasmdagi egri chiziqning eng yuqori nuqtasini toping.",
  ("Y ning maksimumi qayerda?", ["Egri chiziqning eng yuqori nuqtasida", "p = 0 da", "p = 1 da"]), "kinetika")
P('7.2', t("Siqib chiqarish reaktorida Y", 2, "0.97|0.98|0.99|1.00", "0.98"),
  "Siqib chiqarish reaktorida Y kirishdan chiqishgacha o'zgaradi.", "Kirishda p = 0 da Y = 0.97, chiqishda p = 1 da Y = 0.985.",
  ("O'rtacha unum nima?", ["Y ning p bo'yicha o'rtacha qiymati", "Faqat chiqishdagi qiymat", "Faqat kirishdagi qiymat"]), "kinetika")
P('7.3', m("Yo'qotilgan benzol sohalari", 3, "‹m30›\n\n‹m31›"),
  "Siqib chiqarish reaktorida yo'qotilgan benzol — 1 − p.", "Aralashtirishli reaktorda p = 0.95 gacha yo'qotish 1 − 0.99 = 0.01 ga teng.",
  ("Yo'qotilgan benzol grafikda qanday ko'rinadi?", ["Y = 1 chizig'i va Y egri chizig'i orasidagi yuza", "Egri chiziq ostidagi yuza", "Y = 0.96 va egri chiziq orasidagi yuza"]), "kinetika")
P('7.4', [s("P qurilmasida yillik yo'qotish", 2, 2000, "tonna"), s("MP qurilmasida yillik yo'qotish", 2, 1000, "tonna")],
  "Yo'qotilgan ulush = 1 − o'rtacha unum.", "Yillik sarf 100 000 tonna.",
  ("Yo'qotilgan benzol qanday topiladi?", ["Yillik sarfni (1 − Y) ga ko'paytirib", "Yillik sarfni Y ga ko'paytirib", "Yillik sarfni Y ga bo'lib"]), "stexiometriya")
