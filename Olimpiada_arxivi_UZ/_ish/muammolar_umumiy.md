# Tarjima davomida duch kelingan muammolar va ularning yechimlari

Har bir muammo ostida qo'llangan yechim yozilgan. Avval butun arxivga tegishli umumiy muammolar, keyin fayllar bo'yicha aniq muammolar (tarjima jarayonida qo'shib boriladi).

## A. Umumiy muammolar

### 1. Hajm juda katta (250 PDF, taxminan 9 000 bet, 16 mln belgi)
**Muammo:** Bir kishi yoki bitta jarayon bilan bu hajmni bir sessiyada tarjima qilib bo'lmaydi.
**Yechim:** Har fayl 22 betgacha bo'lgan qismlarga bo'lindi (633 qism). Qismlar bir nechta parallel tarjimon agentlar o'rtasida navbat orqali taqsimlandi (har qism atomar qulf bilan band qilinadi, ikki agent bitta qismni tarjima qilmaydi). Hammasi bitta umumiy ko'rsatma ([_ish/TARJIMON_KORSATMASI.md](_ish/TARJIMON_KORSATMASI.md)) va bitta lug'at ([ATAMALAR_LUGATI.md](ATAMALAR_LUGATI.md)) asosida ishlaydi. Tartib: IChO eng yangi yildan eskiga, keyin IMChO.

### 2. Atamalar izchilligi
**Muammo:** Ko'p tarjimon bir vaqtda ishlaganda bitta inglizcha atama turlicha tarjima qilinishi mumkin (masalan, "half-life", "yield", "titration end point").
**Yechim:** Ish boshlanishidan oldin 300 dan ortiq atamali lug'at tuzildi (inglizcha, ruscha, o'zbekcha). Har bir tarjimon shu lug'atdan foydalanadi; lug'atda yo'q atamalarni alohida faylga yozadi, ular yakunda lug'atning "Qo'shimcha atamalar" bo'limiga birlashtiriladi va takroriy/zid variantlar bir xillashtiriladi.

### 3. PDF'dan olingan matnda formulalar buziladi
**Muammo:** pdftotext pastki/ustki indekslarni, kasrlarni va tenglamalarni alohida qatorlarga sochib yuboradi (masalan "cm⁻¹" → "cm\n −1 )", "H2SO4" indekslari yo'qoladi).
**Yechim:** Tarjimon har bir betning matnini ham, PDF tasvirini ham ko'radi va formulalarni tasvirga qarab qayta yozadi. Tarjimada kimyoviy formulalar Pandoc indekslari bilan (H~2~SO~4~), matematik ifodalar LaTeX bilan yoziladi; Word faylga o'tkazilganda ular haqiqiy Word tenglamalariga aylanadi va tahrirlanadi.

### 4. Struktura formulalar, grafiklar, sxemalar va spektrlar
**Muammo:** Organik strukturalar, reaksiya sxemalari, grafiklar va asbob chizmalarini matn sifatida tarjima qilib bo'lmaydi, ularni qayta chizish esa xato kiritish xavfini tug'diradi.
**Yechim:** Bunday chizmalar asl PDF betidan kesib olinib, tarjima matnining tegishli joyiga rasm sifatida qo'yildi. Rasm ichidagi inglizcha/ruscha yozuvlar rasm ostida o'zbekcha izoh bilan tarjima qilindi.

### 5. Chiqish formati
**Muammo:** PDF'ni o'zbekcha matn bilan "qayta yozib" asl ko'rinishni saqlash imkonsiz; foydalanuvchi esa tahrirlay oladigan va o'qish qulay format kerak.
**Yechim:** Har bir manba fayl uchun ikki fayl: `<nom>_UZ.docx` (Word, o'qish va chop etish uchun, tenglamalar Word formatida, rasmlar ichida) va `<nom>_UZ.md` (Markdown manba, tez tahrirlash uchun). Tuzilma asl arxivdagidek: `Olimpiada_arxivi_UZ/IChO/<yil>/`, `Olimpiada_arxivi_UZ/IMChO/<yil>/`. Har betning boshida asl bet raqami yashirin belgi bilan saqlangan, shuning uchun tarjimani asl PDF bilan bet-bet solishtirish mumkin.

### 6. O'nli kasr ajratgichi
**Muammo:** O'zbek tilida o'nli kasr vergul bilan yoziladi, asl manbalarda esa nuqta (inglizcha) yoki vergul (ruscha).
**Yechim:** Raqamlar asl manbadagidek qoldirildi, chunki javoblarni asl yechimlar va javob varaqalari bilan solishtirishda chalkashlik bo'lmasligi muhimroq.

### 7. IChO 2005 fayli "PDF-paket" ekan
**Muammo:** `IChO2005_nazariy_va_amaliy_masalalar_yechimlar.pdf` aslida 1 betli Nuance PDF-paketi (golland tilidagi muqova) bo'lib, ichida 5 ta PDF ilova bor. Oddiy o'qishda faqat muqova ko'rinadi.
**Yechim:** Ilovalar ajratib olindi (`_ish/manba/IChO2005_ilova1..5.pdf`, 26 + 28 + 24 + 12 + 5 bet) va har biri alohida tarjima qilindi: `IChO2005_ilova1_UZ` … `IChO2005_ilova5_UZ`. Golland tilidagi muqova tarjima qilinmadi.

### 8. Takroriy fayllar
**Muammo:** IChO 2013 va 2014 da bir xil materialning ham `.doc`, ham `.pdf` varianti bor; IMChO 2018 1-tur masalalari ham inglizcha, ham ruscha (`_RU`) bor.
**Yechim:** Faqat bitta nusxa tarjima qilindi: IChO uchun PDF variant, IMChO 2018 uchun inglizcha variant (asl til sifatida). Takroriy nusxa tarjima qilinmadi, chunki mazmuni bir xil.

### 9. Ruscha manbalar (IMChO 1997–2013)
**Muammo:** Bu fayllar rus tilida; ingliz va rus atamalari o'zbek tilida bir xil tarjima qilinishi kerak.
**Yechim:** Lug'atga har bir atamaning ruscha varianti ham kiritildi, rus va ingliz manbalari bir xil o'zbekcha atamaga keltirildi.

