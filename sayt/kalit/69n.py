MANBA = "Yechimlar — 2-IChO (Katovitse, 1969) rasmiy yechimlarining o'zbekcha tarjimasi."
BALL_RASMIY = False

P('1.1', [s("V(H~2~)", 1, 49, "dm^3^", foiz=1), s("V(O~2~)", 1, 24.5, "dm^3^", foiz=1)],
  "Elektrolizda tuz o'zgarmaydi, faqat suv kamayadi.",
  "Yakuniy eritma massasini 15 % dan toping (suv zichligi 1 g/cm^3^), parchalangan suvdan gazlar miqdorini hisoblang.",
  ("K~2~SO~4~ eritmasini elektroliz qilganda nima parchalanadi?", ["Suv", "Kaliy sulfat", "Ikkalasi teng miqdorda"]), "elektrokimyo, gazlar")

P('2.1', [m("A ning formulasi", 1, "KNO~3~"), m("B ning formulasi", 1, "KNO~2~"), m("Reaksiya tenglamasi", 1, "2 KNO~3~ → 2 KNO~2~ + O~2~")],
  "Massa ulushlarini atom massalariga bo'ling.",
  "Hosil bo'lgan nisbatlarni eng kichigiga bo'lib, butun sonlarga keltiring; yo'qolgan element gaz holida chiqadi.",
  ("Element ulushidan atomlar nisbati qanday topiladi?", ["Massa ulushini atom massasiga bo'lib", "Massa ulushini atom massasiga ko'paytirib", "Massa ulushlarini to'g'ridan-to'g'ri solishtirib"]), "stexiometriya, elementlar kimyosi")

P('3.1', [s("Formuladagi uglerod atomlari soni (x)", 1, 2, ""), s("Formuladagi vodorod atomlari soni (y)", 1, 2, "")],
  "KOH eritmasi qaysi gazni yutadi?",
  "CO~2~ hajmi uglerodni beradi; sarflangan kislorodning qolgan qismi suv hosil qilishga ketgan.",
  ("Ikkinchi kamayish (65 → 45 cm^3^) nimaga teng?", ["CO~2~ hajmiga", "Ortib qolgan O~2~ hajmiga", "Suv bug'i hajmiga"]), "gazlar, stexiometriya")

P('4.1', [m("Karbid va suvdan boshlang'ich reaksiya", 1, "CaC~2~ + 2 H~2~O → Ca(OH)~2~ + C~2~H~2~"),
          m("a) Etanol", 1, "C~2~H~2~ + H~2~O (HgSO~4~, H~2~SO~4~) → CH~3~CHO; CH~3~CHO qaytarilib C~2~H~5~OH beradi"),
          m("b) Sirka kislota", 1, "C~2~H~2~ + H~2~O (HgSO~4~, H~2~SO~4~) → CH~3~CHO; CH~3~CHO oksidlanib CH~3~COOH beradi"),
          m("c) Etilen va polietilen", 1, "C~2~H~2~ + H~2~ (katalizator) → CH~2~=CH~2~; n CH~2~=CH~2~ → (–CH~2~–CH~2~–)~n~. (Manbada birinchi tenglamada H~2~O yozilgan — bu xato, to'g'risi H~2~.)"),
          m("d) Vinilxlorid", 1, "CH≡CH + HCl → CH~2~=CHCl"),
          m("e) Benzol", 1, "3 C~2~H~2~ → C~6~H~6~ (400–500 °C)")],
  "Hamma sintez bitta gazdan boshlanadi: karbidga suv ta'sir ettiring.",
  "Atsetilenga suv, vodorod, vodorod xlorid birikishi va uning trimerlanishini o'ylang.",
  ("Atsetilenga Hg^2+^ ishtirokida suv birikkanda qanday mahsulot qoladi?", ["Atsetaldegid", "Etilenglikol", "Dimetil efir"]), "organik sintez, mexanizm")
