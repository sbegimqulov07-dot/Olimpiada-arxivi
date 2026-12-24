ulush({1: 7, 2: 7, 3: 8, 4: 9, 5: 7, 6: 7, 7: 8.5, 8: 6.5})

import re as _re
for _m in MS.values():
    _m['kirish_md'] = _re.sub(r'(Jami bahoning [\d.]+% i|### Karbashakar sintezi)\s*', '', _m['kirish_md'])

# 1-masala
kontekst('1d.i', r"""NO va H~2~ orasidagi reaksiya uchun quyidagi mexanizm taklif qilingan:

$$\mathrm{2\,NO(g)\ \overset{k_1}{\underset{k_{-1}}{\rightleftharpoons}}\ N_2O_2(g)}$$
$$\mathrm{N_2O_2(g) + H_2(g) \xrightarrow{k_2} N_2O(g) + H_2O(g)}$$""")
qosh('1d.ii', 'shart', r"""- $k_{-1} \ll k_2P_{H_2}$ bo'lsa
- $k_{-1} \gg k_2P_{H_2}$ bo'lsa
- $k_{-1} > k_2$ bo'lsa
- $k_1 > k_{-1}$ bo'lsa""")
yechim('1d.ii', r"""To'g'ri javob: $k_{-1} \gg k_2P_{H_2}$. Bunda maxrajdagi $k_2P_{H_2}$ hadini hisobga olmasa bo'ladi va tezlik qonuni $\dfrac{k_1k_2}{k_{-1}}(P_{NO})^2P_{H_2}$ ko'rinishiga keladi. (1.5 ball)""")
qosh('1.e', 'shart', "‹m2›")
yechim('1.e', "To'g'ri javob: **d)** diagramma. (2.5 ball)")

# 2-masala
qosh('2.a', 'shart', r"Berilgan: $\Delta_\mathrm{f}H^\circ(\mathrm{NH_3(g)}) = -46.11\ \mathrm{kJ\cdot mol^{-1}}$ va $\Delta_\mathrm{f}H^\circ(\mathrm{H_2O(l)}) = -285.83\ \mathrm{kJ\cdot mol^{-1}}$.")
kes('2.a', 'yechim', "Berilgan:", "$$q_v = \\Delta E")
qosh('2b.iii', 'shart', "- pH > 7.0\n- pH = 7.0\n- pH < 7.0")
yechim('2b.iii', "To'g'ri javob: pH < 7.0. Ekvivalentlik nuqtasida eritmada kuchsiz kislota NH~4~^+^ bor. (2 ball)")

# 3-masala
qosh('3.a', 'shart', r"""$$\mathrm{H_2(g) + D_2(g) \rightarrow 2\,HD(g)}$$

Deyteriy D — massa soni 2 bo'lgan vodorod atomining izotopi. H~2~ molekulasi uchun k = 575.11 N·m^−1^, H va D ning izotop molyar massalari mos ravishda 1.0078 va 2.0141 g·mol^−1^. Berilgan: 0 K da $\varepsilon_{\mathrm{H_2}} = 1.1546\,\varepsilon_\mathrm{HD}$ va $\varepsilon_{\mathrm{D_2}} = 0.8167\,\varepsilon_\mathrm{HD}$.""")
kes('3.a', 'yechim', "Deyteriy D —", r"$$\mathrm{H_2(g) + D_2(g) \rightarrow 2\,HD(g)} \qquad")
kontekst('3c.i', r"""H atomining ruxsat etilgan elektron energiyalari quyidagi ifoda bilan beriladi:

$$E_n = -\dfrac{R_\mathrm{H}}{n^2},\quad n = 1, 2, \ldots \qquad R_\mathrm{H} = 13.5984\ \mathrm{eV},\quad 1\ \mathrm{eV} = 1.602\times10^{-19}\ \mathrm{J}$$""")
kontekst('3.d', "")
qosh('3.d', 'yechim', "[Tarjimon izohi: rasmiy yechimda elektronga moyillik H~2~^+^ + e^−^ → H~2~ jarayonining energiya o'zgarishi (manfiy — energiya ajraladi) sifatida ishora bilan berilgan.]")

# 4-masala
shart('4.d', r"""Yonilg'i elementi bir-biriga yopishtirilgan uchta qismdan iborat: anod, elektrolit va katod. Yonilg'i sifatida vodorod, oksidlovchi sifatida kislorod ishlatiladi. Uch xil qism chegaralarida ikkita kimyoviy reaksiya sodir bo'ladi.

‹m3›

$\mathrm{O_2(g) + 2\,H_2O(l) + 4\,e^- \rightarrow 4\,OH^-(aq)}$

$\mathrm{H_2(g) + 2\,OH^-(aq) \rightarrow 2\,H_2O(l) + 2\,e^-}$

Ikki reaksiyaning yig'indisi: $\mathrm{2\,H_2(g) + O_2(g) \rightarrow 2\,H_2O(l)}$

Yonilg'i elementi uchun vodorod natriy borgidridning gidrolizidan olinadi. Anod yarim reaksiyasining standart qaytarilish potensiali −0.83 V va $\Delta_\mathrm{f}G^\circ(\mathrm{H_2O(l)}) = -237\ \mathrm{kJ\cdot mol^{-1}}$ bo'lsa, katod yarim reaksiyasining standart potensialini hisoblang.""")
yechim('4.d', r"""$\Delta G^\circ = -nFE^\circ$ bo'lgani uchun
$$2(-2.37\times10^5) = -4\times96485\times E^\circ_\mathrm{cell} \qquad E^\circ_\mathrm{cell} = +1.23\ \mathrm{V}$$
$$1.23\ \mathrm{V} = E^\circ_\mathrm{katod} - (-0.83) \qquad E^\circ_\mathrm{katod} = +0.40\ \mathrm{V}$$
(3 ball)

[Tarjimon izohi: asl rasmda elektrolitda H^+^ ko'chishi ko'rsatilgan, matndagi yarim reaksiyalar esa ishqoriy muhit uchun yozilgan.]""")
shart('4.f', r"""Yonilg'i elementining samaradorligi — bajarilgan ishning elementdagi reaksiya natijasida ajralgan issiqlikka nisbati. Shunday qilib, yonilg'i elementining maksimal samaradorligi quyidagicha beriladi:

$$\eta_\text{yonilg'i elementi} = \dfrac{\text{ish}}{\text{issiqlik}}$$

25 °C va standart bosimda quyida berilgan ma'lumotlardan foydalanib, yonilg'i elementining maksimal samaradorligini hisoblang.

| | S° (J·mol^−1^·K^−1^) |
|---|---|
| H~2~(g) | 130.7 |
| O~2~(g) | 205.2 |
| H~2~O(l) | 70.0 |""")
yechim('4.f', r"""$$\Delta_\mathrm{rxn}S^\circ = 2\times70.0 - (2\times130.7 + 205.2) = -326.6\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$$
$$\Delta_\mathrm{rxn}H^\circ = \Delta_\mathrm{rxn}G^\circ + T\Delta_\mathrm{rxn}S^\circ = (-474) + 298.15\times(-326.6\times10^{-3}) = -571.4\ \mathrm{kJ}$$
Maksimal ish $w = \Delta_\mathrm{rxn}G^\circ = -474$ kJ
$$\eta = \dfrac{-474000\ \mathrm{J}}{-571400\ \mathrm{J}} = 0.83$$
(6 ball)""")
shart('4.g', r"""Termodinamikaning ikkinchi qonuniga ko'ra, T~H~ haroratdagi yuqori haroratli rezervuardan olingan issiqlik q~H~ ning hammasini ishga aylantirish mumkin emas. Energiyaning hech bo'lmaganda bir qismi q~C~ past haroratli rezervuarga uzatilishi kerak. Shunday qilib, 100% samaradorlikka ega issiqlik mashinasi termodinamik jihatdan mumkin emas. Issiqlik mashinasi Karno siklidagi kabi qaytar ishlaganda samaradorlik maksimal bo'ladi.

‹m4›

Ikki rezervuar orasida qaytar ishlaydigan issiqlik mashinasi uchun quyidagi munosabatlar o'rinli:

$$q_\mathrm{H} = w + q_\mathrm{C} \qquad \dfrac{q_\mathrm{H}}{T_\mathrm{H}} = \dfrac{q_\mathrm{C}}{T_\mathrm{C}}$$

Sovuq rezervuarning harorati T~C~ 40 °C bo'lsa, f qismda hisoblangan yonilg'i elementi samaradorligini ta'minlash uchun Karno issiqlik mashinasi issiq rezervuarining harorati T~H~ qanday bo'lishi kerak? (Agar samaradorlik qiymatini bilmasangiz, 0.80 dan foydalaning.)""")
yechim('4.g', r"""$$\eta_\text{mashina} = \dfrac{w}{q_\mathrm{H}} = \dfrac{q_\mathrm{H} - q_\mathrm{C}}{q_\mathrm{H}} = 1 - \dfrac{q_\mathrm{C}}{q_\mathrm{H}} = 1 - \dfrac{T_\mathrm{C}}{T_\mathrm{H}}$$
$$0.83 = 1 - \dfrac{313}{T_\mathrm{H}} \qquad T_\mathrm{H} = 1.8\times10^3\ \mathrm{K}\ \text{yoki}\ 1.6\times10^3\ ^\circ\mathrm{C}$$
(4 ball)""")

# 5-masala
qosh('5.a', 'shart', "(ii) Siklik N~5~^−^ uchun energetik jihatdan qulay beshta rezonans shaklli Lyuis tuzilishini yozing. Taqsimlanmagan elektron juftlarini va formal zaryadlarni ko'rsating. Siklik N~5~^−^ ning molekulyar geometriyasini chizing.")
yechim('5.a', "(i) N~5~^+^ — uchta rezonans shakl va V-simon (egilgan) geometriya (5 ball):\n\n‹m5›\n\n(ii) Siklik N~5~^−^ — beshta rezonans shakl va tekis beshburchak geometriya (3 ball):\n\n‹m6›")

# 6-masala
shart('6.f', r"""O~2~ konsentratsiyasi yetarlicha yuqori bo'lmaganda va pH>10 da S~2~O~3~^2−^ [Cu(NH~3~)~4~]^2+^ ni [Cu(S~2~O~3~)~3~]^5−^ gacha qaytaradi, bunda tetrationat ioni S~4~O~6~^2−^ hosil bo'ladi:

2 [Cu(NH~3~)~4~]^2+^(eritma) + 8 S~2~O~3~^2−^(eritma) → 2 [Cu(S~2~O~3~)~3~]^5−^(eritma) + S~4~O~6~^2−^(eritma) + 8 NH~3~(eritma)

Ishqoriy muhitda tetrationat tritionat S~3~O~6~^2−^ va tiosulfatga disproporsiyalanadi. Ushbu disproporsiyalanish reaksiyasi uchun tenglashtirilgan tenglama yozing.""")
kes('6.f', 'yechim', "2 [Cu(NH~3~)~4~]^2+^", "5×/")

# 7-masala
qosh('7.d', 'shart', "DBU tuzilishi:\n\n‹m13›")
yechim('7.a', "‹m12›\n\nS — dixlorketen Cl~2~C=C=O. A, S, B, C, D — har biri 2 ball.")
yechim('7.b', "E (2 ball) va F (1 ball); ikkala enantiomerning istalgan biri qabul qilinadi. Rasmda G~1~, G~2~ va H (keyingi bandlar javobi) ham bor.\n\n‹m14›")
yechim('7.c', "G~1~ va G~2~ — F ga bromning anti-birikishidan hosil bo'lgan ikki diastereomer dibromid (har biri 1 ball).\n\n‹m14›")
yechim('7.d', "H — ikki molekula HBr ajralishidan hosil bo'lgan konjugatlangan dien diatsetat (2 ball).\n\n‹m14›")
yechim('7.e', "I (2 ball), J (2 ball), K (1 ball), L va M (1 + 1 ball), 1a va 1b (1 + 1 ball).\n\n‹m16›")

# 8-masala
kirish(8, """Klik-kimyo — K. B. Sharpless tomonidan 2001-yilda kiritilgan kimyoviy tushuncha bo'lib, u yumshoq sharoitda molekulalarni kichik bo'laklar yordamida biriktirish orqali moddalarni tez, ishonchli va miqdoriy hosil qiluvchi kimyoviy reaksiyalar to'plamini ifodalaydi. Bu metodologiya yaqinda bitsiklik birikmalarning quyidagi sintezida asosiy bosqich sifatida qo'llanildi.

Mindal kislota — sintezda "xiral havza" (chiral pool) sifatida keng qo'llaniladigan ko'p qirrali tabiiy birikma. (R)-mindal kislotani LiBH~4~ bilan qaytarish **A** ni beradi.

‹m18›""")
kontekst('8.a', """**A** ning 1 ekvivalent p-toluolsulfonil xlorid (TsCl) bilan reaksiyasi **B** ni beradi. **B** ni piridinda qizdirish **C** ni hosil qiladi. Bu o'zgarishda **B** va **C** birikmalar o'zlarining absolyut konfiguratsiyasini saqlab qoladi.

A → B: TsCl (1 ekv.), Et~3~N (1.2 ekv.), CH~2~Cl~2~, 0 °C; B → C: piridin, qizdirish.

**C** ning natriy azid bilan suvli asetonitrildagi reaksiyasi enantiomer jihatdan toza regioizomerlar **D** va **E** ning 3:1 nisbatdagi aralashmasini beradi. Aksincha, **B** birikma xuddi shu sharoitda yagona mahsulot sifatida **E** ni beradi.

‹m20›""")
shart('8.a', "**B, C, D** va **E** tuzilishlarini to'g'ri stereokimyo bilan chizing. Uzilgan-ponasimon chiziqlardan foydalaning.")
yechim('8.a', "B va C (har biri 2 ball):\n\n‹m19›\n\nD va E (har biri 1 + 1 ball):\n\n‹m21›")
yechim('8.b', "F va G (har biri 1 ball):\n\n‹m23›\n\nH va I (har biri 1 ball):\n\n‹m24›")
yechim('8.c', "J, K, L, M (har biri 1.5 ball):\n\n‹m26›")
