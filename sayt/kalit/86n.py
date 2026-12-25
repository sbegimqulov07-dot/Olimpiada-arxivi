MANBA = "Yechimlar — 18-IChO (Leyden, 1986) rasmiy yechimlarining o'zbekcha tarjimasi."
BALL_RASMIY = False

# 1-masala
P('1.a', m("Ikki geometrik izomer", 1, "Yassi kvadrat: *sis*- (bir xil ligandlar yonma-yon) va *trans*- (qarama-qarshi) izomerlar.\n\n‹y4›"),
  "Yassi kvadratda ikkita bir xil ligand bir-biriga nisbatan necha xil joylashishi mumkin?", "Cl ligandlarining bittasini mahkamlang va ikkinchisini qolgan o'rinlarga qo'yib ko'ring.",
  ("PtX~2~Y~2~ yassi kvadrat kompleksida geometrik izomeriya nimadan kelib chiqadi?", ["Bir xil ligandlarning yonma-yon yoki qarama-qarshi turishidan", "Xiral Pt atomidan", "Pt–X bog' uzunligidan"]), "koordinatsion kimyo, stereokimyo")
P('1.b', [s("PtBrCl(NH~3~)~2~ izomerlari soni", 1, 2), m("Izomerlarning tuzilishi", 1, "*sis*- va *trans*-PtBrCl(NH~3~)~2~ (rasmning b) qismi):\n\n‹y4›")],
  "Endi ikki galogen har xil, ammo geometriya o'sha.", "Br va Cl bir-biriga nisbatan qanday joylashishi mumkinligini sanang.",
  ("Izomerlarni nima farqlaydi?", ["Br va Cl ning yonma-yon yoki qarama-qarshi turishi", "Br ning Pt tekisligidan yuqorida yoki pastda turishi", "NH~3~ ning burilishi"]), "koordinatsion kimyo, stereokimyo")
P('1.c', m("Faqat bitta tuzilish borligini ko'rsatish", 1, "en ligandining ikki azot atomi faqat yonma-yon (*sis*) o'rinlarni egallay oladi: qisqa −CH~2~CH~2~− ko'prigi qarama-qarshi o'rinlarga yetmaydi. Shuning uchun Br va Cl ham yonma-yon va faqat bitta tuzilish bor.\n\n‹y4›"),
  "Xelat halqaning uzunligi donor atomlarga qanday cheklov qo'yadi?", "en ning ikki azoti trans holatda tura oladimi? Shundan galogenlar o'rni kelib chiqadi.",
  ("Bidentat en ligandi qaysi o'rinlarni egallaydi?", ["Faqat yonma-yon (sis) o'rinlarni", "Faqat qarama-qarshi (trans) o'rinlarni", "Ikkalasini ham"]), "koordinatsion kimyo, stereokimyo")
P('1.d', [s("Izomerlarning umumiy soni (to'rtala birikma bo'yicha)", 1, 9), m("Izomerlarning fazoviy tuzilishi", 1, "PtCl~2~(dmen): 1 ta; PtCl~2~(pn): 2 ta; PtBrCl(dmen): 2 ta; PtBrCl(pn): 4 ta.\n\n‹y5›\n\nRasmda I7 va I9 bir xil chizilgan: I9 da Cl yuqorida, Br pastda bo'lishi kerak.")],
  "pn da xiral uglerod bor; dmen da azotlar har xil.", "Har bir birikma uchun ikki omilni ko'paytiring: ligandning enantiomerlari va Br/Cl ning ikki xil joylashuvi.",
  ("PtBrCl(pn) da izomerlar soni nimalarga bog'liq?", ["pn ning konfiguratsiyasi va Br/Cl ning joylashuviga", "Faqat Br/Cl ning joylashuviga", "Faqat pn ning konfiguratsiyasiga"]), "koordinatsion kimyo, stereokimyo")
P('1.e', m("Xona haroratida bir-biriga aylanadigan izomerlar", 1, "a–c dagi izomerlar o'zgarmaydi (amin ligandlari xona haroratida almashmaydi). d da faqat Br va Cl o'rin almashadi: PtBrCl(dmen) da I4 ⇌ I5; PtBrCl(pn) da bir xil enantiomerning ikki izomeri (I6 ⇌ I8, I7 ⇌ I9). Bunda PtCl~2~(dmen), PtBr~2~(dmen), PtCl~2~(pn), PtBr~2~(pn) ham hosil bo'lishi mumkin.\n\nManbada juftlar «I4–I5, I6–I7, I8–I9» deb yozilgan; I6–I7 va I8–I9 rasmda pn ning turli enantiomerlaridir.\n\n‹y5›"),
  "Qaysi ligandlar oson, qaysilari faqat qizdirilganda almashadi?", "Faqat galogenlar o'rni o'zgaradi; ligandning uglerod konfiguratsiyasi saqlanadi.",
  ("Xona haroratida qaysi ligandlar almashadi?", ["Galogenid ionlari", "Amin ligandlari", "Ikkalasi ham bir xil oson"]), "koordinatsion kimyo, stereokimyo")
P('1.f', [s("PtCl~2~(en) ulushi (PtBr~2~(en) = 1 bo'lganda)", 1, 1), s("PtBrCl(en) ulushi (PtBr~2~(en) = 1 bo'lganda)", 1, 2)],
  "Ikki o'ringa teng miqdordagi ikki xil galogen statistik taqsimlanadi.", "Aralashmada Cl va Br soni teng; har bir o'rinda Br bo'lish ehtimolini toping va uch xil birikma ehtimolini hisoblang.",
  ("Bog'lar bir xil mustahkam bo'lsa, mahsulot taqsimoti nima bilan aniqlanadi?", ["Statistika bilan", "Faqat Br^−^ ning kattaligi bilan", "Reaksiya to'liq PtBr~2~ ga boradi"]), "koordinatsion kimyo, muvozanat")
P('1.g', m("Muvozanat tenglamasi va tushuntirish", 1, "PtCl~2~(NH~3~)~2~ + H~2~O ⇌ [PtCl(H~2~O)(NH~3~)~2~]^+^ + Cl^−^\n\n[PtCl(H~2~O)(NH~3~)~2~]^+^ + H~2~O ⇌ [Pt(H~2~O)~2~(NH~3~)~2~]^2+^ + Cl^−^\n\nQonda Cl^−^ konsentratsiyasi yuqori — muvozanat chapga siljigan, gidroliz deyarli bormaydi; hujayrada Cl^−^ kam — gidroliz sodir bo'ladi."),
  "Gidrolizda Cl^−^ mahsulot sifatida ajraladi.", "Le Shatelye prinsipini ikki muhitdagi Cl^−^ konsentratsiyasiga qo'llang.",
  ("Mahsulot konsentratsiyasi yuqori bo'lsa muvozanat qayoqqa siljiydi?", ["Boshlang'ich moddalar tomonga", "Mahsulotlar tomonga", "Siljimaydi"]), "muvozanat, koordinatsion kimyo")
P('1.h', [t("Qaysi izomer bu bog'ni hosil qiladi?", 1, "sis-izomer|trans-izomer", "sis-izomer", oz=True),
          s("Shu izomerda ikki bog'lovchi N orasidagi masofa", 1, 297, "pm", foiz=1),
          s("Ikkinchi izomerda bu masofa", 1, 420, "pm", foiz=1)],
  "Pt ga bog'langan ikki guanin azoti orasidagi masofani DNK asoslari orasidagi masofa bilan solishtiring.", "Yassi kvadratda yonma-yon ligandlar orasidagi burchak 90°, qarama-qarshilar orasida 180°. Geometriyadan N···N masofani hisoblang.",
  ("90° burchak ostidagi ikki Pt–N bog' uchida N···N masofa qanday topiladi?", ["Pifagor teoremasi bilan", "Bog' uzunliklarini qo'shib", "Bog' uzunligiga teng deb"]), "tuzilish va bog'lanish, biokimyo")

# 2-masala
P('2.a', m("Ikkala ionning tuzilishi", 1, "P~3~O~10~^5−^ — chiziqli (uchta PO~4~ tetraedri P−O−P ko'priklari bilan), P~3~O~9~^3−^ — olti a'zoli halqa.\n\n‹y6›"),
  "P−P bog' bo'lmasa, fosfor atomlari nima orqali bog'lanadi?", "Har bir P tetraedrik; umumiy kislorodlar zanjir yoki halqa hosil qiladi. Formuladagi kislorodlarni sanang.",
  ("Ikki fosfat tetraedri qanday ulanadi?", ["Umumiy kislorod atomi orqali", "P−P bog' orqali", "O−O bog' orqali"]), "tuzilish va bog'lanish")
P('2.b', m("Kompleksning tuzilishi va n", 1, "Rasmiy javob: n = 1 — trifosfatning beshta O^−^ atomi va bitta suv molekulasi oktaedr hosil qiladi.\n\n‹y7›\n\nTridentat bog'lanish (har bir fosfatdan bitta O, n = 3) chizilgan bo'lsa ham, u asosli model hisoblanadi."),
  "Mg^2+^ atrofida oltita donor atom bo'lishi kerak.", "Trifosfat nechta kislorodi bilan bog'lanishini tanlang; qolgan o'rinlarni suv egallaydi.",
  ("Oktaedrik koordinatsiyada n nimaga teng bo'ladi?", ["6 minus ligand band qilgan o'rinlar soni", "Har doim 6", "Kompleks zaryadiga"]), "koordinatsion kimyo")
P('2.c', m("Cho'ktiruvchi ionlar", 1, "Manbadagi javob: Al^3+^ yoki Fe^2+^ (manbada «zaryadi bir xil, o'lchami yaqin» deyilgan; asosga ko'ra Fe^3+^ nazarda tutilgan bo'lishi kerak). Fe^3+^ ham to'g'ri deb olinsin."),
  "Erimaydigan trifosfat beradigan, kompleksdagi Ca^2+^/Mg^2+^ ni siqib chiqara oladigan ionlarni o'ylang.", "Zaryadi yuqori kichik metall ionlari fosfatlar bilan kam eruvchan birikma beradi.",
  ("Qaysi ionlar fosfatlarni yaxshiroq cho'ktiradi?", ["Zaryadi yuqori metall ionlari", "Ishqoriy metall ionlari", "Ammoniy ioni"]), "eritmalar, koordinatsion kimyo")
P('2.d', s("m(Na~5~P~3~O~10~)", 1, 37.6, "g", foiz=1),
  "Trifosfat ikki shaklda bo'ladi: Ca bilan bog'langan va erkin.", "Qolishi mumkin bo'lgan Ca^2+^ dan kompleks konsentratsiyasini, K~1~ dan erkin ligandni toping, yig'indini 20 L ga o'tkazing.",
  ("Kerakli trifosfat miqdoriga nimalar kiradi?", ["Kompleksga bog'langan va erkin trifosfat", "Faqat kompleksga bog'langani", "Boshlang'ich barcha Ca^2+^ ga teng miqdor"]), "muvozanat, koordinatsion kimyo")

# 3-masala
P('3.a', m("To'lqin uzunliklari ifodasi", 1, "λ = 2l/n, n = 1, 2, 3, …"),
  "Quti devorlarida elektron to'lqini nolga teng bo'lishi kerak.", "Uzunlikka yarim to'lqinlarning butun soni sig'adi.",
  ("Turg'un to'lqin sharti qaysi?", ["l = nλ/2", "l = nλ", "l = λ/(2n)"]), "kvant kimyosi")
P('3.b', m("Energiya ifodasi", 1, "E~n~ = h^2^n^2^/(8ml^2^)"),
  "Faqat kinetik energiya bor.", "E = p^2^/(2m) va p = h/λ; a-banddagi λ ni qo'ying.",
  ("Impuls va to'lqin uzunligi qanday bog'langan?", ["p = h/λ", "p = hλ", "p = λ/h"]), "kvant kimyosi")
P('3.c', m("Isbot", 1, "k elektron (k juft) k/2 ta orbitalni to'ldiradi: n~HOMO~ = k/2, n~LUMO~ = k/2 + 1.\n\nΔE = h^2^/(8ml^2^)·[(k/2 + 1)^2^ − (k/2)^2^] = h^2^(k + 1)/(8ml^2^)\n\nλ = hc/ΔE = 8mcl^2^/(h(k + 1))"),
  "Eng uzun to'lqin — eng kichik energiyali o'tish.", "Har orbitalda ikkita elektron. HOMO va LUMO ning n raqamlarini k orqali yozing.",
  ("Eng uzun to'lqinli yutilish qaysi o'tish?", ["HOMO → LUMO", "n = 1 → LUMO", "HOMO → eng yuqori sath"]), "kvant kimyosi, spektroskopiya")
P('3.d', m("λ ning C atomlari soni N orqali ifodasi (N juft)", 1, "λ = 8mc(N − 1)^2^a^2^/(h(N + 1)), a — C−C bog' uzunligi"),
  "Quti uzunligi va π-elektronlar sonini N orqali ifodalang.", "N ta uglerod orasida nechta bog' bor? Har bir uglerod nechta π-elektron beradi? Natijani c-banddagi formulaga qo'ying.",
  ("N ta uglerodli qo'shmalangan zanjirda nechta π-elektron bor (N juft)?", ["N", "N − 1", "2N"]), "kvant kimyosi, spektroskopiya")
P('3.e', s("Minimal C atomlari soni", 1, 10),
  "Ko'rinadigan soha qaysi to'lqin uzunligidan boshlanadi?", "d-banddagi ifodani chegaraviy λ dan katta deb tengsizlik tuzing; N juft ekanini unutmang.",
  ("Qaysi shart qo'yiladi?", ["λ ko'rinadigan sohaning quyi chegarasidan kichik bo'lmasin", "λ ultrabinafsha sohada bo'lsin", "λ ko'rinadigan sohaning yuqori chegarasidan katta bo'lsin"]), "kvant kimyosi, spektroskopiya")
P('3.f', m("Uzunroq to'lqin kuzatilishining sababi", 1, "C5–C6 va C13–C14–O qo'sh bog'lari C7–C12 tizimi bilan 90° dan kichik burchak hosil qiladi, shuning uchun ular qisman qoplanadi. «Quti» uzayadi (l ortadi) va λ uzun to'lqin tomonga siljiydi."),
  "Qutining haqiqiy uzunligi yassi fragment bilan cheklanadimi?", "Burilgan, lekin perpendikulyar bo'lmagan qo'sh bog'lar ham qisman qo'shmalanadi.",
  ("Qo'shni π-sistemalar qachon umuman qoplanmaydi?", ["Burilish burchagi 90° bo'lganda", "Burchak 0° bo'lganda", "Har qanday burchakda"]), "spektroskopiya, tuzilish va bog'lanish")
P('3.g', [m("Bir tekislikka majburlanadigan atomlar", 1, "C5 dan O gacha bo'lgan barcha atomlar (zanjirning butun qo'shmalangan qismi)."),
          s("Hisoblangan λ", 1, 602, "nm", foiz=1.5)],
  "Yutilish to'lqin uzunligi ortgani quti nimaga aylanganini ko'rsatadi?", "Rasmdagi bog' uzunliklarini qo'shib l ni, qo'sh bog'lar sonidan k ni toping va c-banddagi formuladan foydalaning.",
  ("k qanday topiladi?", ["Qo'shmalangan qo'sh bog'lar sonini ikkiga ko'paytirib", "Uglerod atomlari sonidan bir ayirib", "Barcha bog'lar sonidan"]), "kvant kimyosi, spektroskopiya")

# 4-masala
P('4.a', m("Sababi", 1, "A da COOH guruhi amidga nisbatan *sis* holatda va molekula ichidagi (ichki molekulyar) kataliz qiladi. B da COOH *trans* holatda — juda uzoq."),
  "A va B faqat qo'sh bog' geometriyasi bilan farq qiladi.", "Qaysi izomerda COOH guruhi amid guruhiga yetib bora oladi?",
  ("A va B ning asosiy farqi nimada?", ["COOH va amid guruhlarining fazoviy yaqinligida", "Molyar massasida", "Amid azotidagi o'rinbosarda"]), "kinetika, kataliz, mexanizm")
P('4.b', m("pH ga bog'liq emaslik sababi", 1, "0 < pH < 2 da COOH ionlanmagan va molekula ichidagi katalizator sifatida ishlaydi. Gidroliz faqat shu katalizga bog'liq, H~3~O^+^ raqobatlashmaydi, shuning uchun k pH ga bog'liq emas."),
  "Bu oraliqda karboksil guruhi qaysi shaklda?", "Katalizator molekulaning o'zida bo'lsa, tashqi H~3~O^+^ konsentratsiyasi tezlikka kiradimi?",
  ("pH 0–2 da COOH guruhi qaysi shaklda?", ["Protonlangan (ionlanmagan)", "COO^−^", "Teng aralashma"]), "kinetika, kataliz, kislota-asos muvozanati")
P('4.c', m("Keskin kamayish sababi", 1, "pH > 3 da COOH deprotonlanib COO^−^ ga aylanadi; proton ko'chishiga asoslangan molekula ichidagi kislotali kataliz endi mumkin emas."),
  "pH ortganda karboksil guruhiga nima bo'ladi?", "Kataliz uchun proton kerak edi.",
  ("pH ortganda katalitik guruh nimaga aylanadi?", ["Karboksilat ioniga", "Protonlangan karboksil kationiga", "Aldegidga"]), "kinetika, kataliz, kislota-asos muvozanati")
P('4.d', m("Mexanizm va tezlikni belgilovchi bosqich", 1, "COOH dan amid kislorodiga proton ko'chadi → karboksilat amid uglerodiga hujum qiladi (tetraedrik oraliq) → azot protonlanadi → CH~3~NH~2~ ajraladi (**tezlikni belgilovchi bosqich**) → angidrid → tez gidrolizlanib dikislota.\n\n‹y11›"),
  "Ichki karboksil guruhi avval katalizator, keyin nukleofil vazifasini bajaradi.", "Halqali angidrid oraliq mahsuloti orqali boring; amin chiqib ketishi uchun azot qanday bo'lishi kerak?",
  ("Gidroliz qaysi oraliq mahsulot orqali boradi?", ["Halqali angidrid", "Erkin karbkation", "Keten"]), "mexanizm, kataliz")
P('4.e', m("Kuzatuvlarning mexanizmga mosligi", 1, "C + H~2~O avval A beradi (umumiy tetraedrik oraliq). Gidroliz simmetrik angidrid orqali boradi: ^18^O ikki karbonil uglerodining istalganiga kira oladi, dekarboksillanishda massasi 44, 45, 46, 47 bo'lgan CO~2~ teng miqdorda hosil bo'ladi.\n\n‹y12›\n\n‹y13›"),
  "Simmetrik oraliq mahsulotda ^13^C va ^12^C li karbonillar suv uchun deyarli teng.", "Dikislotaning har bir COOH guruhidan bittadan CO~2~ chiqadi: uglerod izotopi va kislorod izotopining barcha juftliklarini yozing.",
  ("To'rtta massa teng miqdorda chiqishi nimani ko'rsatadi?", ["Suv ikki karbonilga teng ehtimol bilan hujum qiladigan simmetrik oraliq borligini", "Suv faqat ^13^C ga hujum qilishini", "Izotop almashinuvi bo'lmasligini"]), "mexanizm, spektroskopiya")

# 5-masala
P('5.a', m("Sut kislota va dilaktidning tuzilishi, Fisher proyeksiyasi", 1, "‹y14›"),
  "Fisher proyeksiyasida COOH yuqorida, CH~3~ pastda yoziladi.", "L-qatorda OH chapda. Dilaktid — ikki molekuladan hosil bo'lgan olti a'zoli halqali diefir.",
  ("L-sut kislotaning Fisher proyeksiyasida OH qayerda?", ["Chapda", "O'ngda", "Yuqorida"]), "stereokimyo")
P('5.b', m("Polilaktid tuzilishi va taktikligi", 1, "Kamida uchta bir xil konfiguratsiyali −O−CH(CH~3~)−CO− zveno:\n\n‹y14›\n\nRasmiy yechimda taktiklik nomi yozilmagan. [Tarjimon izohi: barcha zvenolar bir xil (S) konfiguratsiyali, demak polimer izotaktik.]"),
  "Monomerning xiral markazi polimerlanishda saqlanadi.", "Qo'shni zvenolarning konfiguratsiyalarini solishtiring.",
  ("Barcha xiral markazlar bir xil bo'lgan polimer qanday ataladi?", ["Izotaktik", "Sindiotaktik", "Ataktik"]), "polimerlar, stereokimyo")
P('5.c', m("Izomer dilaktidlar va konfiguratsiyalar", 1, "(R,R), (S,S) va (R,S) — mezo-birikma.\n\n‹y15›"),
  "Ikki xiral markazning har biri R yoki S bo'lishi mumkin.", "Halqa simmetriyasi tufayli ba'zi kombinatsiyalar bir xil moddani beradi.",
  ("Nima uchun to'rtta emas, kamroq izomer bor?", ["(R,S) va (S,R) bir xil mezo-birikma", "(R,R) va (S,S) bir xil", "S konfiguratsiya barqaror emas"]), "stereokimyo")
P('5.d', m("Ketma-ket mahsulotlarning Fisher proyeksiyalari", 1, "Izopropil efiri → mezilat (konfiguratsiya saqlanadi) → S~N~2 mahsuloti (konfiguratsiya teskarisiga aylanadi) → N-benzoil hosilasi (Barnon).\n\n‹y16›"),
  "Qaysi bosqichda xiral uglerodga bog' uziladi?", "Eterifikatsiya va mezillash C−O bog'iga tegmaydi; S~N~2 esa konfiguratsiyani o'zgartiradi.",
  ("S~N~2 bosqichida xiral markaz bilan nima bo'ladi?", ["Konfiguratsiya teskarisiga aylanadi", "Saqlanadi", "Ratsemlanadi"]), "organik sintez, stereokimyo, mexanizm")

# 6-masala
P('6.a', m("Komplementar zanjir va kesish joyi", 1, "5'-pApT ↓ pCpGpApT-3' (ketma-ketlik palindrom: komplementar zanjir ham shu, kesish T va C orasida).\n\nManbadagi «5'-pTpApGpCpT \\\\ pC» javobi xato."),
  "Zanjirlar antiparallel: komplementar zanjirni 5' uchidan o'qing.", "A–T, G–C juftlarini yozing, so'ng yo'nalishni ag'daring va natijani asl ketma-ketlik bilan solishtiring.",
  ("Komplementar zanjir qanday yo'nalgan?", ["Antiparallel", "Parallel", "Perpendikulyar"]), "biokimyo")
P('6.b', s("O'rtacha uchrashlar soni", 1, 24.4, "marta", foiz=1),
  "Har bir o'rinda to'rtta asosdan biri teng ehtimol bilan turadi.", "Olti asosli ketma-ketlik ehtimolini toping va zanjirdagi o'rinlar soniga ko'paytiring.",
  ("n asosli aniq ketma-ketlik ehtimoli qanday?", ["(1/4)^n^", "n/4", "1/(4n)"]), "biokimyo")
P('6.c', m("Tanib olinadigan ketma-ketlik uzunligi", 1, "4 juft asos (4^4^ = 256).\n\nManbada «2 juft asos, ya'ni 4 asos» deb yozilgan — bu xato ifoda."),
  "Fragmentlarning o'rtacha uzunligi ketma-ketlikning uchrash ehtimoliga teskari.", "4^n^ = o'rtacha fragment uzunligi tenglamasini yeching.",
  ("O'rtacha fragment uzunligi nimaga teng?", ["4^n^", "4n", "n^4^"]), "biokimyo")
P('6.d', m("Ikki mumkin bo'lgan ketma-ketlik", 1, "5'-pTpCpGpA-3' yoki 5'-pGpApTpC-3'"),
  "Kesish T va C orasida, ketma-ketlik esa palindrom.", "T|C ni to'rt asosli ketma-ketlikning turli o'rniga qo'ying va palindrom bo'ladiganini tanlang.",
  ("Bu yerda «simmetriya» nimani anglatadi?", ["Ikkala zanjir 5'→3' yo'nalishida bir xil o'qiladi", "Zanjirning o'zi chapdan va o'ngdan bir xil harflar", "Faqat purinlar ketma-ket keladi"]), "biokimyo")
P('6.e', m("Halqasimon va chiziqli molekulalar sxemasi", 1, "‹y18›"),
  "Har ikki zanjir T va C orasida uziladi, uzilish joylari siljigan.", "Ikki zanjirdagi kesish nuqtalari orasida qisqa bir zanjirli «yopishqoq uchlar» qoladi.",
  ("Cla I kesishidan keyin uchlar qanday?", ["Bir zanjirli chiqib turgan (yopishqoq)", "To'mtoq", "Halqaga yopilgan"]), "biokimyo")
P('6.f', [t("Reaksiya (halqasimon ⇌ chiziqli)", 1, "endotermik|ekzotermik", "endotermik"),
          m("Tushuntirish", 1, "Komplementar asoslar orasidagi vodorod bog'lari uziladi (ΔH > 0); harorat ortishi bilan chiziqli DNK ulushi ham ortadi.")],
  "Grafikda harorat ortganda chiziqli DNK ulushi qanday o'zgaradi?", "Le Shatelye prinsipi va uzilayotgan bog'lar.",
  ("Harorat ortishi mahsulot ulushini oshirsa, reaksiya qanday?", ["Endotermik", "Ekzotermik", "Issiqlik effekti nol"]), "termodinamika, biokimyo")
P('6.g', [t("To'g'ri ketma-ketlik", 1, "5'-pTpCpGpA-3'|5'-pGpApTpC-3'", "5'-pTpCpGpA-3'", oz=True),
          m("Asoslash", 1, "Cla I va Taq I egri chiziqlari bir xil, demak ΔH taxminan teng: uziladigan juftlar bir xil bo'lishi kerak. TCGA da Cla I dagi kabi CG yopishqoq uchlari hosil bo'ladi.")],
  "Egri chiziqlarning ustma-ust tushishi nimani bildiradi?", "Har bir variantda yopishqoq uchlar qaysi asoslardan iboratligini Cla I niki bilan solishtiring.",
  ("Egri chiziqlar bir xil bo'lishi uchun nima bir xil bo'lishi kerak?", ["Yopishqoq uchlardagi asos juftlari", "Butun tanib olish ketma-ketligi", "Fragmentlar uzunligi"]), "biokimyo, termodinamika")
P('6.h', m("Taq I uchun egri chiziq ko'rinishi", 1, "Taq I egri chizig'i Cla I nikidan yuqorida (pastroq haroratda ko'tariladi):\n\n‹y19›"),
  "Ikkinchi variantda yopishqoq uchlar qaysi asoslardan iborat?", "A–T juftida vodorod bog'i G–C dagidan kam.",
  ("A–T juftlaridan iborat uchlar CG ga nisbatan qanday ajraladi?", ["Osonroq, pastroq haroratda", "Qiyinroq, yuqoriroq haroratda", "Farq qilmaydi"]), "biokimyo, termodinamika")
P('6.i', [t("ΔH ishorasi", 1, "musbat|manfiy|taxminan nol", "manfiy"),
          m("Tushuntirish", 1, "Manbada izoh berilmagan. [Tarjimon izohi: rekombinatsiyada yopishqoq uchlar orasida vodorod bog'lari hosil bo'ladi (f-banddagi jarayonga teskari).]")],
  "Fragment va fag DNK si ulanganda bog'lar uziladimi yoki hosil bo'ladimi?", "f-banddagi jarayon bilan solishtiring.",
  ("Vodorod bog'lari hosil bo'lganda issiqlik nima bo'ladi?", ["Ajraladi", "Yutiladi", "O'zgarmaydi"]), "termodinamika, biokimyo")
P('6.k', [t("Harorat", 1, "yuqori|past", "past"), t("Ion kuchi", 1, "yuqori|past", "yuqori"),
          m("DNK konsentratsiyasi (o'zingiz baholang)", 1, "Manbadagi javob: past. [Tarjimon izohi: ikki molekula birikadigan reaksiya uchun odatda yuqori konsentratsiya qulayroq. «Yuqori» deb asoslagan bo'lsangiz, to'g'ri deb oling.]")],
  "Birikish ekzotermikmi? DNK zanjirlari manfiy zaryadlangan.", "Harorat va ion kuchini vodorod bog'lari barqarorligi va elektrostatik itarilish orqali, konsentratsiyani esa zarralar soni o'zgarishi orqali tahlil qiling.",
  ("Ion kuchi DNK zanjirlarining birikishiga qanday ta'sir qiladi?", ["Zaryadlarni ekranlab, itarilishni kamaytiradi", "Itarilishni kuchaytiradi", "Vodorod bog'larini uzadi"]), "termodinamika, muvozanat, biokimyo")

# 7-masala
P('7.a', m("Jarayon sxemasi", 1, "A va B retsirkulyatsiya oqimlari bilan aralashib, birga isitiladi/bug'latiladi → reaktor (100 °C) → sovutgich → 1-kolonna (yuqoridan A qaytadi) → 2-kolonna (yuqoridan C mahsulot, quyidan B qaytadi).\n\n‹y22›"),
  "Reaksiyaga kirishmagan moddalar isrof bo'lmasligi kerak.", "Qaynash haroratlari tartibidan foydalanib ikki kolonnani joylashtiring; qaytarilgan oqimlar kirishga qo'shiladi.",
  ("Reaksiyaga kirishmagan A va B bilan nima qilinadi?", ["Reaktorga qaytariladi", "Chiqarib tashlanadi", "Mahsulot bilan birga olinadi"]), "muvozanat")
P('7.b', [m("K~p~ ning konversiya darajasi x va umumiy bosim P orqali ifodasi", 1, "Stexiometrik aralashma (1 mol A, 2 mol B): K~p~ = x^2^(3 − x)/((1 − x)^3^P)"),
          s("P = 0.100 MPa dagi konversiya darajasi", 1, 0.333, "", foiz=2)],
  "1 mol A va 2 mol B uchun muvozanatdagi mol sonlari jadvalini tuzing.", "Parsial bosim = mol ulush × P. K~p~ ifodasiga qo'ying; P = 0.1 MPa da tenglama ancha soddalashadi.",
  ("Konversiya x bo'lganda gazning umumiy mol soni qancha?", ["3 − x", "3 + x", "3 − 3x"]), "muvozanat, gazlar")
P('7.c', [s("s1: A xomashyosi", 1, 0.5, "mol s^−1^"), s("s2: B xomashyosi", 1, 1, "mol s^−1^"),
          s("A retsirkulyatsiyasi (s3)", 1, 1, "mol s^−1^"), s("B retsirkulyatsiyasi (s4)", 1, 2, "mol s^−1^"),
          s("Reaktorga kirishdagi A (s5)", 1, 1.5, "mol s^−1^"), s("Reaktorga kirishdagi B (s6)", 1, 3, "mol s^−1^"),
          s("Reaktordan chiqishdagi A (s8)", 1, 1, "mol s^−1^"), s("Reaktordan chiqishdagi B (s8)", 1, 2, "mol s^−1^"), s("Reaktordan chiqishdagi C (s8)", 1, 1, "mol s^−1^"),
          m("Qolgan oqimlar (kolonnalar orasi va mahsulot)", 1, "s7 = 1.5 mol s^−1^ A + 3 mol s^−1^ B; s9 = 2 mol s^−1^ B + 1 mol s^−1^ C; s10 = 1 mol s^−1^ C.\n\nOqim raqamlari ‹y22› sxemasi bo'yicha.")],
  "Butun sistema chegarasi bo'yicha balans: kiradigan xomashyo mahsulotga to'liq aylanadi.", "Avval s1, s2 ni 1 mol s^−1^ C dan toping, so'ng b-banddagi konversiyadan reaktorga beriladigan miqdorni hisoblang.",
  ("1 mol C olish uchun sistemaga tashqaridan qancha A beriladi?", ["0.5 mol", "1 mol", "2 mol"]), "stexiometriya, muvozanat")
P('7.d', m("Ta'sir qiluvchi sharoitlar", 1, "Bosimni oshirish muvozanatni o'ngga (molekulalar soni kam tomonga) siljitadi; xomashyo nisbati a : b ni o'zgartirish ham ta'sir qiladi. Manbada «umumiy entalpiya o'zgarishi 0, harorat ta'sir qilmaydi» deyilgan, ammo shartda ΔH berilmagan: ΔH ≠ 0 bo'lsa harorat ham ta'sir qiladi."),
  "K~p~ ifodasida qaysi kattaliklar qatnashadi?", "Le Shatelye prinsipi: bosim va reagentlar nisbati.",
  ("A + 2B ⇌ 2C da bosim oshirilsa?", ["Muvozanat o'ngga siljiydi", "Chapga siljiydi", "Siljimaydi"]), "muvozanat")
P('7.e', [m("Energiya qayerga beriladi", 1, "Reaktor oldidagi isitgich/bug'latgichga va ikkala haydash kolonnasining bug'latgichlariga."),
          s("Umumiy energiya (q ning necha baravari, 1 s da)", 1, 10.5, "")],
  "Qaysi apparatlarda suyuqlik bug'ga aylantiriladi?", "Isitgichdan o'tadigan mol sonini q ga, har bir kolonnaning yuqori mahsuloti mol sonini 3q ga ko'paytiring.",
  ("Kolonnadagi issiqlik sarfi nimaga proporsional?", ["Yuqori mahsulot miqdoriga", "Kirish oqimining umumiy miqdoriga", "Quyi mahsulot miqdoriga"]), "termodinamika")
