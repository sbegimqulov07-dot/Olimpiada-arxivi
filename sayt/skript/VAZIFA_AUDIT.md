# Vazifa: tayyor yilni to'liq tekshirish va tuzatish

Avval `/home/claude/icho/skript/YORIQNOMA.md` ni o'qi. Senga bitta kod (masalan `15n`) beriladi. Kalit bor, lekin shoshib yozilgan: ba'zi variantlar savoldagidan farq qiladi, ba'zi ballar va foizlar taxminiy, ba'zi punktlarda kichik savol tushib qolgan, ba'zi javobda "rasmda" deb rasm qo'yilmagan.

Tartib (tejamkor bo'l: har narsani bir marta o'qi, chiqishlarni qisqart):
1. `./qur.sh <kod>` va `python3 tekshir_yil.py <kod>` — muammolar ro'yxati.
2. Masalama-masala `python3 korsat.py <kod> <n>` ni o'qi. HAR BIR maydonni rasmiy yechim bilan solishtir: javob to'g'rimi, son va birlik to'g'rimi, variantlar aynanmi va to'liqmi, savol so'ragan hamma narsa bormi, ballar rasmiymi (`[RASMIY BALL JADVALI]`, `rasmiy ball`). Savol, kontekst, yechim matnini 6 ta belgi bo'yicha ko'r. Xatolarni darrov `kalit/<kod>.py` va `tuzatma/<kod>.py` ga yoz. Yechim matnida javob ko'rinmasa (belgi ✓ rasmda bo'lsa) asl PDF betini och: `pdftoppm -r 80 -png -f N -l N <pdf> /tmp/<kod>` → Read.
3. Rasmlar: ikkala hujjatning ishlatilgan rasmlarini `varaq` bilan ko'r, yomon kesmalarni tuzat.
4. Rasmiy foizlar (ulush): manbada masalaning umumiy balldagi foizi yozilgan bo'lsa tekshir, noto'g'ri bo'lsa `ulush({...})`, umuman yo'q bo'lsa `ulush(None)`.
5. `./qur.sh <kod>` → `tekshir_yil.py` toza bo'lguncha. Oxirida 2 ta masalaning telefon ko'rinishini tekshir (biri rasmga boy).

Hisobot (10 qatorgacha): nechta javob xato edi va qaysilari (punkt: eski → yangi), nechta variant/ball/matn/rasm tuzatildi, hal bo'lmagan joylar.
