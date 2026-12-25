MANBA = "Yechimlar — 19-IChO (Vesprem–Budapesht, 1987) rasmiy yechimlarining o'zbekcha tarjimasi."
BALL_RASMIY = False

# 1-masala
P('1.a', s("Cho'kindida qoladigan uglevod", 1, 15.85, "kg/kun"),
  "Ikkala jarayonda bir mol uglevod birligidan (CH~2~O) necha mol gaz chiqishini tenglamalar bilan tekshiring.", "Ideal gaz tenglamasidan gazning mol miqdorini toping; u oksidlangan va bijg'igan ulushlarga to'g'ri keladi.",
  ("Hosil bo'lgan gaz uglevodning qancha ulushiga mos keladi?", ["Oksidlangan va bijg'igan ulushlar yig'indisiga", "Faqat bijg'igan ulushga", "Cho'kindida qolgan ulushga"]), "stexiometriya, gazlar")
P('1.b', s("Yonishdan olinadigan energiya (musbat son)", 1, 5.178e4, "kJ/kun"),
  "Metan faqat anaerob parchalanishda hosil bo'ladi.", "Bijg'ish tenglamasida gazning yarmi metan. Metan mollarini topib, molyar yonish issiqligiga ko'paytiring.",
  ("Bijg'igan uglevodning bir moli necha mol metan beradi (CH~2~O birligiga)?", ["0.5 mol", "1 mol", "2 mol"]), "stexiometriya, termodinamika")
P('1.c', s("Bir kunda qayta ishlanadigan suv", 1, 140.9, "m^3^/kun"),
  "Avval bir kunda kiradigan uglevodning umumiy massasini toping.", "Gazga aylangan qism ma'lum ulushni tashkil etadi; umumiy massani konsentratsiyaga bo'ling.",
  ("Umumiy uglevod miqdori qanday topiladi?", ["Gazga aylangan mol miqdorini uning ulushiga bo'lish bilan", "Gazga aylangan mol miqdorini uning ulushiga ko'paytirish bilan", "Faqat cho'kindidagi miqdorni olish bilan"]), "stexiometriya, eritmalar")

# 2-masala
P('2.a', [s("HPO~4~^2−^ ulushi", 1, 97.97, "%", foiz=0.5), s("H~2~PO~4~^−^ ulushi", 1, 0.078, "%", foiz=3), s("PO~4~^3−^ ulushi", 1, 1.955, "%", foiz=2)],
  "Har bir zarracha konsentratsiyasini PO~4~^3−^ va H^+^ orqali yig'indi konstantalar yordamida ifodalang.", "pH dan [H^+^] ni toping; nisbatlar β~n~[H^+^]^n^ bilan aniqlanadi, so'ng yig'indiga bo'ling.",
  ("[H~n~PO~4~^n−3^] / [PO~4~^3−^] nimaga teng?", ["β~n~[H^+^]^n^", "β~n~ / [H^+^]^n^", "[H^+^]^n^ / β~n~"]), "kislota-asos muvozanati")
P('2.b', m("Tuzning formulasi", 1, "NaH~2~PO~4~ · 2 H~2~O (M = 156 g mol^−1^)"),
  "Umumiy formula Na~3−n~H~n~PO~4~ · m H~2~O; titrlangan alikvotdagi tuz va sulfat kislota miqdorini hisoblang.", "Proton balansini tuzing: sarflangan NaOH sulfat kislota protonlari va tuzdan ajralgan protonlarga teng (a-banddagi taqsimotdan foydalaning).",
  ("Oxirgi nuqtada bir mol Na~3−n~H~n~PO~4~ tuzdan o'rtacha qancha proton ajraladi?", ["n minus oxirgi nuqtadagi o'rtacha protonlanish darajasi", "Har doim n ta", "3 − n ta"]), "kislota-asos muvozanati, stexiometriya")

# 3-masala
P('3.a', [m("A nuqtagacha boradigan reaksiya", 1, "Ag^+^ + 2 CN^−^ → [Ag(CN)~2~]^−^"),
          m("B nuqtagacha boradigan reaksiya", 1, "[Ag(CN)~2~]^−^ + Ag^+^ → 2 AgCN↓"),
          m("C nuqtagacha boradigan reaksiya", 1, "Ag^+^ + Cl^−^ → AgCl↓")],
  "β~2~ juda katta: qo'shilayotgan kumush ioni avval qaysi ion bilan, qanday shaklda bog'lanadi?", "Uch bosqich bor: kompleks hosil bo'lishi, so'ng ikki cho'kma — eruvchanligi kami oldin.",
  ("Titrlash boshida Ag^+^ nima hosil qiladi?", ["Eruvchan sianidli kompleks", "AgCl cho'kmasi", "AgCN cho'kmasi"]), "analitik kimyo, koordinatsion kimyo")
P('3.b', s("B nuqtadagi titrant hajmi", 1, 4.94, "cm^3^"),
  "A va B gacha sarflangan Ag^+^ miqdorlarini reaksiya tenglamalari bo'yicha solishtiring.", "Kompleksni AgCN ga aylantirish uchun kompleks hosil qilishga ketgan miqdorcha Ag^+^ kerak.",
  ("A→B oralig'ida sarflanadigan Ag^+^ 0→A oralig'idagiga nisbatan qancha?", ["Teng", "Ikki baravar ko'p", "Ikki baravar kam"]), "analitik kimyo")
P('3.c', [s("c(KCN)", 1, 1.98e-2, "mol dm^−3^"), s("c(KCl)", 1, 2.02e-2, "mol dm^−3^")],
  "B nuqtagacha qo'shilgan Ag^+^ butun sianid bilan 1 : 1 nisbatda bog'langan.", "B dan C gacha sarflangan titrant faqat xloridga to'g'ri keladi.",
  ("Xlorid miqdori qaysi hajmdan topiladi?", ["C va B nuqtalar hajmlari farqidan", "C nuqtaning to'liq hajmidan", "C va A nuqtalar hajmlari farqidan"]), "analitik kimyo, stexiometriya")
P('3.d', [s("EYuK (A nuqta)", 1, 0.048, "V", foiz=4), s("EYuK (C nuqta)", 1, 0.227, "V", foiz=2)],
  "EYuK = E(Ag^+^/Ag) − E(kalomel); har nuqtada [Ag^+^] ni muvozanatdan toping.", "A da [Ag^+^] kompleksning dissotsilanishidan ([CN^−^] = 2[Ag^+^]), C da AgCl ning eruvchanligidan aniqlanadi. Suyultirishni hisobga oling.",
  ("A nuqtada erkin [CN^−^] va [Ag^+^] qanday bog'langan?", ["[CN^−^] = 2[Ag^+^]", "[CN^−^] = [Ag^+^]", "[Ag^+^] = 2[CN^−^]"]), "elektrokimyo, muvozanat")
P('3.e', [s("Eritmada n(Cl^−^)/n(CN^−^)", 1, 1.222e6, "", foiz=9), s("Cho'kmada n(AgCl)/n(AgCN)", 1, 1.02, "", foiz=1)],
  "C nuqtada ikkala cho'kma ham bor: eritma ikkalasiga nisbatan to'yingan.", "Eritmadagi nisbat ikki K~sp~ nisbatiga teng; cho'kmadagi nisbat dastlabki miqdorlardan topiladi.",
  ("Eritmadagi [Cl^−^]/[CN^−^] nimaga teng?", ["K~sp~(AgCl) / K~sp~(AgCN)", "K~sp~(AgCN) / K~sp~(AgCl)", "Dastlabki konsentratsiyalar nisbatiga"]), "muvozanat, analitik kimyo")

# 4-masala
P('4.1', [m("A", 1, "{{smi:Brc1ccccc1|brombenzol}}"), m("B", 1, "{{smi:Br[Mg]c1ccccc1|fenilmagniy bromid}}"),
          m("C", 1, "{{smi:OCCc1ccccc1|2-feniletanol}}"), m("D", 1, "{{smi:BrCCc1ccccc1|1-brom-2-feniletan}}"),
          m("E", 1, "{{smi:N#CCCc1ccccc1|3-fenilpropannitril}}"), m("F", 1, "{{smi:OC(=O)CCc1ccccc1|3-fenilpropan kislota}}"),
          m("G", 1, "{{smi:ClC(=O)CCc1ccccc1|3-fenilpropanoil xlorid}}"), m("H", 1, "{{smi:O=C1CCc2ccccc21|indan-1-on}}"),
          m("I", 1, "{{smi:OC1CCc2ccccc21|indan-1-ol}}")],
  "Oxirgi mahsulotdan orqaga qarab ham, boshidan oldinga qarab ham boring: Mg/efir bilan reaksiya qaysi sinf birikmasiga xos?", "Grinyar reaktivi + etilen oksidi zanjirni ikki uglerodga uzaytiradi; NaCN yana bitta uglerod qo'shadi; keyin molekula ichida halqa yopiladi.",
  ("Grinyar reaktivi etilen oksidi bilan (keyin suv) nima beradi?", ["Zanjiri ikki uglerodga uzaygan birlamchi spirt", "Zanjiri bir uglerodga uzaygan ikkilamchi spirt", "Uchlamchi spirt"]), "organik sintez, mexanizm")

# 5-masala
P('5.a', m("Birlamchi : ikkilamchi : uchlamchi mahsulotlar nisbati", 1, "9 : 2 : 1"),
  "Statistik nisbat faqat har turdagi C−H bog'lari soniga bog'liq.", "2-Metilbutan tuzilishini chizing va birlamchi, ikkilamchi, uchlamchi vodorodlarni sanang.",
  ("Reaksiya tezligi barcha C−H bog'lari uchun bir xil bo'lsa, mahsulot ulushi nimaga proporsional?", ["Shu turdagi vodorod atomlari soniga", "Hosil bo'ladigan radikal barqarorligiga", "Uglerod atomlari soniga"]), "mexanizm, stexiometriya")
R = ["1) sovuq konsentrlangan sulfat kislota", "2) CrO~3~ / H~2~SO~4~", "3) ZnCl~2~ / HCl", "4) I~2~ / NaOH"]
P('5.b', [t("Pentan-1-ol qaysi reagentlar bilan reaksiyaga kirishadi?", 1, R, R[0:2], kop=True),
          t("Pentan-2-ol qaysi reagentlar bilan reaksiyaga kirishadi?", 1, R, R, kop=True),
          t("2-Metilbutan-2-ol qaysi reagentlar bilan reaksiyaga kirishadi?", 1, R, [R[0], R[2]], kop=True)],
  "Spirtning birlamchi, ikkilamchi yoki uchlamchi ekanini aniqlang.", "Oksidlanish uchun α-vodorod, yodoform reaksiyasi uchun CH~3~CH(OH)– bo'lagi, Lukas reaktivi uchun yetarlicha barqaror karbokation kerak.",
  ("Yodoform reaksiyasini qaysi tuzilish bo'lagi beradi?", ["CH~3~CH(OH)−", "−CH~2~OH", "Uchlamchi C−OH"]), "organik sintez, mexanizm")
J = ["A/B", "A/C", "A/D", "B/C", "B/D", "C/D"]
P('5.c', [t("Enantiomer juftlar", 1, J, ["A/C", "B/D"], oz=True), t("Diastereomer juftlar", 1, J, ["A/B", "A/D", "B/C", "C/D"], oz=True)],
  "Enantiomerlarda barcha xiral markazlar teskari, diastereomerlarda faqat ayrimlari.", "Har bir Fisher proyeksiyasida to'rtta OH ning chap/o'ng joylashuvini yozib, juftlab solishtiring.",
  ("Ikki tuzilish qachon enantiomer bo'ladi?", ["Barcha xiral markazlarning konfiguratsiyasi qarama-qarshi bo'lsa", "Kamida bitta markaz qarama-qarshi bo'lsa", "Faqat oxirgi markaz qarama-qarshi bo'lsa"]), "stereokimyo, biokimyo")
P('5.d', m("Ikkala uglevodorodning tuzilishi", 1, "*sis*-2-Buten va *trans*-2-buten:\n\n‹y7›"),
  "Ozonolizda faqat bitta aldegid hosil bo'lishi molekulaning qo'sh bog' atrofida simmetrikligini bildiradi.", "Ikkala izomer C~4~H~8~; ular faqat fazoviy joylashuvi bilan farq qiladi.",
  ("Faqat etanal hosil bo'lishi nimani ko'rsatadi?", ["Qo'sh bog' C2 va C3 orasida", "Qo'sh bog' zanjir oxirida", "Molekula halqali"]), "organik sintez, spektroskopiya, stereokimyo")
L = ["serin", "fosfat kislota", "sfingozin", "xolin", "gliserin", "mio-inozit", "fosfatid kislota", "yog' kislotalar"]
P('5.e', t("Letsitinning to'liq gidroliz mahsulotlari", 1, L, ["fosfat kislota", "xolin", "gliserin", "yog' kislotalar"], kop=True),
  "Letsitin — glitserofosfolipid; uning «bosh» qismida qaysi aminospirt borligini eslang.", "To'liq gidrolizda barcha efir bog'lari uziladi, shuning uchun oraliq mahsulotlar qolmaydi.",
  ("«To'liq gidroliz» nimani anglatadi?", ["Barcha efir bog'lari uzilishini", "Faqat bitta yog' kislota ajralishini", "Faqat xolin ajralishini"]), "biokimyo")
P('5.f', m("Krebs siklida hosil bo'ladigan kislotalar", 1, "Manbadagi javob: malein kislota, oksaloatsetat kislota, ketoglutar kislota, fumar kislota.\n\n[Tarjimon izohi: Krebs siklida malein kislota emas, olma (malat) kislota hosil bo'ladi. Javobingizda malein kislota o'rniga olma kislota bo'lsa, uni to'g'ri deb baholang.]"),
  "Sikldagi oraliq moddalarni ketma-ket eslang.", "Suksinatdan keyin degidrogenlanish va suv birikishi bosqichlari keladi; qo'sh bog'ning geometriyasiga e'tibor bering.",
  ("Suksinatdegidrogenaza qaysi mahsulot beradi?", ["Qo'sh bog'li dikislotaning trans-izomerini", "Uning sis-izomerini", "Aromatik kislota"]), "biokimyo")
P('5.g', t("NADH dagi nikotinamid qismi", 1, "A|B|C", "C"),
  "NAD^+^ substratdan gidrid ionini qabul qiladi.", "Gidrid halqaning qaysi uglerodiga birikishini va azotdagi musbat zaryad nima bo'lishini o'ylang.",
  ("NAD^+^ qaytarilganda nima biriktiradi?", ["Gidrid ioni (H^−^)", "Ikkita proton", "Faqat bitta elektron"]), "biokimyo")
