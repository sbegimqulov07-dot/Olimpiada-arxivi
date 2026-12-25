MANBA = "Yechimlar — 9-IChO (Bratislava, 1977) rasmiy yechimlarining o'zbekcha tarjimasi."
BALL_RASMIY = False

h = "abcdefghi"
P('1.1', [t("M~2~S~2~O~3~ uchun tasdiqlar", 1, list(h), list("bfg")), t("M~2~S~2~O~7~ uchun tasdiqlar", 1, list(h), list("cdh")), t("M~2~S~2~O~8~ uchun tasdiqlar", 1, list(h), list("aei"))],
  "Uch xil x qiymatli oltingugurt anionlarini eslang: tiosulfat, disulfat, peroksodisulfat.", "Har bir tasdiqni uchala anionning tuzilishi va olinish usuliga solishtiring.",
  ("Peroksid (O−O) bog'i qanday anionda bo'lishi mumkin?", ["Peroksodisulfatda", "Tiosulfatda", "Disulfatda"]), "elementlar kimyosi")
P('1.2', m("Uch anionning tuzilish formulalari, σ va π bog'lar", 1, "S~2~O~3~^2−^ va S~2~O~7~^2−^: ‹m1›. S~2~O~8~^2−^ (manbada chizilmagan, tarjimon qo'shimchasi): {{smi:[O-]S(=O)(=O)OOS(=O)(=O)[O-]|peroksodisulfat}}"),
  "Har bir S atomi tetraedrik; bog'lar orasida ko'prik atomlar borligini aniqlang.", "Ko'prik: S−O−S yoki S−O−O−S; tiosulfatda bitta kislorod o'rnida oltingugurt.",
  ("Tiosulfat ioni qaysi ionga o'xshash tuzilgan?", ["Sulfat", "Sulfit", "Karbonat"]), "tuzilish va bog'lanish, elementlar kimyosi")
P('1.3', m("d, e, f, g, h, i jarayonlari tenglamalari", 1, "d) 2 HSO~4~^−^ → H~2~O + S~2~O~7~^2−^; e) 2 HSO~4~^−^ − 2e^−^ → 2 H^+^ + S~2~O~8~^2−^; f) SO~3~^2−^ + S → S~2~O~3~^2−^; g) AgBr + 2 S~2~O~3~^2−^ → [Ag(S~2~O~3~)~2~]^3−^ + Br^−^; h) S~2~O~7~^2−^ + 2 OH^−^ → 2 SO~4~^2−^ + H~2~O; i) 2 Mn^2+^ + 5 S~2~O~8~^2−^ + 8 H~2~O → 2 MnO~4~^−^ + 10 SO~4~^2−^ + 16 H^+^"),
  "Har bir harfdagi jarayonni ionli ko'rinishda yozing.", "i) da Mn(II) → Mn(VII) va peroksid bog'i qaytarilishi bo'yicha elektron balansini tuzing.",
  ("e) jarayon qayerda boradi?", ["Anodda (oksidlanish)", "Katodda (qaytarilish)", "Eritmada gidroliz"]), "elementlar kimyosi, elektrokimyo")

P('2.1', [t("To'g'ri tasdiq", 1, ["a", "b", "c", "d"], "c"), m("Tushuntirish", 1, "Elektron balansi: Mn^VII^ + 5e → Mn^II^; (O~2~)^−II^ − 2e → O~2~^0^; 2 Mn^VII^ : 5 H~2~O~2~ — faqat bitta tenglama to'g'ri.")],
  "To'rttala tenglama atomlar bo'yicha tenglashgan; zaryad ham. Yetarli shart shumi?", "Oksidlanish-qaytarilish elektron balansini tekshiring.",
  ("Atom balansi yetarli bo'lmagan holda nimani tekshirish kerak?", ["Elektron balansini", "Moddalarning rangini", "Haroratni"]), "stexiometriya, elektrokimyo")
P('2.2', [t("Oksidlovchi", 1, "MnO~4~^−^|H~2~O~2~|H^+^", "MnO~4~^−^", oz=True), t("Qaytaruvchi", 1, "MnO~4~^−^|H~2~O~2~|H^+^", "H~2~O~2~", oz=True)],
  "Oksidlanish darajalari o'zgarishini kuzating.", "Elektron oluvchi — oksidlovchi, beruvchi — qaytaruvchi.",
  ("Qaytaruvchi nima qiladi?", ["Elektron beradi", "Elektron oladi", "Proton oladi"]), "elektrokimyo")
P('2.3', s("Kaliy permanganat massasi", 1, 0.316, "g", foiz=1),
  "Kislorod hajmini molga o'tkazing.", "To'g'ri tenglamadagi MnO~4~^−^ : O~2~ nisbatidan foydalaning.",
  ("MnO~4~^−^ : O~2~ nisbati qanday?", ["2 : 5", "2 : 3", "5 : 2"]), "stexiometriya, gazlar")

P('3.1', [m("A", 1, "Siklobutan-1,1-dikarbon kislota"), m("B", 1, "sis-Siklobutan-1,3-dikarbon kislota"), m("C", 1, "sis-Siklobutan-1,2-dikarbon kislota ‹m3›"),
          m("D", 1, "trans-Siklobutan-1,2-dikarbon kislota (rasemat)"), m("E", 1, "trans-Siklobutan-1,3-dikarbon kislota ‹m4›")],
  "Barcha 1,1-, 1,2- va 1,3- izomerlarni va ularning sis/trans shakllarini yozing.", "Dekarboksillanish malon kislota turidagi birikmaga xos; angidrid hosil bo'lishi guruhlar fazoviy yaqinligiga bog'liq; e) sintez qaysi halqani beradi?",
  ("Qizdirilganda CO~2~ ajratadigan dikarbon kislota qanday?", ["Ikkala COOH bitta uglerodda", "COOH lar qo'shni uglerodlarda trans", "COOH lar qarama-qarshi uglerodlarda"]), "stereokimyo, organik sintez")
P('3.2', m("a), b), c) jarayonlar tenglamalari", 1, "a) C → siklik angidrid + H~2~O ‹m5›\n\nb) B → ko'prikli angidrid + H~2~O ‹m6›\n\nc) A → siklobutankarbon kislota + CO~2~ ‹m7›"),
  "Har bir jarayonda qanday kichik molekula ajraladi?", "Angidridda ikki COOH bir-biriga yaqin turishi kerak; 1,1-dikislota esa dekarboksillanadi.",
  ("Angidrid hosil bo'lganda nima ajraladi?", ["H~2~O", "CO~2~", "H~2~"]), "organik sintez, stereokimyo")

P('4.1', m("Optik faol efirning tuzilishi", 1, "‹m9› (sec-butil atsetat)"),
  "Gidrolizdan olingan 100 °C da qaynaydigan suyuqlik nima ekanini mol hisobi bilan aniqlang.", "Efir 0.1 mol; 7.4 g mahsulot 0.1 mol — bu spirt molyar massasini beradi. Suvli qatlam optik nofaol.",
  ("Optik faollik qayerda bo'lishi kerak?", ["Spirt qoldig'ida", "Kislota qoldig'ida", "Natriy ionida"]), "stereokimyo, stexiometriya")
P('4.2', m("Boshqa efirning tuzilishi", 1, "‹m10› (metil 2-metilbutanoat)"),
  "Endi optik faollik suvli eritmada qoladi.", "Suvli eritmada tuz qoladi, demak xiral markaz kislota qoldig'ida; C~6~H~12~O~2~ dan uni toping.",
  ("Ishqoriy gidrolizda suvli eritmada nima qoladi?", ["Karboksilat tuzi", "Faqat spirt", "Efir"]), "stereokimyo")
P('4.3', m("Ikkala efirning gidroliz tenglamalari", 1, "‹m11›"),
  "Sovunlanish reaksiyasi: efir + NaOH → tuz + spirt.", "Har ikkala efir uchun asil bog' uziladi.",
  ("Gidrolizda xiral spirtning konfiguratsiyasi nima uchun saqlanadi?", ["Asil−O bog'i uziladi", "C−C bog'i uziladi", "Spirt rasemlanadi"]), "organik sintez, mexanizm")

P('5.1', m("[Cu^+^] ifodasi", 1, r"$[\mathrm{Cu^+}]=\sqrt{K_s(\mathrm{CuA})\left(1+\dfrac{[\mathrm{H^+}]}{K_a(\mathrm{HA})}\right)+K_s(\mathrm{CuB})\left(1+\dfrac{[\mathrm{H^+}]}{K_a(\mathrm{HB})}\right)}$"),
  "Massa balansi: A va B ning barcha shakllari yig'indisi Cu^+^ miqdoriga teng.", "Har bir konsentratsiyani K~s~, K~a~ va [H^+^] orqali [Cu^+^] ga bog'lang.",
  ("Ikki qattiq tuz erisa, qaysi tenglik o'rinli?", ["[A^−^] + [HA] + [B^−^] + [HB] = [Cu^+^]", "[A^−^] = [B^−^] = [Cu^+^]", "[HA] + [HB] = [H^+^]"]), "muvozanat, kislota-asos muvozanati")

P('6.1', m("Azot hajmi", 1, "Manbadagi javob: 0.617 dm^3^ (unda hisob xatosi bor). To'g'ri hisob: n(glitsin) = 0.00500 − 0.00240 = 0.00260 mol, V(N~2~) = nRT/p = 0.0617 dm^3^ = 61.7 cm^3^."),
  "Qo'shilgan perxlorat kislotaning qancha qismi natriy atsetat bilan titrlangan?", "Glitsin molini toping; Van Slyke reaksiyasida 1 mol aminokislota 1 mol N~2~ beradi. Ideal gaz tenglamasida birliklarni tekshiring.",
  ("n(glitsin) qanday topiladi?", ["Qo'shilgan HClO~4~ − titrlangan NaAc", "Qo'shilgan HClO~4~ + NaAc", "NaAc miqdori"]), "analitik kimyo, gazlar")

P('7.1', s("Elementning EYuK", 1, 1.24, "V", foiz=1),
  "Konvertdagi bog'lanish: −ΔG = nFE.", "ΔG = ΔH − TΔS ni 298 K da toping va teskari reaksiya uchun ishorasini o'zgartiring; n ni kislorod qaytarilishidan sanang.",
  ("6 mol O~2~ qaytarilganda necha mol elektron o'tadi?", ["24", "12", "6"]), "elektrokimyo, termodinamika")
P('7.2', s("Fotonlar miqdori", 1, 12, "mol", foiz=1),
  "Fotonlar energiyasi reaksiyaning erkin energiyasiga teng bo'lishi kerak.", "Bir mol foton energiyasi N~A~hc/λ.",
  ("500 nm li bir mol foton energiyasi taxminan qancha?", ["240 kJ", "24 kJ", "2400 kJ"]), "fotokimyo, termodinamika")
P('7.3', s("Elektr quvvati", 1, 1.24, "kW", foiz=1),
  "Havza yuzasini cm^2^ ga o'tkazib, umumiy tokni toping.", "Quvvat = kuchlanish × tok; kuchlanish 7.1 dan.",
  ("10 m tomonli kvadrat yuzasi necha cm^2^?", ["10^6^", "10^4^", "10^3^"]), "elektrokimyo")

P('8.1', s("Oksigemoglobin hosil bo'lish tezligi", 1, 2.688e-5, "mol dm^−3^ s^−1^", foiz=1),
  "Reaksiya Hb va O~2~ bo'yicha birinchi tartibli.", "v = k[Hb][O~2~] ga qiymatlarni qo'ying.",
  ("k ning birligi dm^3^ mol^−1^ s^−1^ bo'lsa, reaksiyaning umumiy tartibi?", ["2", "1", "0"]), "kinetika")
P('8.2.a', s("Zarur O~2~ konsentratsiyasi", 1, 6.5e-6, "mol dm^−3^", foiz=1.5),
  "Tezlik ifodasini [O~2~] ga nisbatan yeching.", "[Hb] o'zgarmas deb oling.",
  ("[O~2~] qanday ifodalanadi?", ["v / (k[Hb])", "k[Hb] / v", "v·k[Hb]"]), "kinetika")
P('8.2.b', m("Amaliy yechim", 1, "Konsentratsiyani taxminan 4 marta oshirish kerak; havo bosimini 4 marta oshirish zararli, shuning uchun bemorga kislorodga boyitilgan havo beriladi."),
  "Konsentratsiya kislorodning parsial bosimiga proporsional.", "Umumiy bosimni oshirishdan tashqari parsial bosimni oshirishning yana qanday yo'li bor?",
  ("Kislorodning parsial bosimini zararsiz oshirish usuli?", ["Aralashmada O~2~ ulushini oshirish", "Umumiy bosimni 4 marta oshirish", "Azot qo'shish"]), "kinetika, gazlar")

P('2a.1', t("Tanlanadigan javob", 1, "1|2", "1"),
  "Galogenlarning oksidlovchilik tartibi oksoanionlarda teskari bo'lishi mumkin.", "Galogen boshqa galogenning galogenatidan uni siqib chiqarsa, qaysi biri yengilroq oksidlanishini o'ylang.",
  ("X~2~ + 2 KYO~3~ → 2 KXO~3~ + Y~2~ reaksiyada X nima bo'ladi?", ["Oksidlanadi", "Qaytariladi", "O'zgarmaydi"]), "elementlar kimyosi")
P('2a.2', t("Y galogeni", 1, "3|4|5", "4"),
  "AgY ning rangi va ammiakda eruvchanligiga qarang.", "Kumush galogenidlarning ranglari va NH~3~ da eruvchanligi turlicha; oq va oson eriydigan bittasi.",
  ("Qaysi kumush galogenid suvda eruvchan?", ["AgF", "AgI", "AgBr"]), "elementlar kimyosi")
P('2a.3', t("Yakuniy javob", 1, "6|7", "7"),
  "Atom raqami shartidan foydalaning.", "X ning atom raqami Y dan katta; qaysi galogen xloratdan xlorni siqib chiqaradi va ishqorda yuqori oksoanionga oson oksidlanadi?",
  ("Qaysi periodat/perbromat ishqorda xlor bilan oson olinadi?", ["Periodat", "Perbromat", "Ikkalasi ham bir xil oson"]), "elementlar kimyosi")

P('4a.1', [m("A va B", 1, "Metil-α- va metil-β-D-galaktopiranozidlar (anomerlar)"), m("C", 1, "D-galaktoza"), m("D", 1, "Galaktitol (mezo, optik nofaol) ‹m8›")],
  "C ning element tarkibidan eng oddiy formulani toping; gidroliz metil guruhini ajratadi.", "D optik nofaol bo'lishi uchun aldogeksozadan olingan poliol mezo-shakl bo'lishi kerak.",
  ("Fehling reaktivini qaytarmaydigan poliol nima?", ["Aldegid guruhi yo'q geksit", "Aldogeksoza", "Ketogeksoza"]), "biokimyo, stereokimyo")
P('4a.2', m("Masala nima uchun bir ma'noli emas", 1, "D-alloza qatorida ham shunga o'xshash yechim bor (undan ham mezo poliol — allitol olinadi)."),
  "Qaysi boshqa aldogeksozalar qaytarilganda optik nofaol poliol beradi?", "D-qatorida mezo-alditol beradigan ikkinchi aldogeksozani qidiring.",
  ("Mezo-shakl nima?", ["Xiral markazlari bor, lekin ichki simmetriyali nofaol birikma", "Rasemat", "Xiral markazi yo'q birikma"]), "stereokimyo")

P('8a.1', s("X elementining ehtimoliy molyar massasi", 1, 35.45, "g mol^−1^", foiz=1),
  "Bir xil sharoitda bir xil hajmdagi gazlarda mollar soni teng.", "Har bir birikmaning molyar massasini toping, X ulushini ko'paytiring va eng katta umumiy bo'luvchini qidiring.",
  ("n(gaz) qayerdan topiladi?", ["N~2~ massasidan", "X ulushidan", "Haroratdan"]), "gazlar, stexiometriya")
