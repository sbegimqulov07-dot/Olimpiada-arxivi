MANBA = "Yechimlar — 12-IChO (Lints, 1980) rasmiy yechimlarining o'zbekcha tarjimasi (A. Sirota to'plami, I qism)."
BALL_RASMIY = False

# 1-masala
P('1.1', s("λ (kritik)", 1, 491, "nm", foiz=0.8), "Bitta mol bog'ni uzish energiyasi bitta molekulaga qancha to'g'ri keladi?", "ΔH = N~A~hc/λ.",
  ("Qaysi ifoda to'g'ri?", ["λ = N~A~hc/ΔH", "λ = ΔH/(N~A~hc)", "λ = hc/ΔH (N~A~ siz)"]), "fotokimyo")
P('1.2', [t("Qaysi yorug'lik ham ta'sir qiladi", 1, "to'lqin uzunligi kritik qiymatdan kichik|to'lqin uzunligi kritik qiymatdan katta|ikkalasi ham", "to'lqin uzunligi kritik qiymatdan kichik", oz=True),
          m("Sababi", 1, "Qisqaroq to'lqinli fotonlar energiyasi kerakligidan katta; uzunroq to'lqinli fotonlar energiyasi bog'ni uzishga yetmaydi.")],
  "Foton energiyasi to'lqin uzunligiga qanday bog'liq?", "E = hc/λ: energiyani kritik qiymat bilan solishtiring.",
  ("λ kamayganda foton energiyasi nima bo'ladi?", ["Ortadi", "Kamayadi", "O'zgarmaydi"]), "fotokimyo")
P('1.3', s("E~1~", 1, 4.03e-19, "J", foiz=1), "1.1 dagi to'lqin uzunligidan foydalaning.", "E = hc/λ.",
  ("Bitta foton energiyasi ΔH bilan qanday bog'langan?", ["E = ΔH/N~A~", "E = ΔH·N~A~", "E = ΔH"]), "fotokimyo")
P('1.4', s("Kvant unumi", 1, 6.1e4, "", foiz=1.5), "Yutilgan energiyani va 253.6 nm li bitta foton energiyasini toping.", "Yutilgan energiya = 10 W · 0.02 · 2.5 s; fotonlar soniga HCl molekulalari sonini bo'ling.",
  ("Foton energiyasi uchun qaysi to'lqin uzunligi olinadi?", ["253.6 nm (lampa)", "491 nm (kritik)", "Ikkalasining o'rtachasi"]), "fotokimyo, kinetika")
P('1.5', [m("Sifat tushuntirishi", 1, "Juda katta kvant unumi zanjir mexanizmini ko'rsatadi."),
          m("Mexanizm", 1, "Boshlanish: Cl~2~ + hν → 2 Cl•; davom etish: Cl• + H~2~ → HCl + H•, H• + Cl~2~ → HCl + Cl•; uzilish: 2 H• → H~2~, 2 Cl• → Cl~2~, H• + Cl• → HCl")],
  "Bitta foton nega minglab molekula mahsulot berishi mumkin?", "Radikal har bosqichda yangi radikal hosil qiladigan jarayonni yozing.",
  ("Zanjirni nima boshlaydi?", ["Cl~2~ ning fotolizi", "H~2~ ning fotolizi", "HCl ning parchalanishi"]), "fotokimyo, mexanizm")

# 2-masala
P('2.a', s("ΔG°~1000~", 1, 2930, "J mol^−1^", foiz=1), "Gibbs energiyasi entalpiya va entropiya bilan qanday bog'langan?", "ΔG = ΔH − TΔS.",
  ("Qaysi ifoda to'g'ri?", ["ΔG = ΔH − TΔS", "ΔG = ΔH + TΔS", "ΔG = TΔS − ΔH"]), "termodinamika")
P('2.b', s("K~p~", 1, 0.703, "", foiz=0.7), "ΔG° va muvozanat konstantasi orasidagi bog'lanishni yozing.", "ln K = −ΔG°/(RT).",
  ("ΔG° > 0 bo'lsa K qanday?", ["K < 1", "K > 1", "K = 0"]), "termodinamika, muvozanat")
P('2.c', [s("K~x~", 1, 0.703, "", foiz=0.7), s("K~c~", 1, 0.703, "", foiz=0.7)], "Reaksiyada gaz mollari soni o'zgaradimi?", "Δn = 0 bo'lsa bosim va konsentratsiya ko'paytuvchilari qisqaradi.",
  ("Δn = 0 da qaysi munosabat o'rinli?", ["K~p~ = K~c~ = K~x~", "K~p~ = K~c~·RT", "K~x~ = K~p~·p"]), "muvozanat, gazlar")
P('2.d', [s("x(CO)", 1, 0.346, "", foiz=1), s("x(H~2~)", 1, 0.454, "", foiz=1), s("x(H~2~O)", 1, 0.096, "", foiz=2), s("x(CO~2~)", 1, 0.104, "", foiz=2)],
  "Boshida CO~2~ yo'q: reaksiya qaysi tomonga boradi?", "x ulush CO~2~ hosil bo'lsin; qolgan uchta ulushni x orqali yozib, K ifodasiga qo'ying.",
  ("Muvozanatda H~2~ ulushi qanday ifodalanadi?", ["0.35 + x", "0.35 − x", "x"]), "muvozanat, gazlar")
P('2.e', s("ΔH°~1400~", 1, 31258, "J mol^−1^", foiz=0.3), "Kirxgof qonunini qo'llang.", "ΔC~p~ = mahsulotlar − boshlang'ich moddalar; uni 1000 dan 1400 K gacha integrallang.",
  ("ΔH~1400~ qanday topiladi?", ["ΔH~1000~ + ∫ΔC~p~ dT", "ΔH~1000~ − ∫ΔC~p~ dT", "ΔH~1000~ · 1400/1000"]), "termodinamika")
P('2.f', [t("Harorat ortganda muvozanat", 1, "mahsulotlar (CO va H~2~O) tomonga siljiydi|boshlang'ich moddalar tomonga siljiydi|siljimaydi", "mahsulotlar (CO va H~2~O) tomonga siljiydi", oz=True),
          m("Asoslash", 1, "ΔH > 0 (endotermik), Vant-Goff tenglamasi bo'yicha ∂ln K~p~/∂T = ΔH/(RT^2^) > 0.")],
  "Reaksiya endotermikmi yoki ekzotermikmi?", "Vant-Goff izobarasi yoki Le Shatelye prinsipidan foydalaning.",
  ("ΔH ning ishorasi qanday?", ["Musbat", "Manfiy", "Nol"]), "termodinamika, muvozanat")

# 3-masala
P('3.a', m("Elementlar", 1, "Manbadagi javob: Na va I (A — yodning kislorodli kislotasi tuzi, ya'ni O ham bor)."),
  "Alanga rangi va sariq cho'kmaning eruvchanligi nimani ko'rsatadi?", "NH~3~ da erimaydigan, lekin CN^−^ va S~2~O~3~^2−^ da eriydigan sariq kumush tuzini eslang.",
  ("NH~3~ da erimaydigan sariq kumush galogenidi qaysi?", ["AgI", "AgCl", "Ag~2~SO~4~"]), "analitik kimyo, elementlar kimyosi",
  yechim="""Qattiq modda tarkibida Na va I bo'lishi shart. Bunzen gorelkasi alangasining sariq rangga bo'yalishi Na borligini ko'rsatadi. Faqat CN^−^ yoki S~2~O~3~^2−^ kabi kuchli kompleks hosil qiluvchilarda eriydigan sariq kumush tuzi AgI bo'lishi kerak.

[Tarjimon izohi: A tarkibida kislorod ham bor (3.b va 3.d ga qarang).]""")
P('3.b', [m("Mumkin bo'lgan birikmalar", 1, "NaIO~3~ va NaIO~4~"), s("M(NaIO~3~)", 1, 197.90, "g mol^−1^", foiz=0.2), s("M(NaIO~4~)", 1, 213.90, "g mol^−1^", foiz=0.2)],
  "Eritma neytral, SO~2~ ham, I^−^ ham u bilan reaksiyaga kirishadi.", "Yodning musbat oksidlanish darajasidagi natriyli tuzlarini ko'rib chiqing.",
  ("A qanday xossaga ega?", ["Oksidlovchi", "Faqat qaytaruvchi", "Inert"]), "elementlar kimyosi, stexiometriya")
P('3.c', m("Ionli tenglamalar", 1, "SO~2~ bilan: 2 IO~4~^−^ + 6 H~2~O + 7 SO~2~ → 7 HSO~4~^−^ + 5 H^+^ + I~2~; 2 IO~3~^−^ + 4 H~2~O + 5 SO~2~ → 5 HSO~4~^−^ + 3 H^+^ + I~2~; I~2~ + SO~2~ + 2 H~2~O → HSO~4~^−^ + 3 H^+^ + 2 I^−^. KI bilan: IO~4~^−^ + 7 I^−^ + 8 H^+^ → 4 I~2~ + 4 H~2~O; IO~3~^−^ + 5 I^−^ + 6 H^+^ → 3 I~2~ + 3 H~2~O. Rangsizlanish: I~2~ + 2 S~2~O~3~^2−^ → 2 I^−^ + S~4~O~6~^2−^"),
  "Har reaksiyada kim oksidlovchi, kim qaytaruvchi?", "Yodat va perioddat SO~2~ ni sulfatgacha oksidlaydi, I^−^ bilan esa I~2~ beradi.",
  ("Ortiqcha SO~2~ da I~2~ nimaga aylanadi?", ["I^−^", "IO~3~^−^", "o'zgarmaydi"]), "elektrokimyo, elementlar kimyosi")
P('3.d', [s("n(S~2~O~3~^2−^)", 1, 3.740e-3, "mol", foiz=0.3), t("A birikma", 1, "NaIO~3~|NaIO~4~", "NaIO~4~", oz=True)],
  "Har bir gipoteza uchun 1 mol tuzga necha mol tiosulfat to'g'ri kelishini toping.", "0.1000 g tuz uchun hisoblangan n(S~2~O~3~^2−^) ni tajribadagi bilan solishtiring.",
  ("1 mol IO~4~^−^ ga necha mol S~2~O~3~^2−^ sarflanadi?", ["8", "6", "4"]), "analitik kimyo, stexiometriya")

# 4-masala
P('4.a', [m("A", 1, "CH~3~-CH=C(CH~3~)-COOH"), m("B", 1, "CH~3~-CH~2~-CH(CH~3~)-COOH")],
  "Gidrogenlash mahsuloti xiral bo'lishi, A esa geometrik izomerlarga ega bo'lishi kerak.", "B da to'rt xil o'rinbosarli uglerod bor; A — unga mos to'yinmagan kislota.",
  ("B dagi xiral markazda qaysi guruhlar bor?", ["H, CH~3~, C~2~H~5~, COOH", "H, H, CH~3~, COOH", "CH~3~, CH~3~, H, COOH"]), "stereokimyo, organik sintez")
P('4.b', [m("A' va A\" stereoformulalari", 1, "‹m2›"), m("B enantiomerlarining Fischer proyeksiyalari", 1, "‹m3›")],
  "Qo'sh bog'ning har uglerodidagi o'rinbosarlarni joylashtiring.", "Fischer proyeksiyasida asosiy zanjir vertikal, COOH yuqorida.",
  ("Enantiomerlarning Fischer proyeksiyalari qanday farqlanadi?", ["Xiral markazda H va CH~3~ o'rni almashgan", "COOH pastga tushgan", "Zanjir uzunligi boshqa"]), "stereokimyo")
P('4.c', s("Bir izomerdan hosil bo'ladigan stereoizomerlar soni", 1, 2, ""), "Brom qo'sh bog'ga qaysi tomonlardan birikadi?", "Anti-birikish qo'sh bog' tekisligining ikki tomonidan teng ehtimol bilan boshlanishi mumkin.",
  ("Br~2~ alkenga qanday birikadi?", ["anti", "sin", "ixtiyoriy"]), "mexanizm, stereokimyo")
P('4.d', m("Asoslash", 1, "Bromning birikishi trans (anti) boradi; ikkita bir xil bo'lmagan asimmetrik C atomi hosil bo'lib, jami 2^2^ = 4 stereoizomer mumkin; har bir alkendan ulardan o'zaro enantiomer bo'lgan ikkitasi hosil bo'ladi."),
  "Nechta xiral markaz hosil bo'ladi va birikish qanchalik stereospetsifik?", "Bromoniy ionining ochilishini kuzating.",
  ("Oraliq zarracha qaysi?", ["Bromoniy ioni", "Erkin radikal", "Karbanion"]), "mexanizm, stereokimyo")
P('4.e', [m("A' dan hosil bo'lganlari (1, 2)", 1, "‹m4›"), m("A\" dan hosil bo'lganlari (3, 4)", 1, "‹m5›"),
          m("Enantiomer va diastereomerlar", 1, "1 va 2, 3 va 4 — enantiomerlar; 1 va 2 ning 3 va 4 ga nisbati — diastereomer.")],
  "To'rtta stereoizomerning barchasini yozing.", "Har bir alkendan anti-birikish mahsulotini avval Nyumen ko'rinishida chizing, so'ng Fischerga o'ting.",
  ("Diastereomerlar nima?", ["Ko'zgu aksi bo'lmagan stereoizomerlar", "Ko'zgu aksi bo'lgan izomerlar", "Konstitutsion izomerlar"]), "stereokimyo")

# 5-masala
P('5.a', m("Si–Si bog'ining reaksiyaga kirishish sababi", 1, "Si–Si bog'i koordinatsion jihatdan to'yinmagan, shuning uchun nukleofil reagentlar ta'sirida bog' uziladi."),
  "Kremniyning koordinatsion imkoniyati uglerodnikidan qanday farq qiladi?", "Nukleofil kremniyga hujum qila oladimi?",
  ("Gidrolizda Si ga kim hujum qiladi?", ["OH^−^ (nukleofil)", "H^+^", "H~2~"]), "tuzilish va bog'lanish, mexanizm")
P('5.b', m("Si–H bog'ining reaksiyaga kirishish sababi", 1, "Vodorod manfiy qutblangan (gidrid tabiatli), shuning uchun suv protonlari bilan reaksiyaga kirishib H~2~ ajratadi."),
  "Si va H ning elektrmanfiyligini solishtiring.", "Manfiy qutblangan vodorod proton bilan nima hosil qiladi?",
  ("Si–H bog'ida qaysi atom manfiy qutblangan?", ["H", "Si", "Qutblanish yo'q"]), "tuzilish va bog'lanish, elementlar kimyosi")
P('5.c', s("x", 1, 2, "", foiz=1), "Bitta molekuladan necha mol H~2~ chiqishini x orqali yozing.", "Si–H bog'larining har biri bitta, Si–Si bog'i esa yana bitta H~2~ beradi.",
  ("1 mol disilandan necha mol H~2~ ajraladi?", ["7 − x", "6 − x", "x"]), "stexiometriya, gazlar")
P('5.d', m("Gidroliz tenglamasi", 1, "n Si~2~H~4~(CH~3~)~2~ + 3n H~2~O → [Si~2~O~3~(CH~3~)~2~]~n~ + 5n H~2~ (simmetrik izomer uchun; ishqorda silanol Si(OH)~3~CH~3~ orqali boradi)"),
  "Har Si–H va Si–Si bog'i qanday mahsulot beradi?", "Avval silanol yozing, so'ng u kondensatlanib siloksan polimeri hosil qiladi.",
  ("Silanollar keyin nima qiladi?", ["Kondensatlanib Si–O–Si bog' hosil qiladi", "Si–Si bog'ni tiklaydi", "Alkenga aylanadi"]), "elementlar kimyosi, polimerlar")
P('5.e', [s("Izomerlar soni", 1, 2, ""), m("Struktura formulalari", 1, "1,2-dimetildisilan va 1,1-dimetildisilan: ‹m7›")],
  "Ikki metil guruhini ikki Si atomiga necha xil taqsimlash mumkin?", "Ikkalasi bitta Si da yoki har birida bittadan.",
  ("Bu qanday izomeriya?", ["Tuzilish (o'rin) izomeriyasi", "Optik", "Sis–trans"]), "tuzilish va bog'lanish, stereokimyo")

# 6-masala
P('6.1', m("A", 1, "{{smi:OC(=O)/C=C/c1ccccc1|dolchin kislota}}"), "Aldegid va faol metilen birikmasining kondensatsiyasi (CO~2~ ajraladi).", "Molyar massani 1.48 g A ga sarflangan vodorod hajmidan tekshiring.",
  ("Bu qaysi turdagi reaksiya?", ["Knövenagel kondensatsiyasi va dekarboksillanish", "Kannitsarro reaksiyasi", "Friedel–Crafts alkillash"]), "organik sintez")
P('6.2', m("B", 1, "{{smi:OC(=O)CCc1ccccc1|3-fenilpropan kislota}}"), "1 mol A nechta mol H~2~ biriktiradi?", "Pt ustida yumshoq sharoitda faqat yon zanjirdagi C=C qaytariladi.",
  ("Qaysi qism qaytariladi?", ["Yon zanjirdagi C=C", "Benzol halqasi", "COOH guruhi"]), "organik sintez")
P('6.3', m("C", 1, "{{smi:O=C1CCc2ccccc21|indan-1-on}} (C~9~H~8~O, M = 132). Rasmiy rasmda halqaning aromatik belgisi tushib qolgan — aromatik halqa saqlanadi."),
  "Element tahlili va M = 132 dan molekulyar formulani toping.", "Polifosfat kislotada kislota o'z halqasini ichki molekulyar atsillaydi.",
  ("Bu qanday reaksiya?", ["Ichki molekulyar Friedel–Crafts atsillash", "Dekarboksillash", "Gidrogenlash"]), "organik sintez, mexanizm")
P('6.4', m("Da va Db", 1, "orto- va para-holat izomerlari: ‹m9›"), "Neytrallash sarfidan molyar massani toping.", "Ikki B molekulasi orasidagi (molekulalararo) atsillanishni o'ylang.",
  ("Nega suyultirish qo'shimcha mahsulotlarni kamaytiradi?", ["Molekulalararo reaksiya sekinlashadi", "Katalizator parchalanadi", "Harorat pasayadi"]), "organik sintez, mexanizm")
P('6.5', m("A ni muqobil sintez qilish", 1, "Masalan, Perkin reaksiyasi (benzaldegid + sirka angidridi): ‹m10›"), "Aromatik aldegiddan α,β-to'yinmagan kislota beradigan nomli reaksiyalarni eslang.", "Kislota angidridi va asosli katalizator.",
  ("Qaysi reaksiya aromatik aldegiddan dolchin kislota beradi?", ["Perkin reaksiyasi", "Kannitsarro reaksiyasi", "Vyurs reaksiyasi"]), "organik sintez")
P('6.6', m("B ni muqobil sintez qilish", 1, "Masalan, malon efiri sintezi: ‹m11›"), "Zanjirni ikki uglerodga uzaytiradigan klassik usulni tanlang.", "Benzil galogenid va faol metilen birikmasi.",
  ("Malon efiri sintezining oxirgi bosqichida nima ajraladi?", ["CO~2~", "H~2~", "N~2~"]), "organik sintez")
P('6.7', [m("a) gidroksilamin bilan", 1, "Indan-1-on oksimi (ikkita stereoizomer: sin va anti)."),
          m("b) C~6~H~5~MgBr, so'ng kislota", 1, "1-fenilindan-1-ol, so'ng suv ajralib 3-fenilinden."),
          m("c) benzaldegid, C~2~H~5~ONa", 1, "2-benzilidenindan-1-on (ikkita stereoizomer). Sxema: ‹m12›")],
  "Uchala reaksiya ham karbonil guruhi yoki uning qo'shni CH~2~ si bilan bog'liq.", "Nukleofil birikish, Grinyar reaksiyasi va aldol kondensatsiyasi.",
  ("c) reaksiyasida nukleofil qaysi?", ["C ning α-uglerodidan hosil bo'lgan enolat", "Benzaldegid", "Etanol"]), "organik sintez, mexanizm")
