ulush(None)   # manbada foiz yo'q, faqat masala ballari

kirish(1, """Peter fevral oyidagi 18 yoshlik tug'ilgan kuni bazmi uchun ota-onasining bog'idagi uychani sun'iy plyajli suzish havzasiga aylantirmoqchi. Suv va uyni isitish xarajatlarini chamalash uchun Peter tabiiy gazning tarkibi va narxi haqida ma'lumot oladi.

**1-jadval: Tabiiy gaz tarkibi**

| Kimyoviy modda | mol ulushi x | Δ~f~H^0^ (kJ mol^−1^) | S^0^ (J mol^−1^ K^−1^) | C~p~^0^ (J mol^−1^ K^−1^) |
|---|---|---|---|---|
| CO~2~ (g) | 0.0024 | −393.5 | 213.8 | 37.1 |
| N~2~ (g) | 0.0134 | 0.0 | 191.6 | 29.1 |
| CH~4~ (g) | 0.9732 | −74.6 | 186.3 | 35.7 |
| C~2~H~6~ (g) | 0.0110 | −84.0 | 229.2 | 52.5 |
| H~2~O (l) | - | −285.8 | 70.0 | 75.3 |
| H~2~O (g) | - | −241.8 | 188.8 | 33.6 |
| O~2~ (g) | - | 0.0 | 205.2 | 29.4 |""")
qosh('1.1', 'shart', "\n\n*Barcha mahsulotlar gaz holida deb faraz qilib, yuqoridagi tenglamalar bo'yicha metan va etan yonishining standart sharoitdagi (1.013·10^5^ Pa, 25.0°C) reaksiya entalpiyasi, reaksiya entropiyasi va Gibbs energiyasini hisoblang.*\n\nTabiiy gazning termodinamik xossalari va tarkibi 1-jadvalda keltirilgan.")
kontekst('1.2', '')
qosh('1.2', 'shart', "\n\n*PUC ma'lumotiga ko'ra, barcha mahsulotlar gaz holida bo'lsa, yonish energiyasi 1 m^3^ tabiiy gazga 9.981 kWh ni tashkil etadi. Bu qiymat b) bandida siz olgan qiymatdan necha foizga farq qiladi?*")
ochir('1.3', 'kontekst', "*PUC ma'lumotiga ko'ra, barcha mahsulotlar gaz holida bo'lsa, yonish energiyasi 1 m^3^ tabiiy gazga 9.981 kWh ni tashkil etadi. Bu qiymat b) bandida siz olgan qiymatdan necha foizga farq qiladi?*")
qosh('1.4', 'shart', r"""

**Tenglama:**

$$J = E\cdot(A\cdot\Delta t)^{-1} = \lambda_{\text{devor}}\cdot\Delta T\cdot d^{-1}$$

bu yerda J — birlik yuza A va vaqt Δt ga to'g'ri keladigan, harorat gradiyenti bo'ylab (devorga tik yo'nalishda) o'tuvchi energiya E oqimi; d — devor qalinligi; λ~devor~ — issiqlik o'tkazuvchanlik; ΔT — uy ichi va tashqarisi orasidagi haroratlar farqi.""")
qosh('1.5', 'shart', "\n\n*Tabiiy gazdan yoki elektr energiyasidan foydalanilganda xarajatlar qancha bo'ladi? Hisob-kitoblarda PUC bergan qiymatlardan foydalaning va elektr isitgichning foydali ish koeffitsientini 100% deb oling.*")

shart('2.2', """*λ-zondga oid quyidagi fikrlarning har biri uchun "to'g'ri", "noto'g'ri" yoki "xulosa qilib bo'lmaydi" ni belgilang.*

1. Agar λ qiymati λ-oyna oralig'ida bo'lsa, uch yo'lli katalitik neytralizatorda uglerod monoksid va uglevodorodlar oksidlanishi mumkin.
2. λ > 1 bo'lganda uch yo'lli katalitik neytralizatorda uglerod monoksid va uglevodorodlar oksidlanishi mumkin.
3. λ < 0.975 bo'lganda azot oksidlari yomon qaytarilishi mumkin.""")
qosh('2.3c', 'shart', "\n\n*Yuqorida berilgan Langmuir izotermasi o'rinli deb faraz qilib, gazning past va yuqori bosimlarida parchalanish reaksiyasining tartibini ko'rsating (mahsulotlar hisobga olinmaydi).*")
yechim('2.3c', r"""| | tartib | ball |
|---|---|---|
| past gaz bosimlarida | 1 | 1.5 |
| yuqori gaz bosimlarida | 0 | 1.5 |

$$r = k\cdot\theta = k\cdot\dfrac{K\cdot p}{1 + K\cdot p}$$

Past bosim: $p \ll 1/K \Rightarrow r = k\cdot K\cdot p$ — reaksiya tartibi 1.

Yuqori bosim: $p \gg 1/K \Rightarrow r = k$ — reaksiya tartibi 0.""")
kontekst('2.3d', '')
qosh('2.3d', 'shart', """

‹m4›

*Rasmdagi yozuvlar: "x axis" (x o'qi): p · (Pa)^−1^; "y axis" (y o'qi): p·V~a~^−1^ · (Pa cm^−3^)^−1^; V~a~ — adsorblangan gaz hajmi.*

*Agar Langmuir izotermasini qo'llash mumkin bo'lsa, metall yuzasini to'liq qoplash uchun zarur gaz hajmi V~a,max~ ni va K·V~a,max~ ko'paytmani aniqlang.*

*Ko'rsatma: θ = V~a~ / V~a,max~ deb oling.*""")
kontekst('2.4', r"""Yuza markazlari bir xil bo'lgan Pd yuzasida CO ning katalitik oksidlanishi quyidagicha boradi deb faraz qiling:

Birinchi bosqichda adsorblangan CO va adsorblangan O~2~ tez muvozanatda adsorblangan CO~2~ hosil qiladi:

$$\mathrm{CO\,(ads.) + 0.5\,O_2\,(ads.)} \underset{k_{-1}}{\overset{k_1}{\rightleftharpoons}} \mathrm{CO_2\,(ads.)}$$

So'ngra sekin boradigan ikkinchi bosqichda CO~2~ yuzadan desorblanadi:

$$\mathrm{CO_2\,(ads.)} \xrightarrow{k_2} \mathrm{CO_2\,(g)}$$""")

qosh('3.5a', 'shart', "\n\n*[r(Ca^+^) ≈ 120 pm (taxminiy), r(Cl^−^) ≈ 167 pm]*\n\nJavob variantlari:\n\n- NaCl\n- CsCl\n- ZnS\n- BN\n- xulosa qilib bo'lmaydi")
ochir('3.5b', 'kontekst', "*[r(Ca^+^) ≈ 120 pm (taxminiy), r(Cl^−^) ≈ 167 pm]*")
yechim('3.6', r"""2 CaCl → CaCl~2~ + Ca

∆H^0^ = ∆~f~H^0^(CaCl~2~) − 2 ∆~f~H^0^(CaCl) = −796.0 kJ mol^−1^ + 463.8 kJ mol^−1^ = −332.2 kJ mol^−1^ (1 ball)

Disproporsiyalanishga nisbatan barqarorlik: **yo'q** (1 ball).

[Tarjimon izohi: rasmiy javob varaqasida "disproportionation" qatorida "yo'q" belgilangan, sarlavha esa "disproporsiyalanishga barqarorlik". ∆H < 0, ya'ni CaCl barqaror emas va disproporsiyalanadi. Shuning uchun belgi "CaCl disproporsiyalanishga barqarormi? — yo'q" ma'nosida olingan; "disproporsiyalanadimi?" degan savolga esa javob "ha" bo'ladi.]""")

qosh('4.3', 'shart', "\n\n*Kuch konstantasi bilan bog' entalpiyasi orasida chiziqli proporsionallik bor deb faraz qilib, Z–H bog'ining kuch konstantasi k ni baholang.*\n\n*Shu ma'lumotlar asosida Z ning atom massasini aniqlang.*\n\n*Z ning kimyoviy belgisini keltiring.*")
yechim('4.2', r"""Ag~a~Y~b~S~0.5a+2b~ + b H~2~ → 0.5a Ag~2~S + b YS + b H~2~S

I) 10 g = n(Ag~a~Y~b~S~0.5a+2b~) · [a·107.87 + b·M(Y) + (0.5a + 2b)·32.07] g mol^−1^ (3 ball)

II) n(H~2~) = pV/(RT) = 100 kPa · 0.295·10^−3^ m^3^ / (8.314 J K^−1^ mol^−1^ · 400 K) = 8.871·10^−3^ mol; n(argirodit) = n(H~2~)/b (1 ball)

III) 11.88 = a·107.87 g mol^−1^ / (b·M(Y)), ya'ni a·107.87 g mol^−1^ = 11.88·b·M(Y) (1 ball)

I va II dan: b·1127 g mol^−1^ = a·107.87 g mol^−1^ + b·M(Y) + (0.5a + 2b)·32.07 g mol^−1^

III ni qo'yib:
$$b\cdot1127 = 11.88\,b\,M(\mathrm{Y}) + b\,M(\mathrm{Y}) + \left(0.5\cdot\frac{11.88\,b\,M(\mathrm{Y})}{107.87} + 2b\right)\cdot 32.07$$

**M(Y) = 72.57 g mol^−1^** (2 + 1 ball)

M(Y) ni III ga qo'yib: a : b = 8 : 1 (1 ball)

**Y — Ge; argiroditning eng oddiy formulasi Ag~8~GeS~6~.**""")

yechim('5.2', r"""∆G°' = −RT·ln K' (0.5 ball)

K' = e^−∆G°'/RT^ (0.5 ball) = e^−13800/(8.314·298.15)^ = **0.0038** (0.5 ball)

$$K' = \frac{c(\text{G6P})/(1\ \mathrm{mol\,L^{-1}})}{c(\text{glyukoza})/(1\ \mathrm{mol\,L^{-1}})\cdot c(\mathrm{HPO_4^{2-}})/(1\ \mathrm{mol\,L^{-1}})} \qquad (0.5)$$

c(glyukoza-6-fosfat) / c(glyukoza) = K' · c(HPO~4~^2−^)/(1 mol L^−1^) (0.5 ball) = 0.0038 · 0.00165 = **6.3·10^−6^** (0.5 ball)""")
qosh('5.4', 'shart', "*\n\n- U tananing entropiyasini kamaytirishga sarflanadi.\n- U tanadan suv molekulasining O–H bog'lari va karbonat angidrid molekulasining C=O bog'lari tarkibida chiqariladi.\n- U ATP hosil bo'lishida katalizator vazifasini bajaruvchi fermentlar holatini tiklashga sarflanadi.\n- U odam tanasini isitadi.")

yechim('6.2', """D1 (1 ball) va D2 (1 ball). Quyidagi tuzilishlar to'g'ri:

‹y19›

*Izoh: bu ikki birikma enantiomerlardir.*

[Tarjimon izohi: rasmiy yechimdagi birinchi chizmada D2 ning tuzilishi chizilmay qolgan, shuning uchun muqobil chizma keltirildi.]""")
ochir('6.3', 'kontekst', " (keyingi betga qarang)")
shart('6.4', """*Diels–Alder reaksiyasiga oid quyidagi fikrlarning har biri uchun "to'g'ri", "noto'g'ri" yoki "xulosa qilib bo'lmaydi" ni belgilang.*

1. Diels–Alder reaksiyasi qaytar.
2. Dastlabki reaksiyada B ning hosil bo'lishi termodinamik nazorat ostida.
3. B termodinamik jihatdan E dan barqarorroq.
4. E termodinamik jihatdan F dan beqarorroq.
5. G — B ning enantiomeri.
6. G termodinamik jihatdan F dan barqarorroq.

Ko'rsatma: bu savolga javob berish uchun 1–6 stereoizomerlardan qaysi biri E, F yoki G ga mos kelishini bilish shart emas.""")

shart('7.1', """*Guruhlarni Cahn–Ingold–Prelog (CIP) tizimi bo'yicha ustuvorligiga ko'ra tartiblang: har bir juftlikka < yoki > belgisini qo'ying (A < B — A ning ustuvorligi B nikidan past).*

1. –SCH~3~ va –P(CH~3~)~2~
2. 2-metiltetragidropiran-4-il va tetragidrofuran-3-il
3. –CCl~3~ va –CH~2~Br""")
qosh('7.2', 'shart', "\n\n*1 dagi har bir stereomarkazning o'rinbosarlarini ustuvorligiga ko'ra tartiblang va ularning absolyut konfiguratsiyasini (R yoki S) aniqlang.*")
kontekst('7.3', '‹m11›')
qosh('7.3', 'shart', "\n\n*1 ning Fischer proyeksiyasini chizing.*")
ochir('7.4', 'kontekst', "*1 ning Fischer proyeksiyasini chizing.*")
kes('7.3', 'yechim', " (yechimlar), 7~2~")
shart('7.5b', """*Izomerlarga oid quyidagi fikrlarning har biri uchun "to'g'ri" yoki "noto'g'ri" ni belgilang.*

1. 1 va 3 — stereoizomerlar.
2. 1 va 3 — enantiomerlar.
3. 1 va 3 — diastereomerlar.
4. 1 va 3 — konformatsion izomerlar.""")

kes('8.2', 'yechim', " (yechimlar), 8~2~")
kes('8.4', 'yechim', " (yechimlar), 8~3~")
shart('8.3', """*O'sayotgan kalsiy karbonat kristalli sirtiga polimerning qaysi bloki birikadi?*

- Poli(etilen oksid) bloki
- Poli(akril kislota) bloki""")
shart('7.2', "*1 dagi stereomarkazlarni yulduzcha (\\*) bilan belgilang.*\n\n*1 dagi har bir stereomarkazning o'rinbosarlarini ustuvorligiga ko'ra tartiblang va ularning absolyut konfiguratsiyasini (R yoki S) aniqlang.*")
