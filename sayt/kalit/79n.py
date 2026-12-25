MANBA = "Yechimlar — 11-IChO (Leningrad, 1979) rasmiy yechimlarining o'zbekcha tarjimasi."
BALL_RASMIY = False

def T(r, nomi, v, j, i1, i2, q, teg):
    togri = [v[k] for k in j]
    P(r, t(nomi, 1, v, togri, kop=len(j) > 1), i1, i2, q, teg)
L = "ABCDE"
def V(*x): return [f"{L[i]}) {a}" for i, a in enumerate(x)]
son = V("1", "2", "3", "4", "5")

T('1.1', "Oksidlanadigan element", V("uglerod", "vodorod", "kaliy", "marganes", "kislorod"), [0],
  "Permanganat oksidlovchi; reaksiyada etilendan diol hosil bo'ladi.", "Har bir elementning reaksiyadan oldingi va keyingi oksidlanish darajasini solishtiring.",
  ("Oksidlanish nima?", ["Oksidlanish darajasining ortishi", "Oksidlanish darajasining kamayishi", "Proton biriktirish"]), "stexiometriya, organik sintez")
T('1.2', "CO~2~ hajmi (taxminan, l)", son, [2],
  "Ikkala reagentning mol miqdorini toping va qaysi biri kamomadda ekanini aniqlang.", "H~2~SO~4~ ikki negizli: 1 mol kislota 2 mol gidrokarbonatni parchalaydi.",
  ("Gaz hajmi qaysi reagent bo'yicha hisoblanadi?", ["Kamomaddagi reagent", "Ortiqcha reagent", "Massasi kattaroq reagent"]), "stexiometriya, gazlar")
T('1.3', "Eng ko'p issiqlik beradigan gaz", V("propan", "metan", "atsetilen", "etilen", "barchasi bir xil beradi"), [0],
  "Bir xil hajmdagi gazlarda molekulalar soni bir xil.", "Bitta molekuladagi oksidlanadigan C va H atomlari (bog'lari) sonini solishtiring.",
  ("1 l gazning yonish issiqligi nimaga bog'liq?", ["Bir molning yonish issiqligiga", "Gazning rangiga", "Faqat H/C nisbatiga"]), "termodinamika")
T('1.4', "C~3~H~5~Br izomerlari soni", son, [4],
  "To'yinmaganlik darajasi 1: qo'sh bog' yoki halqa bo'lishi mumkin.", "Qo'sh bog'li izomerlarda geometrik (sis/trans) izomeriyani ham hisobga oling.",
  ("C~3~H~5~Br da to'yinmaganlik darajasi nechaga teng?", ["1", "0", "2"]), "stereokimyo, tuzilish va bog'lanish")
T('1.5', "Eng yaxshi dvigatel yoqilg'isi", V("siklooktan", "2,2-dimetilgeksan", "normal oktan", "3-etilgeksan", "2,2,4-trimetilpentan"), [4],
  "Yoqilg'i sifati oktan soni bilan baholanadi.", "Uglevodorod zanjiri tarmoqlangan sari detonatsiyaga chidamlilik ortadi.",
  ("Oktan sonining 100 nuqtasi nimaga asoslangan?", ["Kuchli tarmoqlangan alkanga", "Normal geptanga", "Siklik alkanga"]), "tuzilish va bog'lanish")
T('1.6', "Reaksiyaga kirishadigan moddalar", V("CO~2~", "K~2~SO~4~", "HCl", "NaOH", "magniy"), [3, 4],
  "33-element — mishyak; uning yuqori oksidi suvda nima hosil qilishini o'ylang.", "Kislota qaysi sinf moddalar bilan reaksiyaga kirishadi? Bir nechta javob bo'lishi mumkin.",
  ("Mishyakning yuqori oksidlanish darajasi nechaga teng?", ["+5", "+3", "+7"]), "elementlar kimyosi")
T('1.7', "KOH eritmasining minimal massa ulushi", V("5 %", "10 %", "15 %", "20 %", "25 %"), [3],
  "Neytrallanishda KOH va HNO~3~ mol nisbati 1 : 1.", "Kerakli KOH massasini toping va eritma massasiga (1 kg) bo'ling.",
  ("3.57 mol HNO~3~ uchun necha mol KOH kerak?", ["3.57 mol", "1.79 mol", "7.14 mol"]), "stexiometriya, eritmalar")
T('1.8', "C~3~H~9~N birikmalari soni", son, [3],
  "Barcha aminlarni sanang: birlamchi, ikkilamchi, uchlamchi.", "Uglerod skeletining to'g'ri va tarmoqlangan variantlarini ham hisobga oling.",
  ("Uchlamchi aminda azotga nechta uglerod radikali bog'langan?", ["3 ta", "1 ta", "2 ta"]), "tuzilish va bog'lanish")
T('1.9', "Azot miqdori eng katta birikma", V("kaliy nitrat", "bariy nitrat", "alyuminiy nitrat", "litiy nitrat", "natriy nitrat"), [3],
  "Har bir nitratning formulasini yozib, azotning massa ulushini solishtiring.", "Bitta NO~3~^−^ guruhiga to'g'ri keladigan kation massasini solishtirish yetarli.",
  ("Massa ulushi qachon katta bo'ladi?", ["Bir nitrat guruhiga to'g'ri keladigan kation massasi kichik bo'lsa", "Kation zaryadi katta bo'lsa", "Molyar massa katta bo'lsa"]), "stexiometriya")
T('1.10', "Xlor birikadigan uglerod", son, [2],
  "Karboksil guruhi qo'sh bog'ga elektron-aktseptor ta'sir qiladi.", "COOH uglerodini 1 deb sanang; H^+^ qaysi uglerodga birikkanda karbokation barqarorroq bo'lishini tekshiring.",
  ("Konjugatsiyalangan kislotaga HCl birikishida Markovnikov qoidasi qanday ishlaydi?", ["Cl karboksildan uzoqroq (β) uglerodga boradi", "Cl karboksilga qo'shni (α) uglerodga boradi", "Cl karboksil uglerodiga boradi"]), "mexanizm, organik sintez")
T('1.11', "Suv mollari soni", son, [3],
  "Ca(NO~3~)~2~·n H~2~O ning molyar massasini n orqali yozing.", "Suvning massa ulushi uchun tenglama tuzib, n ni toping.",
  ("Suv ulushi qanday yoziladi?", ["18n / (M(tuz) + 18n)", "18n / M(tuz)", "M(tuz) / 18n"]), "stexiometriya")
T('1.12', "Eng kuchli kislota", V("benzoy", "2-xlorbenzoy", "4-metilbenzoy", "2-aminobenzoy", "4-brombenzoy"), [1],
  "O'rinbosarlarning elektron ta'sirini solishtiring.", "Elektron tortuvchi guruh anionni barqarorlashtiradi; orto-holat ta'sirini ham hisobga oling.",
  ("Qaysi ta'sir kislota kuchini oshiradi?", ["Anionni barqarorlashtiruvchi elektron tortish", "Halqaga elektron berish", "Molyar massaning kichikligi"]), "kislota-asos muvozanati, tuzilish va bog'lanish")
T('1.13', "Dissotsilanish darajasi eng yuqori kislota", V("HClO", "HClO~2~", "HClO~3~", "HClO~4~", "barchasining darajasi bir xil"), [3],
  "Kislorodli kislotalar qatorida markaziy atomning oksidlanish darajasiga e'tibor bering.", "Anionda manfiy zaryad qancha ko'p kislorodga taqsimlansa, anion shuncha barqaror.",
  ("Kislotaning kuchi nima bilan bog'liq?", ["Anionning barqarorligi bilan", "Kislotaning rangi bilan", "Molekuladagi vodorodlar soni bilan"]), "kislota-asos muvozanati")
T('1.14', "Gidrolizlanmaydigan tuzlar", V("kaliy bromid", "alyuminiy sulfat", "natriy karbonat", "temir(III) nitrat", "bariy sulfat"), [0, 4],
  "Har bir tuzni hosil qilgan kislota va asosning kuchini aniqlang.", "Kuchli kislota va kuchli asos tuzi gidrolizlanmaydi.",
  ("Qaysi tuz gidrolizga uchraydi?", ["Ioni kuchsiz kislota yoki kuchsiz asosga tegishli bo'lgan tuz", "Har qanday eruvchan tuz", "Faqat kuchli kislota va kuchli asos tuzi"]), "kislota-asos muvozanati")
T('1.15', "Havo hajmi (taxminan, l)", son, [3],
  "Ammiakning to'liq yonish tenglamasini tuzing (N~2~ hosil bo'ladi).", "Avval O~2~ hajmini toping, so'ng havoda kislorod taxminan beshdan bir ulush ekanidan foydalaning.",
  ("Havoda O~2~ ning hajmiy ulushi taxminan qancha?", ["21 %", "78 %", "50 %"]), "stexiometriya, gazlar")
T('1.16', "Oksidlanadigan element", V("natriy", "vodorod", "kislorod", "uglerod", "hech qaysi"), [4],
  "Parchalanish tenglamasini yozing.", "Chap va o'ng tomondagi har bir elementning oksidlanish darajasini solishtiring.",
  ("NaHCO~3~ parchalanganda qanday mahsulotlar hosil bo'ladi?", ["Na~2~CO~3~, CO~2~ va H~2~O", "Na, C va H~2~O", "NaH va CO~2~"]), "stexiometriya")
T('1.17', "Muvozanatga ta'sir qilmaydigan o'zgarishlar", V("haroratni oshirish", "bosimni kamaytirish", "katalizator qo'shish", "CO~2~ konsentratsiyasining o'zgarishi", "boshlang'ich modda miqdorini oshirish"), [2, 4],
  "Le Shatelye prinsipi va geterogen muvozanat konstantasining ifodasini eslang.", "Muvozanat konstantasi ifodasiga qattiq moddalar kirmaydi; bir nechta javob to'g'ri bo'lishi mumkin.",
  ("CaCO~3~ ⇌ CaO + CO~2~ uchun K~p~ nimaga teng?", ["p(CO~2~)", "p(CO~2~)·m(CaO)", "1 / p(CO~2~)"]), "muvozanat")
T('1.18', "Pt-anodda hosil bo'ladigan moddalar", V("alyuminiy", "kislorod", "vodorod", "alyuminiy gidroksid", "xlor"), [1, 4],
  "Anodda oksidlanish boradi: qaysi zarrachalar oksidlanishi mumkin?", "Xlorid ionlaridan tashqari suv ham oksidlanishi mumkin; bir nechta javob bo'lishi mumkin.",
  ("Anodda qanday jarayon boradi?", ["Oksidlanish", "Qaytarilish", "Cho'kish"]), "elektrokimyo")
T('1.19', "To'g'ri yig'ilgan asbob", list("ABCDE"), [2],
  "Ammiak havodan yengil gaz va suvda juda yaxshi eriydi.", "Probirka og'zi qaysi tomonga qiya bo'lishi kerak (ajralgan suv qayoqqa oqadi) va yig'uvchi idish qanday turishi kerakligini tekshiring.",
  ("Havodan yengil gaz qanday yig'iladi?", ["To'ntarilgan idishga, havoni pastga siqib chiqarib", "Og'zi yuqoriga qaragan idishga", "Suv ostida"]), "gazlar, elementlar kimyosi")
T('1.20', "Eng yaxshi asbob", list("ABCDE"), [0],
  "Brometan — past haroratda qaynaydigan, uchuvchan suyuqlik.", "Isitish usuli, haroratni nazorat qilish va bug'ni kondensatlash (sovitgichda suv yo'nalishi)ni solishtiring.",
  ("Sovitgichga suv qaysi tomondan beriladi?", ["Pastki nippeldan", "Yuqori nippeldan", "Farqi yo'q"]), "organik sintez")

P('2.1', [m("Barcha kimyoviy reaksiya tenglamalari", 1, "Sn + 4 HNO~3~ → H~2~SnO~3~ + 4 NO~2~ + H~2~O (keyin SnO~2~); Pb, Bi, Cd nitratlarga o'tadi; NH~3~ bilan Pb(OH)~2~ va Bi(OH)~3~ cho'kadi, Cd kompleksdan CdS holida ajratiladi; Pb(OH)~2~ NaOH da eriydi → PbCrO~4~; 2 PbCrO~4~ + 6 KI + 8 H~2~SO~4~ → 3 I~2~ + 2 PbSO~4~ + 3 K~2~SO~4~ + Cr~2~(SO~4~)~3~ + 8 H~2~O; I~2~ + 2 Na~2~S~2~O~3~ → 2 NaI + Na~2~S~4~O~6~; Bi(NO~3~)~3~ + K~3~PO~4~ → BiPO~4~↓ + 3 KNO~3~"),
          t("A metall", 1, "kadmiy|qalay|vismut|qo'rg'oshin", "qalay"), t("B metall", 1, "kadmiy|qalay|vismut|qo'rg'oshin", "kadmiy"),
          t("C metall", 1, "kadmiy|qalay|vismut|qo'rg'oshin", "qo'rg'oshin"), t("D metall", 1, "kadmiy|qalay|vismut|qo'rg'oshin", "vismut"),
          s("Qalayning massa ulushi", 1, 19.99, "%", foiz=0.5), s("Kadmiyning massa ulushi", 1, 39.99, "%", foiz=0.5),
          s("Qo'rg'oshinning massa ulushi", 1, 14.99, "%", foiz=0.5), s("Vismutning massa ulushi", 1, 25.00, "%", foiz=0.5)],
  "Konsentrlangan HNO~3~ da to'rt metaldan biri erimaydigan modda beradi; ammiak ortiqchasi esa bittasini kompleks holida eritmada qoldiradi.",
  "Har bir tortilgan yoki titrlangan shakldan metall molini toping. Yodometrik titrlashda xromatning bir moli 3 mol elektron qabul qiladi.",
  ("Bir mol PbCrO~4~ ga necha mol tiosulfat to'g'ri keladi?", ["3 mol", "1 mol", "2 mol"]), "analitik kimyo, stexiometriya")

H3 = "Har bir zarrachani alohida ko'rib chiqing: cho'kma, gaz, oksidlanish-qaytarilish yoki o'rin olish mumkinmi?"
P('3.a', m("Ionli tenglamalar", 1, "Ba^2+^ + SO~4~^2−^ → BaSO~4~↓; NH~4~^+^ + OH^−^ → NH~3~ + H~2~O; Al^3+^ + 3 OH^−^ → Al(OH)~3~↓; Al(OH)~3~ + OH^−^ → [Al(OH)~4~]^−^; (ehtimol) Ba^2+^ + 2 [Al(OH)~4~]^−^ → Ba[Al(OH)~4~]~2~↓"),
  "Eritmada qanday ionlar bor: tuzdan uchta, barit suvidan ikkita.", H3 + " Ishqor ortiqchaligida amfoter gidroksidni ham unutmang.",
  ("Barit suvi nima?", ["Ba(OH)~2~ eritmasi", "BaSO~4~ suspenziyasi", "BaCl~2~ eritmasi"]), "elementlar kimyosi, kislota-asos muvozanati")
P('3.b', m("Ionli tenglamalar va sharoitlar", 1, "2 CrO~4~^2−^ + 2 H^+^ → Cr~2~O~7~^2−^ + H~2~O; 6 Fe^2+^ + Cr~2~O~7~^2−^ + 14 H^+^ → 6 Fe^3+^ + 2 Cr^3+^ + 7 H~2~O; Cl^−^ va H~2~SO~4~ konsentratsiyasi yuqori bo'lsa: Cr~2~O~7~^2−^ + 4 Cl^−^ + 6 H^+^ → 2 CrO~2~Cl~2~ + 3 H~2~O (asl manbada 2 koeffitsienti tushib qolgan)."),
  "Avval kislotali muhitda xromat bilan nima bo'lishini o'ylang.", "Keyin Cr(VI) qaysi qaytaruvchini oksidlashini va konsentrlangan sharoitda xlorid bilan nima berishini tekshiring.",
  ("Kislotali muhitda CrO~4~^2−^ nimaga aylanadi?", ["Cr~2~O~7~^2−^", "Cr(OH)~3~", "CrO"]), "elementlar kimyosi, elektrokimyo")
P('3.c', m("Ionli tenglamalar (kislota ortiqcha va karbonat ortiqcha hollari)", 1, "H^+^ ortiqcha: CO~3~^2−^ + 2 H^+^ → CO~2~↑ + H~2~O; CO~3~^2−^ ortiqcha: CO~3~^2−^ + H^+^ → HCO~3~^−^"),
  "Natriy gidrosulfat eritmada kislota xossasini namoyon qiladi.", "Mahsulot reagentlar nisbatiga bog'liq: ikki holni yozing.",
  ("NaHSO~4~ eritmasida qaysi ion karbonat bilan reaksiyaga kirishadi?", ["H^+^", "Na^+^", "SO~4~^2−^"]), "kislota-asos muvozanati")
P('3.d', m("Tenglamalar, reaksiya turlari va sharoitlar", 1, "Yorug'lik/qizdirish (radikal o'rin olish): yon zanjirda xlorlanish, asosan Br−C~6~H~4~−CHCl−CH~3~ + HCl (oz miqdorda CH~2~−CH~2~Cl va polixlorlanish). Katalizator AlCl~3~ (elektrofil o'rin olish): halqaga xlor kiradi; yon mahsulotlar ham bor ‹m5› ‹m7›"),
  "Xlor yon zanjirga ham, halqaga ham kirishi mumkin.", "Yorug'lik/qizdirish va Lyuis kislotasi katalizatori turli mexanizmni ishga tushiradi.",
  ("Yorug'likda xlorlash qanday mexanizm bilan boradi?", ["Radikal o'rin olish", "Elektrofil birikish", "Nukleofil o'rin olish"]), "mexanizm, organik sintez")
P('3.e', m("Tenglamalar, reaksiya turlari va sharoitlar", 1, "Propil vodorod sulfat va dipropil sulfat (eterifikatsiya); dipropil efir (spirt ortiqchaligida, qizdirish); propen (degidratlanish), so'ng gidratlanib propan-2-ol; fenolni sulfolash (orto- va para-, keyin disulfo); fenolni alkillash (n- va izo-propil, polialkillash); qisman oksidlanish mahsulotlari ‹m8› ‹m9›"),
  "Konsentrlangan H~2~SO~4~ ham reagent, ham degidratlovchi, ham katalizator.", "Spirt o'zi bilan, kislota bilan; fenol kislota bilan va spirtdan hosil bo'lgan karbokation bilan nima beradi?",
  ("Fenol konsentrlangan H~2~SO~4~ bilan qanday reaksiyaga kirishadi?", ["Sulfolanadi", "Nitrolanadi", "Gidrogenlanadi"]), "organik sintez, mexanizm")

P('4.1', m("X birikmaning formulasi", 1, "N~2~H~4~ (gidrazin)"),
  "Yutilmagan gazning zichligidan N~2~ : H~2~ nisbatini toping.", "Umumiy massadan yutilmagan qism massasini ayirib, yutilgan gazlarning o'rtacha molyar massasini toping va u qaysi azotli gazlar aralashmasiga mos kelishini o'ylang.",
  ("Gaz aralashmasi 2.8 marta kamaydi. Yutilgan qism hajmi yutilmagan qismnikidan necha marta katta?", ["1.8 marta", "2.8 marta", "3.8 marta"]), "stexiometriya, gazlar")

P('5.1', [m("X birikmaning tuzilishi", 1, "{{smi:CCc1ccc(C)cc1|1-etil-4-metilbenzol (p-etiltoluol)}}"),
          m("Yorug'likda monobromlash mahsulotlari", 1, "CH~3~ guruhida bromlangan (−CH~2~Br) va etil guruhining α-uglerodida bromlangan (−CHBrCH~3~) hosilalar ‹m13›"),
          m("Temir ishtirokida mono- va dibromlash sxemasi", 1, "Ikkita monobromli (halqada 2- va 3-brom, CH~3~ ga nisbatan) va to'rtta dibromli hosila ‹m13›")],
  "Yorug'lik yon zanjirni, Fe (FeBr~3~) esa halqani bromlaydi. Har bir C~9~H~12~ izomeri uchun monohosilalarni sanang.",
  "Qorong'ida faqat ikkita monohosila berishi halqadagi ekvivalent holatlarni talab qiladi: qaysi ikki o'rinbosarli joylashuv shunday simmetriyaga ega?",
  ("Yorug'likda ikki monohosila uchun molekulada nechta har xil benzil uglerodi bo'lishi kerak?", ["Ikkita", "Bitta", "Uchta"]), "organik sintez, stereokimyo")

P('6.1', t("M metall", 1, "magniy|rux|mis|alyuminiy|temir", "rux", oz=True),
  "Ishqor qo'shib qizdirilganda qaysi gaz ajraladi va u eritmadagi qaysi iondan kelib chiqadi?", "Elektron balansi bo'yicha 8 mol M^n+^ valentlikli metallga n mol NH~4~NO~3~ to'g'ri keladi; M ni n orqali ifodalang.",
  ("Suyultirilgan HNO~3~ da aktiv metall azotni qaysi mahsulotgacha qaytarishi mumkin?", ["NH~4~NO~3~", "N~2~O~5~", "HNO~2~"]), "stexiometriya, elementlar kimyosi")
