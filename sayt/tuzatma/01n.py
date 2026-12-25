ulush({1: 7, 2: 7, 3: 8, 4: 9, 5: 11, 6: 12, 7: 9})

# 1-masala
kontekst('1.5', r"""H~2~ molekulasi ikki xil kanal bo'yicha dissotsilanishi mumkin:

(i) H~2~ → H + H (ikkita alohida vodorod atomi)

(ii) H~2~ → H^+^ + H^−^ (proton va gidrid ioni)

H~2~ uchun energiya (E) ning yadrolararo masofa (R) ga bog'liqlik grafigi rasmda sxematik ko'rsatilgan. Atom va molekula energiyalari bir xil shkalada berilgan.

‹m2›""")
shart('1.5', "Grafikdagi ikkita bo'sh katakka mos kanal belgisini — (i) yoki (ii) — qo'ying. (Manbada bu punkt ham 1.4 deb raqamlangan.)")
yechim('1.5', "Yuqori katak (punktir chiziq, −14.3 eV): **(ii)** — H^+^ + H^−^.\n\nPastki katak: **(i)** — H + H.\n\n**1 ball**")
shart('1.6', "H~2~ molekulasining quyidagi kanallarga mos dissotsilanish energiyalari (D~e~, eV da) qiymatlarini aniqlang: (i) H~2~ → H + H; (ii) H~2~ → H^+^ + H^−^. Vodorod atomining asosiy holat energiyasi 1.2 da topilgan.\n\n‹m2›")
shart('1.7', "1.5 dagi grafik ma'lumotlaridan va vodorod atomining asosiy holat energiyasidan quyidagi jarayonning energiya o'zgarishini hisoblang:\n\nH^−^ → H + e^−^\n\n‹m2›")
yechim('1.8', "H^−^ → H + e^−^ jarayoni uchun:\n\n$$-13.6 + 27.2\\,Z_\\mathrm{eff}^2 = 0.7 \\quad (1)$$\n\n$Z_\\mathrm{eff} = 0.7$ — (1)\n\n**2 ball**\n\n[Tarjimon izohi: tenglamaning aniqroq yechimi Z~eff~ = 0.725.]")

# 2-masala
shart('2.1', """Fosfat kislotaning uch ketma-ket dissotsilanishining 25 °C dagi pK qiymatlari:

pK~1a~ = 2.12, pK~2a~ = 7.21, pK~3a~ = 12.32.

Digidrofosfat ionining qo'shma asosini yozing va uning pK~b~ qiymatini aniqlang.""")
yechim('2.1', """Digidrofosfat (H~2~PO~4~^−^) ning qo'shma asosi — gidrofosfat (HPO~4~^2−^): (0.5)

H~2~PO~4~^−^ + H~2~O ⇌ HPO~4~^2−^ + H~3~O^+^ — K~2a~

HPO~4~^2−^ + H~2~O ⇌ H~2~PO~4~^−^ + OH^−^ — K~2b~

2 H~2~O ⇌ H~3~O^+^ + OH^−^ — K~w~

pK~2a~ + pK~2b~ = pK~w~ = 14 — (0.5)

pK~2b~ = 6.79 — (1.0)

**2 ball**""")
shart('2.3', r"""Fosfat kislota qishloq xo'jaligida o'g'it sifatida ishlatiladi. Tuproqning suvli suspenziyasiga 1.00 x 10^−3^ M fosfat kislota qo'shiladi va pH 7.00 ekani aniqlanadi.

Eritmadagi barcha fosfat zarrachalarining ulush konsentratsiyalarini aniqlang. Tuproqning hech bir tarkibiy qismi fosfat zarrachalari bilan ta'sirlashmaydi deb hisoblang. (X = PO~4~; f~0~, f~1~, f~2~, f~3~ — mos ravishda H~3~X, H~2~X^−^, HX^2−^, X^3−^ ulushlari.)

pK~1a~ = 2.12, pK~2a~ = 7.21, pK~3a~ = 12.32.""")
yechim('2.3', r"""$$f_0 = \frac{[\mathrm{H_3X}]}{C},\quad f_1 = \frac{[\mathrm{H_2X^-}]}{C},\quad f_2 = \frac{[\mathrm{HX^{2-}}]}{C},\quad f_3 = \frac{[\mathrm{X^{3-}}]}{C},\qquad f_0+f_1+f_2+f_3=1$$

bunda C — H~3~X ning umumiy boshlang'ich konsentratsiyasi.

$$f_0 = \frac{[\mathrm{H_3O^+}]^3}{D},\quad f_1 = \frac{K_{1a}[\mathrm{H_3O^+}]^2}{D},\quad f_2 = \frac{K_{1a}K_{2a}[\mathrm{H_3O^+}]}{D},\quad f_3 = \frac{K_{1a}K_{2a}K_{3a}}{D}$$

$$D = K_{1a}K_{2a}K_{3a} + K_{1a}K_{2a}[\mathrm{H_3O^+}] + K_{1a}[\mathrm{H_3O^+}]^2 + [\mathrm{H_3O^+}]^3$$

**5 ball**

[Tarjimon izohi: manbada javobning bir qismi kesilib qolgan va son qiymatlari ko'rinmaydi (faqat 2.4 da f~3~ = 1.83 x 10^−6^ keltirilgan). Formulalar bo'yicha pH 7.00 da: f~0~ ≈ 8.15 x 10^−6^, f~1~ ≈ 0.62, f~2~ ≈ 0.38, f~3~ ≈ 1.8 x 10^−6^.]""")
shart('2.4', "Rux o'simliklar o'sishi uchun zarur mikroelement. O'simliklar ruxni faqat suvda eriydigan shaklda o'zlashtira oladi. pH = 7.0 bo'lgan tuproq suvida rux fosfat rux va fosfatning yagona manbai ekani aniqlandi. Eritmadagi [Zn^2+^] va [PO~4~^3−^] ionlari konsentratsiyasini hisoblang. Rux fosfatning K~sp~ qiymati 9.1 × 10^−33^.")
yechim('2.4', r"""Tuproq suvidagi Zn~3~(PO~4~)~2~ ning eruvchanligi S mol L^−1^ bo'lsin.

[Zn^2+^] = 3S — (1)

Turli fosfat zarrachalarining umumiy konsentratsiyasi = 2S mol L^−1^.

[PO~4~^3−^] = f~3~ × 2S — (1)

f~3~ ni 2.3 dagi munosabatdan aniqlash mumkin: pH = 7 uchun f~3~ = 1.83 x 10^−6^ — (1)

$$K_\mathrm{sp} = [\mathrm{Zn^{2+}}]^3[\mathrm{PO_4^{3-}}]^2$$

**5 ball**

[Tarjimon izohi: manbada yechimning davomi kesilib qolgan. Yuqoridagi munosabatlardan: K~sp~ = (3S)^3^(2f~3~S)^2^, S ≈ 3.0 x 10^−5^ M, [Zn^2+^] ≈ 9.1 x 10^−5^ M, [PO~4~^3−^] ≈ 1.1 x 10^−10^ M.]""")

# 3-masala
shart('3.1', """Sistema entropiyasi (ΔS~sys~) va atrof-muhit entropiyasi (ΔS~sur~) o'zgarishi uchun to'g'ri variantni tanlang:

- (a) ΔS~sys~ > 0, ΔS~sur~ = 0
- (b) ΔS~sys~ < 0, ΔS~sur~ > 0
- (c) ΔS~sys~ > 0, ΔS~sur~ < 0
- (d) ΔS~sys~ = 0, ΔS~sur~ = 0""")
yechim('3.1', "**(c)** ΔS~sys~ > 0, ΔS~sur~ < 0\n\n**1 ball**")
shart('3.4', "Koinot entropiyasining o'zgarishini hisoblang. Javobingiz termodinamikaning ikkinchi qonuniga mos keladimi?")
yechim('3.4', "ΔS~uni~ = ΔS~sys~ + ΔS~sur~ = 20.5 J K^−1^ — (0.5)\n\nIkkinchi qonunga mos keladi: **Ha** — (0.5)")
yechim('3.3', r"""q = p~ext~ ΔV — (0.5)

$$\Delta S_\mathrm{sur} = -\frac{q}{T} = -6.94\ \mathrm{J\,K^{-1}} \quad (1)$$

**1.5 ball**""")
for r in ('3.5', '3.6'):
    yechim(r, ("**(b)** u suyuq fazadan o'tmasdan qattiq fazaga o'tadi." if r == '3.5' else "**(a)** u avval suyuq fazaga, so'ng qattiq fazaga o'tadi.") + "\n\n**0.5 ball**")
shart('3.5', """Boshlang'ich bosimi 4.0 bar va harorati 10.0 °C bo'lgan CO~2~ gazi o'zgarmas bosimda sovitiladi. Bu jarayonda

- (a) u avval suyuq fazaga, so'ng qattiq fazaga o'tadi
- (b) u suyuq fazadan o'tmasdan qattiq fazaga o'tadi""")
shart('3.6', """Yuqoridagi (**3.5** dagi) bosim va haroratdan boshlab CO~2~ izotermik siqiladi. Bu jarayonda

- (a) u avval suyuq fazaga, so'ng qattiq fazaga o'tadi
- (b) u suyuq fazadan o'tmasdan qattiq fazaga o'tadi""")
shart('3.8', """Organik sintezda keng qo'llanadigan CO gazini CO~2~ gazini grafit bilan reaksiyaga kiritib olish mumkin: CO~2~(g) + C(grafit) ⇌ 2CO(g). Quyidagi ma'lumotlardan foydalanib, 298.15 K da muvozanat konstantasi birdan kichik ekanini ko'rsating.

| Modda (298.15 K) | ΔH°~f~, kJ mol^−1^ | S°, J K^−1^ mol^−1^ |
|---|---|---|
| CO~2~(g) | −393.51 | 213.79 |
| CO(g) | −110.53 | 197.66 |
| C (grafit) | — | 5.74 |""")
yechim('3.8', "ΔH° = 172.45 kJ mol^−1^ — (0.5)\n\nΔS° = 176 J K^−1^ mol^−1^ — (0.5)\n\nΔG° = ΔH° − TΔS° = 120 kJ mol^−1^ — (1)\n\nΔG° > 0 bo'lishi K < 1 ekanini bildiradi — (0.5)\n\n**2.5 ball**")
almash('3.9', 'shart', "Reaksiyaning muvozanat", "**3.8** dagi reaksiyaning muvozanat")

# 4-masala
shart('4.2', "Monatsit namunasidagi ^206^Pb/^238^U izotop atomlari nisbatini baholang.")
yechim('4.2', r"""Izlanayotgan nisbat x bo'lsin:

$$x = e^{+0.693t/t_{1/2}} - 1$$

bunda t = 2.01 × 10^9^ yil (monatsit mineralining yoshi), t~1/2~ = 4.47 × 10^9^ yil (^238^U).

**2 ball**

[Tarjimon izohi: x ning son qiymati manbada ko'rsatilmagan; shu formuladan x ≈ 0.366.]""")
shart('4.4', """Yangi tayyorlangan radiokimyoviy toza ^101^Mo namunasida dastlab 5000 ta ^101^Mo atomi bor. 14.6 min dan so'ng namunada quyidagi atomlardan nechtadan bo'ladi?

(i) ^101^Mo; (ii) ^101^Tc; (iii) ^101^Ru""")
yechim('4.4', r"""(i) Bir yarim yemirilish davridan so'ng ^101^Mo atomlari soni: N~1~ = 2500 — (0.5)

(ii) ^101^Tc atomlari soni:

$$N_2 = \frac{\lambda_1 N_0}{\lambda_2 - \lambda_1}\left(e^{-\lambda_1 t} - e^{-\lambda_2 t}\right)$$

N~0~ = 5000; $\lambda_1 = \dfrac{0.693}{14.6}$ min^−1^, $\lambda_2 = \dfrac{0.693}{14.3}$ min^−1^.

**2 ball**

N~2~ va N~3~ javoblarida 3 % farqqa ruxsat beriladi.

[Tarjimon izohi: N~2~ va N~3~ ning son qiymatlari manbada kesilib qolgan. Formuladan N~2~ ≈ 1720, N~3~ = 5000 − N~1~ − N~2~ ≈ 780.]""")

# 5-masala
ochir('5.5', 'kontekst', "*33-IChO, 5-masala*")
shart('5.8', """Xlor dioksid natriy gidroksid bilan quyida ko'rsatilgandek reaksiyaga kirishadi:

( ) ClO~2~ + ( ) NaOH → ( ) [X] + ( ) [Y] + H~2~O

X va Y mahsulotlarni (ikkalasi ham xlor saqlaydi) aniqlang va tenglamani tenglashtiring.""")
shart('5.11', """Berilgan anion uchun NaCl turidagi tuzilish grafigi r~+~/r~−~ ning kichik qiymatlarida gorizontal holga keladi, chunki:

- (a) yoq diagonali bo'ylab kation–kation tegishadi
- (b) yoq diagonali bo'ylab anion–anion tegishadi
- (c) yacheyka qirrasi bo'ylab kation–anion tegishadi""")
yechim('5.11', "**(b)** yoq diagonali bo'ylab anion–anion tegishadi.\n\n**1 ball**")
shart('5.12', "LiBr, NaBr va RbBr galogenidlaridan qaysi biri harorat va/yoki bosim o'zgarganda NaCl turidagi tuzilishdan CsCl turidagi tuzilishga faza o'tishiga uchrashi ehtimoli bor? (Radiuslar nisbati jadvali 5.11 oldida berilgan.)")
shart('5.15', """KCl panjarasidagi K^+^ ionining 2- va 3-yaqin qo'shnilari haqida so'ralgan ma'lumotlarni quyidagi jadvalda ko'rsating (a = 628 pm).

| | Soni | Zaryad ishorasi | Masofa (pm) |
|---|---|---|---|
| 2-yaqin qo'shnilar | | | |
| 3-yaqin qo'shnilar | | | |""")
yechim('5.15', """| | Soni | Zaryad ishorasi | Masofa (pm) |
|---|---|---|---|
| 2-yaqin qo'shnilar | 12 | + | 444 |
| 3-yaqin qo'shnilar | 8 | − | 544 |

**3 ball**""")
qosh('5.16', 'yechim', "[Tarjimon izohi: sin θ = 0.212 dan θ ≈ 12.3° chiqadi.]")

# 6-masala
shart('6.1', """Zingeron FeCl~3~ va 2,4-DNF (2,4-dinitrofenilgidrazin) sinamalarida musbat natija beradi. U Tollens reaktivi bilan reaksiyaga kirishmaydi. Demak, Zingeron quyidagi qaysi funksional guruhlarni saqlaydi?

- (a) spirt gidroksili
- (b) aldegid karbonili
- (c) keton karbonili
- (d) fenol gidroksili
- (e) murakkab efir
- (f) alkoksil
- (g) to'yinmaganlik""")
yechim('6.1', "**(c)** keton karbonili va **(d)** fenol gidroksili.\n\n**2 ball**")
shart('6.2', "Yuqoridagi ma'lumotlardan quyidagilarni aniqlang: (i) Zingerondagi yon zanjir; (ii) aromatik halqadagi o'rinbosarlar; (iii) o'rinbosarlarning halqadagi nisbiy holati.")
shart('6.4', r"""Zingeron sintezining quyidagi reaksiyalar ketma-ketligini to'ldiring (**A**, **B** va **C** tuzilishlarini aniqlang):

**A** + **B** (C~3~H~6~O) → (suvli NaOH) → **C** → (H~2~/katalizator) → Zingeron (C~11~H~14~O~3~)""")
yechim('6.4', "‹y13›\n\n*Rasmda: **A** (aldegid) + **B** (C~3~H~6~O), suvli NaOH → **C**; H~2~/katalizator → Zingeron.*\n\nC ni Zingerondan keltirib chiqarish: 1 ball; A va B ni C dan keltirib chiqarish: 2 ball. **3 ball**")
shart('6.5', r"""Zingeronni quyidagi reaksiyalar ketma-ketligi orqali osongina Gingerolga aylantirish mumkin:

$$\underset{\mathrm{(C_{11}H_{14}O_3)}}{\text{Zingeron}} \xrightarrow[\text{(ii) LDA},\ -78^\circ\mathrm{C}]{\text{(i) Me}_3\text{SiCl / (Me}_3\text{Si)}_2\text{NH}} \mathbf{D} \xrightarrow[\text{(ii) H}_2\text{O / H}^+]{\text{(i) geksanal}} \underset{\mathrm{(C_{17}H_{26}O_4)}}{\text{Gingerol}}$$

Izohlar: (1) Me~3~SiCl / (Me~3~Si)~2~NH OH ni OSiMe~3~ ga aylantirish uchun ishlatiladi; SiMe~3~ guruhini kislotali gidroliz bilan olib tashlash mumkin. (2) LDA — litiy diizopropilamid, kuchli, fazoviy jihatdan juda to'silgan, nukleofil bo'lmagan asos.

i. **D** ning tuzilishini chizing.

ii. Gingerolning tuzilishini chizing.

iii. Gingerol R enantiomerining Fisher proyeksiyasini to'ldiring.

iv. Shu ketma-ketlikda Gingerolning boshqa bir struktura izomeri (**E**) ham taxminan 2–3% hosil bo'ladi. **E** ning ehtimoliy tuzilishini chizing.

v. **E** birikma qanday holda hosil bo'ladi?

- (a) enantiomerlar jufti
- (b) diastereomerlar aralashmasi
- (c) enantiomerlar jufti va mezo-izomer aralashmasi

vi. Gingerol (C~17~H~26~O~4~) kuchsiz kislota (masalan, KHSO~4~) bilan qizdirilganda Shogaol (C~17~H~24~O~3~) hosil bo'ladi. Shogaolning tuzilishini chizing.""")
yechim('6.5', """i. **D**:

‹y14›

LDA, −78 °C dan xulosa: 2 ball; faqat LDA ning asos ekanligidan xulosa: 1 ball. **2 ball**

ii. Gingerol:

‹y15›

Geksanalning yon zanjirga birikishi: 1 ball. **2 ball**

iii. (R)-Gingerolning Fisher proyeksiyasi:

‹y16›

**1 ball**

iv. **E**:

‹y17›

Pozitsion izomer tushunchasi: 1 ball. **1 ball**

v. **(b)** diastereomerlar aralashmasi. **1 ball**

vi. Shogaol:

‹y18›

Degidratlanishning asosli ko'rsatilishi: 1 ball. **1 ball**""")
shart('6.6', """Kurkuma (*Curcuma longa*) — hind taomlarida keng qo'llaniladigan ziravor. U Ayurveda dori shakllarida ham ishlatiladi. Kurkumaning faol moddasi kurkumin (C~21~H~20~O~6~) tuzilishi jihatidan Gingerolga o'xshash. U keto–enol tautomeriyasini namoyon qiladi. Kurkumin kurkumaning sariq rangi va ehtimol achchiq ta'mi uchun ham javobgar.

Kurkumin keto shaklining ^1^H YaMR spektrida Gingerolnikiga o'xshash aromatik signallar kuzatiladi. Shuningdek, δ 3.5 atrofida singlet (2H) va δ 6–7 sohasida J = 16 Hz li ikkita dublet (har biri 2H) bor. Uni IKKI mol **A** (6.4 ga qarang) ni bir mol pentan-2,4-dion bilan kondensatlab sintez qilish mumkin.

i. Kurkuminning stereokimyoviy tuzilishini chizing.

ii. Kurkuminning enol shakli tuzilishini chizing.

iii. Kurkumin sariq rangli, chunki unda:

- (a) fenil halqasi bor
- (b) karbonil guruhi bor
- (c) kengaygan qo'shbog'lar tizimi (konyugatsiya) bor
- (d) gidroksil guruhi bor""")
yechim('6.6', """i.

‹y19›

YaMR dan xulosa: COCH~2~CO: 0.5 ball; C=C: 0.5 ball; *trans* stereokimyo: 1 ball; dion bilan kondensatsiya: 1 ball. **3 ball**

ii.

‹y20›

**1 ball**

iii. **(c)** kengaygan qo'shbog'lar tizimi (konyugatsiya) bor. **1 ball**""")

# 7-masala
shart('7.1', """To'liq cho'zilgan konformatsiyadagi geksapeptidning uchlari orasidagi masofa taxminan:

- (a) 10 Å
- (b) 15 Å
- (c) 20 Å
- (d) 25 Å""")
yechim('7.1', "**(c)** 20 Å\n\n**1 ball**")
shart('7.2', """Quyidagi geksapeptid α-spiral konformatsiyasida deb faraz qilib, kislorod atomi va u bilan vodorod bog' hosil qilgan amid NH orasiga birlashtiruvchi strelka chizing (qoldiqlar N-uchidan 1–6 deb raqamlangan):

H~3~N^+^–CH(R~1~)–CO–NH–CH(R~2~)–CO–NH–CH(R~3~)–CO–NH–CH(R~4~)–CO–NH–CH(R~5~)–CO–NH–CH(R~6~)–COO^−^""")
yechim('7.2', "‹y22›\n\nIstalgan to'g'ri javob uchun 1 ball; har qanday noto'g'ri bog'lanish uchun 0. **1 ball**")
almash('7.3', 'shart', "ko'rsating.", "ko'rsating.\n\n**A:** CH~3~CONH–Lys–Ser–Leu–Phe–Glu–Arg–COOCH~3~\n\n**B:** CH~3~CONH–Lys–Ser–Leu–Phe–Arg–Glu–COOCH~3~")
qosh('7.6', 'kontekst', "*Rasmda mexanizmning asosiy bosqichlari ko'rsatilgan; oxirida gidroliz natijasida β-laktam halqasi ochilgan mahsulot ajraladi va ferment serini (Enz–Ser–OH) tiklanadi.*")
shart('7.7', """Shunday o'lchamdagi oqsilda aminokislota qoldiqlarining taxminiy soni:

- (a) 100
- (b) 150
- (c) 275
- (d) 375""")
yechim('7.7', "**(c)** 275\n\n**1 ball**")
shart('7.8', """Faol markazini xaritalash uchun β-laktamaza o'ziga xos ferment — tripsin yordamida gidrolizlandi. Natijada faol markaz serinini saqlagan P1 geksapeptidi hosil bo'ldi. Aminokislota tahlili quyidagilar ekvimolyar nisbatda ekanini ko'rsatdi: Glu, Leu, Lys, Met, Phe va Ser.

P1 ga Edman reagenti (fenil izotiosianat) bilan ishlov berilganda fenilalaninning feniltiogidantoin (PTH) hosilasi va P2 peptidi hosil bo'ldi.

P1 ga sianogen bromid (CNBr) bilan ishlov berilganda kislotali P3 tetrapeptidi va P4 dipeptidi olindi.

P2 ga 1-ftor-2,4-dinitrobenzol bilan ishlov berib, so'ng to'liq gidrolizlanganda N-2,4-dinitrofenil-Glu hosil bo'ldi.

P1, P2 va P3 faol markaz serinini saqlaydi.

Yuqoridagi ma'lumotlardan P1, P2, P3 va P4 ning aminokislota ketma-ketligini aniqlang.""")
yechim('7.8', """| Peptid | Ketma-ketlik |
|---|---|
| P1 | Phe – Glu – Ser – Met – Leu – Lys |
| P2 | Glu – Ser – Met – Leu – Lys |
| P3 | Phe – Glu – Ser – Hms/Met |
| P4 | Leu – Lys |

Hms = 1; Met = 0.5

**4 ball**""")
shart('7.9', """P3 ning molekulyar massasini massa birliklarida (Da) hisoblang. Aminokislotalarning molekulyar massalari (Da): Glu 147, Hms (gomoserin) 119, Leu 131, Met 149, Lys 146, Phe 165, Arg 174, Ser 105.""")
shart('7.10', "β-Laktamazaning faol markazi katalitik serin OH guruhini g'ayrioddiy faol nukleofilga aylantiradigan noyob mikromuhit yaratadi. β-Laktamaza katalizlaydigan reaksiyaning birinchi tartibli tezlik konstantasi 350 s^−1^. Eritmadagi erkin serin OH (1M da) bilan penitsillin gidrolizi uchun psevdobirinchi tartibli tezlik konstantasi 0.5 s^−1^.\n\nYuqoridagi ma'lumotlardan ferment faol markazidagi ushbu nukleofilning effektiv konsentratsiyasini hisoblang.")
yechim('7.10', "350 / 0.5 = **700 M**\n\n**1 ball**")
shart('7.11', """β-Laktamaza faol markaziga bog'lanish uchun penitsillin bilan raqobatlashadigan molekula fermentni ingibirlashi mumkin. Uchta turli ingibitor uchun ingibitor–laktamaza kompleksining dissotsilanish konstantalari (K~D~) quyida berilgan:

| Ingibitor | K~D~ |
|---|---|
| A | 2.0 x 10^−3^ |
| B | 1.0 x 10^−6^ |
| C | 5.0 x 10^−9^ |

Ushbu ingibitorlardan qaysi biri penitsillinni β-laktamazadan himoya qilishda eng samarali ekanini ko'rsating.""")
yechim('7.11', "**C** (K~D~ eng kichik — fermentga eng mustahkam bog'lanadi).\n\n**1 ball**")
qosh('7.12', 'shart', "Ingibitor:\n\n{{smi:O=C1CCN1c1ccc(C(=O)[O-])cc1CBr|Ingibitor}}")
