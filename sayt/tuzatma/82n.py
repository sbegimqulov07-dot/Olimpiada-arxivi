for r, j in (('1.a', "c) geksaamminkobalt(II) xlorid"), ('1.b', "b) 5-brom-2-gidroksi-1-geksanal"), ('1.c', "b) NH~4~^+^ / NH~3~"),
             ('1.d', "e) lakmusga nisbatan neytral eritmada Na^+^, Ca^2+^ va PO~4~^3−^ bor (bunday bo'lishi mumkin emas)"),
             ('1.f', "c) 0.84 %"), ('1.g', "c) 9.8 × 10^−9^"), ('1.h', "b) −0.90 MJ mol^−1^"), ('1.i', r"a) $\dfrac{4x^3}{(a-2x)^2} = K_p$"), ('1.k', "d) 0.07 V")):
    yechim(r, "To'g'ri javob: " + j + ".")
shart('1.i', r"""COCl~2~(g) bo'sh idishga a bosim ostida kiritiladi. U dissotsilanadi va doimiy haroratda quyidagi muvozanat qaror topadi:

2 COCl~2~(g) ⇌ C(grafit) + CO~2~(g) + 2 Cl~2~(g)

Agar x muvozanatdagi CO~2~(g) ning parsial bosimini ifodalasa, muvozanat ifodasi qanday?

a) $\dfrac{4x^3}{(a-2x)^2} = K_p$

b) $\dfrac{2x^4}{(a-2x)^2} = K_p$

c) $\dfrac{2x^3}{(a-x)^2} = K_p$

d) $\dfrac{4x^3}{(a-x)^2} = K_p$

e) $\dfrac{x^3}{(a-3x)^2} = K_p$""")
almash('4.c', 'kontekst', "0.533 g\n\n<!-- sahifa 11 -->\n\nnamunasi", "0.533 g namunasi")
shart('4.c', "Barcha tajriba ma'lumotlaridan foydalanib, birikmaning empirik formulasini keltirib chiqaring.")
_N = "\n\n"
almash('1.f', 'shart', "a) 0.021 %; b) 0.21 %; c) 0.84 %; d) 1.3 %; e) 8.4 %", _N.join(["a) 0.021 %", "b) 0.21 %", "c) 0.84 %", "d) 1.3 %", "e) 8.4 %"]))
shart('1.g', """Hajmi 1.00 dm^3^ bo'lgan eritma qo'rg'oshin yodid PbI~2~ bilan to'yintirilgan. Yodid ionlari konsentratsiyasi 2.7 mol dm^−3^. PbI~2~ ning eruvchanlik ko'paytmasini aniqlang.

[Tarjimon izohi: javob variantlariga ko'ra konsentratsiya 2.7 × 10^−3^ mol dm^−3^ bo'lishi kerak.]

a) 3.6 × 10^−6^

b) 2.0 × 10^−8^

c) 9.8 × 10^−9^

d) 2.5 × 10^−9^

e) 4.9 × 10^−9^""")
shart('1.h', """Quyidagi standart hosil bo'lish entalpiyalari berilgan:

| Birikma | ΔH^0^ |
|---|---|
| Sirka kislota | −0.50 MJ mol^−1^ |
| Karbonat angidrid | −0.40 MJ mol^−1^ |
| Suv | −0.30 MJ mol^−1^ |

Sirka kislotaning yonish ΔH^0^ qiymati:

a) 0.90 MJ mol^−1^

b) −0.90 MJ mol^−1^

c) −0.20 MJ mol^−1^

d) −2.1 MJ mol^−1^

e) 0.20 MJ mol^−1^""")
almash('1.k', 'shart', "a) −0.20 V b) −1.00 V c) 1.00 V d) 0.07 V e) −0.07 V", _N.join(["a) −0.20 V", "b) −1.00 V", "c) 1.00 V", "d) 0.07 V", "e) −0.07 V"]))
almash('5.a', 'shart', "(1) – (3) uchun", "Yuqoridagi (1)–(3) reaksiyalar uchun")
for a, b in (("CH~3~COOH  CH~3~COO^−^", "CH~3~COOH / CH~3~COO^−^"), ("NH~4~^+^  NH~3~", "NH~4~^+^ / NH~3~"), ("H~2~CO~3~  HCO~3~^−^", "H~2~CO~3~ / HCO~3~^−^"),
             ("H~2~PO~4~^−^  HPO~4~^2−^", "H~2~PO~4~^−^ / HPO~4~^2−^"), ("H~2~C~2~O~4~  HC~2~O~4~^−^", "H~2~C~2~O~4~ / HC~2~O~4~^−^")):
    almash('1.c', 'shart', a, b)
almash('1.d', 'shart', "Na+,", "Na^+^,")
