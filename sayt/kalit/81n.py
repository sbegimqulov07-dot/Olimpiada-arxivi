MANBA = "Yechimlar — 13-IChO (Burgas, 1981) rasmiy yechimlarining o'zbekcha tarjimasi (A. Sirota to'plami, I qism)."
BALL_RASMIY = False

# 1-masala
P('1.1', [m("A–L moddalar", 1, "A — S; B — SO~2~; C — SO~3~; D — H~2~SO~4~; E — K~2~SO~4~; F — K~2~S~2~O~8~; G — K~2~SO~3~; H — K~2~S~2~O~3~; I — H~2~S; J — K~2~S; K — K~2~S~x~; L — K~2~S~4~O~6~"),
          m("Sxema tenglamalari (1–12)", 1, "S + O~2~ → SO~2~; 2 SO~2~ + O~2~ → 2 SO~3~; SO~3~ + H~2~O → H~2~SO~4~; 2 KOH + H~2~SO~4~ → K~2~SO~4~ + 2 H~2~O; 2 SO~4~^2−^ − 2 e^−^ → S~2~O~8~^2−^; SO~2~ + 2 KOH → K~2~SO~3~ + H~2~O; K~2~SO~3~ + S → K~2~S~2~O~3~; K~2~S~2~O~3~ + H~2~SO~4~ → K~2~SO~4~ + S + SO~2~ + H~2~O; H~2~ + S → H~2~S; H~2~S + 2 KOH → K~2~S + 2 H~2~O; K~2~S + x S → K~2~S~(x+1)~; K~2~S~(x+1)~ + H~2~SO~4~ → K~2~SO~4~ + x S + H~2~S"),
          m("F (persulfat) bilan reaksiyalar (13–18)", 1, "B, G, H, I, J, K ning K~2~S~2~O~8~ bilan reaksiyalarida oltingugurt sulfat va sulfat kislotagacha oksidlanadi; (18) tenglamaga oid izohni yechimda o'qing."),
          m("Yod bilan reaksiyalar (19–24)", 1, "SO~2~ + 2 H~2~O + I~2~ → H~2~SO~4~ + 2 HI; K~2~SO~3~ + H~2~O + I~2~ → K~2~SO~4~ + 2 HI; 2 K~2~S~2~O~3~ + I~2~ → 2 KI + K~2~S~4~O~6~; H~2~S + I~2~ → 2 HI + S; K~2~S + I~2~ → 2 KI + S; K~2~S~x~ + I~2~ → 2 KI + x S")],
  "A — suvda erimaydigan qattiq oddiy modda; u O~2~ bilan ham, H~2~ bilan ham gaz beradi.", "A ni aniqlagach sxemani ketma-ket to'ldiring; F elektroliz mahsuloti, kuchli oksidlovchi.",
  ("Sulfatning konsentrlangan eritmasi elektroliz qilinganda anodda nima olinadi?", ["Persulfat", "Sulfit", "Sulfid"]), "elementlar kimyosi, stexiometriya")

# 2-masala
P('2.1', [s("K~1~", 1, 1.20e-2, "", foiz=1), s("K~2~", 1, 6.02e-7, "", foiz=1)],
  "Ikki shaklning konsentratsiyalari teng bo'lganda K ifodasi qanday soddalashadi?", "K~1~ = [H^+^][HA^−^]/[H~2~A]; α~0~ = α~1~ bo'lsa, kasr qisqaradi.",
  ("α~0~ = α~1~ bo'lgan nuqtada qaysi tenglik o'rinli?", ["K~1~ = [H^+^]", "K~1~ = [H^+^]^2^", "K~1~K~2~ = [H^+^]"]), "kislota-asos muvozanati")
P('2.2', [s("α~0~ (pH 1.92)", 1, 0.500, "", foiz=1), s("α~1~ (pH 1.92)", 1, 0.500, "", foiz=1), s("α~2~ (pH 1.92)", 1, 2.51e-5, "", foiz=2),
          s("α~0~ (pH 6.22)", 1, 2.51e-5, "", foiz=2), s("α~1~ (pH 6.22)", 1, 0.500, "", foiz=1), s("α~2~ (pH 6.22)", 1, 0.500, "", foiz=1)],
  "Uchala ulushni umumiy maxraj orqali yozing.", "F = [H^+^]^2^ + K~1~[H^+^] + K~1~K~2~; har bir α — F ning mos hadi bo'lib F ga bo'lingani.",
  ("α~1~ qaysi ifodaga teng?", ["K~1~[H^+^]/F", "[H^+^]^2^/F", "K~1~K~2~/F"]), "kislota-asos muvozanati")
P('2.3', [s("pH (α~1~ maksimal)", 1, 4.07, "", foiz=0.5), s("α~1~ maksimal qiymati", 1, 0.986, "", foiz=0.5)],
  "α~1~ ning [H^+^] bo'yicha hosilasi qachon nolga teng?", "Maksimum sharti [H^+^]^2^ = K~1~K~2~.",
  ("Maksimum nuqtasida [H^+^] nimaga teng?", ["√(K~1~K~2~)", "(K~1~ + K~2~)/2", "K~1~/K~2~"]), "kislota-asos muvozanati")
_IND = ["Metil yashili", "Tropeolin 00", "β-Dinitrofenol", "Bromfenol ko'ki", "Kongo qizili", "Metil qizili", "Bromfenol qizili", "Bromtimol ko'ki",
        "Fenol qizili", "Krezol qizili", "Timol ko'ki", "Fenolftalein", "Alizarin sarig'i", "Tropeolin 0", "1,3,5-Trinitrobenzol"]
P('2.4', [s("Birinchi ekvivalentlik nuqtasi pH i", 1, 4.07, "", foiz=1), t("Birinchi ekvivalentlik nuqtasi indikatorlari", 1, _IND, "Bromfenol ko'ki|Kongo qizili"),
          s("Ikkinchi ekvivalentlik nuqtasi pH i", 1, 9.37, "", foiz=1), t("Ikkinchi ekvivalentlik nuqtasi indikatorlari", 1, _IND, "Timol ko'ki|Fenolftalein")],
  "Har ekvivalentlik nuqtasida eritmada nima bor va uning pH i qancha?", "Birinchi nuqtada NaHA, ikkinchisida Na~2~A eritmasi; suyultirishni hisobga oling.",
  ("Ikkinchi ekvivalentlik nuqtasida muhit qanday?", ["Kuchsiz ishqoriy", "Neytral", "Kislotali"]), "analitik kimyo, kislota-asos muvozanati")

# 3-masala
P('3.1', [m("I (yonish)", 1, "Eng oddiy (empirik) formula CH~2~O"), m("II (fenilgidrazin)", 1, "C=O guruhi mavjud"),
          m("III (NaIO)", 1, "–CHO guruhi mavjud; bitta CHO uchun M = 180/n (n — CHO guruhlari soni)"),
          m("IV (KCN, gidroliz, HI)", 1, "6 ta C atomidan iborat uzluksiz zanjir; bitta CHO, C~6~H~12~O~6~ (M = 180)"), m("V (sirka angidridi)", 1, "5 ta OH guruhi")],
  "Har reaktiv bitta aniq savolga javob beradi: tarkib, funksional guruh, zanjir yoki guruhlar soni.", "Yonishdan C, H va O mollarini toping; atsetillashda har bir OH uchun massa qancha ortadi?",
  ("Bitta OH atsetillanganda molyar massa qanchaga ortadi?", ["42 g mol^−1^", "60 g mol^−1^", "43 g mol^−1^"]), "organik sintez, stexiometriya")
P('3.2', m("X ning formulasi", 1, "HOCH~2~(CHOH)~4~CHO"), "Zanjir, aldegid guruhi va gidroksillar sonini birlashtiring.", "Olti uglerodli to'g'ri zanjirli polioksialdegid.",
  ("X qaysi sinfga kiradi?", ["Aldogeksoza", "Ketogeksoza", "Aldopentoza"]), "tuzilish va bog'lanish, biokimyo")
P('3.3', [m("A", 1, "C~6~H~5~NHN=CH–(CHOH)~4~–CH~2~OH"), m("B", 1, "HOOC–(CHOH)~4~–CH~2~OH"), m("C", 1, "NC–(CHOH)~5~–CH~2~OH"),
          m("D", 1, "HOOC–(CHOH)~5~–CH~2~OH"), m("Geptan kislota", 1, "Manbadagi javob: HOOC–(CHOH)~5~–CH~3~. HI bilan to'liq qaytarilganda kimyoviy jihatdan CH~3~(CH~2~)~5~COOH hosil bo'ladi — shu javob ham to'g'ri."),
          m("E", 1, "OHC–(CHOCOCH~3~)~4~–CH~2~OCOCH~3~")],
  "Har reaksiya X ning qaysi guruhiga ta'sir qilishini aniqlang.", "Aldegid: gidrazon, kislotagacha oksidlanish, siangidrin; OH guruhlari: murakkab efir.",
  ("Siangidrin sintezida uglerod zanjiri qanday o'zgaradi?", ["Bitta C ga uzayadi", "O'zgarmaydi", "Bitta C ga qisqaradi"]), "organik sintez")
P('3.4', [m("Tabiiy modda nomi", 1, "D-(+)-glyukoza"), m("Tuzilish formulasi", 1, "Siklik (yarimatsetal) shakl: ‹m6›")],
  "Eng keng tarqalgan tabiiy aldogeksozani eslang.", "Ochiq zanjirli shakl ichki yarimatsetal hosil qiladi.",
  ("Uning eritmada ustun shakli qaysi?", ["Olti a'zoli siklik yarimatsetal", "Ochiq zanjirli aldegid", "Uch a'zoli epoksid"]), "biokimyo, stereokimyo")
P('3.5', m("Uchta xossa", 1, "Aldegidlarga xos ayrim reaksiyalarga kirishmaydi (NaHSO~3~, Schiff reaktivi); mutarotatsiya; beshta OH dan birining reaksion qobiliyati kuchliroq (CH~3~OH/HCl bilan faqat bittasi metillanadi)."),
  "Ochiq aldegid formulasi nimani tushuntira olmaydi?", "Yarimatsetal halqa hosil bo'lishining oqibatlarini o'ylang.",
  ("Bu anomaliyalarning umumiy sababi nima?", ["Siklik yarimatsetal shakl", "Keton guruhi", "Qo'sh bog'"]), "biokimyo, stereokimyo")

# 4-masala
P('4.1', m("Sikl bosqichlari", 1, "2 CuO + 2 MgCl~2~ + H~2~O → 2 CuCl + 2 MgO + 2 HCl + ½ O~2~; 2 Ag + 2 HCl → 2 AgCl + H~2~; CuCl va AgCl ni NH~3~ eritmasida eritish; [Cu(NH~3~)~2~]^+^ bilan [Ag(NH~3~)~2~]^+^ dan Ag va [Cu(NH~3~)~4~]^2+^; MgO bilan qaynatib CuO cho'ktirish (NH~3~ qaytadi); MgCl~2~ eritmasini bug'latish. Yig'indi: H~2~O → H~2~ + ½ O~2~"),
  "Ikki berilgan reaksiyadan keyin qaysi moddalarni qayta tiklash kerak?", "Ag, CuO va MgCl~2~ qaytarilishi shart; xloridlarni ammiak eritmasiga o'tkazing va Cu(I) ning qaytaruvchi xossasidan foydalaning.",
  ("Ag^+^ ni Ag gacha nima qaytaradi?", ["Cu(I) ammiakli kompleksi", "MgO", "O~2~"]), "elementlar kimyosi, elektrokimyo")

# 5-masala
P('5.1', [m("A", 1, "CH~2~=CH–CH=CH~2~ — 1,3-butadien"), m("B", 1, "ClCH~2~–CH=CH–CH~2~Cl — 1,4-dixlor-2-buten"), m("C", 1, "CH~2~=CH–CHCl–CH~2~Cl — 3,4-dixlor-1-buten"),
          m("D", 1, "HOOC(CH~2~)~4~COOH — geksandikislota"), m("E", 1, "H~2~N(CH~2~)~6~NH~2~ — 1,6-geksandiamin"), m("F", 1, "CH~2~=CCl–CH=CH~2~ — 2-xlor-1,3-butadien")],
  "Neylon-6,6 va xloropren monomerlaridan orqaga qarab boring.", "A — xlorni ikki xil usulda biriktiradigan to'rt uglerodli dien.",
  ("Neylon-6,6 qaysi ikki monomerdan olinadi?", ["Dikarbon kislota va diamin", "Ikki diol", "Bitta aminokislota"]), "organik sintez, polimerlar")
P('5.2', [m("Mexanizm va reaksiya turi", 1, "Elektrofil birikish (A~E~): ‹m7›"), t("Ko'proq hosil bo'ladigan izomer", 1, "1,4-dixlor-2-buten|3,4-dixlor-1-buten", "1,4-dixlor-2-buten", oz=True)],
  "Tutash dienga elektrofil birikkanda qanday oraliq zarracha hosil bo'ladi?", "Allil kationi ikki rezonans shaklga ega.",
  ("Oraliq zarracha qaysi?", ["Rezonans barqarorlashgan allil kationi", "Vinil anioni", "Karben"]), "mexanizm, organik sintez")
P('5.3', [m("B dan D va E", 1, "ClCH~2~CH=CHCH~2~Cl + 2 KCN → NCCH~2~CH=CHCH~2~CN + 2 KCl; + H~2~ → NC(CH~2~)~4~CN; gidroliz (+ 4 H~2~O) → D; gidrogenlash (+ 4 H~2~) → E"),
          m("C dan F", 1, "CH~2~=CHCHClCH~2~Cl + OH^−^ → CH~2~=CH–CCl=CH~2~ + Cl^−^ + H~2~O"),
          m("A ning ozonolizi va gidrolizi", 1, "‹m8›")],
  "B ga ikkita uglerod qo'shish kerak; C dan esa HCl ajratiladi.", "Sianid bilan almashinish, so'ng nitril guruhini gidroliz yoki qaytarish.",
  ("Zanjirni 4 dan 6 uglerodga qaysi reagent uzaytiradi?", ["KCN", "KOH", "H~2~O"]), "organik sintez")
P('5.4', m("Sintez sxemasi", 1, "Metandan atsetilen orqali (to'rt variant): ‹m9›"), "Tabiiy gazning asosiy qismi qaysi va undan qaysi to'yinmagan uglevodorod olinadi?", "Atsetilendan to'rt uglerodli skelet yasang.",
  ("Birinchi bosqich mahsuloti qaysi?", ["Atsetilen", "Metanol", "Etan"]), "organik sintez")
P('5.5', m("Fazoviy shakllar", 1, "Qo'sh bog'ga nisbatan sis- va trans-zvenolar: ‹m10›"), "Zvenoda qo'sh bog' qayerda joylashgan?", "Zanjir davomi bo'lgan ikki CH~2~ guruhini bir yoki qarama-qarshi tomonga qo'ying.",
  ("Bu yerda qanday izomeriya bor?", ["Geometrik (sis–trans)", "Optik", "Funksional guruh izomeriyasi"]), "polimerlar, stereokimyo")

# 6-masala
P('6.1', s("c~0~", 1, 46.1, "mmol dm^−3^", foiz=0.3), "A ning har bir molekulasi bitta mahsulot molekulasiga aylanadi.", "To'rtala konsentratsiyani material balansga qo'ying.",
  ("c~0~ nimaga teng?", ["c~A~ + c~B~ + c~C~ + c~D~", "c~A~", "c~B~ + c~C~ + c~D~"]), "kinetika, stexiometriya")
P('6.2', s("k", 1, 0.0983, "s^−1^", foiz=1), "Birinchi tartibli reaksiyaning integral tenglamasini qo'llang.", "k = ln(c~0~/c~A~)/t.",
  ("Qaysi ifoda to'g'ri?", ["k = ln(c~0~/c~A~)/t", "k = (c~0~ − c~A~)/t", "k = ln(c~A~/c~0~)/t"]), "kinetika")
P('6.3', s("τ~1/2~", 1, 7.05, "s", foiz=1), "Yarim yemirilish davri k bilan qanday bog'langan?", "τ~1/2~ = ln 2 / k.",
  ("Birinchi tartibli reaksiyada τ~1/2~ c~0~ ga bog'liqmi?", ["Yo'q", "Ha, to'g'ri proporsional", "Ha, teskari proporsional"]), "kinetika")
P('6.4', [s("B (C~3~H~6~O) hosil bo'lish konstantasi", 1, 0.0428, "s^−1^", foiz=1), s("C (C~3~H~6~) hosil bo'lish konstantasi", 1, 0.0455, "s^−1^", foiz=1),
          s("D (C~3~H~8~) hosil bo'lish konstantasi", 1, 0.00988, "s^−1^", foiz=1)],
  "Parallel reaksiyalarda mahsulotlar nisbati nimaga teng?", "Uchala konstanta yig'indisi k ga, nisbatlari esa mahsulot konsentratsiyalari nisbatiga teng.",
  ("c~B~/c~C~ nimaga teng?", ["B va C hosil bo'lish konstantalari nisbatiga", "Ularning ayirmasiga", "τ~1/2~ ga"]), "kinetika")
P('6.5', [s("c~B~", 1, 10.0, "mmol dm^−3^", foiz=1), s("c~C~", 1, 10.7, "mmol dm^−3^", foiz=1), s("c~D~", 1, 2.32, "mmol dm^−3^", foiz=1)],
  "t = τ~1/2~ da A ning qancha qismi sarflangan?", "Sarflangan c~0~/2 ni mahsulotlar orasida konstantalar nisbatida taqsimlang.",
  ("Bu paytda mahsulotlar yig'indisi nimaga teng?", ["c~0~/2", "c~0~", "c~0~/4"]), "kinetika")
