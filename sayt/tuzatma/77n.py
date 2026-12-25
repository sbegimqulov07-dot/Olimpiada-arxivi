qosh('7.1', 'shart', "[Tarjimon izohi: saytda konvert o'rniga ishoralardan foydalaning.]")
kontekst('8.2.b', "Ba'zi hollarda (uglerod monoksid bilan zaharlanishda) oksigemoglobin hosil bo'lish tezligini 1.1 × 10^−4^ mol dm^−3^ s^−1^ gacha oshirish kerak bo'ladi.")
kirish(9, PT and MS[9]['kirish_md'] + "\n\n[Tarjimon izohi: bu konvertli o'yin. Har keyingi punktdagi konvert matni oldingi punktning to'g'ri javobini ochib beradi, shuning uchun punktlarni tartib bilan yeching.]")
yechim('2a.1', "To'g'ri javob: **1** (X ning atom raqami Y nikidan katta).")
yechim('2a.2', "To'g'ri javob: **4** (Y — xlor).")
yechim('2a.3', "To'g'ri javob: **7** (X = I; KXO~4~ = KIO~4~). Rasmiy yechim: to'g'ri javoblar 1, 4, 7.")
almash('4a.2', 'yechim', "3\\. ", "")
for r, p in (('2a.1', '1'), ('2a.2', '3'), ('2a.3', '6')):
    shart(r, p + '\\. ' + PT[r]['shart_md'])
