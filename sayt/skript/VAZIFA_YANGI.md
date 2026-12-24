# Vazifa: yangi yil(lar)ni saytga qo'shish

Avval `/home/claude/icho/skript/YORIQNOMA.md` ni o'qi. Senga kod(lar) beriladi (masalan `85n` = IChO 1985 nazariy turi). Faqat NAZARIY masalalar kerak, amaliy (laboratoriya) qismi olinmaydi.

Har yil uchun:
1. Hujjatni qator raqamlari bilan o'qi: `cat -n <fayl>_UZ.md` (yechimlar alohida faylda bo'lsa uni ham). Bir marta to'liq o'qi.
2. Xarita yoz: `skript/yil/<kod>.txt`. Qatorlar:
```
FAYL m IChO1985_nazariy_va_amaliy_masalalar_yechimlar_UZ.md
FAYL y IChO2016_nazariy_yechimlar_UZ.md            # faqat yechimlar alohida faylda bo'lsa
MANBA Yechimlar — 17-IChO (Bratislava, 1985) rasmiy yechimlarining o'zbekcha tarjimasi (A. Sirota, IUVENTA to'plami).
MALUMOT m:9-18                                     # doimiylar, formulalar (bo'lsa)
M 1 | Alyuminiy namunasidagi gaz hajmi | 6         # masala raqami | qisqa mazmunli nom | rasmiy foiz (bo'lmasa bo'sh)
K m:23-30                                          # masalaning umumiy sharti
P 1.1                                              # punkt raqami: manbadagidek; harfli bo'lsa 1.a, 1.b
C m:33-35                                          # shu punktdan oldin chiqqan yangi ma'lumot (bo'lsa)
S m:31-32                                          # savolning o'zi
Y m:43-58                                          # shu punktning rasmiy yechimi (y:… ham bo'ladi, bir nechta oraliq vergul bilan)
```
   Masalada punkt raqamlari bo'lmasa, savollarni o'zing 1.1, 1.2 … deb ajrat (bitta savol bo'lsa 1.1). Qator o'rtasidan bo'lish kerak bo'lsa `tuzatma` dagi `kochir`/`kes` dan foydalan. Yechimi manbada yo'q punkt: Y qatorisiz qoldir, kalitda `m(...)` ga "Manbada rasmiy javob berilmagan" deb yoz.
3. Kalit yoz: `kalit/<kod>.py` — har punktga `P(...)`. Eski yillarda javob ko'pincha son yoki tenglama: son bo'lsa `s`, tenglama bo'lsa `m`. Hisobni o'zing ham tekshir; rasmiy yechimda hisob xatosi bo'lsa rasmiy qiymatni saqla va yechimga `[Tarjimon izohi: to'g'ri hisob ... beradi]` qo'sh, tolerantlikni (`foiz`) ikkala qiymatni qamraydigan qilib ber.
4. `./qur.sh <kod>` → ISHLATILMAGAN qatorlarni ko'r (savol yoki yechim tushib qolmaganmi) → `python3 tekshir_yil.py <kod>` toza bo'lguncha.
5. Rasmlarni `varaq` bilan ko'r, yomon kesmalarni tuzat. Bitta-ikkita masalaning telefon ko'rinishini tekshir.

Hisobot (yil boshiga 3–4 qator): masala va punkt soni, son/tanlov/matn maydonlari soni, manbadagi xatolar, hal bo'lmagan joylar.
