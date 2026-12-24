MANBA = "Yechimlar va baholash mezoni — 31-IChO (Bangkok, 1999) rasmiy yechimlarining o'zbekcha tarjimasi."

# 1-masala
P('1.1', [m("Molekulyar formula", 2, "**C~7~H~6~O~2~**"),
          m("Yonish tenglamasi", 1, r"$\mathrm{C_7H_6O_2(s) + \tfrac{15}{2}\,O_2(g) \rightarrow 7\,CO_2(g) + 3\,H_2O(l)}$")],
  "Uglerod va vodorod massasini yonish mahsulotlaridan, kislorodni esa farqdan toping.", "Mollar nisbatini butun sonlarga keltiring va formula massasini molyar massa bilan solishtiring.",
  ("Birinchi qadam qaysi?", ["CO~2~ va H~2~O massasidan namunadagi C va H massasini topish", "Kislorod miqdorini sarflangan O~2~ dan olish", "CO~2~ va H~2~O massalarini to'g'ridan-to'g'ri nisbat qilish"]), "stexiometriya")
P('1.2', s("Kalorimetrning issiqlik sig'imi", 6, 3759, "J K^−1^"),
  "Doimiy hajmda ajralgan issiqlik ichki energiya o'zgarishiga teng.", "Avval butun tizimning umumiy issiqlik sig'imini topib, undan suvning hissasini ayiring.",
  ("Bombada ajralgan issiqlik nimaga teng?", ["nΔU°", "nΔH°", "ΔH°/ΔT"]), "termodinamika")
P('1.3', s("ΔH~f~°(Q)", 5, -532, "kJ mol^−1^"),
  "ΔH° va ΔU° gazlar mollari o'zgarishi orqali bog'langan.", "Yonish entalpiyasini topgach, Gess qonuni bo'yicha mahsulotlar va reagentlarning hosil bo'lish entalpiyalarini yozing.",
  ("ΔH° qanday topiladi?", ["ΔH° = ΔU° + RTΔn~g~", "ΔH° = ΔU° − RTΔn~g~", "ΔH° = ΔU°, tuzatish kerak emas"]), "termodinamika")
P('1.4', t("Benzolda Q", 3, "monomer|dimer", "dimer"),
  "Assotsilanish bo'lsa, ikki fazadagi konsentratsiyalar oddiy nisbati o'zgarmas qolmaydi.", "Jadvalning har bir qatori uchun C~B~/C~W~ va C~B~/C~W~^2^ ni hisoblab, qaysi biri doimiyligini tekshiring.",
  ("Dimerlanishda qaysi nisbat doimiy bo'ladi?", ["C~B~/C~W~^2^", "C~B~/C~W~", "C~B~^2^/C~W~"]), "muvozanat, eritmalar")
P('1.5', s("T~f~", 6, 4.54, "°C"),
  "Benzolda erigan zarrachalar qanday shaklda ekanini oldingi punktdan oling.", "Erigan modda mol ulushini hisoblang, haroratlarni formulaga kelvinda qo'ying.",
  ("Mol ulushini hisoblashda Q ning qaysi molyar massasi olinadi?", ["Dimerning molyar massasi", "Monomerning molyar massasi", "Benzolning molyar massasi"]), "eritmalar", rub=[(3, "Erigan zarrachaning mol ulushi"), (2, "Muzlash haroratining pasayishi"), (1, "T~f~ qiymati")])

# 2-masala
P('2.1', [m("Birinchi reaksiyaga kirishadigan zarracha", 0.5, "**A^2−^**"), m("Mahsulot", 0.5, "**HA^−^**")],
  "Eritmadagi zarrachalardan qaysi biri kuchliroq asos?", "Kuchli kislota avval eng kuchli asosga proton beradi.",
  ("Qaysi zarracha kuchliroq asos?", ["Zaryadi manfiyroq, qo'shma kislotasi kuchsizroq zarracha", "Ko'proq protonli zarracha", "Ikkalasi bir xil"]), "kislota-asos muvozanati")
P('2.2', s("Mahsulot miqdori", 0.5, 0.300, "mmol"),
  "Qo'shilgan HCl to'liq reaksiyaga kirishadi.", "n = c·V va reaksiyadagi 1 : 1 nisbatdan foydalaning.",
  ("Mahsulot miqdori nimaga teng?", ["Qo'shilgan HCl miqdoriga", "Boshlang'ich NaHA miqdoriga", "Alikvota hajmiga"]), "stexiometriya, kislota-asos muvozanati")
P('2.3', m("Muvozanat tenglamasi", 1, r"$\mathrm{HA^- + H_2O \rightleftharpoons H_2A + OH^-}$"),
  "Erituvchi — suv; HA^−^ amfolit.", "K~b~ = K~w~/K~1~ ni K~2~ bilan solishtirib, HA^−^ ning qaysi xossasi ustunligini aniqlang.",
  ("Qaysi ikki kattalik solishtiriladi?", ["K~w~/K~1~ va K~2~", "K~1~ va K~w~", "K~1~ va 1"]), "kislota-asos muvozanati")
P('2.4', [s("Na~2~A", 2, 3.00, "mmol"), s("NaHA", 2.5, 2.40, "mmol")],
  "pH qiymatlarini pK~a2~ va (pK~a1~ + pK~a2~)/2 bilan solishtiring.", "10.00 mL nuqtasi birinchi ekvivalentlik nuqtasi, 1.00 mL nuqtasida esa bufer tarkibini yozing.",
  ("pH 8.34 nimani bildiradi?", ["Hamma A^2−^ HA^−^ ga aylangan", "Hamma HA^−^ H~2~A ga aylangan", "[A^2−^] = [HA^−^]"]), "kislota-asos muvozanati, analitik kimyo")
P('2.5', s("HCl ning umumiy hajmi", 1.25, 28.00, "mL"),
  "Ikkinchi ekvivalentlik nuqtasida hamma zarracha H~2~A ko'rinishida bo'ladi.", "Har bir A^2−^ ikkita, har bir boshlang'ich HA^−^ bitta proton oladi.",
  ("Kerakli H^+^ miqdori qanday yoziladi?", ["2n(Na~2~A) + n(NaHA)", "n(Na~2~A) + n(NaHA)", "n(Na~2~A) + 2n(NaHA)"]), "analitik kimyo, stexiometriya")
P('2.6', s("III eritmaning optik zichligi", 5, 0.027),
  "400 nm da qaysi shakl yutishini I va II eritmalardan aniqlang.", "Sirka kislota eritmasidagi [H^+^] ni topib, [In^−^]/[HIn] nisbatini hisoblang.",
  ("II eritmada indikator qaysi shaklda?", ["Deyarli to'liq In^−^", "Deyarli to'liq HIn", "Teng miqdorda HIn va In^−^"]), "kislota-asos muvozanati, spektroskopiya")
P('2.7', m("Zarrachalar", 1.5, "**CH~3~COOH, CH~3~COO^−^, Na^+^, HIn, In^−^**"),
  "NaOH va CH~3~COOH orasida qanday reaksiya boradi va qaysi biri ortib qoladi?", "Indikatorning ikkala shaklini ham unutmang.",
  ("NaOH bilan nima bo'ladi?", ["To'liq sarflanadi, kislota ortib qoladi", "Ortib qoladi", "Sirka kislota bilan reaksiyaga kirishmaydi"]), "kislota-asos muvozanati")
P('2.8', s("Aralashmaning optik zichligi", 4, 0.218),
  "Aralashma bufer eritma; hajm ikki barobar ortganini hisobga oling.", "Buferdagi [H^+^] ni topib, indikator shakllari nisbatini hisoblang.",
  ("[H^+^] qanday topiladi?", ["K~a~·[CH~3~COOH]/[CH~3~COO^−^]", "√(K~a~·C)", "K~a~·[CH~3~COO^−^]/[CH~3~COOH]"]), "kislota-asos muvozanati, spektroskopiya")
P('2.9', s("Nur o'tkazish koeffitsienti", 1.25, 0.605),
  "Optik zichlik va o'tkazuvchanlik logarifm orqali bog'langan.", "A = −lg T.",
  ("Qaysi ifoda to'g'ri?", ["T = 10^−A^", "T = 1 − A", "T = 10^A^"]), "spektroskopiya")

# 3-masala
P('3.1', s("β^−^ yemirilishlar soni", 2, 4),
  "Massa soni faqat alfa-yemirilishda o'zgaradi.", "Alfa-zarrachalar sonini topib, yadro zaryadi balansini tuzing.",
  ("Birinchi qadam qaysi?", ["Massa soni farqidan α-yemirilishlar sonini topish", "Zaryad farqidan α-yemirilishlar sonini topish", "Yarim yemirilish davrini hisoblash"]), "yadro kimyosi")
P('3.2', s("Ajralgan energiya", 4, 42.67, "MeV"),
  "Energiya massa defektidan hosil bo'ladi.", "Umumiy yadro reaksiyasini yozib, atom massalari farqini MeV ga o'tkazing.",
  ("Massa hisobida β-zarrachalar qanday olinadi?", ["Hosila atomlar massasiga kirgan", "Har biri alohida qo'shiladi", "Har biri ikki marta ayiriladi"]), "yadro kimyosi")
P('3.3', s("Quvvat", 5, 2.79e-5, "W"),
  "Quvvat — aktivlik va bitta yemirilishdagi energiya ko'paytmasi.", "A = λN; λ ni s^−1^ da ifodalang.",
  ("Qaysi ifoda aktivlikni beradi?", ["A = λN", "A = N/λ", "A = N·t~1/2~"]), "yadro kimyosi")
P('3.4', m("He hajmi (rasmiy va tekshirilgan qiymat)", 5, "Rasmiy javob: **3.56×10^3^ cm^3^**. Tarjimon tekshiruvi bo'yicha manbadagi hisobda xato bor, to'g'ri qiymat **≈ 4.91×10^2^ cm^3^** (izoh punkt yechimida)."),
  "^228^Th dan ^208^Pb gacha nechta α-zarracha chiqishini toping.", "20 yil yarim yemirilish davridan ancha uzun: yemirilgan ^228^Th atomlari sonini eksponensial qonundan toping.",
  ("Har bir yemirilgan ^228^Th atomidan nechta He atomi hosil bo'ladi?", ["5", "6", "4"]), "yadro kimyosi, gazlar")
P('3.5', s("Yarim yemirilish davri", 4, 5.75, "yil"),
  "Aktivlik va atomlar soni orqali yemirilish konstantasi topiladi.", "t~1/2~ = 0.693 N/A, so'ng daqiqani yilga o'tkazing.",
  ("λ qanday topiladi?", ["λ = A/N", "λ = N/A", "λ = A·N"]), "yadro kimyosi, kinetika")

# 4-masala
P('4.1', m("L ning formulasi", 2, "**C~10~H~8~N~2~O~2~**"),
  "Piridin bilan berilgan o'xshash reaksiyaga qarang.", "L va bipiridin molyar massalari farqini hisoblang.",
  ("Reaksiyada bipiridin bilan nima bo'ladi?", ["Azot atomlari oksidlanadi", "Halqalar qaytariladi", "Atsetillanadi"]), "koordinatsion kimyo, stexiometriya")
P('4.2', [m("Bipiridin", 2, "2,2′-bipiridin:\n\n{{smi:c1ccnc(c1)-c1ccccn1|2,2′-bipiridin}}"),
          m("L", 2, "2,2′-bipiridin N,N′-dioksid:\n\n‹m14›")],
  "Bidentat xelat hosil qilish uchun donor atomlar qulay masofada bo'lishi kerak.", "Halqalar qaysi holatlarda birikkan izomer xelat hosil qila oladi?",
  ("Qaysi izomer xelat hosil qiladi?", ["2,2′-izomer", "4,4′-izomer", "3,3′-izomer"]), "koordinatsion kimyo, tuzilish va bog'lanish")
P('4.3', t("L ning umumiy zaryadi", 1, "−2 zaryad|−1 zaryad|zaryad yo'q|+1 zaryad|+2 zaryad", "zaryad yo'q"),
  "N–O bog'idagi formal zaryadlarni yozib chiqing.", "Umumiy zaryad — barcha formal zaryadlar yig'indisi.",
  ("Nima hisoblanadi?", ["Formal zaryadlar yig'indisi", "Faqat kislorod zaryadlari", "Donor atomlar soni"]), "tuzilish va bog'lanish")
P('4.4', m("Kompleks tuzilishi", 2, "‹m15›"),
  "L qaysi atomlari orqali metallga bog'lanadi?", "Ikkala N–O guruhining kislorodi donor bo'ladi; hosil bo'lgan halqani sanang.",
  ("Donor atomlar qaysilar?", ["Ikki kislorod atomi", "Ikki azot atomi", "Bitta azot va bitta uglerod"]), "koordinatsion kimyo")
P('4.5', [m("A ning empirik formulasi", 3, "**FeC~30~H~30~Cl~3~N~6~O~21~**"), s("m", 1, 3), s("n", 1, 3),
          m("A ning to'liq formulasi", 1, r"**\[FeL~3~\](ClO~4~)~3~·3H~2~O**"), m("Kation va anion nisbati", 1, "**1 : 3**")],
  "Kislorodning massa ulushini farqdan toping.", "N atomlari soni L sonini, Cl atomlari soni perxlorat sonini beradi.",
  ("Birinchi qadam qaysi?", ["Massa ulushlarini atom massalariga bo'lish", "Massa ulushlarini atom massalariga ko'paytirish", "m ni 2 deb qabul qilish"]), "koordinatsion kimyo, stexiometriya")
P('4.6', [s("Fe ning oksidlanish darajasi", 0.5, 3), s("d-elektronlar soni", 0.5, 5),
          m("Yuqori va past spinli konfiguratsiyalar", 2, "Yuqori spinli: t~2g~^3^ e~g~^2^; past spinli: t~2g~^5^.\n\n‹m16›"),
          t("To'g'ri konfiguratsiya", 1, "Yuqori spinli|Past spinli", "Yuqori spinli"),
          t("Eng yaxshi dalil", 1, "Rang|Element tahlili ma'lumotlari|Magnit momenti|Molyar elektr o'tkazuvchanlik", "Magnit momenti")],
  "Oksidlanish darajasini perxlorat anionlari sonidan toping.", "Ikkala holatda juftlashmagan elektronlar sonidan „faqat spin“ momentini hisoblab, o'lchangan qiymat bilan solishtiring.",
  ("Qaysi formula kerak?", ["μ = √(n(n+2))", "μ = n(n+2)", "μ = √n"]), "koordinatsion kimyo")
P('4.7', s("λ~max~", 1, 450, "nm"),
  "Ko'rinadigan rang yutilgan rangga qo'shimcha.", "4c jadvalda A ning rangini qo'shimcha ranglar ustunidan qidiring.",
  ("Jadvalning qaysi ustunidan boshlanadi?", ["Qo'shimcha rang (ko'rinadigan rang)", "Yutilgan rang", "Magnit momenti"]), "koordinatsion kimyo, spektroskopiya")
P('4.8', s("Faqat spin magnit momenti", 2, 3.87, "B.M."),
  "Cr^3+^ ning d-elektronlari sonini aniqlang.", "μ = √(n(n+2)).",
  ("Cr^3+^ ning elektron konfiguratsiyasi qaysi?", ["d^3^", "d^4^", "d^5^"]), "koordinatsion kimyo")
P('4.9', [m("B ning empirik formulasi", 1, "**CrC~20~H~18~N~4~Cl~3~O~9~**"), s("x", 1, 2), s("y", 1, 2), s("z", 1, 1)],
  "Cr ning massa ulushidan bitta Cr atomiga to'g'ri keladigan molyar massani toping.", "x ni C yoki N dan toping; 1:1 elektrolit shartidan koordinatsion sferadagi va tashqaridagi xlorni ajrating.",
  ("1:1 elektrolit nimani bildiradi?", ["Bitta kation va bitta bir zaryadli anion", "Bitta ligand va bitta metall", "Cl va ClO~4~ soni teng"]), "koordinatsion kimyo, stexiometriya")

# 5-masala
P('5.1', [m("A", 3, "Gentiobiozaning mandelonitril bilan β-glikozidi (rasmda chapda):\n\n‹m17›"),
          m("B", 1, "Mandelonitril, C~6~H~5~CH(OH)CN:\n\n{{smi:N#CC(O)c1ccccc1|B}}"),
          m("C", 2, "6-O-(β-D-glyukopiranozil)-D-glyukoza (rasmda chapda):\n\n‹m18›"),
          m("D", 1.5, "D-glyukoza:\n\n{{smi:OC[C@H]1OC(O)[C@H](O)[C@@H](O)[C@@H]1O|D-glyukoza}}")],
  "Metillash va gidroliz mahsulotlaridan C dagi ikki monosaxarid qaysi uglerod orqali bog'langanini aniqlang.", "A qaytaruvchi emas: demak aglikon disaxaridning anomer uglerodiga birikkan.",
  ("2,3,4-tri-O-metil-D-glyukopiranoza nimani ko'rsatadi?", ["Bu qoldiqning C-6 gidroksili glikozid bog'ida qatnashgan", "Bu qoldiqning C-4 gidroksili bog'da qatnashgan", "Bu qoldiq zanjirning qaytarmaydigan uchida"]), "biokimyo, stereokimyo")
P('5.2', [m("F", 0.5, "**HCN**"), m("G", 0.5, "**H~2~S**"),
          m("H (stereokimyosi bilan)", 2, "β-siano-L-alanin (rasmda chapda):\n\n‹m19›"),
          m("I", 2, "2-aminotiazolin-4-karbon kislota yoki uning imino tautomeri:\n\n{{smi:OC(=O)C1CSC(N)=N1|I}}")],
  "B ning tarkibiga qarab, gidrolizda ajraladigan o'ta zaharli kichik molekulani toping.", "I ning IQ spektrida nitril yutilishi yo'q, C=N ga mos chiziq esa bor: halqa yopilishini o'ylang.",
  ("H gidrolizlanib asparagin bersa, unda qaysi guruh bor?", ["Nitril guruhi", "Aldegid guruhi", "Tiol guruhi"]), "biokimyo, organik sintez")
P('5.3', [t("(−) E konfiguratsiyasi", 0.5, "R|S", "R"), t("(−) N konfiguratsiyasi", 0.5, "R|S", "S"), t("(−) 1-feniletan-1-d konfiguratsiyasi", 0.5, "R|S", "R"),
          m("J, K, L tuzilishlari", 5, "E ham shu rasmda:\n\n‹m20›"),
          m("M, N, O tuzilishlari", 3, "‹m21›")],
  "Qaysi bosqichlarda stereomarkazdagi bog' uzilmasligini aniqlang: ularda konfiguratsiya saqlanadi.", "LiAlD~4~ bosqichidan teskari yo'l bilan boring va N → O da C–O bog'i uzilmasligini hisobga oling.",
  ("Alkogoldan benzolsulfonat efir hosil bo'lganda stereomarkaz bilan nima bo'ladi?", ["Konfiguratsiya saqlanadi", "Konfiguratsiya teskarisiga aylanadi", "Ratsemat hosil bo'ladi"]), "stereokimyo, organik sintez")
P('5.4', t("Mexanizm", 1, "S~N~1|S~N~2|S~N~i|E1|E2", "S~N~2"),
  "Ketuvchi guruh — sulfonat, nukleofil — deyterid.", "Mahsulot optik faol: stereomarkazda nima sodir bo'lishini o'ylang.",
  ("Deyterid qanday rol o'ynaydi?", ["Nukleofil", "Elektrofil", "Radikal"]), "mexanizm, stereokimyo")

# 6-masala
P('6.1', s("Sulfon kislota guruhlari soni", 1, 2),
  "Disulfid bog'ida nechta oltingugurt atomi bor?", "Har bir oltingugurt alohida oksidlanadi.",
  ("Oksidlanishda S–S bog'i bilan nima bo'ladi?", ["Uziladi", "Saqlanadi", "Qo'sh bog'ga aylanadi"]), "biokimyo")
P('6.2', m("DNP-Asp tuzilishi", 2, "{{smi:OC(=O)CC(Nc1ccc([N+](=O)[O-])cc1[N+](=O)[O-])C(=O)O|DNP-Asp}}"),
  "DNFB erkin aminoguruh bilan almashinish reaksiyasiga kirishadi.", "Arilamin azoti asos sifatida juda kuchsiz: izoelektrik nuqtada qaysi guruhlar zaryadlanmaganini o'ylang.",
  ("DNP guruhi qayerga birikadi?", ["α-aminoguruhning azotiga", "Yon zanjir karboksiliga", "α-uglerodga"]), "biokimyo, kislota-asos muvozanati")
P('6.3', m("B8 ketma-ketligi", 2, "**Cya-Tyr-Ile-Glu**"),
  "B8 bilan umumiy qoldiqlari bor di- va tripeptidlarni tanlang.", "N-uchi ma'lum; B2, B4 va B6 fragmentlarini ustma-ust qo'ying.",
  ("Qanday usul qo'llanadi?", ["Fragmentlarni umumiy qoldiqlari bo'yicha ulash", "Molyar massalarni solishtirish", "Aminokislotalarni alifbo tartibida yozish"]), "biokimyo")
P('6.4', m("B9 ketma-ketligi", 1, "**Asp-Cya-Pro-Leu**"),
  "Ikki uch ma'lum; o'rtadagi ikki qoldiq tartibini fragmentlardan toping.", "B1 va B5 ni solishtiring.",
  ("Qaysi fragment Pro ning o'rnini ko'rsatadi?", ["B5", "B3", "B4"]), "biokimyo")
P('6.5', m("A ning to'liq tuzilishi", 5, "**Cys-Tyr-Ile-Glu-Asp-Cys-Pro-Leu-Gly-NH~2~** (ikki Cys orasida disulfid bog'i)\n\n‹m23›"),
  "B8, B9 va B7 bo'laklarini B1–B6 yordamida tartiblang.", "B3 qaysi ikki bo'lakni ulashini aniqlang va ikki sisteinni disulfid bog'i bilan birlashtiring.",
  ("C-uchida qaysi qoldiq turadi?", ["Glitsinamid", "Tirozin", "Asparagin kislota"]), "biokimyo")
P('6.6', m("Qayta ko'rib chiqilgan tuzilish", 3, "**Cys-Tyr-Ile-Gln-Asn-Cys-Pro-Leu-Gly-NH~2~**; ammiak manbalari — Gln, Asn va C-uchdagi amid.\n\n‹m24›"),
  "Kislotali gidroliz qanday guruhlardan ammiak ajratadi?", "Amidga aylanishi mumkin bo'lgan karboksil guruhlarining hammasini sanang va massa farqini tekshiring.",
  ("Bitta −COOH ni −CONH~2~ ga almashtirsak massa qanchaga o'zgaradi?", ["1 birlikka kamayadi", "1 birlikka ortadi", "O'zgarmaydi"]), "biokimyo")
P('6.7', s("A ning izoelektrik nuqtasi", 2, 9),
  "Qayta ko'rib chiqilgan tuzilishda qaysi ionlanuvchi guruhlar qolgan?", "Neytral shaklning ikki tomonidagi pK~a~ qiymatlarining o'rtachasini oling.",
  ("Disulfidga bog'langan Cys yon zanjiri ionlanadimi?", ["Yo'q", "Ha, pK~a~ = 8.5 bilan", "Ha, pK~a~ = 4.4 bilan"]), "biokimyo, kislota-asos muvozanati")
