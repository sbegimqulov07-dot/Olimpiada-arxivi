for i in range(1, 21):
    almash(f'1.{i}', 'shart', f'{i}\\. ', '')
J = {1: "A) uglerod", 2: "C) 3", 3: "A) propan", 4: "E) 5", 5: "E) 2,2,4-trimetilpentan", 6: "D) NaOH va E) magniy", 7: "D) 20 %", 8: "D) 4", 9: "D) litiy nitrat", 10: "C) 3",
     11: "D) 4", 12: "B) 2-xlorbenzoy", 13: "D) HClO~4~", 14: "A) kaliy bromid va E) bariy sulfat", 15: "D) 4", 16: "E) hech qaysi", 17: "C) katalizator qo'shish va E) boshlang'ich modda miqdorini oshirish", 18: "B) kislorod va E) xlor", 19: "C", 20: "A"}
H = {2: r"KHCO~3~: 18 g / 100 g mol^−1^ = 0.18 mol; H~2~SO~4~: 6.5 g / 98 g mol^−1^ = 0.066 mol (kamomadda), demak CO~2~ 0.133 mol ≈ 3.0 dm^3^ (n. sh.).",
     7: r"KOH: 3.57 mol × 56.1 g mol^−1^ = 200 g; 200 g / 1000 g = 20 %.",
     9: r"Azotning massa ulushlari: LiNO~3~ 20.3 %, Al(NO~3~)~3~ 19.7 %, NaNO~3~ 16.5 %, KNO~3~ 13.9 %, Ba(NO~3~)~2~ 10.7 %.",
     11: r"18n / (164 + 18n) = 0.305, bundan n = 4.",
     15: r"4 NH~3~ + 3 O~2~ → 2 N~2~ + 6 H~2~O: 1 dm^3^ NH~3~ ga 0.75 dm^3^ O~2~, ya'ni taxminan 3.6 dm^3^ havo kerak."}
for i in range(1, 21):
    yechim(f'1.{i}', f"Rasmiy javob: **{J[i]}**." + (f"\n\n[Tarjimon izohi: tekshiruv hisobi. {H[i]}]" if i in H else ''))
almash('3.d', 'shart', '4-brometilbenzol va xlor', "4-bromoetilbenzol (1-brom-4-etilbenzol) va xlor")
ochir('3.d', 'yechim', '‹m6 b10›')
ochir('3.e', 'yechim', '(e-1 va e-2 da)')
almash('6.1', 'shart', "[Tarjimon izohi: yechimda 13 g ishlatilgan va javob (rux) faqat 13 g da kelib chiqadi; shartdagi «130 g» bosmaxato.]",
       "[Tarjimon izohi: shartdagi «130 g» bosmaxato; rasmiy yechim namuna massasini 13 g deb oladi. Hisobda 13 g dan foydalaning.]")
qosh('6.1', 'yechim', "[Tarjimon izohi: masala shartida 130 g yozilgan, rasmiy hisob esa 13 g bilan bajarilgan; 130 g bilan hech qaysi metall kelib chiqmaydi. A~r~(M) formulasi maxrajidagi «8 g» aslida birliksiz koeffitsient 8.]")
for i in range(1, 19):
    almash(f'1.{i}', 'shart', 'A) ', 'A\\) ')
