# 00n tuzatmalari: punkt raqami sarlavhalari, katakchalar, raqamlashni rasmiy yechimlar to'plamiga (5.x, 6.x) moslash
for p, r in [('1.%d' % i, '1-%d' % i) for i in range(1, 10)] + [('2.%d' % i, '2-%d' % i) for i in range(1, 9)] + \
            [('3.%d' % i, '3-%d' % i) for i in range(1, 8)] + [('4.%d' % i, '4-%d' % i) for i in range(1, 10)] + \
            [('5.%d' % i, '2-%d' % (i + 8)) for i in range(1, 6)] + [('6.%d' % i, '1-%d' % i) for i in range(1, 10)]:
    almash(p, 'shart', '**%s** ' % r, '')

almash('1.2', 'shart', " X bilan belgilang.", '')
almash('1.4', 'shart', " (tegishli katakchaga X qo'ying)", '')
almash('2.1', 'shart', "X bilan belgilang: ☐ Endotermik ☐ Ekzotermik", '')
almash('2.3', 'shart', "2-2-topshiriqda", "2.2-topshiriqda")
almash('4.3', 'shart', " X bilan belgilang.", '')
almash('4.4', 'shart', " X bilan belgilang.", '')
ochir('4.5', 'kontekst', "<!-- sahifa 18 -->")
almash('4.5', 'shart', " X bilan belgilang.", '')
kes('5.1', 'shart', "[Tarjimon izohi: topshiriq 5-masalada")
almash('5.1', 'yechim', "M(HP~2~O~7~^2−^) = 175 g mol^−1^;", "M(HP~2~O~7~^2−^) = 175 g mol^−1^ [Tarjimon izohi: molyar massasi 175 g mol^−1^ bo'lgan ionning zaryadi aslida 3−, ya'ni HP~2~O~7~^3−^; hisobga ta'sir qilmaydi.];")
qosh('5.3', 'yechim', "\n\n[Tarjimon izohi: 658 pmol — nishonlangan 5′-uchlar (DNK zanjirlari) miqdori, shuning uchun 66 µM ham zanjirlar bo'yicha konsentratsiyadir. Qo'sh zanjirli molekulada ikkita 5′-uch bor; ikkalasi ham nishonlangani hisobga olinsa, qo'sh zanjirli molekulalar konsentratsiyasi 33 µM bo'ladi.]")
almash('6.7', 'shart', "6-6 masala bilan", "6.6-topshiriq bilan")
kes('6.7', 'shart', '[Tarjimon izohi: "6-6 masala"')
almash('6.7', 'yechim', "1-6 topshiriqdan", "6.6-topshiriqdan")
almash('6.8', 'shart', "6-7 masalada", "6.7-topshiriqda")
kes('6.8', 'shart', '[Tarjimon izohi: "6-7 masala"')
almash('6.8', 'yechim', "1-6 topshiriqdan", "6.6-topshiriqdan")

# variantlar savolda qoladi (katakchasiz)
almash('1.4', 'shart', "- ☐ 2-Metil-2-pentenoil xlorid\n- ☐ 1-Xlor-4-metil-3-penten\n- ☐ 4-Metil-3-pentenoil xlorid\n- ☐ 4-Metil-3-penten-1-ol\n- ☐ 4,4-Dimetil-3-butenoil xlorid", "- 2-Metil-2-pentenoil xlorid\n- 1-Xlor-4-metil-3-penten\n- 4-Metil-3-pentenoil xlorid\n- 4-Metil-3-penten-1-ol\n- 4,4-Dimetil-3-butenoil xlorid")
shart('4.3', "Bu tajribalarga ko'ra **A** quyidagi birikmalar sinflaridan qaysi biriga mansub?\n\n- spirt\n- fenol\n- aldegid\n- keton\n- kislota\n- murakkab efir\n- oddiy efir")
shart('4.4', "Bu **A** da quyidagi funksional guruhlardan qaysi biri borligini ko'rsatadi?\n\n- spirtning gidroksi guruhi\n- fenolning gidroksi guruhi\n- aldegidning karbonil guruhi\n- ketonning karbonil guruhi\n- karboksil guruhi\n- murakkab efir guruhi\n- oddiy efirning alkoksi guruhi")
shart('4.5', "Bu quyidagilardan qaysi birini ko'rsatadi?\n\n- Uglerodga bog'langan vodorodning almashinishi\n- Kislorodga bog'langan vodorodning almashinishi\n- Suyultirish effekti\n- Gidroliz")
shart('4.6', "Bu quyidagilardan qaysi birini ko'rsatadi? To'g'ri tasdiqlarni belgilang (bittadan ortiq).\n\n- Vodorod bog'lanishning kuchayishi\n- Vodorod bog'lanishning kamayishi\n- Molekulalararo vodorod bog'lanish\n- Ichki molekulyar vodorod bog'lanish\n- Vodorod bog'lanish yo'q")
qosh('6.9', 'yechim', "\n\n[Tarjimon izohi: K~sp~ = 10^−8.26^ ≈ 5.5×10^−9^ M^2^.]")

