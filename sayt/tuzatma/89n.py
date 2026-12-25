qosh('2.3', 'kontekst', "[Tarjimon izohi: asl shartda muvozanat konstantasi berilmagan; rasmiy yechim K = 3.3 qiymatidan foydalanadi — hisobda shuni oling.]")
qosh('4.6', 'yechim', "[Tarjimon izohi: «aniq yechim»dagi zaryad balansi bu eritmaga qo'llanmaydi (0.1 mol dm^−3^ NH~4~^+^ ning qarshi ionlari hisobga olinmagan). Material balans [Mg^2+^] = [PO~4~^3−^] + [HPO~4~^2−^] + [H~2~PO~4~^−^] bilan hisoblaganda ham S ≈ 2.5×10^−5^ mol dm^−3^ chiqadi.]")
qosh('5.3', 'yechim', "[Tarjimon izohi: 5.2 javobidagi raqamlashda I va II — trans-izomerlar, III — sis-izomer.]")
for p in PT.values():   # punkt raqami savol va yechim boshida takrorlanmasin
    for k in ('shart_md', 'yechim_md'):
        p[k] = re.sub(r'^\*\*\d\.\d\*\*\s*', '', p[k])
