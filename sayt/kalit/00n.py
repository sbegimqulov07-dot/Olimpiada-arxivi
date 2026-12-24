MANBA = "Yechimlar — 32-IChO (Kopengagen, 2000) rasmiy yechimlarining o'zbekcha tarjimasi (A. Sirota, IUVENTA to'plami)."
BALL_RASMIY = False

P('1.1', s("Stereoizomerlar soni", 1, 2),
  "Molekulada stereomarkaz va geometrik izomeriya beradigan qo'sh bog' bor-yo'qligini tekshiring.", "Qo'sh bog' uchidagi ikki o'rinbosar bir xil bo'lsa, u sis-trans izomer bermaydi.",
  ("Birinchi qadam qaysi?", ["Assimetrik uglerod atomlarini topish", "Barcha uglerod atomlarini sanash", "Aromatik halqalarni sanash"]), "stereokimyo")
P('1.2', t("Suyuqlanish harorati bir xilmi?", 1, "ha|yo'q", "ha"),
  "Stereoizomerlar o'zaro qanday munosabatda: enantiomermi yoki diastereomer?", "Ko'zgu aksi bo'lgan molekulalarning skalyar fizik xossalarini solishtiring.",
  ("Avval nimani aniqlash kerak?", ["Izomerlar enantiomer yoki diastereomer ekanini", "Molyar massani", "Qutbli erituvchida eruvchanlikni"]), "stereokimyo")
P('1.3', m("A reagent", 1, "4-metil-3-pentenoil xlorid, (CH~3~)~2~C=CHCH~2~COCl\n\n‹y1›"),
  "Birinchi bosqichda halqaga qanday guruh kirgan?", "Friedel–Crafts atsillashda atsillovchi reagent va Lyuis kislotasi qatnashadi.",
  ("Bu qanday reaksiya?", ["Aromatik halqani atsillash", "Nukleofil almashinish", "Aldol kondensatsiyasi"]), "organik sintez")
P('1.4', t("IUPAC nomi", 1, ["2-Metil-2-pentenoil xlorid", "1-Xlor-4-metil-3-penten", "4-Metil-3-pentenoil xlorid", "4-Metil-3-penten-1-ol", "4,4-Dimetil-3-butenoil xlorid"], "4-Metil-3-pentenoil xlorid"),
  "Atsil guruhidagi uglerod zanjirini raqamlang.", "Karbonil uglerodi 1-raqamni oladi; qo'sh bog' va metil o'rnini shundan boshlab sanang.",
  ("Qaysi uglerod 1-raqamni oladi?", ["Karbonil uglerodi", "Metil uglerodi", "Qo'sh bog' uglerodi"]), "organik sintez")
P('1.5', m("C reagent", 1, "NaBH~4~ (LiAlH~4~ ham qabul qilinadi)"),
  "Ikkinchi bosqichda qaysi funksional guruh o'zgargan?", "Keton spirtga aylanadi: gidrid beruvchi reagent kerak.",
  ("Bu qanday o'zgarish?", ["Qaytarilish", "Oksidlanish", "Gidroliz"]), "organik sintez")
P('1.6', m("E birikma", 1, "5,8-digidroksi-2-(4-metilpenta-1,3-dienil)-1,4-naftoxinon\n\n‹y2›"),
  "SOCl~2~ spirt guruhini nimaga aylantiradi?", "Ishqoriy spirtli muhitda qizdirilganda HCl ajralib, tutash sistema hosil bo'ladi.",
  ("KOH etanolda nima qiladi?", ["Eliminirlanish", "Qaytarilish", "Halqani ochish"]), "organik sintez, mexanizm")
P('1.7', s("E ning stereoizomerlari soni", 1, 2),
  "E da stereomarkaz qoldimi?", "Yon zanjirdagi har bir qo'sh bog' uchun sis-trans izomeriya mumkinligini alohida tekshiring.",
  ("Qanday izomeriyani tekshirish kerak?", ["Qo'sh bog' atrofidagi geometrik izomeriyani", "Halqa konformatsiyalarini", "Tautomerlarni"]), "stereokimyo")
P('1.8', m("F birikma", 1, "Qo'sh bog'ga HBr birikkan uchlamchi bromid, Ar–CH(OCH~3~)CH~2~CH~2~C(CH~3~)~2~Br\n\n‹y3›"),
  "HBr qo'sh bog'ga qaysi yo'nalishda birikadi?", "Barqarorroq karbokation orqali boradigan birikishni tanlang.",
  ("Brom qaysi uglerodga boradi?", ["Ikkita metil tutgan uglerodga", "Uning qo'shnisi bo'lgan CH uglerodiga", "Aromatik halqaga"]), "organik sintez, mexanizm")
P('1.9', m("G birikma", 1, "Karbon kislota, Ar–CH(OCH~3~)CH~2~CH~2~C(CH~3~)~2~COOH\n\n‹y4›"),
  "Mg va alkilgalogeniddan qanday reagent hosil bo'ladi?", "Grinyar reagenti CO~2~ ga birikadi, so'ng kislota bilan ishlov beriladi.",
  ("Mg bilan nima hosil bo'ladi?", ["Grinyar reagenti", "Vittig reagenti", "Alkoksid"]), "organik sintez")

P('2.1', [s("ΔH°", 1, 484, "kJ", 1), t("Reaksiya turi", 1, "Endotermik|Ekzotermik", "Endotermik")],
  "Gess qonuni: mahsulotlar entalpiyasidan reagentlarnikini ayiring.", "1 mol uchun ΔH° ni toping, so'ng 1.00 kg digidratning mol soniga ko'paytiring.",
  ("Birinchi qadam qaysi?", ["1 mol reaksiya uchun ΔH° ni hisoblash", "ΔS° ni hisoblash", "Muvozanat konstantasini topish"]), "termodinamika, stexiometriya")
P('2.2', s("p(H~2~O)", 1, 8.15e-3, "bar", 2),
  "Muvozanat konstantasiga qattiq moddalar kirmaydi.", "ΔG° = ΔH° − TΔS° = −RT ln K, bunda K = p(H~2~O)^3/2^.",
  ("K qanday ifodalanadi?", [r"$K = p(\mathrm{H_2O})^{3/2}$", r"$K = p(\mathrm{H_2O})$", r"$K = 1/p(\mathrm{H_2O})^{3/2}$"]), "termodinamika, muvozanat")
P('2.3', s("Harorat", 1, 380, "K", 1),
  "Bosim 1.00 bar bo'lganda K va ΔG° nimaga teng?", "ΔH° − TΔS° ifodasini shu shartga moslab T ni toping.",
  ("Qaysi shart qo'llanadi?", ["ΔG° = 0", "ΔH° = 0", "ΔS° = 0"]), "termodinamika")
P('2.4', s("E°", 1, 0.84, "V"),
  "Element sxemasida chapda anod, o'ngda katod turadi.", "E° = E°(o'ng) − E°(chap).",
  ("Qaysi ifoda to'g'ri?", ["E°(o'ng) − E°(chap)", "E°(chap) − E°(o'ng)", "E°(o'ng) + E°(chap)"]), "elektrokimyo")
P('2.5', m("Umumiy reaksiya", 1, "2 Fe + O~2~ + 2 H~2~O → 2 Fe^2+^ + 4 OH^−^"),
  "Chap yarim elementda oksidlanish, o'ngda qaytarilish boradi.", "Ikkala yarim reaksiyadagi elektronlar sonini tenglashtirib qo'shing.",
  ("Temir bilan nima bo'ladi?", ["Oksidlanadi", "Qaytariladi", "O'zgarmaydi"]), "elektrokimyo")
P('2.6', s("K", 1, 6.2e56, "", 15),
  "Standart EYuK va muvozanat konstantasi ΔG° orqali bog'langan.", "nFE° = RT ln K; n — umumiy reaksiyada ko'chadigan elektronlar soni.",
  ("n nechaga teng?", ["4", "2", "1"]), "elektrokimyo, muvozanat")
P('2.7', s("m(Fe)", 1, 3.0, "g", 2),
  "Faradey qonuni: avval o'tgan zaryad miqdorini toping.", "Q = It, n(e^−^) = Q/F, har bir Fe uchun ikki elektron.",
  ("Birinchi qadam qaysi?", ["Q = It ni hisoblash", "Nernst tenglamasini yozish", "Temirning hajmini topish"]), "elektrokimyo, stexiometriya")
P('2.8', s("E", 1, 1.19, "V", 1),
  "Nostandart sharoit uchun Nernst tenglamasi kerak.", "pH dan [OH^−^] ni toping; reaksiya kvotientiga [Fe^2+^]^2^, [OH^−^]^4^ va p(O~2~) kiradi.",
  ("[OH^−^] ni nimadan topasiz?", ["pH dan, suvning ion ko'paytmasi orqali", "[Fe^2+^] dan", "p(O~2~) dan"]), "elektrokimyo")

P('3.1', m("sis va trans tuzilishlar", 1, "Chapda — sis (Cl ligandlari yonma-yon), o'ngda — trans (Cl ligandlari qarama-qarshi).\n\n‹y5›"),
  "Kvadrat tekis kompleksda to'rtta ligand kvadrat uchlarida turadi.", "Ikki xlor yonma-yon yoki qarama-qarshi joylashishi mumkin.",
  ("Kompleksning geometriyasi qanday?", ["Kvadrat tekis", "Tetraedrik", "Oktaedrik"]), "koordinatsion kimyo, stereokimyo")
P('3.2', m("Ionli birikmalar", 1, "[Pt(NH~3~)~4~][PtCl~4~]; [Pt(NH~3~)~3~Cl][Pt(NH~3~)Cl~3~]; [Pt(NH~3~)~3~Cl]~2~[PtCl~4~]; [Pt(NH~3~)~4~][Pt(NH~3~)Cl~3~]~2~"),
  "Avval Pt(II) ning barcha mumkin bo'lgan kation va anion komplekslarini yozing.", "Kation va anionni zaryadlar muvozanatlanadigan nisbatda oling va umumiy NH~3~:Cl nisbati 1:1 ekanini tekshiring.",
  ("Birinchi qadam qaysi?", ["Mumkin bo'lgan kompleks kation va anionlarni yozish", "Pt ning oksidlanish darajasini o'zgartirish", "Ko'prikli dimerlarni chizish"]), "koordinatsion kimyo")
P('3.3', s("5d elektronlar soni", 1, 8),
  "Pt ning davriy jadvaldagi guruhini eslang.", "Ion hosil bo'lganda elektronlar avval 6s dan ketadi.",
  ("Pt nechanchi guruhda?", ["10", "8", "12"]), "koordinatsion kimyo, tuzilish va bog'lanish")
P('3.4', t("Eng yuqori energiyali orbital", 1, ["5d~xy~", "5d~xz~", "5d~yz~", "5d~z²~", "5d~x²−y²~"], "5d~x²−y²~", oz=True),
  "Ligandlar qaysi o'qlar bo'ylab joylashgan?", "Elektron zichligi to'g'ridan-to'g'ri ligandlarga yo'nalgan orbital eng kuchli itariladi.",
  ("Energiyani nima oshiradi?", ["Orbital bo'laklarining ligandlarga qarab yo'nalishi", "Orbitaldagi tugunlar soni", "Spin kvant soni"]), "koordinatsion kimyo")
P('3.5', [s("K~1~′", 1, 6.8e19, "M^−1^", 2), s("K~1~″", 1, 4.0e20, "M^−1^", 2)],
  "Bir temirli oqsilning umumiy konsentratsiyasi ikki shaklning yig'indisiga teng.", "K~1~ = K~1~′ + K~1~″ va K = K~1~″/K~1~′ tenglamalarini birga yeching.",
  ("Qaysi bog'lanish to'g'ri?", ["K~1~ = K~1~′ + K~1~″", "K~1~ = K~1~′ · K~1~″", "K~1~ = K~1~″ − K~1~′"]), "muvozanat, koordinatsion kimyo")
P('3.6', [s("K~2~′", 1, 1.7e20, "M^−1^", 3), s("K~2~″", 1, 2.8e19, "M^−1^", 3)],
  "Ikki temirli shaklga ikkala yo'l orqali ham borish mumkin.", "Ketma-ket bosqich konstantalari ko'paytmasi har ikki yo'lda K~1~K~2~ ga teng.",
  ("Qaysi bog'lanish to'g'ri?", ["K~1~′K~2~′ = K~1~K~2~", "K~1~′ + K~2~′ = K~2~", "K~2~′ = K~2~·K"]), "muvozanat, koordinatsion kimyo")
P('3.7', s("Kislorod donor atomlari", 1, 5),
  "Har bir ligandning qaysi atomi bilan bog'lanishini aniqlang.", "Gistidin azot orqali bog'lanadi; qolgan ligandlarning kislorodlarini sanang.",
  ("Qaysi ligand kislorod bermaydi?", ["Gistidin", "Aspartat", "Tirozin"]), "biokimyo, koordinatsion kimyo")

P('4.1', m("Empirik formula", 1, "C~8~H~8~O~3~"),
  "Massa ulushlarini atom massalariga bo'ling.", "Hosil bo'lgan mol nisbatlarini eng kichigiga bo'lib, butun sonlarga keltiring.",
  ("Birinchi qadam qaysi?", ["Har bir elementning mol miqdorini topish", "Massa ulushlarini qo'shish", "Molyar massani taxmin qilish"]), "stexiometriya, analitik kimyo")
P('4.2', m("Molekulyar formula", 1, "C~8~H~8~O~3~"),
  "Mass-spektrda molekulyar ion qayerda?", "Molekulyar ion massasini empirik formula massasi bilan solishtiring.",
  ("Qaysi pik kerak?", ["Molekulyar ion piki", "Eng kichik massali pik", "Istalgan fragment piki"]), "spektroskopiya, stexiometriya")
P('4.3', t("Birikma sinfi", 1, "spirt|fenol|aldegid|keton|kislota|murakkab efir|oddiy efir", "fenol"),
  "Eritmaning kislotaliligiga e'tibor bering.", "NaOH bilan tuz hosil qiladigan, lekin NaHCO~3~ bilan qilmaydigan kuchsiz kislota qaysi?",
  ("Tajribalar nimani taqqoslaydi?", ["Kislota kuchini", "Oksidlanish qobiliyatini", "Molyar massani"]), "kislota-asos muvozanati, analitik kimyo")
P('4.4', t("Funksional guruh", 1, ["spirtning gidroksi guruhi", "fenolning gidroksi guruhi", "aldegidning karbonil guruhi", "ketonning karbonil guruhi", "karboksil guruhi", "murakkab efir guruhi", "oddiy efirning alkoksi guruhi"], "aldegidning karbonil guruhi"),
  "Tollens reaktivi yumshoq oksidlovchi.", "Kumush(I) qaytarilishi uchun oson oksidlanadigan guruh kerak.",
  ("Tollens reaktivi nima qiladi?", ["Oksidlaydi", "Qaytaradi", "Gidrolizlaydi"]), "analitik kimyo")
P('4.5', t("Nimani ko'rsatadi", 1, ["Uglerodga bog'langan vodorodning almashinishi", "Kislorodga bog'langan vodorodning almashinishi", "Suyultirish effekti", "Gidroliz"], "Kislorodga bog'langan vodorodning almashinishi"),
  "D~2~O qaysi vodorodlar bilan tez almashinadi?", "Elektromanfiy atomdagi harakatchan protonni o'ylang.",
  ("Signal nega yo'qoladi?", ["Proton deyteriyga almashadi", "Modda cho'kadi", "Molekula parchalanadi"]), "spektroskopiya")
P('4.6', t("To'g'ri tasdiqlar", 1, ["Vodorod bog'lanishning kuchayishi", "Vodorod bog'lanishning kamayishi", "Molekulalararo vodorod bog'lanish", "Ichki molekulyar vodorod bog'lanish", "Vodorod bog'lanish yo'q"], "Vodorod bog'lanishning kamayishi|Molekulalararo vodorod bog'lanish"),
  "Suyultirilganda molekulalar orasidagi masofa ortadi.", "Ichki vodorod bog' konsentratsiyaga deyarli bog'liq bo'lmaydi.",
  ("Suyultirish nimaga ta'sir qiladi?", ["Molekulalar orasidagi ta'sirlashuvga", "Kovalent bog' uzunligiga", "Yadro spiniga"]), "spektroskopiya, tuzilish va bog'lanish")
P('4.7', m("To'rtta izomer", 1, "4-gidroksi-2-metoksibenzaldegid; 5-gidroksi-2-metoksibenzaldegid; 4-gidroksi-3-metoksibenzaldegid (vanilin); 3-gidroksi-4-metoksibenzaldegid (izovanilin)\n\n‹y6›"),
  "Singletlar qaysi guruhlarga tegishli ekanini aniqlang; aromatik sohada nechta proton bor?", "Uch o'rinbosarli benzol halqasi: OH ichki vodorod bog' hosil qilmaydigan va orto-ta'sirlashuv bor joylashuvlarni tanlang.",
  ("9.8 ppm dagi singlet nimaga mos?", ["Aldegid protoniga", "Metoksi guruhiga", "Aromatik protonga"]), "spektroskopiya")
P('4.8', m("Ajralgan fragmentlar", 1, "137 uchun CH~3~; 123 uchun HC=O"),
  "Molekulyar ion massasidan pik massasini ayiring.", "Ayirmaga mos keladigan kichik guruhlarni molekuladagi o'rinbosarlardan izlang.",
  ("Nimani hisoblash kerak?", ["Molekulyar ion va fragment massalari farqini", "Piklar balandliklari yig'indisini", "Piklar massalari ko'paytmasini"]), "spektroskopiya")
P('4.9', m("Ikki izomer", 1, "4-gidroksi-2-metoksibenzaldegid va 4-gidroksi-3-metoksibenzaldegid (vanilin)\n\n‹y7›"),
  "Fenolyat anioni qaysi holatda qo'shimcha barqarorlashadi?", "Manfiy zaryad CHO guruhiga rezonans orqali o'ta oladigan joylashuvni toping.",
  ("pK~a~ kichik bo'lishi nimani bildiradi?", ["Kislota kuchliroq", "Kislota kuchsizroq", "Asos kuchliroq"]), "kislota-asos muvozanati, tuzilish va bog'lanish")

P('5.1', s("M (DNK)", 1, 616034, "g mol^−1^", 0.2),
  "DNK zanjiri hosil bo'lganda har bir nukleotiddan nima ajralib chiqadi?", "O'rtacha dNTP massasidan pirofosfatni ayiring, nukleotidlar soniga ko'paytiring va zanjir uchlarini hisobga oling.",
  ("1000 juft asosda nechta nukleotid bor?", ["2000", "1000", "500"]), "biokimyo, stexiometriya")
P('5.2', s("m (DNK)", 1, 1.1, "ng", 3),
  "Har bir siklda molekulalar soni ikki barobar ortadi.", "Molekulalar sonini Avogadro soniga bo'lib, molyar massaga ko'paytiring.",
  ("30 sikldan keyin nechta nusxa bo'ladi?", ["2^30^", "2 × 30", "30^2^"]), "biokimyo, stexiometriya")
P('5.3', s("c (nishonlangan 5′-uchlar bo'yicha)", 1, 66, "µM", 2),
  "Radioaktiv yemirilishni hisobga olib, faollikni solishtirma faollik o'lchangan kunga qaytaring.", "A = A~0~e^−kt^, k = ln 2/t~1/2~; A~0~ ni solishtirma faollikka bo'lsangiz, ^32^P miqdori chiqadi.",
  ("Birinchi qadam qaysi?", ["37 kun oldingi faollikni topish", "DNK ning molyar massasini hisoblash", "PZR sikllarini sanash"]), "yadro kimyosi, biokimyo")
P('5.4', s("c (PNK)", 1, 0.1, "mg/mL", 5),
  "Aylanishlar soni bitta ferment molekulasi vaqt birligida nechta substratni o'zgartirishini bildiradi.", "Tezlikni bir xil vaqt birligidagi aylanishlar soniga bo'lib, ferment mol miqdorini toping.",
  ("Ferment miqdori qanday topiladi?", ["v / k~kat~", "v · k~kat~", "k~kat~ / v"]), "kinetika, biokimyo")
P('5.5', s("Triptofan qoldiqlari soni", 1, 8),
  "Buger–Lambert–Ber qonunidan oqsilning molyar yutilish koeffitsientini toping.", "Undan tirozin va fenilalanin hissalarini ayiring.",
  ("Birinchi qadam qaysi?", [r"$\varepsilon = A/(cl)$ ni hisoblash", "Oqsilning massasini topish", "Triptofan sonini 1 deb olish"]), "spektroskopiya, biokimyo")

P('6.1', s("V (CO~2~)", 1, 1.71, "L", 1),
  "1 litr eritmadagi CO~2~ mol miqdori konsentratsiyadan ma'lum.", "Ideal gaz tenglamasi pV = nRT, T = 273.15 K.",
  ("Qaysi tenglama kerak?", ["pV = nRT", "Nernst tenglamasi", "Arrenius tenglamasi"]), "gazlar")
P('6.2', [s("[H^+^]", 1, 1.33e-4, "M", 2), s("[CO~2~]", 1, 0.0751, "M", 0.5)],
  "CO~2~ kuchsiz kislota kabi dissotsilanadi; ikkinchi bosqichni e'tiborsiz qoldirish mumkin.", "[H^+^] = [HCO~3~^−^] va [CO~2~] + [HCO~3~^−^] = umumiy konsentratsiya.",
  ("Qaysi konstanta hal qiluvchi?", ["K~a1~", "K~a2~", "Suvning ion ko'paytmasi"]), "kislota-asos muvozanati, eritmalar")
P('6.3', s("[H^+^]", 1, 1.76e-6, "M", 2),
  "Gaz bosimi doimiy bo'lsa, erigan CO~2~ konsentratsiyasi ham doimiy.", "K~a1~ ifodasiga [HCO~3~^−^] ni tuz konsentratsiyasidan qo'ying.",
  ("[HCO~3~^−^] nimaga teng deb olinadi?", ["Qo'shilgan tuz konsentratsiyasiga", "[H^+^] ga", "CO~2~ konsentratsiyasiga"]), "kislota-asos muvozanati, eritmalar")
P('6.4', s("[H^+^]", 1, 8.8e-7, "M", 2),
  "Karbonat ioni ortiqcha CO~2~ bilan reaksiyaga kirishadi.", "Hosil bo'lgan gidrokarbonat miqdorini toping, so'ng K~a1~ ifodasini qo'llang.",
  ("Birinchi qadam qaysi?", ["CO~3~^2−^ ning HCO~3~^−^ ga aylanishini yozish", "CaCO~3~ cho'ktirish", "K~a2~ dan [H^+^] ni bevosita topish"]), "kislota-asos muvozanati, eritmalar")
P('6.5', s("c (Ca^2+^)", 1, 1.2e-4, "M", 2),
  "Erigan CaCO~3~ ning har bir moli bir mol Ca^2+^ beradi.", "Massani molyar massaga bo'lib, hajmni litrga o'tkazing.",
  ("Nimani hisoblash kerak?", ["1 L dagi CaCO~3~ mol miqdorini", "CO~2~ bosimini", "Eritmaning pH ini"]), "eritmalar, stexiometriya")
P('6.6', s("c (Ca^2+^)", 1, 1.02e-2, "M", 2),
  "Elektroneytrallikdan Ca^2+^ va HCO~3~^−^ konsentratsiyalari bog'lanadi.", "K ifodasida [HCO~3~^−^] = 2[Ca^2+^]; [CO~2~] 6.2-topshiriqdagidek.",
  ("Ionlar nisbati qanday?", ["[HCO~3~^−^] = 2[Ca^2+^]", "[Ca^2+^] = 2[HCO~3~^−^]", "[Ca^2+^] = [HCO~3~^−^]"]), "muvozanat, eritmalar")
P('6.7', s("c (Ca^2+^)", 1, 1.02e-2, "M", 2),
  "Ortiqcha CO~2~ barcha gidroksidni qaysi zarrachaga aylantiradi?", "Boshlang'ich Ca^2+^ konsentratsiyasini 6.6-topshiriqdagi muvozanat qiymati bilan solishtiring.",
  ("Nimani solishtirish kerak?", ["Boshlang'ich Ca^2+^ va muvozanatdagi mumkin bo'lgan maksimal qiymatni", "pK~a1~ va pK~a2~ ni", "CO~2~ va suv hajmini"]), "muvozanat, eritmalar")
P('6.8', s("c (Ca^2+^)", 1, 7.5e-3, "M", 2),
  "Suyultirishdan keyin Ca^2+^ ning boshlang'ich konsentratsiyasini toping.", "Uni CaCO~3~ bilan muvozanatdagi maksimal qiymat bilan solishtiring: cho'kma tushadimi?",
  ("Cho'kma qachon tushadi?", ["Konsentratsiya muvozanat qiymatidan katta bo'lsa", "Har doim", "Konsentratsiya muvozanat qiymatidan kichik bo'lsa"]), "muvozanat, eritmalar")
P('6.9', s("K~sp~", 1, 5.5e-9, "M^2^", 3),
  "Berilgan K ni K~sp~, K~a1~ va K~a2~ orqali ifodalang.", "Erish tenglamasini CaCO~3~ erishi, CO~2~ dissotsilanishi va HCO~3~^−^ hosil bo'lishi yig'indisi deb qarang.",
  ("Qaysi reaksiyalarni birlashtirish kerak?", ["Erish va ikkala kislota dissotsilanishi muvozanatlarini", "Faqat ikkala dissotsilanishni", "Faqat erishni"]), "muvozanat, kislota-asos muvozanati")
