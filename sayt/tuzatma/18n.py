# ---- 18n audit tuzatmalari ----
ulush({1: 7, 2: 8, 3: 8, 4: 6, 5: 8, 6: 7, 7: 7, 8: 9})
# 2-masala
shart('2.2', "Izolevsinning har bir stereoizomeri uchun absolut konfiguratsiyalarni belgilang.\n\n‹m2›\n\n☐ 2S,3R (L-allo-izolevsin)\n\n☐ 2R,3S (D-allo-izolevsin)\n\n☐ 2S,3S (L-izolevsin)\n\n☐ 2R,3R (D-izolevsin)")
kontekst('2.3', "‹m2›")
kes('2.3', 'yechim', "| | |\n|---|---|", "A: G°~m~ = 0 kJ mol^−1^ (L-izoleysin)")
kes('2.7', 'yechim', "374 K da 1.38 ga teng. Keyingi", "a) Hisob-kitob:")
kes('2.8', 'yechim', "Muqaddas Rim imperatori Lothar III", "Hisob-kitob:")
# 3-masala
qosh('3.7', 'shart', "‹y6›\n\nb) Ishqoriy muhit (pH = 14)\n\n‹y7›")
ochir('3.7', 'yechim', "a) Kislotali muhit (pH = 0)", "‹y6›", "b) Ishqoriy muhit (pH = 14)", "‹y7›")
kontekst('3.8', "Zaharliligi, hidi va atrof-muhitga ta'siri tufayli yoqilg'i elementlarida ammiak hosil qilish nihoyatda nomaqbul.")
kes('3.9', 'kontekst', "Gidrazinning asosli muhitda NH~3~ va N~2~ ga parchalanishi:", "Litiy asosidagi")
# 4-masala
almash('4.1', 'yechim', "{}^{1}_{1}p}$$", "2\\,{}^{1}_{1}\\mathrm{p}}$$")
almash('4.1', 'yechim', "^64^~29~Cu + ^1^~1~p", "^64^~29~Cu + 2 ^1^~1~p")
qosh('4.1', 'yechim', "[Tarjimon izohi: tarjimada protonning koeffitsienti 2 tushib qolgan; asl sxemada 2 ^1^~1~p yozilgan (massa: 64 + 2 = 64 + 2; zaryad: 30 + 1 = 29 + 2).]")
kes('4.3', 'kontekst', "Cu^^", "**1-jadval.**")
kochir('4.3', 'kontekst', "**1-jadval.**", '4.2', 'shart', oxiri="Hisob-kitob:", boshiga=False)
almash('4.2', 'shart', "0.550", "0.055")
qosh('4.2', 'shart', "[Tarjimon izohi: masala varaqasida β~4~(Cu) = 0.550 deb bosilgan, rasmiy yechimda esa 0.055 ishlatilgan.]")
kes('4.5', 'kontekst', "V~R~(mis zarrachalari) =  cm^3^ (javobni", "Oddiy tajribaviy formuladan foydalanib, A va B")
kochir('4.6', 'kontekst', "Mis zarrachalarini rux zarrachalaridan ajratish mumkin.", '4.5', 'shart', boshiga=False)
kes('4.6', 'kontekst', "V~0.001~(A) =")
kes('4.7', 'kontekst', "Q~m,theor~ =  mmol g^−1^ (javobni", "Aslida barcha")
kes('4.8', 'kontekst', "Q~v~ =  mmol cm^−3^ (javobni")
# 5-masala
kes('5.2', 'kontekst', "ρ =", "Bogemiya granati Mg")
kochir('5.5', 'kontekst', "‹m6›", '5.4', 'shart', boshiga=False)
kes('5.12', 'kontekst', "P =", "<!-- sahifa 32 -->")
kes('5.14', 'kontekst', "Agar natijani topa olmasangiz")
# 6-masala
kes('6.2', 'kontekst', "‹m10›", "Inson organizmida koprin")
ochir('6.3', 'kontekst', "‹m12›")
kes('6.4', 'kontekst', "‹m14›")
ochir('6.6', 'kontekst', "‹m16›")
kes('6.7', 'kontekst', "‹m19›", "Inson organizmida giromitrin")
kes('6.8', 'yechim', "<!-- sahifa 48 -->")
# 7-masala
kochir('7.2', 'kontekst', "‹m22›", '7.1', 'shart', oxiri="*Rasmdagi", boshiga=False)
kes('7.2', 'kontekst', "*Rasmdagi")
kes('7.4', 'kontekst', "Oldingi betdagi", "4 fosfonatni")
kes('7.5', 'kontekst', "‹m27›", "I birikmaning")
qosh('7.5', 'kontekst', "‹m28›")
kes('7.6', 'kontekst', "*Rasmdagi yozuvlar: M (75%)")
kes('7.6', 'yechim', "<!-- sahifa 55 -->")
# 8-masala
kes('8.3', 'kontekst', "☐ axiral")
kochir('8.5', 'kontekst', "‹m32›", '8.4', 'shart', oxiri="Ha + Hb:")
kes('8.5', 'kontekst', "Ha + Hb:", "Qiziq tomoni")
ochir('8.4', 'yechim', "‹y37›")
ochir('8.6', 'yechim', "‹y40›")
qosh('8.7', 'kontekst', "‹y42›")
ochir('8.7', 'yechim', "‹y42›")
# yechimdagi javob joyi qoldiqlari (bo'sh "x =  birlik" qatorlari) va kontekst/savol oxiridagi "Hisob-kitob:" sarlavhalari
_qold = re.compile(r"(?m)^[^\n=$|]{1,60}=[ ]{1,2}(?:[^\n=0-9$]{0,45}|\((?:javobni|uchta|\d)[^\n]*\))\s*$\n?")
_hisob = re.compile(r"(?m)^\s*Hisob-?(?:kitob(?:lar)?|lash)(?:lar)?:\s*$\n?")
for _p in PT.values():
    for _k in ('yechim_md', 'kontekst_md'):
        _p[_k] = re.sub(r"\n{3,}", "\n\n", _qold.sub('', _p[_k])).strip()
    for _k in ('shart_md', 'kontekst_md'):
        _p[_k] = re.sub(r"\n{3,}", "\n\n", _hisob.sub('', _p[_k])).strip()
for _r in ('4.3', '5.8', '5.15', '5.17'):
    _p = PT[_r]; _p['shart_md'] = re.sub(r"\?\s*\n(?=☐)", "?\n\n", _p['shart_md'])
almash('2.5', 'kontekst', "‹m3›", "‹y3›")
almash('2.7', 'kontekst', "‹m4›", "‹y4›")
almash('2.8', 'kontekst', "‹m5›", "‹y5›")
ochir('6.6', 'kontekst', "‹m17›")
ochir(7, 'kirish', "‹m21›")
