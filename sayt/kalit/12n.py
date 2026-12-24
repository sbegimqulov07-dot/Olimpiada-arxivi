MANBA = "Yechimlar — rasmiy baholash sxemasining (44-IChO, Vashington) o'zbekcha tarjimasi."
P('1a.i', [t('A', 2, 'B~5~H~11~|B~4~H~10~|B~5~H~9~|B~6~H~10~', 'B~5~H~11~'), t('B', 2, 'B~10~H~14~|B~9~H~15~|B~12~H~12~|B~10~H~16~', 'B~10~H~14~')],
 "Borning massa ulushidan B : H nisbatini toping.", "Molyar massa bilan birga ishlating: 65.1 va 122.2 g/mol.", ("83.1 % bor va M = 65.1 g/mol — nechta bor atomi?", ["5", "4", "6"]), 'elementlar kimyosi, stexiometriya')
P('1a.ii', m('B~4~H~10~ tuzilishi', 2, "styx = 4012: 4 ta B–H–B ko'prik, 0 ta BBB uch markazli bog', 1 ta B–B bog', 2 ta BH~2~ guruh. Shu shartlarni qanoatlantiradigan tuzilish rasmiy yechim rasmida (haqiqiy tuzilish noma'lum, maqbul variantlar qabul qilinadi)."),
 "styx raqamidagi har bir raqam nimani bildirishini yozib chiqing.", "4012 → s = 4, t = 0, y = 1, x = 2.", ("styx = 4012 da nechta B–H–B ko'prik bor?", ["4", "0", "2"]), 'kimyoviy bog\'lanish', taklif=False)
P('1a.iii', m('B~4~CCl~6~O tuzilishi', 2, "Bor skeletiga uglerod va kislorod kiritilgan klaster; tuzilish rasmiy yechim rasmida (stereokimyo ko'rsatilishi shart emas)."),
 "Bor klasterlari uchun odatiy koordinatsiyani eslang.", "Xlor atomlari terminal o'rinlarda bo'ladi.", None, 'kimyoviy bog\'lanish', taklif=False)
P('1.b', m('Termokimyoviy sikl', 2, "Gess sikli orqali B–B bog' energiyasi topiladi:\n\n2BCl~3~ → B~2~Cl~4~ + Cl~2~, Δ~r~H° = +317 kJ\n\nSikldagi qiymatlar: Δ~r~H° = −4×443 − 242 kJ − E(B–B) va Δ~r~H° = 6×443 kJ (rasmiy yechim rasmida to'liq)."),
 "Bog' energiyalari orqali termokimyoviy sikl tuzing.", "Barcha B–Cl bog'larini uzib, qaytadan yig'ing.", None, 'termokimyo, kimyoviy bog\'lanish', taklif=False)
P('1.c', m('Diboran kimyosi: 1–5 birikmalar', 10, "Sxemadagi beshta raqamlangan birikmaning tuzilishlari rasmiy yechim rasmida; ular orasida B va N atomlari almashinib keladigan olti a'zoli halqa (borazin, har bir atomda bittadan H) ham bor. Shakliy zaryadlarni ko'rsatish shart emas."),
 "Diboran ammiak bilan avval addukt, qizdirilganda halqali mahsulot beradi.", "«Noorganik benzol» deb ataladigan birikmani eslang.", ("B va N almashinib keladigan olti a'zoli halqa qanday ataladi?", ["Borazin", "Boran", "Borid"]), 'elementlar kimyosi', taklif=False)
P('2.i', m('Izomerlar', 4, "Pt(py)(NH~3~)BrCl — kvadrat tekis kompleks uchun uchta geometrik izomer mavjud (har bir ligand juftining o'zaro *cis*/*trans* joylashuviga qarab); tuzilishlar rasmiy yechim rasmida. 3D perspektiv talab qilinmaydi, lekin ligandlarning nisbiy joylashuvi aniq ko'rsatilishi kerak."),
 "To'rt xil ligandli kvadrat tekis kompleksni ko'rib chiqing.", "Har bir ligandga qarama-qarshi (trans) turuvchi ligandni almashtirib ko'ring.", ("Pt(A)(B)(C)(D) kvadrat tekis kompleksda nechta geometrik izomer bor?", ["3", "2", "4"]), 'kompleks birikmalar, stereokimyo', taklif=False)
P('2.ii', m('Sintez', 4, "Trans-effekt qatoridan foydalaniladi: NO~2~^−^ > Cl^−^ > NH~3~.\n\n*cis*- va *trans*-[Pt(NH~3~)(NO~2~)Cl~2~]^−^ ni olish uchun reagentlarni qaysi tartibda qo'shish kerakligi rasmiy yechim rasmlarida ko'rsatilgan (har biri 2 ball)."),
 "Kuchli trans-effektli ligand o'ziga trans turgan ligandni chiqaradi.", "Reagentlarni qo'shish tartibi mahsulot izomerini belgilaydi.", ("Qaysi ligandning trans-effekti kuchliroq?", ["NO₂⁻", "NH₃", "Cl⁻"]), 'kompleks birikmalar', taklif=False)
P('2b.i', [s('$k_Y$', 3, 5.8e-3, 's^-1 M^-1', 5), s('$k_S$', 3, 0, 's^-1', 100)],
 "Kuzatilgan tezlik konstantasini [Y] ga nisbatan chizing.", "$k_{kuz} = k_S + k_Y[\\mathrm{Y}]$ — kesishma $k_S$, qiyalik $k_Y$.", ("k(kuz) ni [Y] ga nisbatan chizsak, kesishma nimani beradi?", ["k(S) — erituvchi yo'li", "k(Y)", "Nolni"]), 'kinetika')
P('2b.ii', t("[piridin] = 0.10 M da", 1, "Mahsulotning asosiy qismi erituvchi yo'li (k~S~) bilan hosil bo'ladi|Mahsulotning asosiy qismi to'g'ridan-to'g'ri o'rin olish (k~Y~) yo'li bilan hosil bo'ladi|Ikkala yo'l taqqoslasa bo'ladigan miqdorda mahsulot beradi|Xulosa chiqarib bo'lmaydi",
 "Mahsulotning asosiy qismi to'g'ridan-to'g'ri o'rin olish (k~Y~) yo'li bilan hosil bo'ladi"),
 "$k_S$ amalda nolga teng.", "Demak erituvchi yo'li deyarli ishlamaydi.", None, 'kinetika')
P('2.c', [s('Bitta nanozarrachadagi oltin atomlari', 2, 7.1e4, 'atom', 10), s('Oltin massasi', 2, 1.5e-4, 'g', 10)],
 "Nanozarracha hajmini sharsimon deb hisoblang.", "Hajmdan mollarni, mollardan atomlar sonini toping; so'ng zarrachalar soniga ko'paytiring.", None, 'stexiometriya, nanokimyo', taklif=False)
P('3.a', s('$[\\mathrm{MoS_4^{2-}}]$', 4, 7e-12, 'M', 10),
 "To'rtta ketma-ket reaksiyaning massalar ta'siri qonunlarini ko'paytiring.", "Umumiy konstanta — alohida konstantalar ko'paytmasi.", ("Ketma-ket reaksiyalarning umumiy K si qanday topiladi?", ["Konstantalar ko'paytmasi", "Yig'indisi", "O'rtachasi"]), 'muvozanat')
P('3.b', [s('$[\\mathrm{MoS_4^{2-}}]$', 4, 3.08e-6, 'M', 3), s('$[\\mathrm{MoOS_3^{2-}}]$', 4, 2.0e-6, 'M', 3), s('$[\\mathrm{MoO_2S_2^{2-}}]$', 4, 0.9e-6, 'M', 5)],
 "468 nm da faqat MoS~4~^2−^ yutadi.", "Avval MoS~4~^2−^ ni toping, so'ng 395 nm dagi yutilishdan qolganlarini ajrating.", ("468 nm dagi yutilish qaysi zarrachadan?", ["Faqat MoS₄²⁻ dan", "Hammasidan", "MoOS₃²⁻ dan"]), 'analitik kimyo, spektroskopiya', taklif=False)
P('3c.i', m('Oltita tenglama', 2, "To'rtta muvozanat konstantasi ifodasi (masalan $6.5\\times10^{-6} = \\frac{[\\mathrm{MoO_4^{2-}}][\\mathrm{H_2S}]}{[\\mathrm{MoO_3S^{2-}}]}$ ko'rinishida) va ikkita moddiy balans sharti (molibden hamda oltingugurt bo'yicha). Har qanday ekvivalent ko'rinish qabul qilinadi."),
 "Nechta noma'lum bor — shuncha mustaqil tenglama kerak.", "Muvozanat konstantalari + moddiy balanslar.", None, 'muvozanat', taklif=False)
P('3c.ii', [s('$[\\mathrm{H_2S}]$', 2, 7.8e-7, 'M', 5), s('$[\\mathrm{MoO_4^{2-}}]$', 2, 1.8e-7, 'M', 5), s('$[\\mathrm{MoO_3S^{2-}}]$', 2, 2.1e-8, 'M', 5), s('$[\\mathrm{MoO_2S_2^{2-}}]$', 2, 1.0e-9, 'M', 5), s('$[\\mathrm{MoOS_3^{2-}}]$', 2, 8.1e-11, 'M', 5), s('$[\\mathrm{MoS_4^{2-}}]$', 2, 4.9e-12, 'M', 5)],
 "Har bir keyingi almashinish konsentratsiyani keskin kamaytiradi.", "Eng katta zarrachalarni asosiy deb olib, oqilona yaqinlashish qiling.", None, 'muvozanat', taklif=False)
P('4.a', m('Elementar yacheyka', 12, "YBa~2~Cu~3~O~7−δ~ yacheykasida Y markazda, Ba atomlari undan yuqori va quyi qavatlarda, Cu atomlari qirralarda, kislorod esa Cu–O tekisliklari va zanjirlarida joylashadi (rasmiy yechim rasmi; har bir element uchun 3 ball)."),
 "Perovskit tipidagi uch qavatli yacheykani ko'z oldingizga keltiring.", "Y va Ba qatlamlari navbatlashadi.", None, 'kristallokimyo', taklif=False)
P('4.b', [s('a', 7, 396, 'pm', 1), s('c', 7, 1187, 'pm', 1)],
 "Bregg tenglamasi: $n\\lambda = 2d\\sin\\theta$.", "Indekslangan cho'qqilardan $d$ larni toping, so'ng a va c ni ajrating.", ("Bregg tenglamasida θ qanday o'lchanadi?", ["Gradusda (2θ emas)", "Radianda", "Faqat 2θ da"]), 'kristallokimyo', taklif=False)
P('4.c', s('Zichlik', 10, 5.90, 'g cm^-3', 2),
 "Yacheyka hajmi $V = a^2c$.", "Yacheykadagi formula birliklari sonini hisobga olib massani toping.", None, 'kristallokimyo')
P('4d.i', m('Tenglama', 4, "YBa~2~Cu~3~O~7−δ~(s) + 13H^+^(aq) → Y^3+^(aq) + 2Ba^2+^(aq) + 3Cu^2+^(aq) + (0.25[1 − 2δ])O~2~(g) + 6.5H~2~O(l)"),
 "Mis(III) kislotali muhitda Cu^2+^ ga qaytariladi.", "Ortiqcha musbat zaryad kislorod ajralishi bilan kompensatsiyalanadi.", None, 'elektrokimyo, stexiometriya', taklif=False)
P('4d.ii', m('Tenglama', 2, "2Cu^2+^(aq) + 5I^−^(aq) → 2CuI(s) + I~3~^−^(aq)\n\n(yoki 2Cu^2+^ + 4I^−^ → 2CuI(s) + I~2~(aq))"),
 "Mis(II) yodid ioni bilan qanday reaksiyaga kirishadi?", "CuI cho'kadi, yod ajraladi.", ("Cu²⁺ + I⁻ reaksiyasida qanday cho'kma tushadi?", ["CuI", "CuI₂", "Cu(OH)₂"]), 'analitik kimyo', taklif=False)
P('4d.iii', m('Tenglama', 2, "I~3~^−^(aq) + 2S~2~O~3~^2−^(aq) → 3I^−^(aq) + S~4~O~6~^2−^(aq)\n\n(yoki I~2~ + 2S~2~O~3~^2−^ → 2I^−^ + S~4~O~6~^2−^)"),
 "Tiosulfat yodometriyada standart titrant.", "Tiosulfat tetrationatgacha oksidlanadi.", None, 'analitik kimyo', taklif=False)
P('4d.iv', m('Tenglama', 4, "YBa~2~Cu~3~O~7−δ~(s) + (14 − 2δ)H^+^ + (6 + ...)I^−^ → Y^3+^ + 2Ba^2+^ + 3CuI(s) + (7 − δ)H~2~O(l) + (2 − δ)I~2~(aq)\n\n*[Tarjimon izohi: asl matnda δ belgisi bosma jarayonida tushib qolgan; koeffitsientlar stexiometriyaga ko'ra tiklandi.]*"),
 "Ar atmosferasida kislorod ajralmaydi — barcha oksidlovchi ekvivalent yodni oksidlaydi.", "Cu(III) va Cu(II) ning hammasi CuI gacha qaytariladi.", None, 'analitik kimyo, stexiometriya', taklif=False)
P('4e.i', s('$n_{Cu}$', 4, 1.542e-4, 'mol', 2),
 "Birinchi titrlash faqat mis miqdorini beradi.", "$n_{Cu} = n_{tiosulfat}$.", None, 'analitik kimyo')
P('4e.ii', s('δ', 8, 0.35, '', 5),
 "Ikkala titrlash nisbatini yozing.", "$\\dfrac{n_1}{n_2} = \\dfrac{3}{4-2\\delta}$.", None, 'analitik kimyo, stexiometriya')
P('5a.i', t("N-3 atomi ko'proq nukleofil bo'lgan asos", 2, 'Sitozin (C)|Timin (T)', 'Sitozin (C)'),
 "Qaysi asosda N-3 ga elektron zichligi ko'proq to'planadi?", "Sitozindagi amino guruh halqaga elektron beradi.", ("Sitozindagi NH₂ guruh halqaga qanday ta'sir qiladi?", ["Elektron beradi", "Elektron tortadi", "Ta'sir qilmaydi"]), 'biokimyo, organik kimyo')
P('5a.ii', m('Rezonans tuzilishlar', 3, "Sitozin uchun: amino guruhdagi azotning juftlashmagan elektron jufti halqaga ko'chib, N-3 da manfiy zaryad hosil qiladigan ikkita o'zaro to'ldiruvchi rezonans tuzilish (rasmiy yechim rasmida)."),
 "Amino guruhning elektron juftini halqaga suring.", "Manfiy zaryad qayerda to'planishini ko'rsating.", None, 'organik kimyo', taklif=False)
P('5.b', m('Metillanish mahsulotlari', 4, "Guaninning SAM bilan metillanishidan hosil bo'ladigan ikkita mahsulot (protonlangan shakllari ham to'liq ball oladi) va adenozin qismi ajralib chiqishi; tuzilishlar rasmiy yechim rasmida."),
 "SAM — metil guruh donori.", "Guaninning eng nukleofil azotiga qarang.", ("SAM molekulasi nima vazifasini bajaradi?", ["Metil guruh beradi", "Oksidlaydi", "Gidrolizlaydi"]), 'biokimyo', taklif=False)
P('5.c', m('A — oraliq zarracha', 2, "A — uch a'zoli siklik sulfoniy (tiiranoniy) ioni: oltingugurtning juftlashmagan elektron jufti qo'shni uglerodga ichki hujum qilib, xlorid ionini siqib chiqaradi."),
 "Oltingugurt o'z molekulasidagi C–Cl ga ichki hujum qiladi.", "Hosil bo'lgan zarracha juda faol elektrofil.", ("Iprit qanday oraliq zarracha hosil qiladi?", ["Siklik sulfoniy ioni", "Karbokation", "Radikal"]), 'organik mexanizm', taklif=False)
P('5.d', [t('ENG FAOL', 2, 'I|II|III', 'II'), t('ENG KAM FAOL', 2, 'I|II|III', 'I')],
 "Azotdagi elektron zichligi qanchalik yuqori bo'lsa, siklik azirinoniy ioni shunchalik oson hosil bo'ladi.", "Amid va karbamat guruhlari azotning elektron juftini tortib oladi.", ("Azotning elektron jufti amid guruhida qanday bo'ladi?", ["Delokallashgan — nukleofilligi pasayadi", "Erkin", "Ortadi"]), 'organik mexanizm', taklif=False)
P('5.e', m('J va K', 10, "J — duokarmitsin tipidagi birikmaning regioselektiv mahsuloti (boshqa regioizomerlar uchun qisman ball); K — epoksidning ochilishi va nozil (nosyl) guruhi saqlanib qolgan holdagi mahsulot (stereokimyosi bilan). Tuzilishlar rasmiy yechim rasmida."),
 "Epoksid nukleofil hujum ostida qaysi uglerodda ochiladi?", "Nozil guruhi reaksiyada saqlanib qoladi.", None, 'organik sintez, stereokimyo', taklif=False)
P('5.f', m('Mahsulot', 4, "DNK alkillanishining model mahsuloti (eliminirlanish mahsuloti uchun qisman ball); tuzilish rasmiy yechim rasmida."),
 "Siklopropan halqasining ochilishi bilan boradigan alkillanishni ko'rib chiqing.", "Nukleofil halqaning kamroq to'silgan uglerodiga hujum qiladi.", None, 'organik mexanizm', taklif=False)
P('6.a', m('A', 2, "A — bromli va nitril (CN) guruhli aromatik birikma; tuzilish rasmiy yechim rasmida."),
 "Boshlang'ich moddadagi funksional guruhlar o'zgarishini kuzating.", "Galogen va nitril guruhlari saqlanadi.", None, 'organik sintez', taklif=False)
P('6.b', m('B', 2, "^1^H YaMR: δ 7.75 (s, 1H), 7.74 (d, 1H) va boshqalar — aromatik halqada uchta turli muhitdagi proton borligini ko'rsatadi. B ning tuzilishi rasmiy yechim rasmida."),
 "Signallar soni va integral qiymatlaridan o'rinbosarlar joylashuvini aniqlang.", "Singlet — qo'shnisiz proton.", ("Singlet signal nimani bildiradi?", ["Qo'shni protoni yo'q", "Ikki qo'shnisi bor", "Aromatik emas"]), 'YaMR, organik sintez', taklif=False)
P('6.c', m('C, D, F', 6, "C — NH va O saqlagan oraliq mahsulot; D — NH saqlagan halqali birikma; F — ikkita nitro guruh va CF~3~ saqlagan hosila. Tuzilishlar rasmiy yechim rasmida (har biri 2 ball)."),
 "Har bir bosqichda qaysi guruh qo'shilib, qaysi biri ketayotganini yozing.", "Trifluorasetil guruh azotni himoyalash uchun ishlatiladi.", None, 'organik sintez', taklif=False)
P('6.d', m('X, Y va H', 6, "X va Y — G ni vareniklinga aylantiradigan reagentlar (nitro guruhlarni qaytarish va halqa yopish ketma-ketligi); H — ajratib olinadigan oraliq mahsulot. Reagentlarning to'g'ri tartibi uchun qo'shimcha ball beriladi."),
 "Nitro guruhlar aminga qaytarilishi kerak.", "Hosil bo'lgan diamin bilan halqa yopiladi.", ("Nitro guruhni aminga nima aylantiradi?", ["Qaytarish (H₂/kat. yoki Sn/HCl)", "Oksidlash", "Gidroliz"]), 'organik sintez', taklif=False)
P('7a.i', m('Regioizomerlar', 4, "Diels–Alder reaksiyasining ikkita mumkin bo'lgan regioizomer mahsuloti («orto»/«para» tipidagi birikish); tuzilishlar rasmiy yechim rasmida."),
 "Dien va dienofilning qaysi uchlari bog'lanishini o'ylab ko'ring.", "Regioizomerlar — o'rinbosarlarning halqadagi turli holatlari.", None, 'organik sintez, stereokimyo', taklif=False)
P('7a.ii', m('Enantiomerlar', 4, "Bir xil bog'lanish tartibiga ega, lekin bir-birining ko'zgudagi aksi bo'lgan ikkita mahsulot."),
 "Enantiomerlar — ustma-ust tushmaydigan ko'zgu aksi.", "Barcha stereomarkazlarning konfiguratsiyasini teskari qiling.", ("Enantiomerlar nimasi bilan farq qiladi?", ["Barcha stereomarkazlari teskari", "Bitta stereomarkazi", "Bog'lanish tartibi"]), 'stereokimyo', taklif=False)
P('7a.iii', m('Diastereomerlar', 4, "Stereomarkazlarning faqat bir qismi bilan farq qiladigan (endo/ekzo tipidagi) ikkita mahsulot."),
 "Diastereomerlar ko'zgu aksi emas.", "endo- va ekzo-mahsulotlar — klassik misol.", None, 'stereokimyo', taklif=False)
P('7b.i', m('Dien', 2, "Dienda elektron zichligi ortgan va elektron donor vazifasini bajaradigan uglerod atomi belgilanadi (odatda elektron donor o'rinbosarga nisbatan 1- yoki 4-holat); rasmiy yechim rasmida."),
 "Rezonans tuzilishlarni chizing.", "Elektron donor o'rinbosar zichlikni qayerga suradi?", None, 'organik mexanizm', taklif=False)
P('7b.ii', m('Dienofil', 2, "Dienofilda elektron zichligi kamaygan va elektron akseptor vazifasini bajaradigan uglerod atomi belgilanadi (elektron tortuvchi guruhga nisbatan β-uglerod)."),
 "Elektron tortuvchi guruh qaysi uglerodni kambag'allashtiradi?", "Karbonilga konjugatlangan β-uglerodga qarang.", None, 'organik mexanizm', taklif=False)
P('7b.iii', m('Asosiy mahsulot', 4, "Belgilangan donor va akseptor uglerodlar bir-biri bilan bog'lanadi — shu asosda hosil bo'ladigan regioselektiv asosiy mahsulot rasmiy yechim rasmida."),
 "Eng katta zichlikdagi uglerod eng kambag'al uglerod bilan bog'lanadi.", "Shu qoida regioselektivlikni tushuntiradi.", None, 'organik mexanizm', taklif=False)
P('7.c', m('Ferment mahsuloti', 8, "Sun'iy ferment faol markazidagi o'tish holatidan kelib chiqadigan mahsulot — stereokimyosi bilan (noto'g'ri enantiomer uchun qisman, noto'g'ri regioizomer uchun 0 ball)."),
 "O'tish holatidagi reagentlar joylashuvi mahsulot stereokimyosini belgilaydi.", "Rasmda ko'rsatilgan yo'nalishni saqlagan holda halqani yoping.", None, 'organik sintez, stereokimyo', taklif=False)
P('7d.i', t('Tasdiq', 2, "To'g'ri|Noto'g'ri", "To'g'ri"),
 "Kataliz o'tish holati energiyasini pasaytiradi.", "Ferment aynan o'tish holatiga komplementar.", ("Ferment nimani eng kuchli bog'laydi?", ["O'tish holatini", "Reagentni", "Mahsulotni"]), 'kataliz, biokimyo')
P('7d.ii', t('Tasdiq', 2, "To'g'ri|Noto'g'ri", "Noto'g'ri"),
 "Katalizator muvozanat holatini o'zgartira oladimi?", "U faqat tezlikka ta'sir qiladi.", ("Katalizator muvozanat konstantasini o'zgartiradimi?", ["Yo'q", "Ha", "Faqat issiqlikda"]), 'kataliz, termodinamika')
P('7d.iii', t('Tasdiq', 2, "To'g'ri|Noto'g'ri", "Noto'g'ri"),
 "«Doimo» so'ziga e'tibor bering.", "Ferment reagentlarni bir joyga to'plab, aktivlanish entropiyasini odatda **kamaytirmaydi**, aksincha qulaylashtiradi — lekin bu har doim ham shunday emas.", None, 'kataliz, termodinamika')
P('7.e', t('Eng faol ferment', 8, 'I|II|III|IV', 'II'),
 "Faol markazdagi qoldiqlar o'tish holatini qanchalik yaxshi barqarorlashtirishiga qarang.", "Vodorod bog'lari dienofilning karbonil guruhini qutblaydi.", None, 'kataliz, biokimyo', taklif=False)
P('7.f', t('Eng tez reaksiyaga kirishadigan dienofil', 6, '1|2|3|4|5|6', '5'),
 "Ferment faol markazining o'lchami va shakli substrat tanlanishini belgilaydi.", "O'rinbosar juda katta bo'lsa, substrat markazga sig'maydi.", None, 'kataliz, biokimyo', taklif=False)
P('8.a', [s('Antratsen uchun $d_a$', 1, 720, 'pm', 1), s('Pentatsen uchun $d_p$', 1, 1200, 'pm', 1)],
 "Har bir benzol halqasi 240 pm uzunlikka ega.", "Antratsenda 3 ta, pentatsenda 5 ta halqa bor.", None, 'kvant kimyosi')
P('8b.i', m('Energiya ifodasi', 3, "$$E = \\left(\\dfrac{n_y^2}{d^2} + \\dfrac{n_x^2}{w^2d^2}\\right)\\dfrac{h^2}{8m_e} = \\left(n_y^2 + \\dfrac{n_x^2}{w^2}\\right)\\dfrac{h^2}{8m_ed^2}$$"),
 "Ikki o'lchamli qutida $L_x = wd$, $L_y = d$.", "Umumiy ifodaga shu o'lchamlarni qo'ying.", None, 'kvant kimyosi', taklif=False)
P('8b.ii', m('Pentatsen diagrammasi', 4, "Pentatsendagi π elektronlar soni va ularning sathlar bo'yicha joylashuvi hamda har bir sathning ($n_x$, $n_y$) kvant sonlari rasmiy yechim rasmida ko'rsatilgan."),
 "Har bir uglerod bitta π elektron beradi.", "Pauli prinsipi bo'yicha har bir sathda 2 ta elektron.", None, 'kvant kimyosi', taklif=False)
P('8b.iii', m('Benzol diagrammasi', 6, "Benzol uchun w = 1 bo'lgani uchun sathlar aynigan; 6 ta π elektron eng past uchta orbitalni to'ldiradi (rasmiy yechim rasmida)."),
 "Benzolda kvadrat qutiga o'xshash simmetriya bor.", "Simmetriya aynish (vyrojdeniye) ni keltirib chiqaradi.", ("Benzolda nechta π elektron bor?", ["6", "4", "12"]), 'kvant kimyosi', taklif=False)
P('8b.iv', m('Reaksion qobiliyat tartibi', 1, "HOMO–LUMO energiya oralig'i (ΔE) kamayishi bo'yicha: benzol → antratsen → pentatsen; demak reaksion qobiliyat shu tartibda **ortadi** (eng faol — pentatsen).\n\n*[Tarjimon izohi: asl matnda ΔE qiymatlari buzilgan; ular bet tasviridan olinib, $h^2/(8m_ed^2) = 1.046\\times10^{-18}$ J bilan tekshirilgan.]*"),
 "Quti uzunligi ortsa, sathlar orasidagi masofa qanday o'zgaradi?", "Kichik ΔE — oson qo'zg'aladigan va faolroq molekula.", ("Quti uzaysa HOMO–LUMO oralig'i qanday bo'ladi?", ["Kamayadi", "Ortadi", "O'zgarmaydi"]), 'kvant kimyosi', taklif=False)
P('8b.v', m('Spektrlarni moslashtirish', 2, "Yuqori spektr — **antratsen (A)**, o'rta spektr — **pentatsen (P)**, pastki spektr — **benzol (B)**."),
 "Kichik ΔE uzunroq to'lqin uzunligida yutilishni bildiradi.", "Benzol UB sohada, pentatsen ko'rinuvchi sohada yutadi.", ("Pentatsen qaysi sohada yutadi?", ["Ko'rinuvchi (uzun to'lqin)", "Vakuum UB", "Radio"]), 'spektroskopiya, kvant kimyosi', taklif=False)
P('8c.i', s('π elektronlar soni', 5, 24000, 'elektron', 1),
 "Har bir uglerod uchta olti burchak orasida taqsimlangan.", "Bir birlikda 6/3 = 2 ta uglerod, ya'ni 2 ta π elektron.", ("Grafenda bitta olti burchakka nechta uglerod to'g'ri keladi?", ["2", "6", "3"]), 'kristallokimyo, kvant kimyosi', taklif=False)
P('8c.ii', s('E', 8, 1.48e-18, 'J', 5),
 "Ikki o'lchamli qutida berilgan energiyagacha bo'lgan holatlar soni yuza bilan bog'liq.", "$N_{holat} = \\dfrac{\\pi R^2}{4}$ yaqinlashuvidan foydalaning (muqobil yechimda 1.23×10^−19^ J).", None, 'kvant kimyosi', taklif=False)
P('8c.iii', t("Katta namunada energiya oralig'i", 2, 'Kichik|Teng|Katta', 'Kichik'),
 "Namuna o'lchami ortganda sathlar zichlashadi.", "Energiya oralig'i kamaysa, o'tkazuvchanlik ortadi.", ("Namuna kattalashsa o'tkazuvchanlik qanday bo'ladi?", ["Ortadi", "Kamayadi", "O'zgarmaydi"]), 'kvant kimyosi, qattiq jism')

# ---- audit tuzatmalari (25-dekabr) ----
OZ('1a.i')
TUZ('1a.ii', [m('B~4~H~10~ tuzilishi', 2, "styx = 4012: 4 ta B–H–B ko'prik, 0 ta BBB uch markazli bog', 1 ta B–B bog', 2 ta BH~2~ guruh. Rasmiy yechim:\n\n‹y3 b6›\n\nIkkala tuzilishdan istalgan biri (haqiqiy yoki maqbul) to'liq ball oladi.")])
TUZ('1a.iii', [m('B~4~CCl~6~O tuzilishi', 2, "Markaziy B atomi tetraedrik (to'rtta bog': C≡O, ikkita BCl~2~ va bitta B), uchta trigonal tekis B atomi har biri ikkita Cl tutadi. Rasmiy yechim:\n\n‹y4 b7›")])
TUZ('1.b', [s('B–B bog\'ning uzilish entalpiyasi', 2, 327, 'kJ mol^−1^', 1)], i1="Avval 2BCl~3~ → B~2~Cl~4~ + Cl~2~ reaksiyasining Δ~r~H° ini hosil bo'lish entalpiyalaridan toping.", i2="Shu entalpiyani bog' energiyalari orqali (uzilgan bog'lar − hosil bo'lgan bog'lar) ifodalang va E(B–B) ni ajrating.",
    kalit=None, yechim="Hosil bo'lish entalpiyalaridan: Δ~r~H° = (−489) − 2(−403) = +317 kJ.\n\nBog' energiyalaridan: Δ~r~H° = 6×443 − (4×443 + 242 + E(B–B)).\n\n317 = 2658 − 1772 − 242 − E(B–B), ya'ni **E(B–B) = 327 kJ/mol**.\n\n‹y5 b8›\n\n2 ball", teg='termodinamika, tuzilish va bog\'lanish')
TUZ('1.c', [m('1 — trimetil borat', 2, "B(OCH~3~)~3~ (faqat formula uchun 1 ball)"), m('2 — fenilboroksin', 2, "(C~6~H~5~BO)~3~: B~3~O~3~ halqasi, har bir B da C~6~H~5~ (x = 2 yoki 4 ham maqbul)"), m('3 — BCl~3~', 2, "BCl~3~ (tekis uchburchak)"), m('4 — ammiak-boran', 2, "H~3~B–NH~3~ (BNH~6~, shakliy zaryadlar shart emas)"), m('5 — borazin', 2, "B~3~N~3~H~6~: B va N almashinib keladigan olti a'zoli halqa, har bir atomda bitta H\n\nRasmiy jadval:\n\n‹y7 b10›")],
    i1="Diboran CH~3~OH bilan, ammiak bilan va Cl~2~ bilan reaksiyaga kirishadi; har birining mahsulotini yozing.", i2="2-birikmaning molyar massasini muzlash haroratining pasayishidan toping: M = m / (ΔT/K × 0.025 kg).")
TUZ('2.i', [m('Izomerlar', 4, "Pt(py)(NH~3~)BrCl uchun uchta geometrik izomer (ortiqcha tuzilish uchun −1 ball):\n\n‹y10 b12›")])
TUZ('2.ii', [m('cis-[Pt(NH~3~)(NO~2~)Cl~2~]^−^', 2, "PtCl~4~^2−^ → NH~3~ → NO~2~^−^ (trans-effekt: NO~2~^−^ > Cl^−^ > NH~3~):\n\n‹y11 b12›"), m('trans-[Pt(NH~3~)(NO~2~)Cl~2~]^−^', 2, "PtCl~4~^2−^ → NO~2~^−^ → NH~3~:\n\n‹y12 b12›")])
TUZ('2b.ii', [t("[piridin] = 0.10 mol/L da", 1, "Piridinli mahsulotning ko'p qismi erituvchi ishtirokidagi (k~s~) o'rin olish yo'li bilan hosil bo'ladi|Piridinli mahsulotning ko'p qismi to'g'ridan-to'g'ri o'rin olish (k~Y~) yo'li bilan hosil bo'ladi|Ikkala yo'l bilan taqqoslasa bo'ladigan miqdorda mahsulot hosil bo'ladi|Ikki yo'l orqali hosil bo'lgan mahsulotlarning nisbiy miqdori haqida xulosa chiqarib bo'lmaydi", "Piridinli mahsulotning ko'p qismi to'g'ridan-to'g'ri o'rin olish (k~Y~) yo'li bilan hosil bo'ladi")], i2="k~Y~[Y] ni k~S~ bilan solishtiring: k~Y~[Y] = 5.8×10^−3^ × 0.10.")
TUZ('2.c', [s('Platina massasi', 1, 2.0e-7, 'g', 5), s('Bitta nanozarrachadagi oltin atomlari', 2, 7.1e4, 'atom', 10), s('Oltin massasi', 2, 1.5e-4, 'g', 10)], ball=None)
TUZ('3c.i', ball=6, maydonlar=[m('Oltita tenglama', 6, "To'rtta muvozanat konstantasi ifodasi (har biri 2/3 ball... jami 2 ball), Mo bo'yicha moddiy balans (2 ball) va S bo'yicha moddiy balans (2 ball):\n\n$[\\mathrm{MoOS_3^{2-}}][\\mathrm{H_2S}]/[\\mathrm{MoS_4^{2-}}] = 1.3\\times10^{-5}$, va hokazo; $2.0\\times10^{-7} = \\sum[\\mathrm{Mo}]$; $8.0\\times10^{-7} = 4[\\mathrm{MoS_4^{2-}}]+3[\\mathrm{MoOS_3^{2-}}]+2[\\mathrm{MoO_2S_2^{2-}}]+[\\mathrm{MoO_3S^{2-}}]+[\\mathrm{H_2S}]$. Har qanday ekvivalent ko'rinish qabul qilinadi.")])
TUZ('4.a', [t('● (to\'ldirilgan qora doira)', 3, 'Cu|O|Ba|Y', 'Cu', oz=True), t('○ (ochiq doira)', 3, 'Cu|O|Ba|Y', 'O', oz=True), t('⊗ (kesishgan chiziqli doira)', 3, 'Cu|O|Ba|Y', 'Ba', oz=True), t('nuqtali doira', 3, 'Cu|O|Ba|Y', 'Y', oz=True)],
    i1="Yacheykada eng ko'p uchraydigan atom turini aniqlang: formulada Cu 3 ta, O 7 ta.", i2="Y va Ba — metall, markazga yaqin joylashgan: yagona Y atomi yacheyka markazida.", yechim="‹y17 b22›\n\nBelgilar: ● — Cu, ○ — O, ⊗ — Ba, nuqtali doira — Y.\n\nHar bir element uchun 3 ball; jami 12 ball. Haqiqiy tuzilish ortorombik (a ≠ b ≠ c), lekin taxminan tetragonal, a ≈ b ≈ c/3.")
TUZ('4d.iv', [m('Tenglama', 4, "YBa~2~Cu~3~O~7−δ~(s) + (14 − 2δ) H^+^(aq) + (9 − 3δ) I^−^(aq) → Y^3+^(aq) + 2 Ba^2+^(aq) + 3 CuI(s) + (7 − δ) H~2~O(l) + (2 − δ) I~3~^−^(aq)\n\nyoki\n\nYBa~2~Cu~3~O~7−δ~(s) + (14 − 2δ) H^+^(aq) + (7 − 2δ) I^−^(aq) → Y^3+^(aq) + 2 Ba^2+^(aq) + 3 CuI(s) + (7 − δ) H~2~O(l) + (2 − δ) I~2~(aq)")],
    yechim="$$\\mathrm{YBa_2Cu_3O_{7-\\delta}(s) + (14-2\\delta)\\,H^+(aq) + (9-3\\delta)\\,I^-(aq) \\rightarrow Y^{3+}(aq) + 2\\,Ba^{2+}(aq) + 3\\,CuI(s) + (7-\\delta)\\,H_2O(l) + (2-\\delta)\\,I_3^-(aq)}$$\n\n— yoki —\n\n$$\\mathrm{YBa_2Cu_3O_{7-\\delta}(s) + (14-2\\delta)\\,H^+(aq) + (7-2\\delta)\\,I^-(aq) \\rightarrow Y^{3+}(aq) + 2\\,Ba^{2+}(aq) + 3\\,CuI(s) + (7-\\delta)\\,H_2O(l) + (2-\\delta)\\,I_2(aq)}$$\n\nZarralar uchun 2 ball, koeffitsientlar uchun 2 ball.")
TUZ('5a.ii', [m('Rezonans tuzilishlar', 4, "Sitozin: amino guruhidagi N ning juftlashmagan elektron jufti halqa orqali N-3 ga siljiydi; N-3 da manfiy, NH~2~^+^ da musbat shakliy zaryad (har biri 2 ball, 1 ball zaryadlar uchun):\n\n‹y19 b27›")])
TUZ('5.b', [m('Metillanish mahsulotlari', 4, "Metillangan guanin (metil guruh * bilan belgilangan NH~2~ azotida; protonlangan shakli ham to'liq ball) va S-adenozilgomotsistein (SAM dan metil ketgandan keyingi qism), har biri 2 ball:\n\n‹y20 b28›")])
TUZ('5.c', [m('A — oraliq zarracha', 2, "A — uch a'zoli siklik sulfoniy (tiiranoniy) ioni, Cl^−^ qarshi ioni bilan:\n\n‹y22 b28›")], i1="S atomining erkin elektron jufti molekuladagi C–Cl uglerodiga hujum qiladi.")
TUZ('5.d', [t('i — ENG FAOL', 2, 'I|II|III', 'II'), t('i — ENG KAM FAOL', 2, 'I|II|III', 'I'), t('ii — ENG FAOL', 2, 'I|II|III', 'I'), t('ii — ENG KAM FAOL', 2, 'I|II|III', 'III'), t('iii — ENG FAOL', 2, 'I|II|III', 'II'), t('iii — ENG KAM FAOL', 2, 'I|II|III', 'I')])
TUZ('5.e', [m('J', 2, "J — NIS bilan yodlangan aromatik birikma (aril yodid); boshqa regioizomer uchun 1 ball.\n\n‹y26 b30›"), m('K', 4, "K — N-alkillangan hosila: NaH ta'sirida N–H deprotonlanadi va nosil-epoksid (glisidil nozilat) bilan alkillanadi; epoksid halqasi saqlanadi (stereokimyosi bilan; enantiomer uchun 3 ball).")],
    i1="NIS — elektrofil yodlash reagenti; qaysi aromatik uglerod eng nukleofil?", i2="NaH deprotonlaydi; hosil bo'lgan anion nozilat (OSO~2~Ar) ni siqib chiqaradi, epoksid esa saqlanadi.")
TUZ('5.f', [m('Z — reaktiv oraliq mahsulot', 4, "Z (C~21~H~18~N~2~O~4~S) — spirosiklopropan-dienon: fenolat (NaHCO~3~ ta'sirida) molekula ichida C–Cl ni siqib chiqarib, siklopropan halqasini hosil qiladi; keyin guanin shu halqani ochib alkillanadi. Eliminirlanish mahsuloti uchun 1 ball.\n\n‹y27 b31›")],
    i1="NaHCO~3~ fenolni deprotonlaydi.", i2="Hosil bo'lgan fenolat o'zining CH~2~Cl guruhidagi uglerodga ichki hujum qiladi (HCl yo'qoladi, brutto formula C~21~H~18~N~2~O~4~S dagi Z ga mos keladi).")
TUZ('6.a', [m('A', 2, "A — 2-bromfenilatsetonitril (2-BrC~6~H~4~CH~2~CN):\n\n‹y29 b33›")])
TUZ('6.b', [m('B', 4, "B — spiro-ketal (1,3-dioksolan) va CN guruhli indenga o'xshash birikma; ikkita CH~2~ triplet (4.97 va 4.85, 2H) OCH~2~CH~2~O fragmentiga mos. Rasmiy tuzilish:\n\n‹y30 b33›\n\nYaMR ga mos kelmaydigan, lekin ishonarli muqobil uchun 2 ball.")])
TUZ('6.c', [m('C', 2, "C — rasmiy yechimdagi (yuqori chap) NH va C=O saqlagan siklik oraliq mahsulot (laktam). Barcha tuzilishlar:\n\n‹y32 b34›"), m('D', 2, "D — ikkilamchi amin (NH), ko'prikli bitsiklik; E ni olish uchun asos"), m('F', 2, "F — E ning dinitro hosilasi (N-trifluoroatsetil himoyasi bilan)\n\nF ning rasmiy tuzilishi:\n\n‹y32 b34›")])
TUZ('6.d', [m('X', 2, "X — glioksal (OHC–CHO): o-diaminni xinoksalin halqasiga aylantiradi"), m('Y', 2, "Y — suvli NaOH (yoki amidni gidrolizlovchi boshqa har qanday reagent): CF~3~CO himoyasini olib tashlaydi"), m('H', 2, "H — N-trifluoroatsetil himoyali xinoksalin (rasmiy yechim):\n\n‹y33 b34›"), m('Reagentlar tartibi', 2, "Avval X (glioksal), so'ng Y (NaOH)")],
    i1="G da ikkita qo'shni NH~2~ guruh (o-diamin) va himoyalangan ikkilamchi amin bor.", i2="Qaysi 1,2-dikarbonil birikma o-diamin bilan pirazin halqasini beradi? Himoya guruhi oxirgi bosqichda olib tashlanadi.",
    kalit=("G dagi qo'shni ikkita NH₂ guruh qaysi turdagi reagent bilan halqa hosil qiladi?", ["1,2-dikarbonil birikma", "Spirt", "Alkil galogenid"]))
TUZ('7a.i', [m('Regioizomerlar', 3, "Dien va dienofil orasidagi ikkita regioizomer mahsulot (har qanday mantiqiy Diels–Alder mahsuloti uchun 1 ball, regioizomerlik munosabati uchun 2 ball):\n\n‹y34 b35›")])
TUZ('7a.ii', [m('Enantiomerlar', 3, "Ikkita enantiomer (1 ball + 2 ball):\n\n‹y35 b36›")])
TUZ('7a.iii', [m('Diastereomerlar', 3, "Ikkita diastereomer (1 ball + 2 ball):\n\n‹y36 b36›")])
TUZ('7b.i', [m('Dien', 5, "Aylana ichiga olingan uglerod — dienning N dan uzoqdagi terminal CH~2~ uglerodi (2 ball); rezonans tuzilish N^+^= (2 ball); rasmiy zaryadlar (1 ball):\n\n‹y37 b37›")], ball=None)
TUZ('7b.ii', [m('Dienofil', 5, "Aylana ichiga olingan uglerod — karbonilga konjugatlangan β-uglerod, terminal CH~2~ (2 ball); rezonans tuzilish (enolyat, O^−^) (2 ball); rasmiy zaryadlar (1 ball):\n\n‹y38 b37›")])
TUZ('7b.iii', [m('Asosiy mahsulot', 5, "Belgilangan donor va akseptor uglerodlar bog'lanadi (stereokimyo baholanmaydi):\n\n‹y39 b38›")])
TUZ('7.c', [m('Ferment mahsuloti', 8, "Stereokimyoli mahsulot (noto'g'ri enantiomer — 4 ball, noto'g'ri diastereomer — 2 ball, noto'g'ri regioizomer — 0 ball):\n\n‹y40 b39›")])
TUZ('7d.i', i2="Linus Poling: ferment aktivlanish to'sig'ini qaysi tuzilmani barqarorlashtirish orqali pasaytiradi?", kalit=None)
TUZ('7d.ii', i1="Katalizator ΔG° ga ta'sir qiladimi?", i2="Katalizator oldinga ham, teskari reaksiyaga ham bir xil darajada ta'sir qiladi.", kalit=None)
TUZ('7d.iii', i2="Ferment ikki substratni faol markazda bog'laydi: ularning erkin harakati (translyatsion/aylanma erkinlik) qanday o'zgaradi?")
TUZ('8b.ii', [m('Elektronlar joylashuvi va π elektronlar soni', 2, "Antratsenda 14 ta π elektron: (1;1), (2;1), (3;1), (4;1), (5;1), (1;2), (2;2) sathlari har biri ↑↓ bilan to'ladi (7 sath × 2 e^−^)."), m('Kvant sonlari', 2, "To'lgan sathlar: (1;1), (2;1), (3;1), (4;1), (5;1), (1;2), (2;2). Eng past bo'sh sath: (6;1) va (3;2) (ikkalasi bir xil energiyali).")],
    yechim="Antratsen:\n\n| Sath (n~x~; n~y~) | Elektronlar |\n|---|---|\n| (6; 1) va (3; 2) (bir xil energiya) | bo'sh |\n| (2; 2) | ↑↓ |\n| (1; 2) | ↑↓ |\n| (5; 1) | ↑↓ |\n| (4; 1) | ↑↓ |\n| (3; 1) | ↑↓ |\n| (2; 1) | ↑↓ |\n| (1; 1) | ↑↓ |\n\n‹y45 b45›\n\nElektronlarning to'g'ri joylashtirilishi va π elektronlar soni uchun 2 ball; kvant sonlari uchun 2 ball. Jami 4 ball. Qo'shimcha bo'sh sathlar uchun jarima yo'q.")
TUZ('8b.iii', [m('Benzol diagrammasi', 6, "w = 1: sathlar (1;1) ↑↓; (2;1) va (1;2) — aynigan, har biri ↑↓; eng past bo'sh sath (2;2). 6 ta π elektron:\n\n‹y46 b45›\n\nTo'g'ri diagramma 2 ball, elektronlar va soni 2 ball, kvant sonlari 2 ball.")])
TUZ('8b.iv', [s('Benzol uchun ΔE', 1, 3.14e-18, 'J', 2), s('Antratsen uchun ΔE', 1, 5.81e-19, 'J', 2), s('Pentatsen uchun ΔE', 1, 1.26e-19, 'J', 2), t('Reaksion qobiliyat ortishi tartibi', 1, 'B, A, P|B, P, A|A, B, P|A, P, B|P, A, B|P, B, A', 'B, A, P', oz=True)],
    i1="ΔE = E(eng past bo'sh) − E(eng yuqori band); energiya birligi $h^2/(8m_ed^2)$ ni d = 240 pm da fundamental doimiylardan hisoblang.", i2="Sathlar energiyasi $(n_y^2 + n_x^2/w^2)$ birlikda; benzolda w = 1, antratsenda w = 3, pentatsenda w = 5. Eng yuqori band va eng past bo'sh sathlarni ayiring.",
    kalit=("Quti uzaysa HOMO–LUMO oralig'i qanday bo'ladi?", ["Kamayadi", "Ortadi", "O'zgarmaydi"]),
    yechim="Birlik: $h^2/(8m_ed^2) = 1.046\\times10^{-18}$ J.\n\n| Molekula | ΔE (birlik) | ΔE (J) |\n|---|---|---|\n| Benzol | E(2;2) − E(1;2) = 3 | 3.14×10^−18^ (muqobil: E(3;2) − E(2;2) = 5 → 5.23×10^−18^) |\n| Antratsen | E(6;1) − E(2;2) = 5/9 | 5.81×10^−19^ |\n| Pentatsen | E(3;2) − E(9;1) = 3/25 | 1.26×10^−19^ |\n\nReaksion qobiliyat ΔE ga teskari: B < A < P. Har biri 1 ball, tartib 1 ball. Jami 4 ball.")
TUZ('8c.i', [s('Olti burchakli birliklar soni', 2, 12000, '', 3), s('π elektronlar soni', 3, 24000, 'elektron', 3)])
TUZ('8c.ii', i2="$N_{holat}$ — (n~x~, n~y~) to'rining to'ldirilgan chorak doirasidagi nuqtalar soni.")
