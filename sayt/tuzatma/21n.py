_md = open('/home/claude/olimpiada-arxivi/Olimpiada_arxivi_UZ/IChO/2021/IChO2021_nazariy_yechimlar_UZ.md', encoding='utf-8').read()
def md(boshi, oxiri, orq=False):
    i = _md.index(boshi); j = _md.index(oxiri, i + len(boshi))
    return _md[i:j].strip()

ulush({1: 11, 2: 11, 3: 8, 4: 11, 5: 12, 6: 13, 7: 13, 8: 11, 9: 10})
# kirishdagi ball jadvallari
for _n, _oxir in ((2, '‹m8 b13›'), (3, 'Ushbu masalada kyuveta'), (7, 'Professor Nozoe')):
    kes(_n, 'kirish', '| Umumiy ballning' if _n != 7 else '| 13 % (umumiy', _oxir)

# 1
kochir('1.B.2', 'kontekst', "$C$ ni $k_1$ va $k_2$ orqali", '1.B.1', 'shart', oxiri="Sirt yuzasi", boshiga=False)
qosh('1.B.4', 'shart', "‹m7›")
kes('1.B.4', 'yechim', "‹y7 b14›")
# 2
kochir('2.A.2', 'kontekst', "3-tenglama uchun juda past", '2.A.1', 'shart', oxiri="Quyidagi jarayonning", boshiga=False)
yechim('2.A.3', md("H~2~, HD va D~2~ konsentratsiyalarining yig'indisi", "<!-- sahifa 20 -->"))
# 4
almash('4.B.2', 'yechim', "‹y11 b31›", "")
ochir('4.B.2', 'yechim', "Fudzi tog'i")
kochir('4.B.4', 'kontekst', "Atmosferadagi kislorodning", '4.B.3', 'shart', boshiga=False)
yechim('4.B.3', md("**1-yechim:**\n\n(9) dan 3776 m", "**B.4** (9 ball)").replace('<!-- sahifa 32 -->', ''))
yechim('4.B.4', md("(10) dan:\n$\\mathrm{Zn^{2+}", "<!-- sahifa 34 -->"))
# 5
kochir('5.A.3', 'kontekst', "‹m15 b23›", '5.A.2', 'shart', oxiri="**C** ning ksilol", boshiga=False)
yechim('5.A.2', md("Aromatik barqarorlashuv energiyasini (ASE) har bir", "**C** ning ksiloldagi"))
qosh('5.B.1', 'yechim', md("**Javob:** Na~2~SiF~6~ + Ce~2~", "- **CCl~4~ ning"))
# 6
kochir('6.A.3', 'kontekst', "‹m17 b27›", '6.A.2', 'shart', oxiri="Metall oksidlari MO", boshiga=False)
kes('6.A.3', 'yechim', "| | CaO", "> Kristall panjara entalpiyasi")
kochir('6.B.3', 'shart', "**A** — izolyator", '6.B.4', 'kontekst')
kes('6.B.3', 'yechim', "**A** — izolyator")
almash('6.B.3', 'yechim', "> ‹y201›", "‹y52›")
almash('6.C.1', 'yechim', "> ‹y202›", "‹y53›")
kes('6.C.1', 'yechim', "‹y24 b48›", "> *n* = *m* = 12")
kochir('6.C.2', 'kontekst', "‹m20 b30›", '6.C.1', 'shart', oxiri="Rux kompleksi", boshiga=False)
# 7
almash('7.A.1', 'yechim', "> ‹y203›", "‹y54›")
kochir('7.A.3', 'kontekst', "‹m26 b35›", '7.A.2', 'shart', boshiga=False)
kes('7.A.2', 'yechim', "**A** uchun mos tuzilishni **tanlang**. (2 ball)", "> **III**")
kochir('7.B.1', 'kontekst', "‹m27 b35›", '7.A.3', 'shart', oxiri="### B qism", boshiga=False)
yechim('7.A.3', "‹y55›\n\n" + md("*8 (3 ball): terminal alkin", "\n## ") if False else "‹y55›\n\n" + md("*8 (3 ball): terminal alkin", "<!-- sahifa 59 -->").replace('<!-- sahifa 58 -->', ''))
almash('7.B.1', 'yechim', "> ‹y205›", "‹y56›")
# 8
almash('8.A.1', 'yechim', "> ‹y206›", "‹y57›")
almash('8.A.2', 'yechim', "> ‹y207›", "‹y58›")
kochir('8.A.3', 'kontekst', "[**D** (δ", '8.A.2', 'shart', oxiri="[5]- va undan katta", boshiga=False)
kochir('8.B.1', 'kontekst', "‹m34 b39›", '8.A.3', 'shart', oxiri="### B qism", boshiga=False)
almash('8.A.3', 'yechim', "> ‹y208›", "‹y59›")
kes('8.B.1', 'yechim', "‹y43 b69›")
# 9
kes('9.A.1', 'yechim', "**1** ning mass-spektrida")
