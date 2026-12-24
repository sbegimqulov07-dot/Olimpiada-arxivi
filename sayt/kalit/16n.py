MANBA = "Yechimlar — 48-IChO (Tbilisi, 2016) rasmiy yechimlarining o'zbekcha tarjimasi (A. Sirota, IUVENTA to'plami)."

P('1.1', [t("Elektrod", 1, "Katod|Anod", "Anod"),
          m("Yarim reaksiya", 2, r"$\mathrm{NH_4^+ + 3\,F^- \rightarrow NF_3 + 4\,H^+ + 6\,e^-}$ yoki $\mathrm{NH_4F + 2\,HF \rightarrow NF_3 + 6\,H^+ + 6\,e^-}$")],
  "Azotning oksidlanish darajasi NH~4~^+^ dan NF~3~ ga o'tishda qanday o'zgaradi?", "Ftor manbai suyuqlanmadagi ftorid/HF; zaryad va atomlar balansini elektronlar bilan tenglang.",
  ("Birinchi qadam qaysi?", ["Azotning oksidlanish darajasi o'zgarishini topish", "Vodorodni qaytarish reaksiyasini yozish", "Ftorid ionini F~2~ gacha qaytarish"]), "elektrokimyo, elementlar kimyosi")
P('1.2', t("Modda", 1, ["NF~3~", "NHF~2~", "NH~2~F"], "NF~3~"),
  "Molekulalar orasidagi qaysi ta'sir kondensatsiyalanish haroratini belgilaydi?", "Qaysi molekulalarda vodorod bog' donori bo'lgan N–H bog'lari borligini solishtiring.",
  ("Nimani solishtirish kerak?", ["Vodorod bog' hosil qilish imkoniyatini", "Faqat molyar massalarni", "N–F bog' energiyalarini"]), "tuzilish va bog'lanish")
P('1.3', [s("NH~2~F da N–F", 0.7, 142, "pm"), s("NHF~2~ da N–F", 0.6, 140, "pm"), s("NF~3~ da N–F", 0.7, 136, "pm")],
  "Ftor elektron tortadi: azotdagi qisman zaryad ftorlar soniga bog'liq.", "N va F qisman zaryadlari bir xil ishorali bo'lib qolsa yoki qarama-qarshiligi ortsa, elektrostatik tortishish qanday o'zgarishini solishtiring.",
  ("F atomlari ko'paysa, azotdagi qisman zaryad qanday o'zgaradi?", ["Musbatroq bo'ladi", "Manfiyroq bo'ladi", "O'zgarmaydi"]), "tuzilish va bog'lanish")
P('1.4', m("Tenglama", 2, r"$\mathrm{2\,NHF_2 + 2\,KF \rightarrow N_2F_2 + 2\,KHF_2}$ yoki $\mathrm{2\,NHF_2 \rightarrow N_2F_2 + 2\,HF}$"),
  "Ikki geometrik izomerga ega binar birikmada qanday bog' bo'lishi kerak?", "NHF~2~ dan HF ajraladi; KF uni bog'laydi.",
  ("Geometrik izomeriya nimadan darak beradi?", ["N=N qo'sh bog'idan", "N–N oddiy bog'idan", "Ionli tuzilishdan"]), "elementlar kimyosi, stereokimyo")
P('1.5', m("Reagent va tenglama", 2, r"$\mathrm{NF_3 + F_2 + SbF_5 \rightarrow NF_4^+ + SbF_6^-}$; har qanday kuchli ftorid akseptori (AsF~5~, BF~3~) mos keladi."),
  "NF~4~^+^ kationi barqaror bo'lishi uchun yirik qarshi anion kerak.", "F^−^ ni o'ziga biriktirib oladigan kuchli Lyuis kislotasini tanlang.",
  ("Reagent qanday xossaga ega bo'lishi kerak?", ["Kuchli ftorid akseptori", "Kuchli qaytaruvchi", "Kuchli Brensted asosi"]), "elementlar kimyosi")
P('1.6', [m("Gidroliz tenglamasi", 2, r"$\mathrm{2\,NF_4^+ + 2\,H_2O \rightarrow 2\,NF_3 + O_2 + 2\,HF + 2\,H^+}$"),
          m("Yon reaksiya", 2, r"Masalan, $\mathrm{NF_4^+ + 2\,H_2O \rightarrow NF_3 + H_2O_2 + HF + H^+}$; HOF, O~3~, OF~2~ hosil bo'lishi ham qabul qilinadi.")],
  "NF~3~ miqdoriy chiqadi, demak azot saqlovchi yagona mahsulot shu.", "Kislorod O~2~ dan boshqa kislorodli zarracha ko'rinishida ketib qolishi mumkin.",
  ("Yon reaksiya nimani o'zgartiradi?", ["Kislorodning bir qismi boshqa mahsulotga o'tadi", "NF~3~ miqdori kamayadi", "Qo'shimcha NF~3~ hosil bo'ladi"]), "elementlar kimyosi, stexiometriya")
P('1.7', m("Tuz formulasi", 3, "**(NF~4~)~2~XeF~8~**"),
  "Parchalanishda ajralgan F~2~ va NF~3~ nisbatidan anionda ham ftor borligini ko'ring.", "Formulani (NF~4~)~x~AF~y~ deb oling, x:y nisbatini topib, ftorning massa ulushi tenglamasidan M(A)/x ni hisoblang.",
  ("Birinchi qadam qaysi?", ["F~2~:NF~3~ nisbatidan x:y ni topish", "A ni rux deb qabul qilish", "Tuzning molyar massasini 100 deb olish"]), "stexiometriya, elementlar kimyosi")

P('2.1.1', [t("Mis atomlari", 1, "A|B", "B"),
            t("A atomlari hosil qiladigan struktura", 1, "oddiy kub|yoqlari markazlashgan kub|hajmi markazlashgan kub|olmos", "hajmi markazlashgan kub"),
            t("B atomlari hosil qiladigan struktura", 1, "oddiy kub|yoqlari markazlashgan kub|hajmi markazlashgan kub|olmos", "yoqlari markazlashgan kub"),
            s("A ning koordinatsion soni", 1, 4), s("B ning koordinatsion soni", 1, 2)],
  "Yacheykadagi A va B atomlari sonini sanang.", "Cu~2~O formulasidagi nisbat bilan solishtiring va har bir atomning qo'shnilarini sanang.",
  ("Birinchi qadam qaysi?", ["Yacheykadagi atomlar sonini hisoblash", "Zichlikni hisoblash", "Ion radiuslarini qidirish"]), "kristallar va qattiq jism")
P('2.1.2', [s("O–O", 1, 369.8, "pm", 1), s("Cu–O", 1, 184.9, "pm", 1), s("Cu–Cu", 1, 301.9, "pm", 1)],
  "Har bir masofa yacheykaning qaysi diagonali bo'ylab yotishini aniqlang.", "Fazoviy diagonal $a\\sqrt{3}$, yoq diagonali $a\\sqrt{2}$.",
  ("Cu atomi O atomlariga nisbatan qayerda joylashgan?", ["Fazoviy diagonalda", "Qirraning o'rtasida", "Yoqning markazida"]), "kristallar va qattiq jism")
P('2.1.3', s("Zichlik", 2, 6.106, "g cm^−3^", 1),
  "Yacheykaga nechta formula birligi to'g'ri keladi?", "$\\rho = \\dfrac{ZM}{N_A a^3}$.",
  ("Yacheyka tarkibi qanday?", ["4 Cu va 2 O", "2 Cu va 1 O", "8 Cu va 4 O"]), "kristallar va qattiq jism, stexiometriya")
P('2.2', [s("Bo'sh mis o'rinlari", 1, 0.2, "%", 3), s("x", 1, 0.004, "", 3)],
  "Kristall elektroneytral bo'lishi kerak: Cu^2+^ paydo bo'lsa nima yetishmaydi?", "1000 ta mis ionini oling va anion zaryadini hisoblab, normal mis o'rinlari sonini toping.",
  ("Bitta Cu^2+^ paydo bo'lishi nechta bo'sh o'rin beradi?", ["Bitta", "Ikkita", "Yarimta"]), "stexiometriya, kristallar va qattiq jism")
P('2.3', [m("1-reaksiya", 1, r"$\mathrm{2\,Cu_2O + O_2 \rightarrow 4\,CuO}$"),
          m("2-reaksiya", 1, r"$\mathrm{Cu_2O + 2\,H^+ \rightarrow Cu + Cu^{2+} + H_2O}$"),
          m("3-reaksiya", 1, r"$\mathrm{Cu_2O + H_2SO_4 + 4\,H^+ \rightarrow 2\,Cu^{2+} + SO_2 + 3\,H_2O}$")],
  "Cu(I) disproporsiyalanishi va oksidlanishi mumkin.", "Suyultirilgan kislotada gaz ajralmaydi; konsentrlangan kislota esa oksidlovchi sifatida ishlaydi.",
  ("2-reaksiyadagi cho'kma nima?", ["Metall mis", "CuSO~4~", "CuS"]), "elementlar kimyosi")
P('2.4', [s("CuO va Cu~2~O almashinish harorati", 3, 1480, "K", 1),
          m("Barqarorlik oraliqlari", 3, "500–1480 K: CuO; 1480–1500 K: Cu~2~O; metall Cu bu oraliqda barqaror emas.")],
  "Har bir oksidning hosil bo'lish Gibbs energiyasini haroratning funksiyasi sifatida yozing.", "2 CuO ⇌ Cu~2~O + ½ O~2~ uchun $\\Delta_rG = 0$ bo'lgan haroratni toping.",
  ("Birinchi qadam qaysi?", [r"$\Delta_f G = \Delta_f H - T\Delta_f S$ ni har bir oksid uchun tuzish", "Faqat entalpiyalarni solishtirish", "Nernst tenglamasini qo'llash"]), "termodinamika")
P('2.5', [m("Katod", 1, r"$\mathrm{2\,H_2O + 2\,e^- \rightarrow H_2 + 2\,OH^-}$"), m("Anod", 1, r"$\mathrm{2\,Cu + 2\,OH^- \rightarrow Cu_2O + H_2O + 2\,e^-}$")],
  "Anodda mis oksidlanadi, katodda ishqoriy eritmadan nima qaytariladi?", "Ishqoriy muhitda yarim reaksiyalarni OH^−^ va H~2~O bilan tenglang.",
  ("Katodda nima qaytariladi?", ["Suv", "Na^+^", "Platina"]), "elektrokimyo")
P('2.6.1', m("Yarim reaksiya", 1, r"$\mathrm{2\,Cu^{2+} + H_2O + 2\,e^- \rightarrow Cu_2O + 2\,H^+}$"),
  "Mis +2 dan +1 ga qaytariladi.", "Kislotali muhitda kislorodni suv bilan, vodorodni H^+^ bilan tenglang.",
  ("Ikkita Cu^2+^ uchun nechta elektron kerak?", ["2", "1", "4"]), "elektrokimyo")
P('2.6.2', s("Maksimal pH", 3, 5.15, "", 1),
  "Yuqori pH da mis(II) eritmada qolmaydi — qaysi cho'kma tushadi?", "Cu(OH)~2~ ning eruvchanlik ko'paytmasidan [OH^−^] ni toping.",
  ("Qaysi shart qo'llanadi?", ["Cu(OH)~2~ cho'ka boshlash sharti", "Cu~2~O ning standart potensiali", "Suvning elektroliz potensiali"]), "kislota-asos muvozanati, muvozanat")
P('2.6.3', s("Minimal pH", 6, 2.69, "", 3),
  "Past pH da Cu^2+^ metall misgacha qaytarilishi Cu~2~O hosil bo'lishidan afzal bo'ladi — ikki potensialni solishtiring.", "2Cu^2+^/Cu~2~O juftining E° ini termodinamik sikl (ΔG° lar) bilan toping, so'ng Nernst tenglamalarini tenglashtiring.",
  ("Birinchi qadam qaysi?", ["Cu^2+^ → Cu~2~O jarayonining E° ini ΔG° lardan topish", "Cu(OH)~2~ ning K~sp~ ini ishlatish", "Cu^+^/Cu potensialini to'g'ridan-to'g'ri olish"]), "elektrokimyo, termodinamika")

P('3.1.1', m("Ion tenglama", 2, r"$\mathrm{IO_3^- + 8\,I^- + 6\,H^+ \rightarrow 3\,I_3^- + 3\,H_2O}$ yoki $\mathrm{IO_3^- + 5\,I^- + 6\,H^+ \rightarrow 3\,I_2 + 3\,H_2O}$"),
  "Yodning +5 va −1 holatlari bitta oraliq darajaga keladi.", "Elektron balansini tuzib, kislorodni suv bilan tenglang.",
  ("Qanday turdagi reaksiya?", ["Sinproporsiyalanish", "Disproporsiyalanish", "Almashinish"]), "analitik kimyo")
P('3.1.2', m("Ion tenglama", 2, r"$\mathrm{I_3^- + 2\,S_2O_3^{2-} \rightarrow 3\,I^- + S_4O_6^{2-}}$ yoki $\mathrm{I_2 + 2\,S_2O_3^{2-} \rightarrow 2\,I^- + S_4O_6^{2-}}$"),
  "Tiosulfat yodni qaytaradi va o'zi dimer anionga aylanadi.", "Ikki tiosulfat ikki elektron beradi.",
  ("Tiosulfat nimaga oksidlanadi?", ["Tetrationatga", "Sulfatga", "Sulfitga"]), "analitik kimyo")
P('3.1.3', s("Yod miqdori", 6, 37.3, "ppm", 2),
  "Titrant mollaridan yodat mollariga o'ting.", "Bitta IO~3~^−^ ga necha mol S~2~O~3~^2−^ to'g'ri kelishini ikkala tenglamadan aniqlang; ppm = mg yod / kg tuz.",
  ("n(IO~3~^−^) : n(S~2~O~3~^2−^) nisbati qanday?", ["1 : 6", "1 : 2", "1 : 3"]), "analitik kimyo, stexiometriya")
P('3.2.1', s("$K_\\mathrm{sp}^\\mathrm{I}$", 5, 1.6e-16, "", 10),
  "Xloridsiz tajribada ekvivalent nuqtagacha bo'lgan istalgan nuqtani oling.", "|E| dan [Ag^+^] ni, qo'shilgan Ag^+^ dan qolgan [I^−^] ni toping.",
  ("Qaysi tajriba mos keladi?", ["A tajriba, ekvivalent nuqtadan oldin", "B tajriba, platoda", "A tajriba, 15 mkmol da [I^−^] dan"]), "elektrokimyo, analitik kimyo")
P('3.2.2', s("$K_\\mathrm{sp}^\\mathrm{Cl}$", 4, 1.6e-10, "", 15),
  "AgCl cho'kayotganini potensialning qanday xatti-harakati ko'rsatadi?", "Platodagi potensialdan [Ag^+^] ni toping; [Cl^−^] amalda boshlang'ich qiymatda qoladi.",
  ("Qaysi nuqta mos keladi?", ["B tajribaning platosi", "A tajribaning oxiri", "B tajribaning birinchi nuqtasi"]), "elektrokimyo, muvozanat")
P('3.2.3', s("$K_\\mathrm{f}$", 7, 1.2e5, "", 15),
  "Kumushning material balansi: AgI cho'kmasi, erkin Ag^+^ va AgCl~2~^−^.", "AgCl endi cho'ka boshlagan nuqtani (yoki ekvivalentlik nuqtasini) tanlab [AgCl~2~^−^] ni balansdan toping.",
  ("[AgCl~2~^−^] qanday topiladi?", ["Kumush (yoki yod) material balansidan", "To'g'ridan-to'g'ri potensialdan", "[Cl^−^] ning yarmi sifatida"]), "muvozanat, koordinatsion kimyo")
P('3.3.1', [m("Umumiy reaksiya", 2, r"$\mathrm{2\,Ce^{4+} + H_3AsO_3 + H_2O \rightarrow 2\,Ce^{3+} + H_3AsO_4 + 2\,H^+}$"),
            m("Ce(IV) + yodli zarracha", 2, r"$\mathrm{2\,Ce^{4+} + 2\,I^- \rightarrow 2\,Ce^{3+} + I_2}$"),
            m("H~3~AsO~3~ + yodli zarracha", 2, r"$\mathrm{H_3AsO_3 + I_2 + H_2O \rightarrow H_3AsO_4 + 2\,I^- + 2\,H^+}$")],
  "Katalizator bir bosqichda sarflanib, keyingisida qayta tiklanishi kerak.", "Ce(IV) yodidni oksidlaydi; hosil bo'lgan yod esa As(III) ni oksidlaydi.",
  ("Katalitik siklda yodid nimaga aylanadi?", ["I~2~ ga", "IO~3~^−^ ga", "CeI~3~ ga"]), "kataliz, kinetika")
P('3.3.2', [s("m (H~3~AsO~3~ bo'yicha tartib)", 2, 0), s("n (Ce(IV) bo'yicha tartib)", 2, 1), s("p (I^−^ bo'yicha tartib)", 2, 1),
            s("k", 5, 2.07e4, "dm^3^ mol^−1^ s^−1^", 6)],
  "Qaysi reagent cheklovchi va reaksiya davomida konsentratsiyasi sezilarli o'zgaradi?", "Har tajriba uchun $\\ln(A/A_0)$ ni vaqtga bog'lab k~obs~ ni toping va tajribalarni juft-juft solishtiring.",
  ("Ce(IV) bo'yicha tartib qanday aniqlanadi?", ["Bitta tajribada A ning vaqtga bog'liqligidan", "Faqat boshlang'ich A qiymatlaridan", "Tajriba 1 va 3 ni solishtirib"]), "kinetika, kataliz")
P('3.3.3', s("Yod miqdori", 5, 44.5, "ppm", 3),
  "Avval kyuvetadagi k~obs~ ni toping.", "k~obs~ = k[I^−^]; keyin suyultirishni (kyuvetadagi umumiy hajm) hisobga oling.",
  ("k~obs~ dan nima topiladi?", ["Kyuvetadagi [I^−^]", "Ce(IV) ning molyar yutish koeffitsiyenti", "[H~3~AsO~3~]"]), "kinetika, analitik kimyo")

P('4.1.1', s("Oksidlanish vaqti", 5, 14.2, "daqiqa", 2),
  "Jadvaldan har bir reagent bo'yicha reaksiya tartibini aniqlang.", "Tezlik qonunini integrallang; dioksan sarfi peroksodisulfat sarfiga teng.",
  ("Dioksan bo'yicha tartib qanday chiqadi?", ["Nol", "Birinchi", "Ikkinchi"]), "kinetika")
P('4.1.2', m("Tezlik tenglamasi", 3, r"$v = \dfrac{k_1k_3[\mathrm{S_2O_8^{2-}}][\mathrm{D}][\mathrm{Ag^+}]}{k_2[\mathrm{SO_4^{2-}}]^2 + k_3[\mathrm{D}]}$"),
  "Ag(III) hosil bo'lish va sarflanish tezliklarini tenglang.", "[Ag^3+^] ni ifodalab, dioksan oksidlanadigan bosqich tezligiga qo'ying.",
  ("Ag(III) qaysi bosqichlarda sarflanadi?", ["Teskari bosqichda va dioksan bilan", "Faqat dioksan bilan", "Faqat teskari bosqichda"]), "kinetika, mexanizm")
P('4.1.3', t("To'g'ri gaplar", 2, "A|B|C|D", "A|C"),
  "Maxrajdagi ikki hadning qaysi biri har bir chegaraviy holda ustun?", "Chegaraviy ifodani 4.1.1 dagi tajribaviy tartiblar bilan solishtiring.",
  ("Dioksan juda ko'p bo'lsa, tezlik [D] ga bog'liqmi?", ["Bog'liq emas", "To'g'ri proporsional", "Kvadratik bog'liq"]), "kinetika")
P('4.2.1', m("Ifoda", 1, r"$k_\mathrm{obs} = k_\mathrm{H}[\mathrm{H^+}] + k_0 + k_\mathrm{OH}\dfrac{K_\mathrm{w}}{[\mathrm{H^+}]}$"),
  "Ikki tezlik ifodasini tenglang.", "[OH^−^] ni suvning ion ko'paytmasi orqali yozing.",
  ("[OH^−^] ni qanday almashtirasiz?", [r"$K_w/[\mathrm{H^+}]$", r"$[\mathrm{H^+}]/K_w$", r"$K_w[\mathrm{H^+}]$"]), "kinetika, kislota-asos muvozanati")
P('4.2.2', t("To'g'ri gaplar", 2, "A|B|C|D", "B|D"),
  "Grafikning yassi qismi va yonbag'irlari qaysi hadga mos keladi?", "Tezlik k~obs~ bilan bir xil yo'nalishda o'zgaradi; grafikdan o'qing.",
  ("Grafikning yassi qismida qaysi had ustun?", ["k~0~", "k~H~[H^+^]", "k~OH~[OH^−^]"]), "kinetika")
P('4.2.3', [s("$k_0$", 2, 1.00e-4, "min^−1^", 3), s("$k_\\mathrm{OH}$", 2, 1.24, "dm^3^ mol^−1^ min^−1^", 3), s("$k_\\mathrm{H}$", 2, 6.0e-4, "dm^3^ mol^−1^ min^−1^", 5)],
  "Uch pH qiymatining har birida qaysi had ustun?", "Avval yassi sohadan k~0~ ni oling; chekka nuqtalarda k~0~ ni e'tiborsiz qoldirish mumkinligini tekshiring.",
  ("Qaysi pH dan k~0~ topiladi?", ["5.300", "1.300", "12.180"]), "kinetika")
P('4.3.1', t("To'g'ri mulohazalar", 2, "a|b|c|d", "b|c"),
  "pK~a~ ga qarab har oraliqda aspirinning qaysi shakli ustunligini aniqlang.", "Profilning yassi qismi H^+^ va OH^−^ ga bog'liq bo'lmagan yo'lga, ko'tarilishi OH^−^ ga mos keladi.",
  ("pH > 3.57 da aspirinning qaysi shakli ustun?", ["Anion", "Molekulyar kislota", "Protonlangan shakl"]), "kinetika, kislota-asos muvozanati")
P('4.3.2', s("Minimumdagi pH", 4, 2.40, "", 2),
  "k~obs~ ni faqat [H^+^] funksiyasi sifatida yozing.", "Hosilani nolga tenglang (yoki o'zgaruvchan ikki had teng bo'ladigan nuqtani toping).",
  ("Minimum sharti qaysi?", [r"$k_H[\mathrm{H^+}] = k_{OH}K_w/[\mathrm{H^+}]$", r"$k_H[\mathrm{H^+}] = k_0$", r"$k_0 = k_{OH}[\mathrm{OH^-}]$"]), "kinetika")

P('5.1.1', s("Gazlar massasi", 1, 6.75, "g", 1),
  "Reaksiyada massa saqlanadi.", "Reagentlar massalari yig'indisidan pigment massasini ayiring.",
  ("Qaysi qonun yetarli?", ["Massaning saqlanish qonuni", "Ideal gaz qonuni", "Gess qonuni"]), "stexiometriya")
P('5.1.2', [s("H~2~O miqdori", 1.5, 0.045, "mol", 3), s("CO~2~ miqdori", 1.5, 0.136, "mol", 2)],
  "Ikki haroratdagi hajmlardan modda miqdorlarini hisoblang.", "Kondensatsiyalangan komponentni farqdan, qolgan gazni molyar massasidan aniqlang.",
  ("Sovitishda qaysi modda kondensatsiyalanadi deb taxmin qilinadi?", ["Suv", "Uglerod(IV) oksid", "Kislorod"]), "gazlar, stexiometriya")
P('5.1.3', [s("B ning molyar massasi", 1, 100, "g mol^−1^", 1), m("B formulasi", 1, "**CaCO~3~**")],
  "B siz va B bilan ajralgan gaz miqdorlarini solishtiring.", "Farq B dan chiqqan gaz; B ni karbonat deb olib, bitta karbonat guruhiga to'g'ri keladigan massani toping.",
  ("B dan chiqqan gaz miqdorini qanday topasiz?", ["Ikki tajriba gaz miqdorlari ayirmasidan", "Pigment massasidan", "SiO~2~ miqdoridan"]), "stexiometriya, gazlar")
P('5.1.4', m("C formulasi", 2, "**BaCO~3~**"),
  "C dan ham B dagi kabi miqdorda gaz chiqadi.", "Molyar massadan karbonat guruhini ayirib, metallni toping.",
  ("Nima bir xil qoladi?", ["Ajralgan gazning modda miqdori", "Mineral massasi", "Pigmentning molyar massasi"]), "stexiometriya")
P('5.1.5', [m("Misr ko'ki", 2.5, "**CaCuSi~4~O~10~**"), m("Xitoy ko'ki", 2.5, "**BaCuSi~4~O~10~**")],
  "Mol nisbatlari bo'yicha umumiy tenglamani yozing.", "Pigmentni 2CaO·8SiO~2~·nMe~x~O~y~ ko'rinishida yozib, qolgan oksidning molyar massasini toping.",
  ("A dan pigmentga nima o'tadi?", ["Metall oksidi", "Karbonat angidridi", "Kristallizatsiya suvi"]), "stexiometriya, elementlar kimyosi")
P('5.1.6', m("A formulasi", 2, "**Cu~2~CO~3~(OH)~2~** (malaxit)"),
  "A qizdirilganda metall oksidi va ikki xil gaz beradi.", "A dan chiqqan CO~2~ va H~2~O nisbatini umumiy balansdan toping.",
  ("A dan nechta xil gaz chiqadi?", ["Ikki xil", "Bir xil", "Uch xil"]), "elementlar kimyosi, stexiometriya")
P('5.2.1', m("Mineral formulasi", 1, "**BaSO~4~** (barit)"),
  "Mineralda ham kerakli metall, ham oltingugurt bo'lishi kerak.", "Tabiatda keng tarqalgan eng barqaror shunday birikmani eslang.",
  ("Oltingugurt izlari nimadan darak beradi?", ["Boshlang'ich mineralda oltingugurt bo'lganidan", "Misning sulfidlanganidan", "Kremnezyom toza emasligidan"]), "elementlar kimyosi")
P('5.2.2', t("Haroratni pasaytirish mumkinmi?", 1, "Ha|Yo'q", "Yo'q"),
  "Ikki bariy tuzining termik barqarorligini solishtiring.", "Kuchli kislota anioni bo'lgan tuz odatda qiyinroq parchalanadi.",
  ("Nima solishtiriladi?", ["Mineralning termik barqarorligi", "Mineralning rangi", "Mineralning zichligi"]), "termodinamika, elementlar kimyosi")
P('5.3', m("Binar birikma", 2, "**Cu~2~O** (qizil; ko'k bilan aralashib binafsha rang beradi)."),
  "Ko'kni binafshaga aylantirish uchun qanday rang qo'shilishi kerak?", "Kremnezyom yetishmaganda ortib qolgan mis yuqori haroratda qanday oksid beradi?",
  ("Qaysi rang qo'shiladi?", ["Qizil", "Sariq", "Yashil"]), "elementlar kimyosi")

P('6.1.1', [m("A va B", 8, "A: 2-brom-4,5-dimetoksibenzaldegid; B: 2-brom-5-gidroksi-4-metoksibenzaldegid ‹y1›"),
            m("C va D", 8, "C: imin; D: ikkilamchi amin ‹y2›"),
            m("F va G", 8, "F: bromli N-formil birikmaning ketali (rasmda chapda, asl manbada xato «E» deb yozilgan); G: bromsiz N-metil ketal ‹y3›")],
  "A ning YaMR ma'lumoti brom qaysi holatga kirganini ko'rsatadi.", "Keyingi bosqichlarda: tanlab demetillash, imin hosil bo'lishi, qaytarish, keton himoyasi va LiAlH~4~ bilan qaytarish.",
  ("A da aromatik protonlar qanday joylashgan?", ["Para", "Orto", "Meta"]), "organik sintez")
P('6.1.2', m("X reagenti", 4, "CH~3~CH~2~OCHO (etilformiat) yoki boshqa mos formillovchi reagent."),
  "D dan E ga o'tishda azotga qanday guruh qo'shiladi?", "Aminni formillaydigan reagent tanlang.",
  ("Qanday o'zgarish bo'ladi?", ["N-formillash", "O-metillash", "Aromatik bromlash"]), "organik sintez")
P('6.2.1', s("ee", 3, 96.4, "%", 0.5),
  "Aralashmaning burilishi ikki enantiomer burilishlarining ulushlar bo'yicha yig'indisi.", "(−) shakl ulushini x deb oling, ikkinchisining burilishi qarama-qarshi ishorali.",
  ("Ikkinchi enantiomerning solishtirma burilishi qancha?", ["+415", "0", "+400"]), "stereokimyo")
P('6.2.2', [t("α markaz", 2, "R|S", "S", oz=True), t("β markaz", 2, "R|S", "R", oz=True), t("γ markaz", 2, "R|S", "S", oz=True)],
  "Har bir markazda o'rinbosarlarning CIP ustunligini aniqlang.", "Eng kichik o'rinbosar kuzatuvchidan uzoqda turganda aylanish yo'nalishini o'qing.",
  ("Birinchi qadam qaysi?", ["CIP ustunlik tartibini belgilash", "Optik burilish ishorasiga qarash", "Halqalar sonini sanash"]), "stereokimyo")
P('6.2.3', m("Reagent", 2, "NaBH~4~, LiAlH~4~ va boshqalar."),
  "L-selektrid qanday turdagi reagent?", "Ketonni spirtgacha qaytaradigan oddiy gidrid donorini yozing.",
  ("H → 1 qanday o'zgarish?", ["Keton qaytarilishi", "Alken gidrogenlanishi", "Amin metillanishi"]), "organik sintez")
P('6.3.1', m("Y", 2, "CH~3~NH~2~ (metilamin)"),
  "Mahsulotning molekulyar formulasi va tuzilishiga qarang.", "Aldegiddan imin hosil qiladigan birikmani tanlang.",
  ("Qanday reaksiya boradi?", ["Imin hosil bo'lishi", "Aldol kondensatsiyasi", "Asetal hosil bo'lishi"]), "organik sintez")
P('6.3.2', [m("J", 4, "J (C~17~H~22~N~2~O~3~): yetti a'zoli halqali aminal (NH~2~ tutgan); asl manbada ochiq zanjirli shakllar ham chizilgan. ‹y4›"),
            m("K", 4, "K (C~17~H~21~NO~4~): halqali yarim aminal (N–CH(OH)). ‹y6›")],
  "DIBAL-H nitrilni qaysi oksidlanish darajasigacha qaytaradi?", "Molekulyar formulalarni kuzating; kislotali gidrolizda azotli qaysi guruh almashadi?",
  ("DIBAL-H nitrildan dastlab nima beradi?", ["Imin (alyuminiy imidi)", "Birlamchi spirt", "Karbon kislota"]), "organik sintez, mexanizm")

P('7.1', m("Empirik formula", 2, "**C~2~H~3~O**"),
  "Massa ulushlarini atom massalariga bo'ling.", "Hosil bo'lgan mol nisbatlarini eng kichigiga bo'lib, butun sonlarga keltiring.",
  ("Birinchi qadam qaysi?", ["Massa ulushlarini molyar massalarga bo'lish", "Foizlarni to'g'ridan-to'g'ri indeks qilish", "Molekulyar massani 100 deb olish"]), "stexiometriya")
P('7.2', [m("A va B", 8, "A: dietil siklopent-3-en-1,1-dikarboksilat; B: siklopent-3-enkarbon kislota ‹y7›"),
          m("C va D", 8, "C: kislota xloridi; D: etil efiri ‹y8›"),
          m("E1 va E2", 8, "Ikki sis-diol (efir guruhiga nisbatan stereokimyosi bilan farqlanadi) ‹y9›"),
          m("F1 va F2", 8, "Ikki diastereomer epoksid ‹y10›"),
          m("G", 4, "Etil 4-okso-2-(2-oksoetil)butanoat, C~8~H~12~O~4~ {{smi:CCOC(=O)C(CC=O)CC=O|G}}")],
  "Malonat efiri ikki marta alkillanib halqa yopadi.", "Gidroliz–dekarboksillash, xlorangidrid, efir; so'ng qo'sh bog'ning oksidlanishi va uzilishi.",
  ("A hosil bo'lishida qanday jarayon boradi?", ["Malonatning ikki marta alkillanishi", "Diels–Alder reaksiyasi", "Klyayzen kondensatsiyasi"]), "organik sintez, stereokimyo")
P('7.3.1', [m("H", 6, "N-(etoksikarbonilmetil) guruhli bisiklik aminoketon ‹y11›"),
            m("I", 5, "H dagi keton spirtgacha qaytarilgan ‹y12›"),
            m("J", 5, "I ning tetragidropiranil (THP) efiri ‹y13›")],
  "Dialdegid, birlamchi amin va atsetondikarbon kislota bir idishda reaksiyaga kirishadi.", "Bu Mannix tipidagi (Robinson) halqalanish; keyin qaytarish va spirtni himoyalash.",
  ("H hosil bo'lishi qaysi klassik reaksiyaga o'xshaydi?", ["Robinsonning tropinon sintezi", "Fisherning indol sintezi", "Vittig reaksiyasi"]), "organik sintez, mexanizm")
P('7.3.2', [m("K1 (asosiy)", 4, "‹y14›"), m("K2 (qo'shimcha)", 4, "‹y15›")],
  "t-butoksid efirlar orasida ichki kondensatsiyani keltirib chiqaradi.", "Kislotali qaynatishda efir gidrolizlanadi, dekarboksillanadi va THP himoyasi olinadi.",
  ("t-butoksid bilan qanday reaksiya boradi?", ["Dikman (ichki Klyayzen) kondensatsiyasi", "Kannitssaro reaksiyasi", "Eliminlanish bilan alken hosil bo'lishi"]), "organik sintez, stereokimyo")
P('7.4', m("N", 4, "Indol-3-karbon kislota va trifluorsirka kislotaning aralash angidridi ‹y16›"),
  "M — kuchli kislotaning angidridi.", "Karboksil guruhi faollashtiriladi.",
  ("M nima uchun ishlatiladi?", ["Kislotani atsillovchi shaklga faollashtirish uchun", "Indol azotini metillash uchun", "Kislotani qaytarish uchun"]), "organik sintez")

P('8.1.1', t("To'g'ri gap", 1, ["A — α-izomer", "A — β-izomer", "A na α, na β", "A — α va β izomerlar aralashmasi"], "A — α-izomer"),
  "Diasetonidda anomer uglerodning konfiguratsiyasi qanday qulflanadi?", "1,2-asetonid hosil bo'lishi uchun 1- va 2-kisloroddagi guruhlar halqaning bir tomonida bo'lishi kerak.",
  ("1,2-asetonid uchun qanday talab bor?", ["O1 va O2 sis joylashishi", "O1 va O2 trans joylashishi", "Hech qanday talab yo'q"]), "stereokimyo, biokimyo")
P('8.1.2', t("To'g'ri gap", 1, ["A mahsulotni faqat boshlang'ich modda sifatida α-D-glyukoza ishlatilgandagina olish mumkin", "A mahsulotni faqat boshlang'ich modda sifatida β-D-glyukoza ishlatilgandagina olish mumkin", "A mahsulotni boshlang'ich modda sifatida α- yoki β-D-glyukozadan olish mumkin"], "A mahsulotni boshlang'ich modda sifatida α- yoki β-D-glyukozadan olish mumkin"),
  "Kislotali muhitda anomerlar bilan nima sodir bo'ladi?", "Mutarotatsiya muvozanatini hisobga oling.",
  ("Kislotali eritmada α va β anomerlar:", ["O'zaro bir-biriga o'tadi", "Umuman o'zgarmaydi", "Parchalanadi"]), "stereokimyo, biokimyo")
P('8.1.3', t("X reagenti", 1, ["50% sirka kislota", "konsentrlangan H~2~SO~4~", "suvdagi 6 M HCl", "suvdagi 1 M NaOH", "sirka kislotadagi 6 M HCl"], "50% sirka kislota"),
  "Ikki asetal guruhining barqarorligi har xil.", "Faqat bittasini uzish uchun yumshoq sharoit kerak.",
  ("Asetallar qaysi muhitda gidrolizlanadi?", ["Kislotali", "Ishqoriy", "Neytral"]), "organik sintez")
P('8.1.4', t("B tuzilishi", 1, ["1-tuzilish", "2-tuzilish", "Bulardan hech biri"], "2-tuzilish"),
  "Gidrolizda C5 dagi konfiguratsiya o'zgaradimi?", "D-glyukozaning C5 konfiguratsiyasini Xeuors proyeksiyasiga o'tkazib solishtiring.",
  ("Gidroliz paytida C–C bog'lar va C5 markazi:", ["Saqlanib qoladi", "Inversiyaga uchraydi", "Ratsematlanadi"]), "stereokimyo")
P('8.2.1', [m("C va D1", 4, "C: aldegid; D1: D-glyuko konfiguratsiyali karboksilat ‹y18›"),
            m("D2 va E", 4, "D2: C5 epimeri (L-ido); E: 1,2-O-izopropiliden-α-D-glyukofuranoza ‹y19›"),
            m("F", 2, "D-glyukoza (piranoza shakli) ‹y20›")],
  "Periodat qo'shni diolni uzadi; NaCN aldegidga birikadi.", "Siangidrin hosil bo'lganda yangi stereomarkaz ikki konfiguratsiyada yuzaga keladi.",
  ("Periodat B ning qaysi bog'ini uzadi?", ["C5–C6", "C1–C2", "C3–C4"]), "stereokimyo, organik sintez")
P('8.2.2', t("Qaysi holda", 1, ["F ning 6-uglerodida ^13^C bilan belgilash", "F ning 5-uglerodida ^13^C bilan belgilash", "F ning 1-uglerodida ^13^C bilan belgilash", "F ning glikozid OH guruhida ^15^O bilan belgilash", "F ning noodatiy izomerini sintez qilish"], "F ning 6-uglerodida ^13^C bilan belgilash"),
  "Bu ketma-ketlikda qaysi uglerod tashqaridan kiritiladi?", "NaCN dan kelgan uglerod F da qaysi raqamni olishini kuzating.",
  ("Yangi uglerod qaysi reagentdan keladi?", ["NaCN", "Aseton", "LiAlH~4~"]), "biokimyo, organik sintez")
P('8.3.1', [m("G", 2, "Uch halqali lakton (chapdagi tuzilish) ‹y21›"), m("H", 2, "L-iduron kislota, piranoza shakli (o'ngdagi tuzilish, G bilan birga berilgan)")],
  "Suvsizlanishda karboksil guruhi qaysi OH bilan lakton hosil qila oladi?", "Kislotali gidrolizda lakton va asetonid ochiladi; keyin barqaror olti a'zoli halqa yopiladi.",
  ("G qanday birikma?", ["Lakton", "Angidrid", "Alken"]), "stereokimyo, biokimyo")
P('8.3.2', t("Halqalar tutashuvi", 1, ["ikkala tutashuv cis", "bitta tutashuv cis, bittasi trans", "ikkala tutashuv trans"], "ikkala tutashuv cis"),
  "Besh a'zoli ikki halqaning tutashuvi qaysi holatda kam kuchlanishli?", "G ning tutashuv atomlaridagi vodorodlarning o'zaro joylashuvini tekshiring.",
  ("Ikki besh a'zoli halqa tutashganda odatda qaysi biri barqaror?", ["cis", "trans", "Farqi yo'q"]), "stereokimyo")
P('8.3.3', t("To'g'ri gaplar", 2, ["H qaytaruvchi shakar (Feling reaktivi bilan reaksiyaga kirishadi)", "H aldar kislota (aldozaning dikarbon kislotali hosilasi)", "H aldon kislota (aldozaning α-karboksil hosilasi)", "H uron kislota (aldozaning ω-karboksil hosilasi)", "H ketoza", "H laktondir", "H D-shakar", "H axiral", "H mezo-birikma"],
  ["H qaytaruvchi shakar (Feling reaktivi bilan reaksiyaga kirishadi)", "H uron kislota (aldozaning ω-karboksil hosilasi)"]),
  "H ning ikkala uchidagi funksional guruhlarga qarang.", "Erkin yarim asetal bormi va karboksil guruhi qaysi uglerodda?",
  ("H da C1 qanday holatda?", ["Erkin yarim asetal", "Karboksil guruhi", "Metil asetal"]), "biokimyo, stereokimyo")
