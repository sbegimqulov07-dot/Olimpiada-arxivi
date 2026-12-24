ulush({1: 5, 2: 5, 3: 9, 4: 4, 5: 6.5, 6: 7, 7: 8, 8: 8, 9: 7.5})

yechim('1.5.1', r"""Kub uchun $L_x = L_y = L_z = L$, shuning uchun
$$E = \dfrac{h^2\,(n_x^2+n_y^2+n_z^2)}{8mL^2}$$

$E_{111} = \dfrac{3h^2}{8mL^2}$ — *1 ball*

$E_{112} = E_{121} = E_{211} = \dfrac{6h^2}{8mL^2}$ — *1 ball*

$E_{122} = E_{212} = E_{221} = \dfrac{9h^2}{8mL^2}$ — *1 ball*""")
yechim('1.5.2', r"""$E_{111}$ — faqat bitta holat.

$E_{112}$ — uch karra aynigan ($n_x$, $n_y$ yoki $n_z$ dan biri 2 ga teng).

$E_{122}$ — uch karra aynigan ($n_x$, $n_y$ yoki $n_z$ dan biri 1 ga teng).

$E_{222} = \dfrac{12h^2}{8mL^2}$ — bitta holat.

‹y1›

*Rasmda: kub qutining energiya diagrammasi ("Cubic box" — kub quti, "Energy" — energiya). Jami 4 ball.*""")

yechim('2.1a', r"""| | N~2~O~4~ | ⇌ 2NO~2~ |
|---|---|---|
| Boshlang'ich mol soni | 1 | 0 |
| Muvozanatda | 1 − x | 2x |

$n_\mathrm{jami} = 1 + x = \dfrac{PV}{RT} = \dfrac{1.190\cdot10^5\cdot 24.44\cdot10^{-3}}{8.3145\cdot 298} = 1.174$ mol, demak x = 0.174 mol — *4 ball*

$P_{\mathrm{N_2O_4}} = \dfrac{1-x}{1+x}P = 0.837$ bar, $P_{\mathrm{NO_2}} = \dfrac{2x}{1+x}P = 0.353$ bar

$K_{298} = \dfrac{(0.353)^2}{0.837} = 0.1489$

$\Delta G^\circ_{298} = -RT\ln K = -8.3145\cdot298\cdot\ln 0.1489 = 4.72$ kJ mol^−1^ — *4 ball*

348 K uchun: $1 + x = \dfrac{1.886\cdot10^5\cdot 24.44\cdot10^{-3}}{8.3145\cdot 348} = 1.593$, x = 0.593 mol

$P_{\mathrm{N_2O_4}} = 0.482$ bar, $P_{\mathrm{NO_2}} = 1.404$ bar, $K_{348} = 4.0897$

$\Delta G^\circ_{348} = -8.3145\cdot348\cdot\ln 4.0897 = -4.07$ kJ mol^−1^ — *4 ball*""")
yechim('2.1b', r"""$\Delta G^\circ_{348} = -4.07 = \Delta H^\circ - 348\,\Delta S^\circ$ (1)

$\Delta G^\circ_{298} = 4.72 = \Delta H^\circ - 298\,\Delta S^\circ$ (2)

(2) − (1): **ΔS° = 0.176 kJ mol^−1^ K^−1^** — *4 ball*

**ΔH° = 4.72 + 298 · 0.176 = 57.2 kJ mol^−1^** — *4 ball*""")
kes('2.3', 'yechim', "(i) 3-bosqichda gaz", "**Yechim.**")
ochir('2.3', 'yechim', "Nazariy 3-masala (umumiy balning 9.0 %i)")

almash('3.2a', 'kontekst', "‹m3 b15›", r"$$\Delta H_\mathrm{lat} = U_\mathrm{lat} + nRT$$")
qosh('3.2b', 'yechim', r"$$U_\mathrm{lat}(\mathrm{Ag^{II}O}) = U_\mathrm{lat}(\mathrm{Cu^{II}O})\left(\dfrac{V_m(\mathrm{Cu^{II}O})}{V_m(\mathrm{Ag^{II}O})}\right)^{1/3} = 4157.5\left(\dfrac{0.02030}{0.02803}\right)^{1/3} = 3733.6\ \mathrm{kJ\,mol^{-1}}$$")
ochir('3.4c', 'yechim', "Nazariy 4-masala (umumiy balning 4.0 %i)")

# 4.1b savoli va jadval keyingi punkt kontekstiga tushib qolgan
shart('4.1b', """[PtCl~3~C~2~H~4~]^−^ anionining mass-spektrometriyasi massa sonlari 325–337 bo'lgan va turli intensivlikdagi bitta cho'qqilar to'plamini ko'rsatadi. Quyida berilgan ma'lumotlardan foydalanib, eng ko'p tarqalgan izotoplardan tashkil topgan anionning massa sonini hisoblang.

| Izotop | ^192^Pt | ^194^Pt | ^195^Pt | ^196^Pt | ^198^Pt | ^35^Cl | ^37^Cl | ^12^C | ^13^C | ^1^H |
|---|---|---|---|---|---|---|---|---|---|---|
| Tabiiy tarqalganligi, % | 0.8 | 32.9 | 33.8 | 25.3 | 7.2 | 75.8 | 24.2 | 98.9 | 1.1 | 99.99 |""")
kes('4.2a', 'kontekst', "Quyida berilgan ma'lumotlardan", "Zeyze tuzi anionining ba'zi")
yechim('4.1b', "Eng ko'p tarqalgan izotoplar: ^195^Pt, ^35^Cl, ^12^C, ^1^H.\n\n195 + 3·35 + 2·12 + 4·1 = **328** — *1 ball*")
yechim('4.3b', "‹y5›\n\n*Rasmda: B–G tuzilishlari; har biri uchun 1 ball.*")
yechim('4.3c', "| Tuzilish | D | F |\n|---|---|---|\n| Harakatlantiruvchi kuch(lar) | i | iii va iv |\n| Ball | 2 | 2 |")
ochir('5.4', 'yechim', "| Nazariy | Kod: | Savol | 6a | 6b | 6c | 6d | 6e | Jami |\n|---|---|---|---|---|---|---|---|---|\n| 6-masala | Tekshiruvchi | Ball | 6 | 8 | 4 | 12 | 2 | 32 |\n| Jami ballning 7.0 % i | | Baho | | | | | | |")

# 6-masala
almash('6a', 'shart', "(Xohlasangiz, katakli maydonlardan foydalaning.)", "Tartiblarni butun son deb hisoblang.")
yechim('6a', """- [ArCl] bo'yicha tartib = 1
- [NiLL'] bo'yicha tartib = 1
- [L'] bo'yicha tartib = −1

*Jami 6 ball.*""")
kes('6b', 'kontekst', "Reaktivlarga nisbatan tartiblarni", "[L'] bo'yicha tartib =")
ochir('6b', 'kontekst', "[L'] bo'yicha tartib =")
qosh('6b', 'shart', r"""$$\mathrm{NiLL' \;\underset{k_{-1}}{\overset{k_1}{\rightleftharpoons}}\; NiL + L'}\qquad(1)$$
$$\mathrm{NiL + ArCl \;\overset{k_2}{\longrightarrow}\; NiL(Ar)Cl}\qquad(2)$$

Statsionar holat yaqinlashuvidan foydalanib, [NiL(Ar)Cl] hosil bo'lishining tezlik tenglamasi ifodasini keltirib chiqaring.""")
kes('6c', 'kontekst', "‹m9 b32›", "Umumiy reaksiyaning keyingi bosqichlarida")
almash('6c', 'shart', "(Xohlasangiz, katakli maydonlardan foydalaning.)", "")
yechim('6b', r"""[NiL] uchun statsionar holat:
$$\mathrm{[NiL]} = \dfrac{k_1[\mathrm{NiLL'}]}{k_{-1}[\mathrm{L'}] + k_2[\mathrm{ArCl}]}$$
$$\text{tezlik} = \dfrac{k_1k_2[\mathrm{NiLL'}][\mathrm{ArCl}]}{k_{-1}[\mathrm{L'}]+k_2[\mathrm{ArCl}]}$$

*Jami 8 ball: [NiL] uchun 4 ball, tezlik uchun 4 ball.*

*[Tarjimon izohi: manbada "oxidation addition" deb yozilgan; to'g'risi "oxidative addition" — oksidlovchi birikish.]*""")
yechim('6c', """- [NaO^t^Bu] bo'yicha tartib = 0 — *2 ball*
- [RNH~2~] bo'yicha tartib = 0 — *2 ball*""")
ochir('6e', 'yechim', "| Nazariy | Kod: | Savol | 7a | 7b | 7c | 7d | 7e | 7f | Jami |\n|---|---|---|---|---|---|---|---|---|---|\n| 7-masala | Tekshiruvchi | Ball | 12 | 8 | 8 | 12 | 12 | 12 | 64 |\n| Jami ballning 8.0 % i | | Baho | | | | | | | |")

# 7-masala: sxemalar
almash(7, 'kirish', "‹m11 b38›", "‹y10›")
qosh('7a', 'shart', "‹y11›")
qosh('7b', 'kontekst', "‹y12›")
qosh('7c', 'kontekst', "‹y13›")
qosh('7d', 'kontekst', "‹y14›")
qosh('7e', 'kontekst', "‹y15›")
ochir('7f', 'kontekst', "‹m12 b41›")
almash('7f', 'kontekst', "*Rasmdagi yozuvlar: L →", "*Sxema: L →")
ochir('7f', 'yechim', "| Nazariy | Kod: | Savol | 8a | 8b | 8c | 8d | Jami |\n|---|---|---|---|---|---|---|---|\n| 8-masala | Tekshiruvchi | Ball | 15 | 2 | 12 | 10 | 39 |\n| Jami ballning 8.0 % i | | Baho | | | | | |")

# 8-masala
yechim('8a', """‹y209›

*Y~1~ va Y~2~ (har biri 1 ball); Y~3~ = CH~3~OH (2 ball).*

A: {{smi:OC(=O)C1=CC(O)C(O)C(O)C1|A — C7H10O5}}

B:

‹y210›

C va D:

‹y18›

*A va B uchun 2 balldan, C uchun 3 ball, D uchun 4 ball (B ning ochiq shakli ham qabul qilinadi). D rasmidagi COOH yozuvi asl hujjatda ham qisman kesilgan.*""")
ochir('8b', 'kontekst', "‹m14 b43›")
ochir('8b', 'kontekst', "*Rasmdagi yozuvlar: anetol tuzilishi.*")
yechim('8b', "^1^H YaMR ma'lumotlariga ko'ra faqat **v** tasdiq: E da anetoldagidek ikkita *trans* etilen protoni yo'q — *2 ball*")
kes('8c', 'kontekst', "Yuqoridagi tasdiqlardan birini tanlang:", "150 °C da bir necha soat")
qosh('8c', 'kontekst', "‹y21›")
ochir('8d', 'shart', "| H | I |\n|---|---|\n|  |  |\n| J | K |\n|---|---|\n|  |  |")
qosh('8d', 'kontekst', "‹y22›")
yechim('8d', "‹y212›\n\n*H va I — 2 balldan, J va K — 3 balldan.*")

# 9-masala
qosh(9, 'kirish', "‹y25›")
ochir('9a', 'shart', "| A | B | C |\n|---|---|---|\n|  |  |  |")
ochir('9c', 'shart', "| E | F |\n|---|---|\n|  |  |")
yechim('9f', """i) Molekulyar formulasi turlicha: masalan H~1~ va H~3~ (3 ball).

ii) Konstitutsion izomerlar: masalan H~1~ va H~5~ (3 ball).

iii) Stereoizomerlar: masalan H~5~ va H~7~ (3 ball).

‹y29›""")

# Yechimdagi bir ustunga siqilgan rasm jadvallarini ixchamlash
almash(7, 'kirish', "*Rasmdagi yozuvlar: Artemisia annua o'simligi va artemisinin tuzilishi.*", "")
yechim('7a', "‹y202›\n\n*A uchun 4 ball (stereokimyo noto'g'ri bo'lsa 2 ball); B uchun 4 ball; C uchun 4 ball.*")
yechim('7b', "**C** kislota C~3~ xiral markazida epimer bo'lgan **D** va **E** yodlaktonlarga aylanadi.\n\n‹y203›\n\n*Chapda D, o'ngda E; har biri 4 ball.*")
yechim('7c', "Alkillangan **F** lakton ma'lum bo'lgani uchun **X** — metilvinilketon; **H** — **D** ning qaytarilgan mahsuloti.\n\n‹y204›\n\n*X uchun 2 ball; H uchun 6 ball.*")
yechim('7d', "**F** ning keto guruhi etanditiol va BF~3~·Et~2~O bilan **I** va asosiy izomer **J** tioketal laktonlarini beradi.\n\n‹y205›\n\n*I va J har biri 6 ball (almashtirilgan bo'lsa 3 balldan).*")
yechim('7e', "**J** ni gidrolizlab, eterifikatsiyalash **K** ni beradi; **K** ning PCC bilan oksidlanishi keto efir **L** ni hosil qiladi.\n\n‹y206›\n\n*K va L har biri 6 ball.*")
yechim('7f', "**L** ning Wittig reaksiyasi metil vinil efir **M** ni, tioketal himoyasini olib tashlash **N** ni beradi.\n\n‹y207›\n\n*M va N har biri 6 ball.*")
yechim('8c', "‹y211›\n\n*E va F — 4-(4-metoksifenil)-3-metil-1,2,5-oksadiazol N-oksidining ikki izomeri; G — shu furazanning N-oksidsiz shakli. Har biri 4 ball.*")
yechim('9a', "‹y214›\n\n*A — metil 4-aminobenzoat; B — 4-aminobenzogidrazid; C — 5-[4-(3,3-dimetiltioureido)fenil]-1,3,4-oksadiazol-2-tiol. A va B 2 balldan, C 4 ball.*\n\n*[Tarjimon izohi: rasmda B uchun «CO~2~NHNH~2~» bosmaxato; to'g'risi CONHNH~2~.]*")
yechim('9c', "‹y215›\n\n*E — 4-R-fenil tiosemikarbazid (2 ball); F — 5-(4-R-fenilamino)-1,3,4-tiadiazol-2-tiol (4 ball).*")
yechim('9e', "‹y216›\n\n*G — N-(4-R-fenil)-N'-(2-gidroksietil)tiomochevina (2 ball).*")
