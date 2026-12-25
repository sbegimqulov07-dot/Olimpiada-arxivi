qosh_izoh = "\n\n[Tarjimon izohi: sxemada chapdagi mahsulotda manfiy zaryad tushib qolgan (asl manbada ham shunday): u O~2~^−^ bo'lishi kerak.]"
kirish(2, """Tarkibida O~2~^−^, O~2~^2−^ va hatto O~2~^+^ ionlari bo'lgan birikmalarni olish mumkin. Bu ionlar odatda quyidagi sxemada ko'rsatilganidek, turli reaksiyalar davomida kislorod molekulalaridan hosil bo'ladi:

‹m5›

(Sxema: O~2~ → O~2~^−^; O~2~ → O~2~^+^; O~2~ → O~2~^2−^.)""" + qosh_izoh)
for r in ('2.1', '2.2'):
    ochir(r, 'yechim', "1 va 2)")
yechim('2.4', """| Zarracha | Atomlararo masofa (pm) |
|---|---|
| O~2~ | 121 |
| O~2~^+^ | 112 |
| O~2~^−^ | 132 |
| O~2~^2−^ | 149 |""")
yechim('2.5', """| Zarracha | Bog' energiyasi (kJ mol^−1^) |
|---|---|
| O~2~ | 490 |
| O~2~^+^ | 625 |
| O~2~^−^ | – |
| O~2~^2−^ | 200 |""")
yechim('2.6', """| Zarracha | Bog' tartibi |
|---|---|
| O~2~ | 2 |
| O~2~^+^ | 2.5 |
| O~2~^−^ | 1.5 |
| O~2~^2−^ | 1 |""")
for r in ('3.4', '3.5'):
    ochir(r, 'yechim', "+ 5) ")
ochir('7.4', 'kontekst', "4) ")
qosh('1.4', 'yechim', "\n\n[Tarjimon izohi: rasmda brom atomlari 6- va 7-holatlarda chizilgandek; to'g'risi 5,7-dibrom hosila.]")
qosh('1.5', 'yechim', "\n\nDemak, n(Al^3+^) : n(BrO~3~^−^) = 1 : 2.")
qosh('4.4', 'yechim', "\n\n[Tarjimon izohi: 505.4 K uchun 177500 bosmaxato; hisob ≈ 187500 J mol^−1^ beradi va o'rtacha 187100 J mol^−1^ shu qiymat bilan chiqqan.]")
qosh('8.1', 'yechim', "\n\n[Tarjimon izohi: fruktoza rasmida C2 dagi OH guruhi tushib qolgan.]")
almash('7.4', 'kontekst', r"$$\mathrm{A + OH^-} \underset{k_{-1}}{\overset{k_1}{\rightleftharpoons}} \mathrm{M + H_2O} \qquad \text{reaksiyaning birinchi bosqichi}$$", r"""Birinchi bosqich:

$$\mathrm{A + OH^-} \underset{k_{-1}}{\overset{k_1}{\rightleftharpoons}} \mathrm{M + H_2O}$$""")
almash('7.4', 'kontekst', r"$$\mathrm{M + A} \xrightarrow{k_1} \mathrm{B} \qquad \text{reaksiyaning ikkinchi bosqichi}$$", r"""Ikkinchi bosqich:

$$\mathrm{M + A} \xrightarrow{k_1} \mathrm{B}$$""")
almash('7.5', 'yechim', "(4) tezlik tenglamasi", "4-tezlik tenglamasi")
