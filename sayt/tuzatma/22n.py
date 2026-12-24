_M = '/home/claude/olimpiada-arxivi/Olimpiada_arxivi_UZ/IChO/2022/IChO2022_nazariy_masalalar_UZ.md'
_Y = _M.replace('masalalar', 'yechimlar')

def _olib(fayl, boshi, oxiri):
    """Tarjima hujjatidan 'boshi' bilan boshlangan qatordan 'oxiri' bilan boshlangan qatorgacha (usiz)."""
    L = open(fayl, encoding='utf-8').read().split('\n')
    i = next(k for k, l in enumerate(L) if l.startswith(boshi))
    j = next(k for k in range(i + 1, len(L)) if L[k].startswith(oxiri))
    x = '\n'.join(l for l in L[i:j] if not l.startswith(('<!--', '*Q', '*Nazariy', '[Javob uchun joy]')))
    # bet chegarasida uzilgan jumlalarni ulash
    x = x.replace("kichik sinfi bo'lib,\n", "kichik sinfi bo'lib, ")
    while "bo'lib, \n" in x: x = x.replace("bo'lib, \n", "bo'lib, ")
    while '\n\n\n' in x: x = x.replace('\n\n\n', '\n\n')
    return x.strip()

# Parser tushirib qoldirgan punktlararo ma'lumotlar
kontekst('1.1', _olib(_M, '![Asl manba, 7-bet]', '**0.1-rasm**') + "\n\n**0.1-rasm.** Rang g'ildiragi.")
almash('1.1', 'shart', "**Umumiy ko'rsatmalar**dagi **0.1-rasm**", "yuqoridagi **0.1-rasm**")
for p, b in [('1.4', 'Oltin nanozarrachalar sintezi vodorod'), ('1.5', 'Nishon nuklein kislotani kolorimetrik'), ('2.2', 'Shpinel tuzilishli qora sopol'),
             ('2.4', "Qora sopol siriga qo'shimcha"), ('3.3', 'Yaqinda DAC'), ('3.7', 'Seolit tipidagi'), ('3.11', 'ZIF-8 katalizator sifatida'),
             ('3.12', 'ZIF-8 nisbatan yuqori'), ('4.2', "Oltingugurtdan tashqari"), ('4.4', 'Litiy-oltingugurt akkumulyatori nazariy'),
             ('4.6', "O'rtacha ishchi kuchlanishi 3.8"), ('4.7', 'Elementar oltingugurt odatda'), ('4.8', '"Moki effekti"'),
             ('4.12', "Tadqiqotlar shuni ko'rsatdiki"), ('9.2', '(*R*)-Epixlorgidrin'), ('9.4', 'Diketal **14**')]:
    kontekst(p, _olib(_M, b, '**%s**' % p))

# 3.11: variantlar rasmi 3.12 ga o'tib qolgan edi
qosh('3.11', 'shart', _olib(_M, '![Asl manba, 19-bet]', '[Javob uchun joy]'))
# 4.11: savolning davomi 4.12 ga o'tib qolgan edi
shart('4.11', _olib(_M, '**4.11**', 'Tadqiqotlar').replace('**4.11** (6.0 ball) ', ''))
# 6.7: variantlar rasmi tushib qolgan edi
qosh('6.7', 'shart', _olib(_M, '![Asl manba, 33-bet]', '<!-- sahifa 34'))
almash('6.5', 'shart', "har bir noto'g'ri yulduzcha uchun 0 ballgacha ball ayiriladi.", "har bir noto'g'ri yulduzcha uchun ball ayiriladi; umumiy natija noldan pastga tushmaydi.")

kirish(7, _olib(_M, 'Murakkab peptidlar', '**7.1**'))
kirish(9, _olib(_M, '*Curculigo capitulata* o', '**9.1**'))

# Yechimlar
qosh('1.4', 'yechim', "Oltin atomlarining umumiy soni: (1 ball)", boshiga=True)
yechim('2.9', _olib(_Y, '**2.9**', '## ').replace('**2.9** (2.0 ball)', ''))
qosh('4.10', 'yechim', r"$$[\mathrm{Li_2S_6}] > [\mathrm{LiS_6^-}] > [\mathrm{LiS_3^\bullet}] > [\mathrm{S_6^{2-}}]$$", boshiga=True)
yechim('4.11', _olib(_Y, '**4.11**', '**4.12**').replace('**4.11** (6.0 ball)', ''))
almash('7.1', 'yechim', "ketenimin tipidagi ion juftli tuzilish ^−^CH~2~=C=N^+^(Ts)(CH~3~)", "ketenimin tipidagi rezonans tuzilish ^−^CH=C=N^+^(Ts)(CH~3~)")

# Markdown "(a) ...", "(2) ..." qatorlarini noto'g'ri raqamlangan ro'yxatga aylantirib yubormasin
almash('4.2', 'yechim', "(a) da NaOH", r"\(a) da NaOH")
almash('4.2', 'yechim', "(b) da oksidlanish", r"\(b) da oksidlanish")
almash('4.11', 'yechim', "(2) − (1):", r"\(2) − (1):")
