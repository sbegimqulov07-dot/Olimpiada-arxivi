MANBA = "Yechimlar — 5-IChO (Sofiya, 1973) rasmiy yechimlarining o'zbekcha tarjimasi."
BALL_RASMIY = False

P('1.1', [m("Stexiometrik (molekulyar) formula", 1, "C~6~H~3~N~3~O~7~"),
          m("Tuzilish formulasi", 1, "2,4,6-trinitrofenol: {{smi:Oc1c([N+](=O)[O-])cc([N+](=O)[O-])cc1[N+](=O)[O-]|2,4,6-trinitrofenol}}")],
  "Qaytarilishda har bir nitroguruh qancha elektron qabul qiladi? Faradey qonunida unumni ham hisobga oling.",
  "Ekvivalent massani zaryaddan toping va kislorodning massa ulushi bilan birga ikki tenglama tuzing.",
  ("Bitta –NO~2~ guruhini –NH~2~ gacha qaytarish uchun nechta elektron kerak?", ["6 ta", "4 ta", "2 ta"]), "elektrokimyo, stexiometriya")

P('2.1', m("Uglevodorodning formulasi", 1, "C~3~H~6~"),
  "Bosim ortishi gaz moddalarining umumiy miqdori ortganini bildiradi; 406.5 K da suv ham gaz holatida.",
  "Yonishdan oldingi va keyingi umumiy modda miqdorini pV = nRT dan toping, so'ng suv miqdori orqali x va y ga ikkita tenglama tuzing.",
  ("Reaksiyadan keyin idishda qaysi gazlar bor?", ["CO~2~, suv bug'i va ortib qolgan O~2~", "Faqat CO~2~ va suv bug'i", "CO~2~ va ortib qolgan O~2~"]), "gazlar, stexiometriya")

P('3.1', [s("CH~3~COOH ning ionlanish darajasi α~1~", 1, 0.125, "", foiz=1.5), s("HClO ning ionlanish darajasi α~2~", 1, 2.94e-4, "", foiz=2)],
  "Ikkala kislota bitta umumiy [H~3~O^+^] orqali bog'langan.",
  "Suyultirilgandan keyingi konsentratsiyani toping; kuchliroq kislota [H~3~O^+^] ni belgilaydi.",
  ("Aralashmada HClO ning ionlanishiga sirka kislota qanday ta'sir qiladi?", ["Uni kamaytiradi", "Uni oshiradi", "Ta'sir qilmaydi"]), "kislota-asos muvozanati")
P('3.2', s("HClO ning ionlanish darajasi (sirka kislotasiz)", 1, 6.08e-3, "", foiz=1),
  "Endi eritmada faqat bitta kuchsiz kislota bor; konsentratsiya o'sha-o'sha.",
  "Ostvaldning suyultirish qonunini yozing; α juda kichik bo'lgani uchun soddalashtirish mumkin.",
  ("Juda kichik α uchun qaysi ifoda to'g'ri?", ["K = α^2^c", "K = αc", "K = α^2^/c"]), "kislota-asos muvozanati")
P('3.3', s("Aralashmaning pH qiymati", 1, 3.9, "", foiz=1),
  "Vodorod ionlari ikkala kislotadan keladi.",
  "[H~3~O^+^] ni har bir kislotaning ionlanish darajasi va konsentratsiyasi orqali yozing.",
  ("[H~3~O^+^] qanday ifodalanadi?", ["(α~1~ + α~2~)·c", "α~1~·α~2~·c", "(α~1~ − α~2~)·c"]), "kislota-asos muvozanati")

P('4.1', [m("Cho'ktirishga olingan ikki modda", 1, "Ca(NO~3~)~2~ va (NH~4~)~2~CO~3~"),
          m("Cho'ktirish reaksiyasi", 1, "Ca(NO~3~)~2~ + (NH~4~)~2~CO~3~ → CaCO~3~↓ + 2 NH~4~NO~3~"),
          m("Cho'kmaning 1100 °C da parchalanishi", 1, "CaCO~3~ → CaO + CO~2~"),
          m("Quruq qoldiqning 215 °C da parchalanishi", 1, "NH~4~NO~3~ → N~2~O + 2 H~2~O")],
  "Quruq qoldiqdan boshlang: suv massasi va gazlarning umumiy hajmi ikkinchi gazning miqdorini beradi.",
  "Gazsimon oksidning molyar massasini toping, so'ng cho'kma va MO massalaridan M ni aniqlang.",
  ("Termik parchalanib N~2~O va suv beradigan tuz qaysi?", ["NH~4~NO~3~", "NH~4~NO~2~", "(NH~4~)~2~CO~3~"]), "elementlar kimyosi, stexiometriya")

P('5.1', [m("Benzoy kislotaning etil efiri", 1, "‹y2›"),
          m("o- va p-aminobenzoy kislotalar", 1, "‹y3›"),
          m("m-Aminobenzoy kislota", 1, "‹y4›")],
  "Toluoldan boshlang. Metil va karboksil guruhlari yangi o'rinbosarni turli holatlarga yo'naltiradi.",
  "orto- va para-izomerlar uchun avval nitrolang, keyin oksidlang; meta-izomer uchun tartibni almashtiring.",
  ("–COOH guruhi elektrofil almashinishda qaysi holatga yo'naltiradi?", ["meta", "orto va para", "faqat para"]), "organik sintez, mexanizm")

P('6.1', m("Boshlang'ich aralashmadagi uglevodorodlar", 1, "Etin (atsetilen) CH≡CH va propin CH~3~–C≡CH"),
  "Vodorodga nisbatan zichlikdan o'rtacha molyar massani toping.",
  "Qo'shni gomologlardan biri o'rtacha qiymatdan yengil, ikkinchisi og'ir; gidratlanib, mahsuloti Ag~2~O bilan reaksiyaga kirishadigan qatorni o'ylang.",
  ("O'rtacha molyar massa qancha?", ["28.8 g/mol", "14.4 g/mol", "57.6 g/mol"]), "organik sintez, gazlar")
P('6.2', m("Barcha reaksiyalar tenglamalari (gidratlanish, Ag~2~O bilan, ammiakli eritma, HNO~3~, NaBr, gidrogenlash)", 1,
           "CH≡CH + H~2~O → CH~3~CHO; CH~3~C≡CH + H~2~O → CH~3~COCH~3~; 2 AgNO~3~ + 2 NH~3~ + H~2~O → Ag~2~O + 2 NH~4~NO~3~; CH~3~CHO + Ag~2~O → CH~3~COOH + 2 Ag; Ag~2~O + 4 NH~3~ + H~2~O → 2 [Ag(NH~3~)~2~]OH; CH~3~COOH + NH~3~ → CH~3~COONH~4~; [Ag(NH~3~)~2~]OH + 3 HNO~3~ → AgNO~3~ + 2 NH~4~NO~3~ + H~2~O; CH~3~COONH~4~ + HNO~3~ → NH~4~NO~3~ + CH~3~COOH; NH~3~ + HNO~3~ → NH~4~NO~3~; AgNO~3~ + NaBr → AgBr↓ + NaNO~3~; CH≡CH + 2 H~2~ → C~2~H~6~; CH~3~C≡CH + 2 H~2~ → C~3~H~8~"),
  "Masala matnidagi har bir amalni ketma-ket tenglamaga aylantiring.",
  "Gidratlanish mahsulotlaridan qaysi biri kumush(I) oksid bilan oksidlanadi? Ortib qolgan Ag~2~O ning keyingi taqdirini kuzating.",
  ("Gidratlanish mahsulotlaridan qaysi biri Ag~2~O bilan oksidlanadi?", ["Atsetaldegid", "Aseton", "Ikkalasi ham"]), "organik sintez, analitik kimyo")
P('6.3', [m("C~2~H~2~ ning hajmiy ulushi, %", 1, "Manbadagi javob: 73.3 %. Manbadagi xato: masala shartidan to'g'ri hisob 80.0 % beradi (o'zingizni shu bilan baholang)."),
          m("C~3~H~4~ ning hajmiy ulushi, %", 1, "Manbadagi javob: 26.7 %. Manbadagi xato: to'g'ri hisob 20.0 % beradi.")],
  "Vodorodga nisbatan zichlik qaysi aralashmaga tegishli ekaniga e'tibor bering.",
  "Boshlang'ich aralashmaning umumiy miqdori va o'rtacha molyar massasidan foydalaning.",
  ("14.4 soni qaysi aralashmaga tegishli?", ["Boshlang'ich aralashmaga", "Reaksiyaga kirishmagan qismga", "Gidrogenlashdan keyingi gazga"]), "stexiometriya, gazlar")
P('6.4', [m("C~2~H~2~ ning gidratlangan ulushi, %", 1, "Manbadagi javob: 63.64 %. Manbadagi xato tufayli; shartga mos hisob 58.3 % beradi."),
          m("C~3~H~4~ ning gidratlangan ulushi, %", 1, "Manbadagi javob: 75.0 %. Manbadagi xato tufayli; shartga mos hisob 100 % beradi.")],
  "Gidratlangan miqdorni kumushli sinovdan, umumiy miqdorni oldingi banddan oling.",
  "10 g eritmadagi natijani butun 350 g eritmaga ko'chiring; gidratlanmagan qismni gidrogenlash hajmidan toping.",
  ("10 g eritmada reaksiyaga kirishgan Ag~2~O miqdori nimaga teng?", ["Qo'shilgan Ag~2~O minus reaksiyaga kirishmagani", "Qo'shilgan AgNO~3~ ning hammasi", "AgBr miqdorining o'zi"]), "stexiometriya, analitik kimyo")
