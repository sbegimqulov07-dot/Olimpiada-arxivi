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

## B. Fayllar bo'yicha aniq muammolar


### IChO 2026

#### IChO2026_amaliy_masalalar, 6-bet: H334 kodi GHS jadvalida yo'q
**Muammo:** W1–W7 eritmalari uchun H334 xavf kodi ko'rsatilgan, ammo 5-betdagi GHS iboralari jadvalida H334 berilmagan (manbadagi kamchilik).
**Yechim:** Kod asl holicha qoldirildi va `[Tarjimon izohi: …]` bilan H334 ning standart ma'nosi berildi.

#### IChO2026_amaliy_masalalar, 26-, 28-bet: javob varaqasi jadvallari juda murakkab
**Muammo:** Q2.1–Q2.3 va Q2.7 javob jadvallarining har bir katakchasida 5 ta belgilash katagi (N, Y, G, B, PR) joylashgan; pipe-jadvalda asl ko'rinishini to'liq takrorlab bo'lmaydi. Shuningdek, 26-betda "Q2.123 (56.0pt)" va 27-betda Q2.5 ikki marta (5.0pt va 5pt) berilgan — asl shablonning texnik qoldiqlari.
**Yechim:** Jadvallar har katakda "□N □Y □G □B □PR" ko'rinishida pipe-jadvalga o'tkazildi va asl betdan `[[RASM:26:33-82]]` rasm qo'shildi; takroriy yozuvlar asl holicha qoldirildi.

#### IChO2026_amaliy_masalalar, 22–23-, 25-, 33-bet: reaksiya sxemalari va tuzilishlar faqat rasmda
**Muammo:** Ferment reaksiyalari, W1–W7 va antotsianlar (A–D) tuzilishlari matnda yo'q, faqat chizmada.
**Yechim:** `[[RASM]]` qo'yildi; rasm ostida reaksiyalar va moddalar nomlari (tarjimon aniqlagan: masalan, W4 — metamizol natriy, W6 — natriy xolat, D-antotsian shakllari) izoh sifatida berildi.

#### IChO2026_amaliy_yechimlar, 6-bet: H334 kodi izohsiz
**Muammo:** W1–W7 eritmalar uchun H334 kodi keltirilgan, ammo 5-betdagi GHS iboralari jadvalida bu kod yo'q (manbadagi kamchilik).
**Yechim:** Kod o'zgarishsiz qoldirildi, standart GHS ma'nosi `[Tarjimon izohi]` sifatida berildi.

#### IChO2026_amaliy_yechimlar, 13-bet: suyuqlanish oralig'i formulasi
**Muammo:** Manbada $\Delta T = T_\mathrm{onset}^\mathrm{aver} - T_\mathrm{clear}^\mathrm{aver}$ deb yozilgan, bu manfiy qiymat beradi (ehtimol, ishoralar almashib ketgan).
**Yechim:** Formula asl holicha qoldirildi va `[Tarjimon izohi]` qo'shildi.

#### IChO2026_amaliy_yechimlar, 27-, 31-, 33-betlar: yechim jadvallari faqat rasmda
**Muammo:** Q2.1–Q2.3, Q2.5 va Q2.7 yechimlari belgilangan katakchalar ko'rinishidagi rasm; pdftotext matnida yo'q.
**Yechim:** Betlar yuqori aniqlikda ko'rib o'qildi, javoblar pipe-jadval sifatida qo'shimcha yozildi (asl rasm ham `[[RASM]]` bilan qoldirildi). Natijalar o'zaro mosligi tekshirildi (E1–E5 ↔ iv, ii, v, iii, i).

#### IChO2026_amaliy_yechimlar, 28–30-, 34-betlar: reaksiya sxemalari
**Muammo:** Fermentativ reaksiyalar va Q2.8 tenglamalari struktura formulalar bilan berilgan.
**Yechim:** `[[RASM]]` bilan berildi, ostida tenglamalar moddalar nomlari bilan matnda yozildi (mahsulot nomlari — tarjimon talqini: 5-gidroksiizourat, xinonimin bo'yoq, indofenol, digidroksiatseton fosfat).

#### IChO2026_amaliy_yechimlar, 43-bet: "MV" qisqartmasi izohsiz
**Muammo:** Yechimda "MV±0.25 mL" qisqartmasi izohsiz ishlatilgan (aniq titr qiymati o'rniga).
**Yechim:** Asl holicha qoldirildi va bir marta [Tarjimon izohi] berildi: MV — "master value", tashkilotchilar aniqlagan etalon qiymat (talqin).

#### IChO2026_nazariy_masalalar, 19-bet: jadval ustun sarlavhalari rasm ko'rinishida
**Muammo:** π-π ta'sirlashuv energiyalari jadvalida ikki ustun sarlavhasi faqat chizma (ustma-ust va siljigan halqalar) bilan berilgan.
**Yechim:** Jadval rasmi [[RASM:19:40-55]] qo'yildi, pipe-jadvalda sarlavhalar so'z bilan tavsiflandi va bu haqda izoh berildi.

#### IChO2026_nazariy_masalalar, 16-bet: topologiya nomlari bo'yicha tarjimonlarga ko'rsatma
**Muammo:** Asl matnda "Tetragonal means Tetragonal, …" jumlasi — rasmda inglizcha qolgan yozuvlar uchun tarjimonlarga mo'ljallangan.
**Yechim:** "**Tetragonal** — tetragonal, **Hexagonal** — geksagonal, …" ko'rinishida tarjima qilindi; 3.3 jadval sarlavhalarida o'zbekcha nomlar ishlatildi.

#### IChO2026_nazariy_masalalar, 7-bet: tuzilish nomlari berilmadi
**Muammo:** 1–10 birikmalarning nomlarini (masalan, azulen hosilasi) izohda keltirish 1.1–1.3 javoblariga ishora berib qo'yadi.
**Yechim:** Masala sharti bo'lgani uchun tuzilishlar faqat rasm va formulalar bilan berildi, nomlari yozilmadi.

#### IChO2026_nazariy_masalalar, 33-bet: 4 ta o'nli xona
**Muammo:** "Provide 4 decimal places" — o'zbekchada "verguldan keyin" deyiladi, lekin lug'at nuqtani saqlashni talab qiladi.
**Yechim:** "Verguldan keyin 4 ta xona aniqligida" deb tarjima qilindi; raqamlarda nuqta saqlanadi.

#### IChO2026_nazariy_masalalar, 34–35-betlar: rasmli jadvallar
**Muammo:** Red/Ad jadvallarida reagentlar struktura rasmlari bilan berilgan (metallotsenlar, piridiniy tuzlari).
**Yechim:** Jadval rasmi [[RASM]] bilan berildi va qo'shimcha ravishda moddalar nomlari bilan pipe-jadval tuzildi (nomlar rasmdan aniqlangan).

#### IChO2026_nazariy_yechimlar, 26-bet: q_e formulasi yozuvi
**Muammo:** 3.7 yechimida umumiy formula $q_e = (C_0 - C_e)/(m \cdot L)$ ko'rinishida yozilgan, ammo hisoblashda ayirma hajmga (V = 200.0 mL) ko'paytirilib, massaga bo'linadi.
**Yechim:** Asl formula saqlandi, [Tarjimon izohi] bilan to'g'ri ko'rinishi $(C_0 - C_e)V/m$ ko'rsatildi.

#### IChO2026_nazariy_yechimlar, 31-bet: 4.7 dagi ortiqcha qator
**Muammo:** "−750 kJ/mol uchun muqobil javob" deyilgandan keyin noto'g'ri qator $\Delta_r H_{2000} = -781.9$ kJ mol^−1^ takrorlangan, so'ngra to'g'ri muqobil javob −729.6 berilgan.
**Yechim:** Qator saqlandi, [Tarjimon izohi] qo'shildi.

#### IChO2026_nazariy_yechimlar, 32-bet: 4.9 dagi bosmaxatolar
**Muammo:** TN = 4.23 × 10^24^ topilgan, ammo mol hisobida 4.27 × 10^24^ yozilgan; oxirgi hisobda 1.65 kg o'rniga 1.67 qo'yilgan (natija 5.56 kg 1.65 ga mos).
**Yechim:** Asl raqamlar saqlandi, ikkala joyga [Tarjimon izohi] qo'shildi.

#### IChO2026_nazariy_yechimlar, 36-bet: pK~a2~ haqidagi ifoda
**Muammo:** Asl matnda ichki molekulyar vodorod bog' "pK~a2~ qiymatini sezilarli kamaytiradi" deyilgan; mazmunan monoanion Y barqarorlashib, pK~a2~ ortadi (shartda pK~a2~ ≫ pK~a1~).
**Yechim:** Asl ifoda tarjima qilinib saqlandi, [Tarjimon izohi] qo'shildi.

#### IChO2026_nazariy_yechimlar, 61-bet: 7.6 yechimidagi izoh jadvalga mos emas
**Muammo:** "C>D" asoslashida "OTf^−^ dan Cl^−^ ga o'tish" deyilgan, lekin 7.6 jadvalida D qo'shimchasi ham CF~3~SO~3~^−^ (aniliniy triflat, p*K*~a~ 10.6); Cl^−^ faqat 7.5 dan keyingi jadvaldagi **2**-tajribada bor. Izoh manbaning oldingi versiyasidan qolgan bo'lishi mumkin.
**Yechim:** Matn asl holicha tarjima qilindi, `[Tarjimon izohi: …]` qo'shildi.

#### IChO2026_nazariy_yechimlar, 60–61-betlar: jadvallar rasm ko'rinishida
**Muammo:** Red/Ad jadvallari (metallotsenlar, piridiniy tuzlari tuzilish formulalari bilan) PDF da rasm sifatida berilgan.
**Yechim:** `[[RASM]]` qo'yildi va qo'shimcha ravishda moddalar nomlari bilan pipe-jadval tuzildi (nomlar tasvirdan aniqlangan).

#### IChO2026_nazariy_yechimlar, 82-bet: 9.7 baholash mezonida formula nomuvofiqligi
**Muammo:** Yechimda OAc guruhi uchun C~2~H~3~O~2~ qo'shilgan, baholash mezonida esa "m/z without C~2~H~2~O~2~" deb yozilgan.
**Yechim:** Asl holicha qoldirildi, `[Tarjimon izohi]` qo'shildi.

#### IChO2026_nazariy_yechimlar, 74-bet: 8.9 tenglamalari raqamlanishi
**Muammo:** 8.9 topshiriq yechimidagi tenglamalar "eq.8.10.1–8.10.4" deb raqamlangan (8.10 emas, 8.9 ga tegishli).
**Yechim:** Raqamlash saqlandi, `[Tarjimon izohi]` qo'shildi.

#### IChO2026_nazariy_yechimlar, 77–78-betlar: "t-Bu~4~NF" reagenti
**Muammo:** Sxemada desililash reagenti t-Bu~4~NF deb ko'rsatilgan; odatda n-Bu~4~NF (TBAF) ishlatiladi — ehtimol manbadagi bosmaxato. Yozuv rasm ichida.
**Yechim:** Rasm izohida asl ko'rinishda (t-Bu~4~NF) qoldirildi.

#### IChO2026_nazariy_yechimlar, 67–68, 79–85-betlar: yechimlar asosan sxema/rasm ko'rinishida
**Muammo:** 8.4, 9.5, 9.8 yechimlari faqat tuzilish sxemalaridan iborat, matn yo'q.
**Yechim:** `[[RASM]]` qo'yildi; 8.4 uchun OS/CN/VE/Z jadvali alohida pipe-jadval qilib berildi, boshqalari uchun rasm tarkibi qisqacha izohlandi.


### IChO 2025

#### IChO2025_amaliy_javob_varaqasi, 7-bet: tarjima qilib bo'lmaydigan so'z o'yini
**Muammo:** 3-masala sarlavhasi "R~f~ you ready to spot the answers?" — "R~f~"/"Are" va "spot" (dog'/topmoq) so'z o'yini o'zbekchada saqlanmaydi.
**Yechim:** Ma'noga yaqin tarjima berildi, asl sarlavha qavsda qoldirildi va tarjimon izohi qo'shildi.

#### IChO2025_amaliy_masalalar, 1–19-betlar: matn qatlamida ligaturalar yo'qolgan
**Muammo:** pdftotext matnida "fi", "fl", "ff", "ffi" ligaturalari tushib qolgan (masalan, "re ll", "modi cation", "Schi base"), FeCl~3~, 10^−4^ kabi indekslar buzilgan.
**Yechim:** barcha betlar PDF tasviridan tekshirilib, tarjima tasvir asosida qilindi.

#### IChO2025_amaliy_masalalar, 8-bet: masala nomlaridagi so'z o'yini
**Muammo:** "A complex problem", "Exploring the AminOasis", "R~f~ you ready to spot the answers?" nomlaridagi so'z o'yinini o'zbekchada saqlab bo'lmaydi.
**Yechim:** mazmunli tarjima berildi, asl nom qavsda qoldirildi va `[Tarjimon izohi]` qo'shildi.

#### IChO2025_amaliy_yechimlar, 12-bet: ikki xil ballar jadvali
**Muammo:** Manbada 3-masala ballar taqsimotining eski (chizib tashlangan, jami 73) va yangilangan (rang bilan ajratilgan, jami 62) variantlari bor.
**Yechim:** Ikkalasi ham berildi; eskisi ~~chizilgan~~ holda, amaldagisi alohida ko'rsatildi.

#### IChO2025_amaliy_yechimlar, 14-bet: bosmaxato "PC"
**Muammo:** 3.11 da "Real PC or AS TLC" — "PS" bo'lishi kerak.
**Yechim:** Asl holicha qoldirildi, tarjimon izohi qo'shildi.

#### IChO2025_amaliy_yechimlar, 17-bet: mavjud bo'lmagan 3.23 havolasi va "F–G"
**Muammo:** Yangilangan jadvalda 3.23 yo'q, lekin matnda unga havola qilinadi; 3.20 da "F–G dan biror birikma" deyilgan, mantiqan E–H bo'lishi kerak.
**Yechim:** Asl holicha qoldirildi, tarjimon izohlari qo'shildi.

#### IChO2025_amaliy_yechimlar, 14–18-betlar: rangli belgilashlar
**Muammo:** Ba'zi bandlar qizil/ko'k/binafsha rang bilan ajratilgan (tuzatish belgilari), matnda buni ifodalab bo'lmaydi.
**Yechim:** Bir marta izoh berildi, matn to'liq tarjima qilindi.

#### IChO2025_nazariy_masalalar, 10- va 11-bet: tarjima shabloni qoldiqlari
**Muammo:** Rasmiy inglizcha matnda tarjimonlar uchun shablon qatorlari qolib ketgan: "equiv. = translation 'equiv.'" va "H+ (cat.)="translation H+ (cat.)"" (12-betda ham).
**Yechim:** Ular izoh sifatida o'zbekchaga o'girildi: "equiv. — ekvivalent (ekv.)", "H^+^ (cat.) — H^+^ (katalizator)"; 12-betdagi takror sxema izohiga kiritildi.

#### IChO2025_nazariy_masalalar, 23-bet: qism masala o'rtasidan boshlanadi
**Muammo:** Qism 3-masalaning o'rtasidan (3.3 jadvali davomi) boshlanadi; 3-masala sarlavhasi oldingi qismda.
**Yechim:** Sarlavha qo'yilmadi, matn bevosita jadvaldan davom ettirildi.

#### IChO2025_nazariy_masalalar, 24–27-betlar: rangli 3D modellar va rasmli jadvallar
**Muammo:** 3.6 va 3.7 jadvallarining sarlavha katakchalari fonus izomerlarining rangli 3D rasmlaridan iborat.
**Yechim:** Jadvallar butun rasm sifatida berildi, qo'shimcha ravishda (i)–(iv) × (1)–(4) belgilari bilan pipe-jadval ko'rinishida takrorlandi (berilgan 2 va 4 qiymatlari saqlandi).

#### IChO2025_nazariy_yechimlar, 1-bet: Fayl mazmuni nomiga mos emas
**Muammo:** `IChO2025_nazariy_yechimlar.pdf` aslida yechimlar emas, balki "Theory Schemes Booklet" (nazariy tur sxemalari kitobchasi, 17 bet) — faqat reaksiya sxemalari, yechim/baholash mezoni yo'q. pdftotext faqat kolontitul va "Q1…Q9" sarlavhalarini beradi.
**Yechim:** Har bir sxema `[[RASM:…]]` bilan berildi, ostiga rasmdagi reagent/shart yozuvlari o'zbekcha izohlandi. Arxivda haqiqiy nazariy yechimlar fayli yo'qligini tekshirish kerak.


### IChO 2024

#### IChO2024_amaliy_masalalar, 9-bet: pdftotext matnida raqam buzilgan
**Muammo:** Matn faylida oksalat kislota uchun "pK~a1~ −−1.27" ko'rinishida chiqqan (minus belgisi soxta).
**Yechim:** PDF tasviri bo'yicha tekshirildi: to'g'ri qiymat pK~a1~ = 1.27; shu qiymat yozildi.

#### IChO2024_amaliy_yechimlar, 10-bet: rangli R_f jadvali rasm sifatida
**Muammo:** YuQX natijalari jadvali rangli (issiqlik xaritasi) rasm ko'rinishida, mayda shriftda; matn qatlami yo'q.
**Yechim:** Jadval rasmdan ko'rib pipe-jadvalga ko'chirildi va asl rasm [[RASM:10:36-79]] ham qoldirildi; ayrim mayda raqamlarni rasm bilan solishtirib tekshirish tavsiya etiladi.

#### IChO2024_amaliy_yechimlar, 17-bet: matn va rasm nomuvofiqligi
**Muammo:** 1.7 yechimida ikkinchi tajribada B (TB) o'rniga C (BG) ishlatilgan deyilgan, ammo rasmda "+B (Thymol Blue)" yozuvi turibdi.
**Yechim:** Asl holicha tarjima qilindi, [Tarjimon izohi] qo'shildi.

#### IChO2024_amaliy_yechimlar, 22–25 va 39–41-betlar: Yechimlar faylida bo'sh javob varaqalari
**Muammo:** Yechimlar PDF'i ichida 1- va 2-topshiriqlarning to'ldirilmagan javob varaqasi betlari (A1-2…A1-5, A2-1…A2-3) bor; ularda javob yo'q.
**Yechim:** Bo'sh kataklar `[Javob uchun joy]` sifatida, jadvallar pipe-jadval ko'rinishida berildi.

#### IChO2024_amaliy_yechimlar, 37-bet: D.4 baholashida havola xatosi
**Muammo:** D.4 yechimida "1 pt for using data consistently reported in D.4" deb yozilgan; mantiqan D.3 bo'lishi kerak.
**Yechim:** Asl holicha tarjima qilindi va `[Tarjimon izohi: …]` qo'shildi.

#### IChO2024_amaliy_yechimlar, 42–49-betlar: yechimlar faylida bo'sh javob varaqasi
**Muammo:** "Amaliy yechimlar" PDF ining bu betlari (A2-4 … A2-11) yechimlarni emas, A2 masalasining bo'sh javob varaqasini o'z ichiga oladi (hech qanday javob yozilmagan).
**Yechim:** Bo'sh javob varaqasi sifatida tarjima qilindi, javob joylari [Javob uchun joy] bilan belgilandi.

#### IChO2024_nazariy_yechimlar, 23-bet: birlikdagi bosmaxato
**Muammo:** 3.3 yechimida k_catechol hisobida maxrajda "10 mmol" yozilgan (to'g'risi 10 mmol dm^-3).
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2024_nazariy_yechimlar, 34-bet: gidroliz konstantasi qiymati
**Muammo:** 4.4 yechimida "gidroliz konstantasi (11.8)" deyilgan, aslida bu pK_b qiymati.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2024_nazariy_yechimlar, 42-bet: yechimdagi yaxlitlangan qiymatlar
**Muammo:** 100% unumda "3.75 g (0.01 mol) A" deyilgan, ammo [Cu(NH~3~)~4~](MnO~4~)~2~ ning 0.01 moli ≈ 3.70 g; 0.82 g va 1.18 g qiymatlari ham yaxlitlash tufayli biroz mos kelmaydi. Manbada o'nli ajratgich ham aralash (0,859 / 0.859; 17, 19 mg).
**Yechim:** Raqamlar asl holicha qoldirildi, `[Tarjimon izohi: …]` qo'shildi.

#### IChO2024_nazariy_yechimlar, 47, 49, 51, 55-betlar: struktura formulalari va sxemalar
**Muammo:** Penitsillin VK, sintez sxemasi, A–F tuzilishlari va oligomerlash mexanizmi faqat rasm sifatida beriladi.
**Yechim:** `[[RASM:…]]` belgilari qo'yildi, rasmdagi yozuvlar va birikmalar nomlari izohda berildi.

#### IChO2024_nazariy_yechimlar, 60-bet: "wavelengths" o'rniga to'lqin sonlari
**Muammo:** Matnda jadvalda "to'lqin uzunliklari" (wavelengths) berilgan deyilgan, aslida jadvalda to'lqin sonlari (cm^−1^) keltirilgan.
**Yechim:** Asl holicha tarjima qilindi va [Tarjimon izohi] qo'shildi.

#### IChO2024_nazariy_yechimlar, 63–65, 71–72-betlar: yechimlar faylidagi javob varaqalari
**Muammo:** Yechimlar PDF ichida bo'sh javob varaqasi betlari (A7-1…A7-3, A8-1, A8-2) bor.
**Yechim:** Qisqa tarjima qilinib, javob joylari [Javob uchun joy] bilan belgilandi.


### IChO 2023

#### IChO2023_amaliy_yechimlar, 5-bet: yorug'lik tezligida o'nli vergul
**Muammo:** Doimiylar jadvalida $c = 2,99792458 \cdot 10^8$ m s^−1^ — o'nli ajratgich sifatida vergul ishlatilgan (boshqa barcha qiymatlarda nuqta).
**Yechim:** Asl holicha qoldirildi va `[Tarjimon izohi: …]` qo'shildi.

#### IChO2023_amaliy_yechimlar, 7–11-betlar: masalalar to'plami bilan bir xil betlar
**Muammo:** G0-7…G0-11 betlarning matni IChO2023_amaliy_masalalar dagi mos betlar bilan aynan bir xil (diff bilan tekshirildi).
**Yechim:** Atamalar izchilligi uchun 072-qismdagi tarjima ko'chirildi (manba bilan solishtirildi); 1–6 va 12–20-betlar mustaqil tarjima qilindi.

#### IChO2023_amaliy_yechimlar, 42-bet: 2.5-savolda javob belgilanmagan
**Muammo:** Asl yechimda 2.5-savol uchun to'g'ri javob katakchasi belgilanmagan, faqat izoh (Fe^3+^ gidrolizi, FeOOH cho'kmasi) berilgan.
**Yechim:** Variantlar o'zgarishsiz qoldirildi; izoh tarjima qilinib, `[Tarjimon izohi: …]` bilan to'g'ri variant ("Fe^3+^ ni kimyoviy barqarorlashtirish") ko'rsatildi.

#### IChO2023_amaliy_yechimlar, 43-bet: manbada bosmaxato
**Muammo:** 2.7-yechimda "strong enough complex with Fe3+ to complete with EDTA" — ma'noga ko'ra "compete" bo'lishi kerak.
**Yechim:** Tarjimada "raqobatlasha oladigan" deb berildi va `[Tarjimon izohi]` qo'shildi.

#### IChO2023_amaliy_yechimlar, 46 va 49-betlar: chizib tashlangan katakli jadval
**Muammo:** Kuzatishlar jadvalida diagonal ostidagi kataklar katta "X" bilan chizib tashlangan.
**Yechim:** Pipe-jadvalda bu kataklar "✕" bilan belgilandi va izoh berildi.

#### IChO2023_nazariy_masalalar, 15-bet: 2.7 dagi havola
**Muammo:** 2.7 da "Agar 2.5-topshiriqda natija ololmagan bo'lsangiz, FE(EtOH) = 45.1% ..." deyilgan, ammo etanol/propanol FE qiymatlari mantiqan 2.6 natijasidan kelib chiqadi (2.5 metall cho'ktirish FE si haqida).
**Yechim:** Asl holicha tarjima qilindi, [Tarjimon izohi] qo'shildi.

#### IChO2023_nazariy_masalalar, 42-bet: RVC qisqartmasi izohi
**Muammo:** manbada "RVC = glassy carbon" deb berilgan; RVC odatda "reticulated vitreous carbon" (to'rsimon shishasimon uglerod) degani, ya'ni izoh to'liq aniq emas.
**Yechim:** asl izoh saqlandi va `[Tarjimon izohi: …]` qo'shildi.

#### IChO2023_nazariy_masalalar, 38, 40, 42-betlar: bo'sh "Translations" qatorlari
**Muammo:** manbada sxemadagi raqamlangan atamalar uchun tarjima qatorlari bo'sh qoldirilgan (milliy delegatsiya to'ldirishi uchun).
**Yechim:** bo'sh qatorlar sxemadagi inglizcha atamalarning o'zbekcha tarjimasi bilan to'ldirildi.

#### IChO2023_nazariy_yechimlar, 16-bet: 2.2 yechimida indeks va yaxlitlash xatosi
**Muammo:** ΔG~R3~ formulasida indekslar ΔH~R2~, ΔS~R2~ deb yozilgan (R3 bo'lishi kerak); berilgan qiymatlar bilan ΔG ≈ −95.4 kJ/mol chiqadi, manbada −95.53.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2023_nazariy_yechimlar, 19-bet: 2.6 va 2.7 yechimlaridagi bosmaxatolar
**Muammo:** "1 cm^−2^" (1 cm^2^ o'rniga), "see X.4" havolasi, propanol hisobida "m(EtOH)", hajm hisobida R = "0.314" (8.314 o'rniga).
**Yechim:** Asl holicha qoldirildi, har biriga [Tarjimon izohi] qo'shildi.

#### IChO2023_nazariy_yechimlar, 20-bet: 3.1 yechimi berilmagan
**Muammo:** Manbada 3.1 uchun faqat baholash mezoni bor, hisob-kitob ko'rsatilmagan.
**Yechim:** Manbadagidek tarjima qilindi, yechim qo'shilmadi.

#### IChO2023_nazariy_yechimlar, 32-bet: birikma raqamlari mos kelmaydi
**Muammo:** Matnda "10 birikma 8 dan TCICA (9) bilan olinadi" deyilgan, sxemada esa 10 → 12, TCICA = 11; 4.8 ko'rsatmasida "11 ni R–IF2 deb belgilang".
**Yechim:** Asl holicha tarjima qilindi, [Tarjimon izohi] qo'shildi.

#### IChO2023_nazariy_yechimlar, 34-bet: ishora xatosi
**Muammo:** 4.9 yechimida ln k2 = Ea/RT2 + lnA (minus ishorasi tushib qolgan).
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2023_nazariy_yechimlar, 46-bet: manbada mavjud bo'lmagan jadvalga havola
**Muammo:** 6.8 yechimida "the value given in Table 1" deyilgan, ammo masalada 1-jadval yo'q; qiymat (2.604×10^−3^ s^−1^) matnda EPR o'lchashlaridan berilgan.
**Yechim:** Tarjimada asl holicha "1-jadval" qoldirildi va `[Tarjimon izohi: …]` qo'shildi.

#### IChO2023_nazariy_yechimlar, 68-bet: savol matnida harflar mos emas
**Muammo:** 9.5 savolida "Provide the structures for both products J and K" deyilgan, ammo mahsulotlar K va L (J — ko-kislota).
**Yechim:** Asl holicha qoldirildi, `[Tarjimon izohi: …]` qo'shildi.

#### IChO2023_nazariy_yechimlar, 62, 67, 70-betlar: bo'sh "Translations" qatorlari
**Muammo:** Manbada "Translations: 1: 2: 3:" qatorlari milliy delegatsiyalar to'ldirishi uchun bo'sh qoldirilgan.
**Yechim:** Rasmdagi tegishli inglizcha atamalar ("Base", "Undivided cell", "Applied potential" va h.k.) o'zbekchaga tarjima qilinib, shu qatorlarga yozildi.


### IChO 2022

#### IChO2022_nazariy_masalalar, 44–46-bet: sahifa chegarasi va bosmaxato
**Muammo:** Qism masalaning o'rtasidan (Q9-2) boshlanadi — masala sarlavhasi, ballar jadvali va kirish matni 43-betda (boshqa qismda). Shuningdek 46-betda "tolunesulfonic acid" bosmaxatosi bor.
**Yechim:** 44-betdan sarlavhasiz davom ettirildi; "toluolsulfon kislota" deb to'g'ri tarjima qilindi (ma'no aniq, alohida izoh qo'yilmadi).

#### IChO2022_nazariy_yechimlar, 9-bet: N atom massasi nomuvofiqligi
**Muammo:** 3.9 da azot atom massasi bir joyda 14.02, boshqasida 14.01 deb yozilgan.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi (natijaga ta'sir qilmaydi).

#### IChO2022_nazariy_yechimlar, 20-bet: 5.4 dagi ifodada xato
**Muammo:** Δ~r~H ifodasida NO oldidagi 2 koeffitsienti yo'q va O~2~ uchun Δ~f~ o'rniga Δ~r~ yozilgan; son natija (−116.4 kJ/mol) to'g'ri.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2022_nazariy_yechimlar, 21-bet: 5.6 ball soni mos emas
**Muammo:** 5.6 sarlavhasida "(6.0 pt)", baholash mezonida esa "8 points in total" (qismlar yig'indisi ham 8).
**Yechim:** Asl holicha qoldirildi, `[Tarjimon izohi: …]` qo'shildi.

#### IChO2022_nazariy_yechimlar, 22-bet: θ~0~ bosmaxatosi
**Muammo:** 5.8 baholash mezonida $\theta_0/\theta_v$ yozilgan, $\theta_\mathrm{O}/\theta_v$ nazarda tutilgan.
**Yechim:** Asl holicha qoldirildi, `[Tarjimon izohi: …]` qo'shildi.


### IChO 2021

#### IChO2021_nazariy_masalalar, 11–22-betlar: tenglamalar matn qatlamida yo'q
**Muammo:** Ko'plab raqamlangan tenglamalar (masalan, 1-masala (1a)–(5); 2-masala (1)–(11); 4-masala (1)–(11)) PDF da rasm sifatida berilgan va pdftotext chiqishida umuman yo'q.
**Yechim:** Tenglamalar bet tasviridan ko'rib o'qilib, LaTeX da qayta yozildi.

#### IChO2021_nazariy_masalalar, 23–44-betlar: ko'p murakkab sxemalar
**Muammo:** 7, 8, 9-masalalardagi sintez sxemalari (strukturalar, stereokimyo) matn bilan to'liq ifodalab bo'lmaydi; ba'zi strukturalarning nomlari (masalan, 9-masaladagi **2** va glikoluril hosilalari) taxminiy berildi.
**Yechim:** sxemalar [[RASM]] sifatida berildi, ostiga reagentlar va shartlar tarjimasi hamda strukturalarning qisqacha tavsifi yozildi.

#### IChO2021_nazariy_yechimlar, 28-bet: tenglama raqamlari
**Muammo:** A.1 ning 2-yechimida "From (2')" va "From (3')" yozilgan, mazmunan (2) va (3) tenglamalar nazarda tutilgan.
**Yechim:** Asl holicha qoldirildi, `[Tarjimon izohi]` qo'shildi.

#### IChO2021_nazariy_yechimlar, 37-bet: 1/RT qiymatida bosmaxato
**Muammo:** 120 °C uchun 1/RT = 0.3095 deb yozilgan, hisobda esa to'g'ri qiymat 0.3059 ishlatilgan.
**Yechim:** Asl holicha qoldirildi, tarjimon izohi qo'shildi.

#### IChO2021_nazariy_yechimlar, 39-bet: Ce^3+^ konsentratsiyasida xato
**Muammo:** "6.034 × 10^−2^ × 2 = 1.207 × 10^−2^ mol L^−1^" — to'g'risi 1.207 × 10^−1^.
**Yechim:** Asl holicha qoldirildi, tarjimon izohi qo'shildi.

#### IChO2021_nazariy_yechimlar, 43-bet: Co^2+^ konfiguratsiyasida xato
**Muammo:** Co^2+^ (yuqori spin, O~h~) uchun "t~2g~^4^e~g~^3^" yozilgan; to'g'risi t~2g~^5^e~g~^2^ (CFSE = −0.80Δ~O~ ga mos).
**Yechim:** Asl holicha qoldirildi, tarjimon izohi qo'shildi.

#### IChO2021_nazariy_yechimlar, 47-bet: B.4 da daraja ishorasi xatosi
**Muammo:** Tenglamada "(4x/100)/(0.1956 × 10^−27^) = 2.05 × 10^−27^" — o'ng tomonda 10^27^ bo'lishi kerak (shartda 2.05 × 10^27^ teshik m^−3^).
**Yechim:** Asl holicha qoldirildi va [Tarjimon izohi] qo'shildi.

#### IChO2021_nazariy_yechimlar, 45–66-betlar: javoblar asosan struktura formulalari
**Muammo:** A.1, A.3, B.1 (Q7) va A.1–A.3 (Q8) javoblari faqat chizma ko'rinishida; pdftotext matnida reaksiya sxemalari umuman yo'q.
**Yechim:** Sxemalar PDF tasviridan o'qilib, [[RASM]] markerlari ostida matnli tavsif va taxminiy nomlar berildi.


### IChO 2020

#### IChO2020_nazariy_masalalar, 25-bet: tenglamalar matn qatlamida buzilgan
**Muammo:** (Eq.1)–(Eq.3) formulalar pdftotext matnida tartibsiz chiqqan.
**Yechim:** PDF tasviridan qayta o'qilib, LaTeX'da yozildi.

#### IChO2020_nazariy_masalalar, 28-bet: manbada so'z takrori
**Muammo:** 6.7-savolda "in the cycle cycle" — so'z ikki marta yozilgan (bosmaxato).
**Yechim:** Ma'noga ta'sir qilmagani uchun tarjimada bir marta "sikldagi" deb berildi.

#### IChO2020_nazariy_yechimlar, 23–44-betlar: yechimlar asosan struktura formulalarda
**Muammo:** 2-, 3-, 4-masalalar yechimlari asosan chizilgan struktura formulalar va sxemalardan iborat; matnda (pdftotext) ular yo'qolgan.
**Yechim:** Har bir chizma [[RASM]] bilan berildi, tuzilishlar so'z bilan (IUPAC nomi yoki qisqa tavsif) izohlandi; ball mezonlari to'liq tarjima qilindi.

#### IChO2020_nazariy_yechimlar, 37-bet: Woodward–Hoffmann jadvali
**Muammo:** Jadvalda birlashgan sarlavha katakchalari bor.
**Yechim:** Sarlavha qatorlari pipe-jadvalga soddalashtirilib, ustunlar nomi takrorlandi.

#### IChO2020_nazariy_yechimlar, 58-bet: baholash izohidagi bosmaxato
**Muammo:** "For w= 3 points, for 3 q~c~=3 points" — ortiqcha "3" yozilgan.
**Yechim:** "q~c~ uchun 3 ball" deb tarjima qilindi, `[Tarjimon izohi: …]` qo'shildi.

#### IChO2020_nazariy_yechimlar, 63-bet: baholash izohida belgi tushib qolgan
**Muammo:** "2 points for °" — ΔS° belgisi tushib qolgan.
**Yechim:** Asl holicha qoldirildi ("° uchun 2 ball"), `[Tarjimon izohi: …]` qo'shildi.

#### IChO2020_nazariy_yechimlar, 71-bet: 7.6 savol matnida "3p"
**Muammo:** Yechim qismida 7.6-savol "3p electrons" deb qayta yozilgan, masala shartida (68-bet) va javob jadvalida esa "2p".
**Yechim:** Asl holicha tarjima qilindi va [Tarjimon izohi] qo'shildi.

#### IChO2020_nazariy_yechimlar, 81-bet: 8.11 da ikkita katakcha belgilangan
**Muammo:** Rasmiy yechimda birinchi (qora) va uchinchi (qizil) katakchalar ☒ bilan belgilangan, holbuki mezon bittadan ortiq belgilashni taqiqlaydi; to'g'ri javob qizil bilan ajratilgan uchinchi variant.
**Yechim:** Asl belgilash saqlandi, to'g'ri javob qalin bilan ajratildi va [Tarjimon izohi] qo'shildi.


### IChO 2019

#### IChO2019_amaliy_yechimlar, 29-bet: matnda buzilgan reaksiya tenglamalari
**Muammo:** pdftotext natijasida tenglamalardagi indekslar va zaryadlar aralashib ketgan.
**Yechim:** tenglamalar stexiometriya va kontekst asosida tiklandi; PDF tasviri ochilmadi.

#### IChO2019_nazariy_masalalar, 19-bet: formula belgisi matnda yo'qolgan
**Muammo:** T3 masalasi berilganlarida kompleksning hosil bo'lish doimiysi belgisi (β~n~) matnda tushib qolgan ("n = 10^7.2^").
**Yechim:** Belgi kontekstdan β~n~ deb tiklandi; qiymat o'zgartirilmadi.

#### IChO2019_nazariy_yechimlar, 32-bet: regressiya ifodalari matnda buzilgan
**Muammo:** K~t~ ni aniqlashdagi og'ish/kesim formulalari matnda qisman buzilgan.
**Yechim:** Formulalar kontekstdan tiklandi, [Tarjimon izohi] qo'shildi.

#### IChO2019_nazariy_yechimlar, 46-57-betlar: belgilangan katakchalar matnda ko'rinmaydi
**Muammo:** to'g'ri javob belgilari pdftotext matnida yo'q edi.
**Yechim:** PDF tasviridan tekshirib, barcha to'g'ri javoblar belgilandi (T8: 6, 13, 14, 15-savollar tuzatildi); izohlar olib tashlandi.
#### IChO2019_nazariy_yechimlar, 49-bet: manbada nomuvofiqlik
**Muammo:** 9-savol baholashida "10-savol" va NH~4~Cl eslatilgan, ro'yxatda esa NH~4~PF~6~ bor.
**Yechim:** asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.


### IChO 2018

#### IChO2018_amaliy_yechimlar, 12–13-betlar: baholash shartlarida nomuvofiqlik
**Muammo:** R~f~ baholash shartlarida tengsizlik belgilari ma'noga ega bo'lmagan (takroriy) ko'rinishda berilgan.
**Yechim:** asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2018_nazariy_masalalar, 46-bet: yunoncha harf matnda yo'q
**Muammo:** pdftotext "-Caryophyllene" deb berdi (β belgisi tushib qolgan).
**Yechim:** kontekstga (kariofillen, 3-birikma) ko'ra β-kariofillen deb tarjima qilindi; rasm tekshirilmadi.

#### IChO2018_nazariy_yechimlar, 9-bet: belgilangan katakcha ko'rinmaydi
**Muammo:** 1.5-savolda "palindrom / palindrom emas" katakchasi belgisi matnda yo'q.
**Yechim:** yechim xulosasiga ko'ra "palindrom" belgilandi, [Tarjimon izohi] qo'shildi.

#### IChO2018_nazariy_yechimlar, 38-bet: bosmaxato
**Muammo:** 5.12 javobida "AllII" deb bosilgan.
**Yechim:** Al^III^ deb tushunildi, tarjimon izohi qo'shildi.

#### IChO2018_nazariy_yechimlar, 46-63-betlar: struktura chizmalari matnda yo'q
**Muammo:** 48-63-betlar deyarli butunlay struktura/sxema chizmalaridan iborat; matnda faqat baholash mezonlari bor. Tejamkor rejim tufayli PDF tasviri ochilmadi, rasm o'rinlari (`[[RASM:N:y0-y1]]`) taxminiy.
**Yechim:** Rasm o'rinlari bet tuzilishidan taxmin qilindi; ba'zi y0-y1 diapazonlarini yig'ishda tekshirish tavsiya etiladi. 46-bet mavzusi (6.7) oldingi qismdan davom etadi.


### IChO 2017

#### IChO2017_amaliy_masalalar, 21-bet: K~sp~ qiymati matnda buzilgan
**Muammo:** "710-7" deb ko'chirilgan (ustki indeks yo'qolgan).
**Yechim:** 7 × 10^−7^ deb tarjima qilindi, tarjimon izohi qo'shildi.

#### IChO2017_amaliy_yechimlar, 11-bet: yakuniy javob qatorida 0.0542 va 0.0796 qiymatlari
**Muammo:** Manbada "[KIO3] = 0.0239 − 2×0.00924 = 0.0542" hisobidan keyin "= 0.0796" yozuvi ham bor (ehtimol bosmaxato/ortiqcha yozuv).
**Yechim:** Asl holicha saqlandi (0.0542), tarjimon izohi qo'shildi.

#### IChO2017_nazariy_masalalar, 7-bet: formula matnda buzilgan
**Muammo:** 1-B dagi tezlik formulasi pdftotext'da buzilgan.
**Yechim:** bet tasviridan tiklandi (r = 1 / (p°/(k~red~p~C3H8~) + p°/(k~ox~p~O2~))).


### IChO 2016

#### IChO2016_amaliy_yechimlar, 9-bet: qalin harflar yo'qolgan
**Muammo:** Baholash mezonida xarakterli reaksiyalar qalin harf bilan belgilangan, lekin matnli faylda qalin ko'rinmaydi.
**Yechim:** Tarjimon izohi qo'shildi; belgilash tushirib qoldirildi.

#### IChO2016_amaliy_yechimlar, 33-bet: MgCl2 nomi xato
**Muammo:** A ilovada MgCl~2~ "Manganese chloride" (marganets xlorid) deb yozilgan — bosmaxato.
**Yechim:** Tarjimada asl holicha qoldirildi va [Tarjimon izohi] qo'shildi.

#### IChO2016_amaliy_yechimlar, 29-bet: 3.5 sxemasida FeCl~2~
**Muammo:** Sxema matnida FeCl~2~ ko'rsatilgan (Fe(III) gidroksamat kompleksi hosil bo'lishida FeCl~3~ dan keladi); rasm kesib olinadi, rasm izohi asl holicha berildi.
**Yechim:** Rasm [[RASM]] sifatida qoldirildi.


### IChO 2015

#### IChO2015_amaliy_masalalar, 8-bet: 1-jadvaldagi tuzilishlar rasmi
**Muammo:** Monobromlangan tiofenlarning tuzilishlari matnda yo'q (rasm); jadval belgilanishlari matnda "A, B, T3, T4" deb chiqqan.
**Yechim:** Jadval o'rniga [[RASM:8:36-52]] qo'yildi, matn jadvali faqat n~D~ qiymatlari bilan berildi.

#### IChO2015_amaliy_yechimlar, 19-bet: baholash formulalari matnda buzilgan
**Muammo:** Ball formulalari (kasr ko'rinishidagi) pdftotext'da chalkashib chiqqan.
**Yechim:** Formulalar mantiqan tiklandi va tarjimon izohi qo'shildi; rasm ham qo'yildi.

#### IChO2015_nazariy_yechimlar, 6-, 7-, 8- va 19-betlar: belgilangan javoblar matnda ko'rinmaydi
**Muammo:** 1.2 (aylana ichiga olingan kattalik), 3-savoldagi "Ha/Yo'q" va 2.2 sxemasidagi formulalar matn qatlamida yo'q.
**Yechim:** Ular masala mazmuni va baholash mezonidan tiklandi (1.2 — S; 3 — Yo'q; 2.2 — H > HG~a~ > HG~b~ > HG~2~) va [Tarjimon izohi] bilan belgilandi; 2.2 sxemasi uchun [[RASM]] qo'yildi.


### IChO 2014

#### IChO2014_amaliy_masalalar, 9-bet: manbada tenglama xatolari
**Muammo:** (2) tenglamada Fe^2+^ o'rniga "Fe^+^" bosilgan; (3) tenglama stexiometrik jihatdan noto'g'ri (I^−^ + 2S~2~O~3~^2−^ → I~3~^−^ + S~4~O~6~^2−^). Tenglamalar matn qatlamida yo'q edi, tasvirdan olindi.
**Yechim:** Asl holicha qoldirildi va [Tarjimon izohi] qo'shildi.

#### IChO2014_amaliy_masalalar, 14-bet: jadval sarlavhalari buzilgan
**Muammo:** Matnda ustun tartibi buzilgan (#A2-1, H~2~O, KI).
**Yechim:** Ustunlar qatordagi yig'indi (55 mL) va ln[I^−^]~0~ qiymatlari bilan tekshirib tiklandi (20.4 + 31.6 + 3.0 = 55).

#### IChO2014_nazariy_yechimlar, 19-bet: manbada mol hisobi uchun massa aralash
**Muammo:** SO~4~^2−^ hisobida 0.6164 g o'rniga 0.6160 g yozilgan (bosmaxato).
**Yechim:** asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2014_nazariy_yechimlar, 28-bet: manbada hisob-kitob nomuvofiqligi
**Muammo:** HA uchun α = 0.635 keltirilgan, lekin dissotsilanish foizi 65.5 % deb yozilgan.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.


### IChO 2013

#### IChO2013_nazariy_masalalar_va_yechimlar, 10/11/14-bet: belgilangan javoblar matnda ko'rinmaydi
**Muammo:** 4a, 6 (Ha/Yo'q) va 1b ning ayrim katakcha belgilari matnga chiqmagan.
**Yechim:** Yechim mantig'idan tiklandi, [Tarjimon izohi] qo'shildi; asl bilan solishtirish kerak.
#### IChO2013_nazariy_masalalar_va_yechimlar, 15-16-bet: 3-savol fenol tuzilmalari jadvali
**Muammo:** Jadval rasm, belgilar (✓) faqat qisman matnda; rasm kesimi taxminiy.
**Yechim:** [[RASM]] bilan berildi; belgilangan katakchalar tekshirilmagan, asl varaq bilan solishtirish kerak.
#### IChO2013_nazariy_masalalar_va_yechimlar, 9-bet: 2-masala grafigi joyi taxminiy
**Muammo:** Grafik betning pastida, aniq y-koordinata noaniq.
**Yechim:** [[RASM:9:60-100]] va [[RASM:10:0-30]] berildi.

#### IChO2013_nazariy_masalalar_va_yechimlar, 23-24-bet: matn qatlamida darajalarning minus belgilari yo'qolgan
**Muammo:** pdftotext da 10^-11, 10^-6 kabi darajalar ishorasiz chiqqan (masalan, 1.7·10^11).
**Yechim:** hisob-kitob orqali tiklandi, tarjimon izohi qo'shildi.
#### IChO2013_nazariy_masalalar_va_yechimlar, 25-bet: C struktura rasmidagi tavsif taxminiy
**Muammo:** struktura formulalari rasm sifatida, matnda yo'q (C, F–L).
**Yechim:** [[RASM]] bilan berildi; C tavsifi mantiqiy xulosa asosida yozilgan, rasm bilan solishtirib tekshirish tavsiya etiladi.

#### IChO2013_nazariy_masalalar_va_yechimlar, 37-bet: manbada bosmaxato
**Muammo:** Javobda "Ses" yozilgan (to'g'risi Sec).
**Yechim:** Asl holicha qoldirib, [Tarjimon izohi] qo'shildi.


### IChO 2011

#### IChO2011_amaliy_masalalar, 4-bet: R/S iboralari jadvali
**Muammo:** 3-topshiriq qatorlarining R/S kodlari matnda birlashgan katakchalar tufayli qaysi reagentga tegishli ekani aniq emas.
**Yechim:** Matndagi tartib bo'yicha taxminiy taqsimlandi va [Tarjimon izohi] qo'shildi; PDF tasviri bilan solishtirish tavsiya etiladi.

#### IChO2011_amaliy_yechimlar, 11-bet: ball jadvallari grafik shaklida
**Muammo:** matnda A/B fraksiya ustunlari aralashib, sarlavhalar yo'q edi.
**Yechim:** bet tasviri ochilib, chap ustun A, o'ng ustun B ekani aniqlandi; chiqish yozuvlari shunga ko'ra bo'lindi.


### IChO 2010

#### IChO2010_nazariy_masalalar_va_yechimlar, 8-bet: manbadagi nomuvofiqlik
**Muammo:** 1f masalasidagi [D] variantda ^126^I → ^126^Ar + β^−^ yozilgan (asl matnda shunday), yechimda esa mahsulot ^126^Xe + β^−^ bo'lishi kerakligi aytilgan.
**Yechim:** Asl holicha tarjima qilindi; yechim matni o'zgartirilmadi.


### IChO 2026

#### IChO2026_preparatory_amaliy_yechimlar, 14-bet: eritma belgisi nomuvofiqligi
**Muammo:** 13-betda tahlil qilinayotgan eritma "A" deb atalgan, 14-betdagi jadvalda esa "solution 1" (1-eritma).
**Yechim:** asl holicha qoldirildi (1-eritma); masala shartidagi jadval shaklidan kelib chiqqan bo'lishi mumkin.

#### IChO2026_preparatory_masalalar_1-qism, 1-bet: muqova betida matn qatlami yo'q
**Muammo:** 1-bet (muqova) grafik tasvir, pdftotext bo'sh matn qaytardi.
**Yechim:** matn tasvirdan ko'rib o'qib tarjima qilindi; butun bet [[RASM:1:0-100]] sifatida ham qo'yildi.

#### IChO2026_preparatory_masalalar_2-qism, 40-bet: savolda sxemada yo'q F birikma so'ralgan
**Muammo:** 12.9-savolda "A–F va X tuzilishlarini chizing" deyilgan, ammo sintez sxemasida F belgisi umuman yo'q (faqat A, B, C, C', D, E, X).
**Yechim:** Asl matn o'zgartirilmadi, savol oxiriga [Tarjimon izohi] qo'shildi.

#### IChO2026_preparatory_masalalar_2-qism, 59-bet: reagent formulasidagi bosmaxato
**Muammo:** Z~2~ reagentlar kombinatsiyasida "BuN~4~^+^F^−^" yozilgan; to'g'ri formula Bu~4~N^+^F^−^ (TBAF).
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2026_preparatory_masalalar_2-qism, 59-bet: aktinobolin manbasi va ishorasi
**Muammo:** Matnda "culture fluid of Streptomycin" (to'g'risi *Streptomyces* — mikroorganizm jinsi) deyilgan; matnda (+)-Actinobolin, sxemada esa (-)-Actinobolin yozilgan.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2026_preparatory_masalalar_2-qism, 82-bet: birikma nomidagi bosmaxato
**Muammo:** Matnda bir joyda "APP-1" deb yozilgan, qolgan joylarda "AAP-1".
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2026_preparatory_masalalar_2-qism, 66–67, 72–74-betlar: ko'p ma'lumotli sxemalar
**Muammo:** Elementar bosqichlar va katalitik sikllar sxemalarida OS/CN/VE qiymatlari rasm ichida berilgan; matn bilan to'liq ifodalab bo'lmaydi.
**Yechim:** Sxemalar [[RASM]] sifatida berildi, ostida bosqichlar ketma-ketligi va yozuvlar qisqa izohlandi. OS, CN, VE qisqartmalari asl holicha saqlandi.

#### IChO2026_preparatory_masalalar_2-qism, 95-bet: J birikma ta'rifsiz
**Muammo:** 30-masala, 7-savolda J, K, L va W tuzilishlarini chizish so'ralgan, lekin J matnda (va betdagi sxemalarda) boshqa joyda tilga olinmagan — manbadagi xato yoki tushib qolgan ma'lumot bo'lishi mumkin.
**Yechim:** Asl holicha tarjima qilindi, `[Tarjimon izohi: …]` qo'shildi.

#### IChO2026_preparatory_masalalar_3-qism, 15-bet: titrlash ish tartibida qadam raqamlari
**Muammo:** 31-masala, B qism, 8-qadamda "Repeat steps 2–3 as necessary" deyilgan, mazmunan esa alikvotani titrlash (4–7-qadamlar) takrorlanishi kerak — ehtimoliy bosmaxato.
**Yechim:** Asl holicha tarjima qilindi, `[Tarjimon izohi: …]` qo'shildi.

#### IChO2026_preparatory_nazariy_yechimlar, 13-bet: manbada (1)/(2) reaksiyalar tartibi almashgan
**Muammo:** "Salts S1 and S2 precipitate through reactions (1) and (2) respectively" deyilgan, ammo (1) Fe^2+^ (S2 = FeSO~4~·7H~2~O), (2) esa Fe^3+^ (S1 = FeCl~3~·6H~2~O) reaksiyasi.
**Yechim:** Asl holicha tarjima qilindi, [Tarjimon izohi] qo'shildi.

#### IChO2026_preparatory_nazariy_yechimlar, 16-bet: daraja yozuvi noodatiy
**Muammo:** "60 × 10^−7×3^" kabi yozuv (60×10^−7^)^3^ ma'nosida ishlatilgan.
**Yechim:** Asl yozuv saqlandi, [Tarjimon izohi] qo'shildi.

#### IChO2026_preparatory_nazariy_yechimlar, 18-bet: bosmaxato "8.25 × 1010"
**Muammo:** Manbada 10^10^ o'rniga "1010" yozilgan (ikki joyda).
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2026_preparatory_nazariy_yechimlar, 9-bet: pdftotext formulani buzgan
**Muammo:** Matnda Q = 10·0.785·0.12·3600 ko'rinadi; tasvirda 0.1^2^.
**Yechim:** Tasvirga ko'ra 0.1^2^ yozildi.

#### IChO2026_preparatory_nazariy_yechimlar, 19-bet: ICE-jadvalda bosmaxato
**Muammo:** 6b-banddagi jadvalda muvozanatdagi O~2~ miqdori "0.5" deb berilgan, keyingi K~p~ ifodasiga ko'ra 0.5x bo'lishi kerak.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2026_preparatory_nazariy_yechimlar, 28-bet: x ni topishdagi nisbatda ko'paytuvchi tushib qolgan
**Muammo:** 8-masala, 1-band: birinchi nisbatning suratida [0.3]^x^ yo'q, ammo keyingi qadam (0.3/0.2)^x^ ni beradi.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2026_preparatory_nazariy_yechimlar, 29-bet: "DFPDS" bosmaxatosi
**Muammo:** 8-masala, 8-band: DFDPS o'rniga "DFPDS" yozilgan.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2026_preparatory_nazariy_yechimlar, 32-bet: [TRH] belgisi
**Muammo:** 9-masala, 4–5-bandlar: α ifodasining maxrajida [TR] o'rniga [TRH] yozilgan.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2026_preparatory_nazariy_yechimlar, 24–27-betlar: formulalarda "Urease" va "total"
**Muammo:** Formulalar ichida inglizcha "Urease" va "total" indekslari ishlatilgan.
**Yechim:** Bir xillik uchun formulalarda ham "Ureaza" va "umumiy" deb tarjima qilindi.

#### IChO2026_preparatory_nazariy_yechimlar, 55-bet: formulada emoji belgisi
**Muammo:** 15.3 yechimida $\Delta M = M(🤔)$ — asl manbada noma'lum guruh o'rniga emoji qo'yilgan (bosmaxato/shablon qoldig'i).
**Yechim:** Tarjimada "?" bilan almashtirildi va [Tarjimon izohi] qo'shildi.

#### IChO2026_preparatory_nazariy_yechimlar, 56-bet: sxemadagi "D" belgisi
**Muammo:** Au(111) strelkasi ostida qizdirish belgisi Δ o'rniga "D" bo'lib chiqqan (shrift xatosi, rasm ichida).
**Yechim:** Rasm o'zgartirilmadi, rasm ostidagi izohda "D" — qizdirish (Δ) deb tushuntirildi.

#### IChO2026_preparatory_nazariy_yechimlar, 67-bet: band raqamlashida bo'shliq
**Muammo:** 19-masala yechimida 6-banddan keyin to'g'ridan-to'g'ri 8-band keladi, 7-band yo'q (manbadagi raqamlash xatosi yoki band tushib qolgan).
**Yechim:** Raqamlash asl holicha qoldirildi, `[Tarjimon izohi]` qo'shildi.

#### IChO2026_preparatory_nazariy_yechimlar, 57–78-betlar: yechimlarning katta qismi faqat sxemalardan iborat
**Muammo:** Ko'p bandlar (masalan 18.4–18.7, 22.1–22.2, 22.10) faqat struktura/sxema rasmlaridan iborat, matn qatlamida ma'lumot yo'q.
**Yechim:** Rasmlar `[[RASM]]` bilan berildi, rasmdagi inglizcha yozuvlar va OS/CN/VE qiymatlari izohda o'zbekchaga o'girildi.

#### IChO2026_preparatory_nazariy_yechimlar, 86-87-bet: tenglamalar sistemalari matnda buzilgan
**Muammo:** pdftotext matnida 25-masala tenglamalar sistemalari (kasrlar, figurali qavslar) buzilgan.
**Yechim:** PDF tasviri asosida LaTeX `cases` bilan qayta yozildi; 87-betdagi "−173,208.3" (vergul — minglik ajratgich) asl holicha qoldirilib, Tarjimon izohi qo'shildi.

#### IChO2026_preparatory_nazariy_yechimlar, 89-bet: eksponentadagi qavslar
**Muammo:** 26-masala, 4-savol formulasida 10^3^ ko'paytuvchisi uchun tashqi qavs yo'q.
**Yechim:** Formula asl holicha qoldirildi, Tarjimon izohi qo'shildi (natija 30 to'g'ri).

#### IChO2026_preparatory_nazariy_yechimlar, 93-bet: manbadagi bosmaxatolar
**Muammo:** 27-masala, 9-savol: "Na (E2)" deb yozilgan (aslida E1, chunki E2 — vodorod); "sodium hydroselenide NaHS (X2)" — formula NaHSe bo'lishi kerak.
**Yechim:** Asl holicha qoldirildi, har ikkisiga Tarjimon izohi qo'shildi.

#### IChO2026_preparatory_nazariy_yechimlar, 97-bet: graf yechimidagi xatoliklar
**Muammo:** 1a da ikki graf G' o'rniga "G = (V, E)"; 1b da "≥ 246" (aslida > 246 kerak); 2a da "2·E'' = E + 2" (mazmunan E − 2).
**Yechim:** Asl holicha qoldirildi, Tarjimon izohlari qo'shildi.

#### IChO2026_preparatory_nazariy_yechimlar, 101-bet: manbada "ester" o'rniga "ether"
**Muammo:** 9-savolda glitserinning gidroksi guruhlari hosil qiladigan bog'lar "ester bonds" deb atalgan, ammo jadval sarlavhasi va kontekstga ko'ra bu oddiy efir (ether) bog'lari.
**Yechim:** Asl holicha tarjima qilindi, [Tarjimon izohi] qo'shildi.

#### IChO2026_preparatory_nazariy_yechimlar, 102-bet: "complex membranes"
**Muammo:** 10-savolda "complex membranes" iborasi — ruscha "сложный эфир" kalkasi, murakkab efirli (ester) membranalar nazarda tutilgan.
**Yechim:** "murakkab efirli membranalar" deb tarjima qilindi, [Tarjimon izohi] qo'shildi.

#### IChO2026_preparatory_nazariy_yechimlar, 105-bet: GDGT "tetraester"
**Muammo:** Manbada GDGT "glycerol dialkyl glycerol tetraester" deb kengaytirilgan; to'g'risi — tetraether (oddiy efir).
**Yechim:** "tetraefirlari" deb berildi, [Tarjimon izohi] qo'shildi.

#### IChO2026_preparatory_nazariy_yechimlar, 99–115-betlar: ko'p struktura formulalari
**Muammo:** Betlarning katta qismi uzun izoprenoid zanjirlar, saxarid va karotinoid tuzilishlaridan iborat; matnda ifodalab bo'lmaydi.
**Yechim:** [[RASM]] belgilari bilan berildi, ostiga birikma nomlari (tarjimon tomonidan aniqlangan) izoh sifatida yozildi.


### IChO 2025

#### IChO2025_preparatory_amaliy_masalalar, 19–34-betlar: matn qatlamida ligatura va indekslar buzilgan
**Muammo:** pdftotext matnida "fi/fl/ff" ligaturalari tushib qolgan ("dichloro uorescein", "bu er", " ask"), cm^3^ va formulalar indekslari alohida qatorlarga ajralib ketgan.
**Yechim:** barcha betlar PDF tasviri bo'yicha tekshirilib tarjima qilindi.

#### IChO2025_preparatory_amaliy_masalalar, 28-bet: yorliqdagi formula yozilishi
**Muammo:** jadvaldagi yorliqda kristallogidrat formulasi "CoCl~2~-6H~2~O" (nuqta o'rniga chiziqcha) deb berilgan; 33-betda esa "CoCl~2~.6H~2~O".
**Yechim:** yorliq asl holicha qoldirildi (bu idishdagi yozuv); matnda CoCl~2~·6H~2~O shaklida berildi.

#### IChO2025_preparatory_amaliy_masalalar, 36–37-betlar: "A eritma" nomi bir-biriga zid
**Muammo:** 36-betda nazorat (salt) eritma "Solution A" deb nomlangan, 3.1-savolda esa kobalt konsentratsiyasini "A eritmada" aniqlash so'ralgan (mazmunan kobalt–nitrozo-R kompleksi eritmasi).
**Yechim:** Asl holicha tarjima qilindi, [Tarjimon izohi] qo'shildi.

#### IChO2025_preparatory_amaliy_masalalar, 39-bet: "Micropipette types"
**Muammo:** Asbob-uskunalar jadvalida "Micropipette types" yozilgan, mazmunan "tips" (uchliklar).
**Yechim:** "Mikropipetka uchliklari" deb tarjima qilindi, [Tarjimon izohi] qo'shildi.

#### IChO2025_preparatory_amaliy_masalalar, 42-bet: KI hajmlarida birlik yo'q
**Muammo:** "300, 150, 100, 75 of 0.1 M KI" — birlik (µL) ko'rsatilmagan.
**Yechim:** Raqamlar o'zgarishsiz qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2025_preparatory_amaliy_masalalar, 35–54-betlar: pdftotext'da ligaturalar yo'qolgan
**Muammo:** Matn faylida "fi", "fl", "ff" ligaturalari tushib qolgan (masalan, "ask" = flask), indekslar buzilgan.
**Yechim:** Barcha betlar PDF tasviri bo'yicha tekshirib tarjima qilindi.

#### IChO2025_preparatory_amaliy_masalalar, 55, 58, 65-bet: manbadagi bosmaxatolar jadvallarda
**Muammo:** "GHG code(s)" (GHS o'rniga), EtOAc uchun H319 ikki marta, "1 ml of concentrated H2SO4 in 10 ml of EtO" (EtOH o'rniga); 65-betda H~2~O uchun hazil "Highly toxic:)".
**Yechim:** Asl holicha qoldirildi, Tarjimon izohlari qo'shildi.

#### IChO2025_preparatory_amaliy_masalalar, 63-bet: qadam raqamlarida xato
**Muammo:** C qism 6-qadamda "Repeat steps 6-8" deyilgan, mazmunan suyultirish qadamlari (2–5) nazarda tutilgan.
**Yechim:** Asl holicha qoldirildi, Tarjimon izohi qo'shildi.

#### IChO2025_preparatory_amaliy_masalalar, 67-bet: "Buchner flask" o'rniga funnel
**Muammo:** 16-qadamda filtr qog'oz "Byuxner kolbasidan" chiqarib olinadi deyilgan (mazmunan voronkadan).
**Yechim:** Asl holicha tarjima qilindi, Tarjimon izohi qo'shildi.

#### IChO2025_preparatory_nazariy_masalalar, 3-bet: manbada joy nomi xatosi
**Muammo:** "Mr Aleksandr Koronatov, Technion, Croatia" — Technion Isroilda joylashgan, "Croatia" ehtimol xato.
**Yechim:** Asl holicha qoldirildi va [Tarjimon izohi] qo'shildi.

#### IChO2025_preparatory_nazariy_masalalar, 12–16-betlar: so'z o'yinlari
**Muammo:** "Stereocamelstry", "palin-dromedary", "straw broke his back / eye of a needle" — inglizcha so'z o'yinlari va maqollar o'zbekchada saqlanmaydi.
**Yechim:** Mazmunan tarjima qilindi, asl ibora qavsda berildi va [Tarjimon izohi] bilan tushuntirildi.

#### IChO2025_preparatory_nazariy_masalalar, 23-bet: "gypsum" — mazmunan xato
**Muammo:** Urushiollar "gypsum and poison oak" tarkibida deyilgan; gips (mineral) urushiol manbai emas — ehtimol "poison ivy" (zaharli pechak) nazarda tutilgan.
**Yechim:** Asl holicha tarjima qilindi ("gips (gypsum)"), tarjimon izohi qo'shildi.

#### IChO2025_preparatory_nazariy_masalalar, 27-bet: bosmaxato "cedrine"
**Muammo:** Matnda "cedrine" deb yozilgan, "cedrene" bo'lishi kerak.
**Yechim:** Sedren deb tarjima qilindi, tarjimon izohi qo'shildi.

#### IChO2025_preparatory_nazariy_masalalar, 21–42-betlar: ko'p reaksiya sxemalari
**Muammo:** Sintez sxemalari, Nyuman/o'tish holati shablonlari va metabolik sxemalar matnda ifodalanmaydi.
**Yechim:** [[RASM]] belgilari bilan berildi, ostiga yozuvlar tarjimasi va moddalar nomlari qo'shildi.

#### IChO2025_preparatory_nazariy_masalalar, 50-bet: jadval katakchalarida rasmlar
**Muammo:** (f) topshiriq jadvalida reagentlarning bir qismi struktura formulalari ko'rinishida berilgan (katakcha ichida rasm).
**Yechim:** Jadval [[RASM:50:64-90]] sifatida berildi va qo'shimcha pipe-jadvalda reagentlar matn bilan yozildi (allil bromid; trans- va cis-Br–CH~2~–CH=CH–Br; propargil bromid). Dibrompropen izomerlarining talqini rasmga qarab tekshirilishi tavsiya etiladi.

#### IChO2025_preparatory_nazariy_masalalar, 65-bet: qism masala o'rtasidan boshlanadi
**Muammo:** Qism 13-masalaning (f) bandidan boshlanadi; masala sarlavhasi oldingi qismda.
**Yechim:** Sarlavha qo'yilmadi, matn bevosita davom ettirildi.

#### IChO2025_preparatory_nazariy_masalalar, 67-bet: "e-carbon" belgisi
**Muammo:** Manbada "labelled on the e-carbon" va "e-labelled lysine" deb yozilgan; shrift almashinishi tufayli ε (epsilon) "e" ko'rinishida chiqqan.
**Yechim:** Kontekstga ko'ra (lizinning ε-uglerodi) "ε-uglerod" deb tarjima qilindi.

#### IChO2025_preparatory_nazariy_masalalar, 67-bet: "O^16^" yozuvi
**Muammo:** 29-birikma rasmida kislorod belgisi yonida "16" yozilgan (nishonlash uchun ^18^O kutiladi, ammo manbada 16).
**Yechim:** Rasm o'zgarishsiz qoldirildi, izohda asl yozuvicha ekanligi qayd etildi.

#### IChO2025_preparatory_nazariy_masalalar, 86-bet: manbada bosmaxato
**Muammo:** Asl matnda "The Noble Prize in Chemistry 2023" deb yozilgan (to'g'risi "Nobel Prize").
**Yechim:** Tarjimada "Nobel mukofoti" deb berildi va [Tarjimon izohi] qo'shildi.

#### IChO2025_preparatory_nazariy_masalalar, 97-bet: (d) bandida grammatik buzilgan jumla
**Muammo:** "assuming that there is a solid represent two pure phases SiO2 and Si" — jumla grammatik jihatdan to'liq emas.
**Yechim:** Ma'nosi bo'yicha tarjima qilindi: "Qattiq jism ikkita toza faza — SiO~2~ va Si dan iborat (rasmdagidek) deb hisoblab".

#### IChO2025_preparatory_nazariy_masalalar, 102-bet: Bandlar belgisida bosmaxato
**Muammo:** 25-masala (a) bandi manbada "(a) (a)" deb ikki marta yozilgan.
**Yechim:** Tarjimada bir marta "(a)" berildi va `[Tarjimon izohi: …]` qo'shildi.


### IChO 2024

#### IChO2024_preparatory_masalalar, 22-bet: belgilashdagi nomuvofiqlik
**Muammo:** Manbada zarracha o'lchami matnda *d*~i~, formulada esa *r*~i~ bilan belgilangan.
**Yechim:** Asl holicha qoldirildi, `[Tarjimon izohi: …]` qo'shildi.

#### IChO2024_preparatory_masalalar, 27–29-betlar: "substrat" so'zi ingibitor ma'nosida
**Muammo:** 1-jadval sarlavhasida va kalorimetrik titrlash tavsifida ("with respect to substrate", "molar ratio of substrate") aslida ingibitorlar (statinlar) nazarda tutilgan.
**Yechim:** Asl holicha tarjima qilindi, 27-betda tarjimon izohi qo'shildi.

#### IChO2024_preparatory_masalalar, 29-bet: 9.5 savolining noaniq ifodasi
**Muammo:** "the concentration of free (unbound) drug molecules are equal" — nima bilan tengligi aytilmagan.
**Yechim:** Erkin va bog'langan dori konsentratsiyalari tengligi deb talqin qilindi, tarjimon izohi qo'shildi.

#### IChO2024_preparatory_masalalar, 52-bet: manbada buzilgan jumla
**Muammo:** "The label only said has disappeared" — jumla grammatik jihatdan buzilgan.
**Yechim:** Ma'nosi bo'yicha ("yorliqdagi yozuv yo'qolgan") tarjima qilindi va [Tarjimon izohi] qo'shildi.

#### IChO2024_preparatory_masalalar, 52-bet: manfiy spin kvant sonlari
**Muammo:** Jadvalda ^29^Si, ^15^N uchun −½ va ^17^O uchun −5/2 spin kvant soni berilgan (spin kvant soni manfiy bo'lmaydi; ehtimol giromagnit nisbat ishorasi nazarda tutilgan).
**Yechim:** Qiymatlar asl holicha qoldirildi; tarjimada izoh qo'shilmadi.

#### IChO2024_preparatory_masalalar, 40–51-betlar: sxemalar va reaksiya strelkalari
**Muammo:** pdftotext matnida reaksiya sxemalari, strelka ustidagi k~i~ belgilari va struktura formulalari buzilgan.
**Yechim:** Elementar bosqichlar LaTeX'da qayta yozildi; sxemalar [[RASM]] bilan berilib, ostida matnli tavsif keltirildi.

#### IChO2024_preparatory_masalalar, 61-bet: harflar mos kelmaydi
**Muammo:** Matnda "1,2,3-triazol I" va "E contains two condensed six-membered rings" deyilgan, lekin sxemada triazol J, I esa reagent, E harfi umuman yo'q.
**Yechim:** Asl holicha tarjima qilindi, [Tarjimon izohi] qo'shildi.

#### IChO2024_preparatory_masalalar, 66–67-betlar: bosmaxatolar
**Muammo:** 28.1 da "draw the draw" takrori; 67-bet ramkasida Mes = H~3~C–SO~2~– (metansulfonil) deb berilgan, Grubbs katalizatorida odatda mezitil.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2024_preparatory_masalalar, 74–75-bet: Br~2~/Br^–^ potensiali ikki xil
**Muammo:** 74-betdagi matnda Br~2~ + 2 e^–^ = 2 Br^–^ uchun E° = +1.09 V, 75-betdagi jadvalda esa +1,07 V (o'nli vergul bilan) berilgan.
**Yechim:** Ikkala qiymat ham asl holicha qoldirildi, 75-betda [Tarjimon izohi] qo'shildi.

#### IChO2024_preparatory_masalalar, 76-bet: 32.6 jadvalida "ikkinchi ustun"
**Muammo:** "Fill the second column" deyilgan, ammo jadvalda ikkinchi ustunda eritmalar nomi, javob uchun joy esa uchinchi ustunda.
**Yechim:** Matn asl holicha tarjima qilindi, [Tarjimon izohi] qo'shildi.


### IChO 2023

#### IChO2023_preparatory_masalalar, 19-bet: (1) tenglama matnda buzilgan
**Muammo:** pdftotext matnida (1) tenglama "CeO2 → CeO2−δ + 2δ O2" ko'rinishida chiqqan, PDF tasvirida esa δ/2 O~2~.
**Yechim:** PDF tasviri bo'yicha $\frac{\delta}{2}$ O~2~ yozildi.

#### IChO2023_preparatory_masalalar, 8-bet: ikkinchi tartib tenglamasida xato
**Muammo:** Ikkinchi tartibli integrallangan tezlik qonunida chap tomonda 1/[A] o'rniga 1/A yozilgan.
**Yechim:** Asl holicha qoldirildi va [Tarjimon izohi] qo'shildi.

#### IChO2023_preparatory_masalalar, 17-bet: bosmaxato
**Muammo:** T23 nomida "Introdcution" bosmaxatosi.
**Yechim:** Ma'nosi bo'yicha tarjima qilindi, [Tarjimon izohi] qo'shildi.

#### IChO2023_preparatory_masalalar, 2-bet: hujjat sarlavhasi
**Muammo:** 1-betda ("Preparatory Problems / Finding Solutions") to'liq hujjat nomi yo'q.
**Yechim:** `#` sarlavha sifatida "55-Xalqaro kimyo olimpiadasi, Shveytsariya 2023 — Tayyorlov masalalari" logotip yozuvidan tuzildi.

#### IChO2023_preparatory_masalalar, 23-bet: RuBP tuzilishida bosmaxato
**Muammo:** Rasmda RuBP ning pastki guruhi "CH~2~OPO~2~^2-^" deb berilgan; ribuloza-1,5-bisfosfatda CH~2~OPO~3~^2-^ bo'lishi kerak.
**Yechim:** Rasm o'zgartirilmadi, rasm izohiga [Tarjimon izohi] qo'shildi.

#### IChO2023_preparatory_masalalar, 26-bet: tok zichligi birligi
**Muammo:** Parsial tok zichliklari birligi manbada "mA cm^2^" deb yozilgan (to'g'risi mA cm^−2^).
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2023_preparatory_masalalar, 28-bet: tenglashtirilmagan tenglama
**Muammo:** "2 H^+^ + 2 e^−^ ⟶ 2 H~2~" tenglamasi manbada noto'g'ri tenglashtirilgan (to'g'risi ⟶ H~2~).
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2023_preparatory_masalalar, 43-bet: kremniy izotopi
**Muammo:** Matnda "^27^Si NMR" deyilgan; YaMR-faol kremniy izotopi ^29^Si.
**Yechim:** Asl holicha qoldirildi, `[Tarjimon izohi]` qo'shildi.

#### IChO2023_preparatory_masalalar, 44 va 46-betlar: kompleks formulasi va taqqoslash elektrodi
**Muammo:** Sxemalarda "[Ru(bpy~2~)]" (to'g'risi [Ru(bpy)~3~]^2+^), matnda "Fe^0/+^" (ehtimol Fc^0/+^, ferrotsen) yozilgan.
**Yechim:** Asl holicha qoldirildi, tarjimon izohlari qo'shildi.

#### IChO2023_preparatory_masalalar, 47-bet: "I-J" kationlari
**Muammo:** Uchta kation (I, J, K) berilgan, matnda "I-J" deyilgan.
**Yechim:** Asl holicha qoldirildi, izoh qo'shildi.

#### IChO2023_preparatory_masalalar, 60-bet: entropiya qiymati
**Muammo:** 2·k~b~·ln2 ≈ 1.91·10^−23^ J/K (11.5 J/(mol·K)), manbada 1.87·10^−23^ (11.3).
**Yechim:** Raqamlar asl holicha, `[Tarjimon izohi]` qo'shildi.

#### IChO2023_preparatory_masalalar, 42–59-betlar: grafiklar, sxemalar va fotosuratlar
**Muammo:** EPR grafigi va spektri, siloksan, piridiniy, arsoran, ferment sxemalari, fotosuratlar matnga to'liq o'tmaydi.
**Yechim:** `[[RASM:…]]` belgilari va yozuvlar izohi berildi; oddiy reaksiya sxemalari (13.3, 14-masala) LaTeX da qayta yozildi.

#### IChO2023_preparatory_masalalar, 63-bet: vakansiya hosil bo'lish energiyasining birligi
**Muammo:** 16.5 da "molar energy of vacancy formation of 1.006 eV mol^−1^" — eV mol^−1^ birligi g'ayrioddiy (odatda bitta vakansiyaga eV yoki kJ mol^−1^).
**Yechim:** Asl holicha qoldirildi, `[Tarjimon izohi: …]` qo'shildi.

#### IChO2023_preparatory_masalalar, 66-bet: Mg~3~Bi~2~ "katod" deb atalgan
**Muammo:** Mg~3~Bi~2~ anod o'rniga qo'yilishi aytilgan, ammo keyingi jumlada "Mg~3~Bi~2~ cathode" deyilgan — manbadagi noaniqlik/bosmaxato.
**Yechim:** Asl holicha tarjima qilindi, `[Tarjimon izohi: …]` qo'shildi.

#### IChO2023_preparatory_masalalar, 143-bet: Reglament raqami nomuvofiq
**Muammo:** MgSO~4~ qatorida "Regulation (EC) No. 1221/2021" yozilgan, qolgan qatorlarda 1272/2008.
**Yechim:** Asl holicha qoldirildi, `[Tarjimon izohi]` qo'shildi.

#### IChO2023_preparatory_masalalar, 148-bet: GHS P-kodlarida bosmaxatolar
**Muammo:** X tuzi qatorida "P301+P3012", "P320+P352+P312", "P305+P315+P338" — mavjud bo'lmagan/xato kodlar.
**Yechim:** Kodlar o'zgarishsiz qoldirildi, ehtimoliy to'g'ri shakllari tarjimon izohida berildi.

#### IChO2023_preparatory_masalalar, 151-bet: pipetka hajmi nomuvofiq
**Muammo:** Ish tartibida 50.00 mL o'lchov pipetkasi bilan olish aytilgan, jihozlar ro'yxatida esa 25.00 mL li o'lchov pipetkasi.
**Yechim:** Asl holicha tarjima qilindi, tarjimon izohi qo'shildi.

#### IChO2023_preparatory_masalalar, 152-bet: ligand nomi
**Muammo:** Rasm izohida "acetylacetonate (C5H8O2)" — formula va protonlangan shakl atsetilatsetonga tegishli.
**Yechim:** Asl holicha qoldirildi, tarjimon izohi qo'shildi.

#### IChO2023_preparatory_masalalar, 153-bet: mavjud bo'lmagan H-kod
**Muammo:** Erioxrom qora T uchun "H441" kodi (mavjud emas, ehtimol H411).
**Yechim:** Kod o'zgarishsiz qoldirildi, tarjimon izohi qo'shildi.

#### IChO2023_preparatory_masalalar, 154-bet: gidrokarbonat formulasidagi bosmaxato
**Muammo:** PDF tasvirida gidrokarbonat ioni "HCO^3−^" ko'rinishida (indeks noto'g'ri joyda) bosilgan.
**Yechim:** tarjimada to'g'ri shakl HCO~3~^−^ berildi va `[Tarjimon izohi: …]` qo'shildi.

#### IChO2023_preparatory_yechimlar, 17–22-betlar: yunon harflari o'qilmaydi
**Muammo:** PDF da λ, β, α, γ, μ, ε, ν, Δ belgilari shrift muammosi tufayli bo'sh kataklar sifatida chiqqan (matnda ham, tasvirda ham).
**Yechim:** Belgilar kontekst va formulalar bo'yicha tiklandi (masalan, T~1/2~ = ln2/λ, β^−^/β^+^/α, μmol/L, ε l c); tarjimada izoh qo'shildi.

#### IChO2023_preparatory_yechimlar, 3, 12, 18, 20, 21-betlar: manbadagi xatolar/bosmaxatolar
**Muammo:** 1.5 da α~1673~ uchun δ~red,1773 K~ indeksi; 4.12 da λ~ex~ formulasida bo'lish belgisi tushib qolgan; 6.7 da "α^−1^" (yil^−1^ o'rniga); 7.8 da birinchi tartibli k uchun "μmol L^−1^ min^−1^" birligi; 8.3 da N~A~·E~foton~ ko'paytmasi to'liq yozilmagan; 8.7 da "task 1.4" (8.4 o'rniga); 6.6 da band raqamlari takrorlangan; 4.6 da "348 = T·29.9".
**Yechim:** Asl holicha qoldirildi, har biriga `[Tarjimon izohi: …]` qo'shildi.

#### IChO2023_preparatory_yechimlar, 3–4-betlar: savol raqamlari
**Muammo:** Manbada 1-masala yechimlari 1.4 dan keyin "5.", "6." … "12." deb raqamlangan (1.5–1.12 o'rniga).
**Yechim:** Asl raqamlash saqlandi.

#### IChO2023_preparatory_yechimlar, 8-bet: 3.4 hisobi ikki marta takrorlangan
**Muammo:** Manbada bir xil hisob ikki marta berilgan.
**Yechim:** Hech narsa tashlab yuborilmadi, ikkalasi ham saqlandi va izoh qo'shildi.

#### IChO2023_preparatory_yechimlar, 23–26-betlar: manbadagi bosmaxatolar
**Muammo:** 8.12 da "^27^SI NMR" (^29^Si bo'lishi kerak); 9.7 da E~m~ hisobida E~photon~ ga ko'paytirish tushib qolgan; 9.12 da "2.11" (9.11 o'rniga) va (O+S) = 22.15% hisoblanib, keyin "21.15%" deb yozilgan.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2023_preparatory_yechimlar, 31-bet: 11.2–11.3 dagi xatolar
**Muammo:** Planck doimiysi birligi "J s^−1^"; tezlik ifodasida ortiqcha "·t".
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2023_preparatory_yechimlar, 24, 29–30, 32-betlar: struktura formulalari
**Muammo:** Ko'p yechimlar faqat struktura chizmalaridan iborat (matnda yo'q).
**Yechim:** [[RASM]] belgilari qo'yildi va har biriga qisqa o'zbekcha tavsif (nomi/tuzilishi) berildi.

#### IChO2023_preparatory_yechimlar, 45-bet: 15.8 dagi sonli nomuvofiqlik
**Muammo:** W = 4 hisobida ΔG ifodasida 22.6 o'rniga 17.9 J·mol^−1^·K^−1^ qoldirilgan; shuningdek k~b~ln9 va k~b~ln16 ning sonli qiymatlari (17.9 va 22.6) R·ln9 ≈ 18.3 va R·ln16 ≈ 23.0 dan farq qiladi.
**Yechim:** asl holicha qoldirildi, `[Tarjimon izohi: …]` qo'shildi.

#### IChO2023_preparatory_yechimlar, 49-bet: 17.4 da Mg uchun zaryad
**Muammo:** Mg uchun Ah ga o'tkazishda suratda 385940 C yozilgan, to'g'risi 192970 C (natija 53.6 Ah to'g'ri).
**Yechim:** asl holicha qoldirildi, tarjimon izohi qo'shildi.

#### IChO2023_preparatory_yechimlar, 50-bet: 17.6 da maxraj
**Muammo:** m(Mg~3~Bi~2~) hisobida ikkinchi kasrda maxraj 2 yozilgan, to'g'risi 6 (natija 1.53 g to'g'ri); chapda m(Mg) yozilgan.
**Yechim:** asl holicha qoldirildi, tarjimon izohi qo'shildi.

#### IChO2023_preparatory_yechimlar, 55-bet: 18.9 dagi indeks
**Muammo:** q~H,after~ formulasida wt%~H,before~ yozilgan.
**Yechim:** asl holicha qoldirildi, tarjimon izohi qo'shildi.

#### IChO2023_preparatory_yechimlar, 56-bet: 19.6 dagi bosmaxato
**Muammo:** birinchi indeks hisobida 17.38 o'rniga 17.33 yozilgan (1979 natijasi 17.38 bilan olinadi).
**Yechim:** asl holicha qoldirildi, tarjimon izohi qo'shildi.

#### IChO2023_preparatory_yechimlar, 52-bet: bo'sh bet
**Muammo:** bet butunlay bo'sh.
**Yechim:** "(Bu bet bo'sh.)" deb belgilandi.

#### IChO2023_preparatory_yechimlar, 63-bet: 22.2 hisobida raqam nomuvofiqligi
**Muammo:** Birinchi qatorda 0.0193 mol, ikkinchi qatorda 0.00193 mol yozilgan; 1863.16 C natijasi 0.0193 mol ga mos (96485.33 · 0.00193 ≈ 186 C bo'lardi).
**Yechim:** Raqamlar asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2023_preparatory_yechimlar, 78-bet: 26.4 da xato
**Muammo:** "69% of (R)-carvone and 31% of (R)-carvone" — ikkinchisi (S) bo'lishi kerak; matnda ee 37.8%, formulada 38%.
**Yechim:** Asl holicha tarjima qilindi, [Tarjimon izohi] qo'shildi.

#### IChO2023_preparatory_yechimlar, 70- va 73-betlar: bosmaxatolar
**Muammo:** 24.2 da "Br~2~, hn" (hν o'rniga); 24.10 da "Boc a ^t^Bu" ("and" o'rniga).
**Yechim:** Asl holicha qoldirilib, [Tarjimon izohi] qo'shildi.

#### IChO2023_preparatory_yechimlar, 58–79-betlar: yechimlar asosan struktura formulalaridan iborat
**Muammo:** Ko'p javoblar faqat chizma ko'rinishida (matnda yo'q); ba'zi murakkab tuzilishlarning (21.9 N, 22.3 B, 22.6 G/I, 25.2–25.5) IUPAC nomini aniq berish qiyin.
**Yechim:** [[RASM]] markerlari qo'yildi, ostida qisqa tavsif/taxminiy nom berildi; aniq bo'lmagan hollarda umumiy tavsif bilan cheklanildi.

#### IChO2023_preparatory_yechimlar, 67-bet: 23.6 dagi K tuzilishi
**Muammo:** Rasmda K dagi Fmoc fragmenti fluorenil–CH~2~CH~2~–C(O)O– ko'rinishida chizilgan (Fmoc uchun fluorenil–CH~2~–O–C(O)– kutiladi) — ehtimol manbadagi chizma noaniqligi.
**Yechim:** Rasm o'zgarishsiz qoldirildi, izohda "aralash angidrid" deb ta'riflandi.

#### IChO2023_preparatory_yechimlar, 80–91-betlar: yechimlar asosan rasm
**Muammo:** Ko'p betlarda (80–91) javoblar faqat struktura formulalari ko'rinishida, matn qatlami deyarli bo'sh.
**Yechim:** Har bir chizma [[RASM]] bilan berildi, ostiga qisqa o'zbekcha tavsif yozildi.

#### IChO2023_preparatory_yechimlar, 84-bet: belgilar shrifti buzilgan
**Muammo:** D reagenti uchun belgilash katakchalari matnda "S £ S £ £" (Wingdings shrifti) ko'rinishida.
**Yechim:** Tasvirga qarab ☒/☐ ga aylantirildi: Me~3~SiN~3~ ☒, BnN~3~ ☐, NaN~3~ ☒, CH~2~N~2~ ☐, NH~3~ ☐.

#### IChO2023_preparatory_yechimlar, 98-bet: jadval oldingi betdan davom etadi
**Muammo:** 2.2-jadval 97-betda boshlanib, 98-betda davom etadi; "+2" satrining nomi bet chegarasida bo'lingan.
**Yechim:** Jadval sarlavhasi o'qish qulayligi uchun takrorlandi, "+2" satri oldingi qismda qoldirildi, izoh berildi.

#### IChO2023_preparatory_yechimlar, 107-bet: molyar massa hisobidagi bosmaxatolar
**Muammo:** 7.3 da umumiy formulada 12·MW~H~, sonli ifodada esa 14·1.008 yozilgan; N uchun 14.07 g/mol ishlatilgan. Natija (335.9 g/mol) 12 ta H ga mos.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2023_preparatory_yechimlar, 110–111-betlar: "dehydrate" va mavjud bo'lmagan H441 kodi
**Muammo:** "disodium salt dehydrate" (digidrat o'rniga) va Erioxrom qora T uchun GHS tizimida yo'q "H441" kodi.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi (ehtimol H411).

#### IChO2023_preparatory_yechimlar, 114-bet: reaksiya tenglamalaridagi xatolar
**Muammo:** Ion almashinuv tenglamasida mahsulot oldida ortiqcha "2" koeffitsienti va R-SO~3~^2–^ qisqartmasi; qaynatish tenglamasida "MCaCO~3~".
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] bilan to'g'ri shakli ko'rsatildi.


### IChO 2022

#### IChO2022_preparatory_masalalar, 8-bet: reaksiya nisbati formulasida bosmaxato
**Muammo:** Q = [C]^c^[D]^c^/([A]^a^[B]^b^) — [D] ning daraja ko'rsatkichi *d* o'rniga *c* yozilgan.
**Yechim:** Formula asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2022_preparatory_masalalar, 10-bet: davriy jadvaldagi xatolar
**Muammo:** Asl davriy jadvalda Y ning tartib raqami 38 (39 bo'lishi kerak), Zn ning atom massasi 63.38 (65.38), Rh niki 120.9 (102.9) deb berilgan.
**Yechim:** Davriy jadval ko'rsatma bo'yicha rasm sifatida berildi ([[RASM:10:0-100]]); xatolar faqat shu yerda qayd etildi.

#### IChO2022_preparatory_masalalar, 20-bet: manbada bosmaxatolar
**Muammo:** 3-5-1 da "ferricyanate" (ferricyanide o'rniga), 3-5-2 (e) da "e~2g~" (e~g~ o'rniga).
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2022_preparatory_masalalar, 23-bet: spektr o'qi noto'g'ri nomlangan
**Muammo:** 5.1-rasmda o'q "Wavenumber (nm)" deb berilgan, nm birligi to'lqin uzunligiga mos.
**Yechim:** Rasm izohida [Tarjimon izohi] berildi.

#### IChO2022_preparatory_masalalar, 23-bet: muvozanat belgisi matnda buzilgan
**Muammo:** pdftotext muvozanat strelkasini xitoycha belgilar sifatida chiqargan.
**Yechim:** PDF tasviridan LaTeX bilan qayta yozildi (qizdirish/sovitish).

#### IChO2022_preparatory_masalalar, 27-bet va 32-bet: bosmaxatolar
**Muammo:** "detective spinel" (defective o'rniga); "l54.2 pm" (154.2 pm o'rniga).
**Yechim:** Tarjimada to'g'ri ma'no berildi va [Tarjimon izohi] qo'shildi.

#### IChO2022_preparatory_masalalar, 34-bet: rasm raqami xato
**Muammo:** 12-masaladagi Likurg kubogi rasmi asl manbada "Figure 11.1" deb raqamlangan (12-masalaga tegishli).
**Yechim:** Raqam asl holicha qoldirildi, `[Tarjimon izohi]` qo'shildi.

#### IChO2022_preparatory_masalalar, 36-bet: bosmaxatolar ("EATE", "diphenyl-prinol")
**Muammo:** Matnda "EATE reactions" (EATA o'rniga) va "(S)-diphenyl-prinol" (difenilprolinol o'rniga) deb yozilgan.
**Yechim:** Asl holicha qoldirilib, `[Tarjimon izohi]` bilan to'g'ri shakli ko'rsatildi; nom tarjimada "difenilprolinol" deb berildi.

#### IChO2022_preparatory_masalalar, 41–42-bet: 14-3 da mahsulotlar soni mos emas
**Muammo:** Topshiriqda "2-6 mahsulotlar" so'ralgan, sxemada esa faqat 2–5 uchun ramka bor; 6 keyingi topshiriqda boshlang'ich modda.
**Yechim:** Matn asl holicha tarjima qilindi, `[Tarjimon izohi]` qo'shildi.

#### IChO2022_preparatory_masalalar, 54-bet: jumla qism chegarasida uzilgan
**Muammo:** 19-1 topshirig'ining birinchi jumlasi 54-betda boshlanib, 55-betda davom etadi (keyingi qism).
**Yechim:** Jumlaning 54-betdagi qismi "..." bilan tarjima qilindi; davomi keyingi qism tarjimasida bo'ladi.

#### IChO2022_preparatory_masalalar, 59-bet: nomda bosmaxato
**Muammo:** "deschloro 12-epi-ficherindole I nitrle" — "fischerindole" va "nitrile" so'zlari xato yozilgan.
**Yechim:** Rasm izohida asl holicha berildi, [Tarjimon izohi] qo'shildi.

#### IChO2022_preparatory_masalalar, 63-bet: noto'g'ri savolga havola
**Muammo:** 22-3 savolida "In question 1.2" deyilgan, aslida 22-2 nazarda tutilgan.
**Yechim:** Asl holicha tarjima qilindi, [Tarjimon izohi] qo'shildi.

#### IChO2022_preparatory_masalalar, 69-bet: formulada o'lchamlilik xatosi
**Muammo:** Ikki o'lchamli quti energiyasi formulasida maxrajda ortiqcha l^2 bor (h^2/8ml^2 · (nx^2/a^2 + ny^2/b^2)).
**Yechim:** Formula asl holicha qoldirildi, to'g'ri ko'rinishi [Tarjimon izohi] da berildi.

#### IChO2022_preparatory_masalalar, 73- va 75-betlar: bosmaxatolar
**Muammo:** O'simlik oilalari "fimariaceae, papeveraceae" (Fumariaceae, Papaveraceae) va "NaCO3" (Na2CO3) xato yozilgan.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2022_preparatory_masalalar, 91-bet: GHS kodida bosmaxato
**Muammo:** Sirka angidrid uchun "H31 4" yozilgan (H314 bo'lishi kerak).
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2022_preparatory_masalalar, 76-bet: qism masala o'rtasidan boshlanadi
**Muammo:** 76-bet P2 masalasining o'rtasidan (asbob-uskunalar ro'yxati davomidan) boshlanadi, masala sarlavhasi oldingi qismda.
**Yechim:** Sarlavhasiz davom ettirildi; P3–P8 masalalari "## P3. …" ko'rinishida sarlavhalandi.

#### IChO2022_preparatory_yechimlar, 5-bet: 2-3-1 va 2-3-8 dagi xatolar
**Muammo:** 2-3-1 da "Al~2~O~3~" (As~2~O~3~ bo'lishi kerak, Marsh sinovi); 2-3-8 dagi tenglama H va O bo'yicha tenglashmagan (chapda 11H~2~O bo'lishi kerak); suv soni ifodasida qavslar yo'q.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2022_preparatory_yechimlar, 9-bet: 8-2 va 9-3-2 dagi hisob xatolari
**Muammo:** 8-2 da "m = m·Mr" (n·Mr bo'lishi kerak); 9-3-2 da (90.0/1000)×5.19%/22.4 = 2.09·10^−4^ mol, manbada 0.0000209 mol (10 marta kichik) va u keyingi qatorlarda ishlatilgan; "22.4 mol/L" birligi noto'g'ri.
**Yechim:** Raqamlar o'zgartirilmadi, [Tarjimon izohi] qo'shildi.

#### IChO2022_preparatory_yechimlar, 13–22-betlar: struktura formulalari ko'p
**Muammo:** 13–21-masalalar yechimlari asosan struktura chizmalaridan iborat, matnda berilmagan.
**Yechim:** Har biriga [[RASM]] belgisi va qisqa o'zbekcha tavsif berildi; tavsiflardagi IUPAC nomlari tarjimon tomonidan chizmadan aniqlangan — tekshirish tavsiya etiladi.

#### IChO2022_preparatory_yechimlar, 26-bet: eksponentada ishora tushib qolgan
**Muammo:** 24-2 da $K^\ominus = \exp(13.21\times1000/8.314/383)$ yozilgan, minus ishorasi yo'q; natija 0.0158 minus bilan mos.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2022_preparatory_yechimlar, 27–28-betlar: kinetika formulalaridagi xatolar
**Muammo:** 26-1 da ln ichidagi qiymatlarning darajalari almashgan (4.914×10^−6^ / 8.392×10^−5^); 26-3 da $k_b = k_1k_2/k_{-1}$ dan $E_{a,b} = E_{a,1} + E_{a,2} - E_{a,-1}$ kelib chiqishi kerak, manbada indekslar almashgan.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2022_preparatory_yechimlar, 29-bet: Hückel energiya farqi va birlik
**Muammo:** 28-5 da $E_{LUMO} - E_{HOMO} = -0.828\beta$ deb yozilgan, berilgan sathlardan −0.890β chiqadi; 28-3 da *b* = 245 nm (molekula uchun shubhali birlik).
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2022_preparatory_yechimlar, 32-bet: tozalik formulasida qavslar
**Muammo:** P2 dagi *m* formulasida kvadrat qavs noto'g'ri joyda (M qavs ichida).
**Yechim:** Asl holicha qoldirildi, to'g'ri o'qilishi izohda berildi.

#### IChO2022_preparatory_yechimlar, 35-bet: P4 II usul tenglamasida mahsulot xato
**Muammo:** Fe(ClO~4~)~2~ dan {[Fe(Htrz)~3~](BF~4~)~2~}~n~ hosil bo'lishi yozilgan.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.


### IChO 2021

#### IChO2021_preparatory_masalalar, 4-bet: manbada nomuvofiqlik
**Muammo:** So'zboshida "31 ta nazariy masala va 6 ta amaliy topshiriq" deyilgan, mundarijada esa 7 ta amaliy topshiriq sanalgan.
**Yechim:** Asl holicha tarjima qilindi, `[Tarjimon izohi: …]` qo'shildi.

#### IChO2021_preparatory_masalalar, 7–9-betlar: formulalar matnda buzilgan
**Muammo:** pdftotext matnida darajalar (10^8^, 10^–34^), kasrlar (Nernst, Henderson–Hasselbalch, geometrik progressiya) buzilgan.
**Yechim:** Barcha ifodalar PDF tasviridan tekshirilib, LaTeX bilan qayta yozildi.

#### IChO2021_preparatory_masalalar, 16-bet: formulalar matnda buzilgan
**Muammo:** pdftotext matnida daraja ko'rsatkichlari va indekslar buzilgan (masalan, "4.070 × 108", "1.091 × 10/", "mol.4").
**Yechim:** barcha qiymatlar PDF tasviridan tekshirildi (4.070 × 10^4^ J mol^−1^, 1.091 × 10^2^ J K^−1^ mol^−1^ va h.k.).

#### IChO2021_preparatory_masalalar, 28–29-bet: "tetragonal" atamasi
**Muammo:** asl matnda metan va muz kristallida qo'shni molekulalar "tetragonal fashion" da joylashgan deyilgan; ma'no bo'yicha tetraedrik joylashuv nazarda tutilgan.
**Yechim:** asl atama saqlandi, "[Tarjimon izohi: ...]" qo'shildi.

#### IChO2021_preparatory_masalalar, 27-bet: 3-savolda n ko'rsatilmagan
**Muammo:** "ΔS ni gaz doimiysi R, V~1~ va V~2~ orqali ifodalang" — javobda modda miqdori n ham qatnashadi, lekin ro'yxatda yo'q (kichik noaniqlik).
**Yechim:** asl holicha tarjima qilindi.

#### IChO2021_preparatory_masalalar, 75-bet: sxemada qavs tushib qolgan
**Muammo:** D → E bosqichida BuLi strelkasi ostidagi yozuv manbada "BuBr)" ko'rinishida (ochilgan qavs yo'q).
**Yechim:** Asl holicha qoldirildi, rasm izohida "(– BuBr)" ma'nosi va [Tarjimon izohi] berildi.

#### IChO2021_preparatory_masalalar, 64-bet: tenglamalar matn qatlamida buzilgan
**Muammo:** (2), (5), (6) tenglamalar pdftotext matnida buzilgan belgilar bilan chiqqan.
**Yechim:** Tenglamalar PDF tasviridan qayta o'qilib, LaTeX'da yozildi.

#### IChO2021_preparatory_masalalar, 102-bet: "sequences" o'rniga grafiklar
**Muammo:** 30-masala 3-savolida (A – F) grafiklar "sequences" (ketma-ketliklar) deb atalgan — manbadagi noaniqlik.
**Yechim:** Asl holicha tarjima qilindi va [Tarjimon izohi] qo'shildi.

#### IChO2021_preparatory_masalalar, 113-bet: [OH^−^] = pH − 13.833 ifodasi
**Muammo:** Manbada "[OH^−^] = pH − 13.833" deb yozilgan; to'g'risi log[OH^−^] = pH − 13.833 (30 °C da pK~w~ = 13.833).
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2021_preparatory_masalalar, 101-bet: zanjir uchi belgisi
**Muammo:** Reaksiya sxemasidagi to'lqinsimon zanjir belgisi Markdown'da tilda (pastki indeks / o'chirish) bilan to'qnashadi.
**Yechim:** Sxema pipe-jadvalga o'tkazildi, zanjir belgisi "∿∿∿" bilan berildi.

#### IChO2021_preparatory_masalalar, 129-bet: manbada bosmaxato va raqamlar nomuvofiqligi
**Muammo:** 6-topshiriq ish tartibining 2-qadamida "30 mL of ethanolic" deb yozilgan (bosmaxato). Bundan tashqari, 128-betdagi "Materials" ro'yxatida NaOH 3.0 g va etanol 50 mL, ish tartibida esa NaOH 5.0 g va etanol 30 mL ko'rsatilgan.
**Yechim:** Raqamlar asl holicha qoldirildi, "etanol" deb tarjima qilindi va `[Tarjimon izohi: …]` qo'shildi.

#### IChO2021_preparatory_yechimlar, 14-bet: manbada bosmaxato
**Muammo:** 5-masala, 2-savol yechimida "W(51,59)" va "P(51,59)" deb yozilgan; mantiqan (51,49) bo'lishi kerak.
**Yechim:** Asl holicha qoldirildi va [Tarjimon izohi] qo'shildi.

#### IChO2021_preparatory_yechimlar, 6–16-betlar: formulalar matn qatlamida buzilgan
**Muammo:** pdftotext matnida ko'plab formulalar (Unicode matematik belgilar, indekslar, kasrlar) buzilgan.
**Yechim:** Barcha formulalar PDF tasviridan ko'rib, LaTeX shaklida qayta yozildi.

#### IChO2021_preparatory_yechimlar, 25-bet: manbadagi bosmaxato ([A^2−^]~MR~ ifodasi)
**Muammo:** Asl matnda "[A^2−^]~MR~, which is 1.547 × 10^−5^ mol L^−1^ – [A^2−^]~MR~" deb yozilgan; mazmunan 1.547 × 10^−5^ – [HA^−^]~MR~ bo'lishi kerak (keyingi tenglamaga ko'ra).
**Yechim:** Asl holicha qoldirildi, `[Tarjimon izohi: …]` qo'shildi.

#### IChO2021_preparatory_yechimlar, 31-bet: javobdagi raqam nomuvofiqligi (Cu massasi)
**Muammo:** Hisob-kitobda Cu = 34.6 kg chiqadi, ammo "Answer" qatorida 34.7 kg deb yozilgan.
**Yechim:** Asl holicha qoldirildi, `[Tarjimon izohi: …]` qo'shildi.

#### IChO2021_preparatory_yechimlar, 43-bet: kichik harf "c"
**Muammo:** 21-masala, 3-javobda "furnishes c" deb kichik harf bilan yozilgan; boshqa birikmalar katta qalin harflar bilan belgilangan (A, B, D...), ehtimol C nazarda tutilgan.
**Yechim:** Asl holicha qoldirildi va [Tarjimon izohi] qo'shildi.

#### IChO2021_preparatory_yechimlar, 59-bet: manbada hisob xatosi
**Muammo:** 1-topshiriq, 5-savol: $k_2 = 6.084\times10^{-2}/0.00500 = 13.61$ deb berilgan, ammo hisob 12.17 mol^−1^ L min^−1^ ni beradi.
**Yechim:** Qiymat asl holicha qoldirildi, `[Tarjimon izohi: …]` qo'shildi.

#### IChO2021_preparatory_yechimlar, 67-bet: formula nomi noaniq
**Muammo:** 6-topshiriq, 2–3-savollar: amaldagi unum formulasining chap tomoni "Theoretical yield of A [%]" deb yozilgan.
**Yechim:** "A ning unumi [%]" deb tarjima qilindi va tarjimon izohi qo'shildi.

#### IChO2021_preparatory_yechimlar, 56–57-betlar: murakkab struktura formulalar
**Muammo:** Tetrodotoksin sintezi oraliq mahsulotlari (2, 6, 9, 10, 12, 13, 15, 17, 18, 19, 21, 23) faqat chizma ko'rinishida.
**Yechim:** [[RASM]] belgilari bilan berildi, qisqa izoh qo'shildi.


### IChO 2020

#### IChO2020_preparatory_masalalar, 7-bet: "1A^0^" belgisi
**Muammo:** Manbada angstrem "1A^0^ = 10^−10^ m" ko'rinishida noto'g'ri yozilgan.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi (Å nazarda tutilgan).

#### IChO2020_preparatory_masalalar, 8-bet: standart chetlanish formulasi
**Muammo:** Manbadagi formulada yig'indi indeksi x=1 va hadi x~1~ deb yozilgan (odatda i=1, x~i~).
**Yechim:** Asl holicha berildi, odatiy yozuvi [Tarjimon izohi] sifatida qo'shildi.

#### IChO2020_preparatory_masalalar, 10-bet: aromatik spin-spin konstantalari
**Muammo:** Rasmdagi jadvalda orto/meta/para konstantalari ^2^J/^3^J/^4^J deb belgilangan (odatda ^3^J/^4^J/^5^J; IChO 2020 nazariy turidagi xuddi shu jadvalda to'g'ri berilgan).
**Yechim:** Rasm o'zgarishsiz, izohda [Tarjimon izohi] qo'shildi.

#### IChO2020_preparatory_masalalar, 18-bet: DDQ nomi
**Muammo:** Manbada DDQ "2,3-Dichloro-4,5-dicyano-1,4-benzoquinone" deb nomlangan; to'g'ri nomi 2,3-dixlor-5,6-disian-1,4-benzoxinon.
**Yechim:** Asl nom tarjimada saqlandi, [Tarjimon izohi] qo'shildi.

#### IChO2020_preparatory_masalalar, 25-bet: manbada bosmaxato
**Muammo:** "analogues of pinnae monoterpenes" — "pinane" (pinan) o'rniga "pinnae" yozilgan.
**Yechim:** "pinan monoterpenlari" deb tarjima qilindi va [Tarjimon izohi] qo'shildi.

#### IChO2020_preparatory_masalalar, 27-bet: rasmdagi ism xatosi
**Muammo:** Portret ostida "Igor Igorevich Wagner" yozilgan; Kazan universiteti kimyogari Yegor Yegorovich Vagner.
**Yechim:** Rasm izohida asl holicha berildi, [Tarjimon izohi] qo'shildi.

#### IChO2020_preparatory_masalalar, 38-bet: savol raqamlari mos emas
**Muammo:** Matnda "the first step for problems 8.1 and 8.2 is the Bartoli reaction" deyilgan, ammo gap 7-masaladagi strategiyalar (7.1 va 7.3) haqida; 7.4 da ham "Ligand 3/4" (K3/K4 o'rniga).
**Yechim:** Asl raqamlar saqlandi, [Tarjimon izohi] qo'shildi.

#### IChO2020_preparatory_masalalar, 47-bet: manbada nomuvofiqlik
**Muammo:** 10.4-savolda "Domino Diels–Alder reaction of A with succinimide" deyilgan, sxemada esa dienofil sifatida maleimid (qo'sh bog'li halqa) chizilgan.
**Yechim:** Matn asl holicha tarjima qilindi, [Tarjimon izohi] qo'shildi.

#### IChO2020_preparatory_masalalar, 61-bet: bosmaxato
**Muammo:** 13.4-savolda "ffc units" deb yozilgan (fcc o'rniga).
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2020_preparatory_masalalar, 65-bet: manbada bosmaxato
**Muammo:** 14.9-savolda "Oxaplatin" deb yozilgan, matnda esa "oxoplatin" kompleksi keltirilgan.
**Yechim:** "Oksaplatin" deb asl holicha qoldirildi va `[Tarjimon izohi: …]` qo'shildi.

#### IChO2020_preparatory_masalalar, 68-bet: holat belgisi xatosi
**Muammo:** 15.2-savolda H~2~O ning suyuq holati "(I)" (katta i harfi) bilan yozilgan.
**Yechim:** Asl holicha qoldirildi, tarjimon izohi qo'shildi.

#### IChO2020_preparatory_masalalar, 75–77-betlar: birlik belgisi matnda yo'qolgan
**Muammo:** pdftotext matnida tok birligi "A" bo'lib chiqqan, PDF tasvirida esa µA.
**Yechim:** Tasvir bo'yicha µA yozildi.

#### IChO2020_preparatory_masalalar, 78-bet: qisqartma bosmaxatosi
**Muammo:** "assuming FME" — yuqorida kiritilgan FEM (free electron model) o'rniga.
**Yechim:** Asl holicha qoldirildi, tarjimon izohi qo'shildi.

#### IChO2020_preparatory_masalalar, 92-bet: Δφ ta'rifida ishora tushib qolgan
**Muammo:** Manbada "φ~AO−DNA~ φ~AO~ = Δφ" deb yozilgan; mazmunan φ~AO−DNA~ − φ~AO~ = Δφ.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2020_preparatory_masalalar, 96-bet: grafikdagi tenglama va ΔG‡ nomi
**Muammo:** Benesi–Hildebrand grafigidagi tenglama "y = 6.20E-11 x 2.23E-7" (ishora yo'q); 25.5 da ΔG^‡^ "free activation enthalpy" deb atalgan.
**Yechim:** Ikkala holda ham asl matn saqlandi, [Tarjimon izohi] qo'shildi.

#### IChO2020_preparatory_masalalar, 104-bet: B qism bandlar raqamlanishi
**Muammo:** Ish tartibida bandlar 1, 2, 2, 4, 5, 6 tartibida raqamlangan (manbadagi xato). Shuningdek, asbob ro'yxatida 100 mL li stakan, ish tartibida esa 250 mL li stakan ko'rsatilgan.
**Yechim:** Raqamlash asl holicha qoldirildi va [Tarjimon izohi] qo'shildi; hajmlar o'zgartirilmadi.

#### IChO2020_preparatory_masalalar, 131-bet: ln A − ln k = K
**Muammo:** Keltirib chiqarishda "Consider, ln A − ln k = K" deb yozilgan, ammo oldingi qatordagi (ln A − ln p) ga ko'ra K = ln A − ln p bo'lishi kerak (manbadagi bosmaxato).
**Yechim:** Asl holicha qoldirildi va [Tarjimon izohi] qo'shildi.

#### IChO2020_preparatory_yechimlar, 1–20-bet: masalalar nashri bilan bir xil betlar
**Muammo:** 1–20-betlar "IChO2020_preparatory_masalalar" (143-qism) bilan deyarli bir xil; farqi faqat sarlavha ("& Solutions"), nashr sanasi (10.02.2020), so'zboshidagi sanalar va mundarijadagi bet raqamlarida. Yechimlar 20-betdan keyin boshlanadi.
**Yechim:** 143-qism tarjimasi har bir bet PDF tasviri bilan solishtirilib qayta ishlatildi; farqlar (sarlavha, nashr, sanalar, mundarija raqamlari) yangilandi, 10-betdagi sis/trans ^3^J qiymatlari rasm izohiga qo'shildi. Bir xil matn ikki hujjatda izchil bo'lishi uchun shunday qilindi.

#### IChO2020_preparatory_yechimlar, 31-bet: "pinnae monoterpenes"
**Muammo:** Manbada "analogues of pinnae monoterpenes" deb yozilgan; ehtimol "pinane" (pinan qatori) nazarda tutilgan bosmaxato.
**Yechim:** Asl so'z qoldirildi va [Tarjimon izohi] qo'shildi.

#### IChO2020_preparatory_yechimlar, 34-bet: Wagner ismi
**Muammo:** Rasm ostida "Igor Igorevich Wagner" deb yozilgan; tarixiy shaxs Yegor Yegorovich Vagner (Georg Wagner).
**Yechim:** Rasm izohida ikkala shakl ko'rsatildi; matnda "Wagner" asl holicha qoldirildi.

#### IChO2020_preparatory_yechimlar, 43–64-bet: masala matnlari takrorlanadi
**Muammo:** Yechimlar hujjatida masala shartlari (43, 46–49, 52–55, 59-betlar) "IChO2020_preparatory_masalalar" ning 33–42-betlari bilan bir xil; 53-betda esa (±)-trikentrin A uchun faqat ^13^C YaMR ma'lumotlari qoldirilgan (^1^H YaMR ma'lumotlari olib tashlangan).
**Yechim:** 144-qismdagi tarjima PDF tasvirlari bilan solishtirilib qayta ishlatildi; 53-betdagi farq hisobga olindi. Yechim betlarida (44–45, 50–51, 56–58, 60–61) tuzilishlar faqat rasmda berilgani uchun rasm izohlarida birikmalar nomi/tavsifi keltirildi.

#### IChO2020_preparatory_yechimlar, 52 va 54-bet: savol raqamlari mos emas
**Muammo:** "first step for problems 8.1 and 8.2" (aslida 7-masala) va 7.4 da "Ligand 3/4" (K3/K4) — manbadagi noaniqlik yechimlar nashrida ham saqlangan.
**Yechim:** Asl raqamlar saqlandi, [Tarjimon izohi] berildi.

#### IChO2020_preparatory_yechimlar, 63-bet: "χ-tropolone"
**Muammo:** Rasmda "χ-tropolone" deb yozilgan; γ-tropolon (4-gidroksitropon) nazarda tutilgan.
**Yechim:** Rasm izohida γ-tropolon deb berildi va [Tarjimon izohi] qo'shildi.

#### IChO2020_preparatory_yechimlar, 69-bet: manbada nomuvofiqlik
**Muammo:** 10.4-savolda "succinimide" deyilgan, sxema va yechimda (73-bet) dienofil — maleimid.
**Yechim:** Asl holicha tarjima qilindi, [Tarjimon izohi] qo'shildi.

#### IChO2020_preparatory_yechimlar, 79-bet: yechimda bosmaxato
**Muammo:** 11.2-savolda ruxning oksidlanish darajasi H birikmada so'ralgan, yechimda esa "Oxidation state of Zinc in G = 2+" deb yozilgan (G — metallsiz porfirin).
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2020_preparatory_yechimlar, 80-bet: noto'g'ri raqamlash
**Muammo:** 11.5-savol yechimi "12.5" deb raqamlangan.
**Yechim:** Asl raqam saqlandi, [Tarjimon izohi] qo'shildi.

#### IChO2020_preparatory_yechimlar, 65–86-betlar: yechimlar asosan rasm ko'rinishida
**Muammo:** 9- va 10-masala yechimlarining aksariyati faqat tuzilish formulalari/sxemalardan iborat, matn qatlamida yo'q.
**Yechim:** [[RASM]] belgilari qo'yildi va har biri uchun rasmdagi yozuvlar hamda tuzilish nomlari izohda berildi. 68–71, 75–78 va 81–86-betlar masalalar matnining takrori bo'lib, ular 145-qismdagi tarjima bilan bir xil tarzda berildi.

#### IChO2020_preparatory_yechimlar, 95-96-bet: 13.8 hisobida manbadagi nomuvofiqliklar
**Muammo:** Asl matnda "25.471 − 24.754" (24.724 bo'lishi kerak) va Mn^2+^ uchun χ~m~ formulasida 2.828 yozilgan, lekin 0.159 qiymati 0.7977 bilan hisoblangan.
**Yechim:** Asl holicha qoldirildi va [Tarjimon izohi] qo'shildi.

#### IChO2020_preparatory_yechimlar, 101-102-bet: 14.7, 14.8 javoblari
**Muammo:** Asl yechimda "oksidlanish darajasi 4+, oktaedrik" va "satraplatin, chunki oktaedrik" deb qisqa yozilgan (14.8 uchun asoslash qisqa); Pt^2+^ konfiguratsiyasi [Xe]4f^14^5d^8^ shaklida berilgan.
**Yechim:** Asl holicha tarjima qilindi, o'zgartirilmadi.

#### IChO2020_preparatory_yechimlar, 124-bet: 17.7 yechimida ichki ziddiyat
**Muammo:** Asl matnda "Cl^–^ kamayganda potensial ortadi" deyilib, so'ng "potensial pastroq qiymatlarga siljiydi (kamayadi)" deb xulosa qilingan.
**Yechim:** Asl holicha tarjima qilindi, `[Tarjimon izohi]` qo'shildi.

#### IChO2020_preparatory_yechimlar, 119-bet: jadvalda birlik μ yo'qolgan
**Muammo:** Matn qatlamida I~pa~/A deb chiqqan (μ belgisi tushib qolgan).
**Yechim:** Yechimdagi μA ga asoslanib μA deb yozildi, izoh qo'shildi.

#### IChO2020_preparatory_yechimlar, 144-bet: 21.5 yechimida formula xatosi
**Muammo:** Manbada $\Delta H^\ddagger = E_\mathrm{a} + RT\ln T$ deb berilgan (aslida $E_\mathrm{a} = \Delta H^\ddagger + RT$ bo'lishi kerak).
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2020_preparatory_yechimlar, 154-bet: t~1/2~ birligi xato
**Muammo:** 23.8 da t~1/2~ birligi "h^−1^" yozilgan (aslida h).
**Yechim:** Asl holicha saqlandi, izoh qo'shildi.

#### IChO2020_preparatory_yechimlar, 155-bet: ε birligi xato
**Muammo:** DNK uchun ε birligi "mol dm^−3^ cm^−1^" deb yozilgan (aslida dm^3^ mol^−1^ cm^−1^).
**Yechim:** Asl holicha saqlandi, izoh qo'shildi.

#### IChO2020_preparatory_yechimlar, 190-bet: Scatchard grafigidagi og'ish koeffitsienti nomuvofiqligi
**Muammo:** Grafikdagi chiziq tenglamasi y = −116.81x + 62.274, matnda esa K = 166.81 deb berilgan (bosmaxato bo'lishi mumkin).
**Yechim:** Asl holicha saqlandi, [Tarjimon izohi] qo'shildi.

#### IChO2020_preparatory_yechimlar, 195-bet: "singlet triplet peak" bosmaxatosi
**Muammo:** Manbada "the singlet triplet peak" yozilgan.
**Yechim:** Tarjimada "singlet (triplet)" deb berildi va [Tarjimon izohi] qo'shildi.

#### IChO2020_preparatory_yechimlar, 213-bet: jadvalda qatorlar tartibi/qiymatlari mos emas
**Muammo:** P7.1 jadvalida 15 va 20 min qatorlari almashgan va qiymatlari V~HCl~ jadvaliga mos kelmaydi.
**Yechim:** Asl holicha qoldirildi, izoh qo'shildi.

#### IChO2020_preparatory_yechimlar, 218-bet: [KBr] hisobi
**Muammo:** 50/119/12.5 = 0.034 M, manbada 0.0033 M deb yozilgan.
**Yechim:** Asl holicha qoldirildi, izoh qo'shildi.

#### IChO2020_preparatory_yechimlar, 200-bet: eluent nisbati nomuvofiq
**Muammo:** 12-bandda CH2Cl2/MeOH 9/1, keyingi ro'yxatda 4/1.
**Yechim:** Asl holicha qoldirildi, izoh qo'shildi.

#### IChO2020_preparatory_yechimlar, 202/204-bet: P5.4, P5.6 javoblari tuzilish rasmlarida
**Muammo:** Belgilangan katakchalar tuzilish rasmlariga bog'langan; matnda faqat ☒/☐ belgilari bor.
**Yechim:** Rasm sifatida berildi; P5.6 uchun matndagi belgilar (chap/o'ng) izohda ko'rsatildi. Kerak bo'lsa rasm bilan tekshirilsin.


### IChO 2019

#### IChO2019_preparatory_masalalar, 8-bet: H–H bog'lanish jadvali tuzilma tasvirlari bilan
**Muammo:** Jadvaldagi vodorod turlari tuzilma tasvirlari bilan berilgan, matn qatlamida to'liq chiqmagan.
**Yechim:** Jadval rasm sifatida berildi, qiymatlar matn izohida takrorlandi.

#### IChO2019_preparatory_yechimlar, 8-bet: 4.5-savolda -286 va -287 nomuvofiqligi
**Muammo:** Δ_combH° avval −286 kJ/mol deb topilgan, samaradorlik formulasida esa −287 yozilgan.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2019_preparatory_yechimlar, 10-bet: 5.4-savolda ρ_H ko'rsatkichi
**Muammo:** Manbadagi ρ_H = 6.6·10^−6 kg m^−3 berilgan formula bo'yicha ≈6.6 kg m^−3 ga to'g'ri keladi (ehtimol bosmaxato).
**Yechim:** Asl holicha qoldirildi, izoh qo'shildi.

#### IChO2019_preparatory_yechimlar, 16-bet: 9.3-javobda "ikkita singlet"
**Muammo:** Javobda A uchun "ikkita singlet" deyilgan, lekin masalada A spektri d va dd signallardan iborat.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2019_preparatory_yechimlar, 4–18-betlar: rasm joylari taxminiy
**Muammo:** Bu betlardagi sxemalar vektor grafika bo'lib, matn bilan aralash; [[RASM]] oraliqlari betning past o'lchamli ko'rinishidan taxminiy aniqlandi.
**Yechim:** Yig'ishda chegaralarni tekshirish tavsiya etiladi.


### IChO 2018

#### IChO2018_preparatory_nazariy_yechimlar, 20-bet: manbada hisob-kitob nomuvofiqligi
**Muammo:** 9.3-yechimda $\Delta_\mathrm{r}H = 36.88$ kJ mol^−1^ hisoblangan, keyingi formulada esa 36 520 J mol^−1^ ishlatilgan.
**Yechim:** asl holicha qoldirildi, `[Tarjimon izohi: …]` qo'shildi.

#### IChO2018_preparatory_nazariy_yechimlar, 23-bet: manbada bosmaxato
**Muammo:** $[\mathrm{OH^-}] = 10^{14}/(2\times10^{-2})$ yozilgan, to'g'risi $10^{-14}$.
**Yechim:** asl holicha qoldirildi, tarjimon izohi qo'shildi (formula PDF tasviridan tekshirildi).


### IChO 2017

#### IChO2017_preparatory_masalalar, 44-bet: manbada bosmaxato
**Muammo:** 33.2(ii) savolda "trans-cyclononone" deb yozilgan, boshqa joylarda "trans-cyclononene".
**Yechim:** asl holicha qoldirildi (trans-siklononon), `[Tarjimon izohi: …]` qo'shildi.

#### IChO2017_preparatory_yechimlar, 6-bet: manbada xato
**Muammo:** 4.1 yechimda ΔE = E~1~ − E~2~ yozilgan (to'g'risi E~1~ − E~0~).
**Yechim:** asl holicha qoldirildi, `[Tarjimon izohi: …]` qo'shildi.

#### IChO2017_preparatory_yechimlar, 14-bet: manbada tenglama koeffitsienti tushib qolgan
**Muammo:** 13.2 da "2Cu2+ + 4I- → CuI(s) + I2" (CuI oldida 2 yo'q).
**Yechim:** 2 CuI(s) deb yozildi va tarjimon izohi qo'shildi.

#### IChO2017_preparatory_yechimlar, 15-bet: bosmaxato
**Muammo:** 14.2 da "180/2" yozilgan (180/90 bo'lishi kerak).
**Yechim:** asl holicha qoldirib, tarjimon izohi berildi; 15.3 da [.001]^8 uchun ham izoh qo'shildi.


### IChO 2016

#### IChO2016_preparatory_masalalar, 6-bet: formulalar matnda buzilgan
**Muammo:** "Doimiylar va formulalar" jadvalidagi $\Delta_rG^\circ$, Nernst, Arrhenius va Lambert–Ber formulalarining belgilari matn qatlamida yo'qolgan.
**Yechim:** Formulalar standart ko'rinishda tiklandi (tasvir ochilmadi); tekshirish uchun asl betga qarash tavsiya etiladi.

#### IChO2016_preparatory_yechimlar, 1-bet: fayl nomi va mazmuni mos emas
**Muammo:** Fayl nomi "IChO2016 tayyorlov yechimlari", lekin 1–16-betlar aslida 40-IChO (Budapesht, 2008) tayyorlov masalalarining shartlari (yechimlar emas; yechimlar 50-betdan boshlanadi).
**Yechim:** Manbadagi haqiqiy mazmun bo'yicha tarjima qilindi (hujjat nomi 2008-yil tayyorlov masalalari sifatida berildi).

#### IChO2016_preparatory_yechimlar, 6-bet: davriy jadval
**Muammo:** Davriy jadval matnda buzilgan.
**Yechim:** Doimiylar va formulalar jadvali tarjima qilindi, davriy jadval [[RASM]] sifatida berildi.

#### IChO2016_preparatory_yechimlar, 48-bet: jumla betlar chegarasida uzilgan
**Muammo:** 37-masalaning "Ammoniy rodanilat" bo'limi 48-betning oxirida jumla o'rtasida tugaydi ("Under the").
**Yechim:** Jumla asl holicha uzilgan; keyingi bet keyingi qismda tarjima qilinadi, bu yerda "[jumla keyingi betda davom etadi]" izohi qo'yildi.

#### IChO2016_preparatory_yechimlar, 60-bet: manbada ehtimoliy xato (8b)
**Muammo:** SiO~2~ + 6 HF reaksiyasi manbada SiF~6~^–^ bilan yozilgan (zaryad/balans noto'g'ri).
**Yechim:** Asl holicha qoldirildi va [Tarjimon izohi] qo'shildi.

#### IChO2016_preparatory_yechimlar, 61-bet: masala sharti bilan yechim raqami mos emas (10b)
**Muammo:** Shartda KIO~3~ massasi 0.08590 g, yechimda 0.0895 g.
**Yechim:** Asl holicha qoldirildi va izoh qo'shildi.

#### IChO2016_preparatory_yechimlar, 67-bet: manbada nomuvofiqlik (13e)
**Muammo:** Cr^3+^/Cr^2+^ potensiali avval –0.42 V deb hisoblangan, keyin E°~element~ hisobida –0.40 V ishlatilgan.
**Yechim:** Asl holicha qoldirildi va [Tarjimon izohi] qo'shildi.

#### IChO2016_preparatory_yechimlar, 69–80-betlar: struktura formulalari ko'p
**Muammo:** 14–21-masalalar yechimlari asosan struktura chizmalaridan iborat.
**Yechim:** Barchasi [[RASM]] bilan berildi; ba'zi chizmalar uchun qisqa izoh (taxminiy nomlar) tasvirdan olindi, shuning uchun tekshirish tavsiya etiladi.

#### IChO2016_preparatory_yechimlar, 83-bet: anionlar qatori buzilgan
**Muammo:** 23e) da "O2– → O22– → O2–" qatori ekstraksiyada buzilgan (oxirgi O^2−^ bo'lishi kerak).
**Yechim:** Mantiqan superoksid → peroksid → oksid qatori qo'yildi va [Tarjimon izohi] qo'shildi.

#### IChO2016_preparatory_yechimlar, 85-bet: K qiymatida manba xatosi
**Muammo:** 24d) da uchinchi element uchun K = 952 "second cell" deb yozilgan.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2016_preparatory_yechimlar, 96-bet: V~1~ ikki marta
**Muammo:** 33b) da ikkala hajm ham V1 deb yozilgan.
**Yechim:** Asl holicha qoldirildi, izoh qo'shildi.


### IChO 2015

#### IChO2015_preparatory_masalalar, 25-35-betlar: sxemalar rasm sifatida
**Muammo:** Ko'plab sxema va tuzilish formulalari (adamantan oksidlanishi, ozonoliz, nigrikanin, noskapin, turneforsidin, makrosfelid, AZT, fermentlar) bet matnida yo'q.
**Yechim:** Joylari matn bo'shliqlari (bbox) bo'yicha aniqlanib, `[[RASM:N:y0-y1]]` qo'yildi; tasvir ochilmadi, shuning uchun foizlar taxminiy (33-bet nukleoasoslar rasmi tasvirdan tekshirildi).

#### IChO2015_preparatory_masalalar, 36-37-betlar: harorat belgisi buzilgan
**Muammo:** "(250С, 1 atm)" ekstraksiyada buzilgan (25 °C bo'lishi aniq, avvalgi paragrafdagi qiymatga ko'ra).
**Yechim:** 25 °C deb berildi.

#### IChO2015_preparatory_masalalar, 45-bet: magniy sulfat gidrati nomuvofiq
**Muammo:** Jadvalda "Magnesium sulfate heptahydrate" nomi MgSO4*6H2O formulasi bilan berilgan.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2015_preparatory_masalalar, 55-bet: NaSO4 formulasi
**Muammo:** Natriy sulfat formulasi "NaSO4" deb yozilgan (Na2SO4 bo'lishi kerak).
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2015_preparatory_masalalar, 54, 56, 58-betlar: rasm o'rni taxminiy
**Muammo:** Reaksiya sxemalari va asbob chizmasi matnda yo'q.
**Yechim:** `[[RASM]]` foizlari matn bo'shliqlaridan (bbox) taxmin qilindi, tasvir ochilmadi.

#### IChO2015_preparatory_tuzatishlar, 2-bet: 17-masala F moddasi formulalari ko'rinmaydi
**Muammo:** "substance F: ___ was replaced by ___" qatorida almashtirilgan tuzilishlar PDF tasvirida ham bo'sh (ko'rinmaydigan) ob'ekt sifatida chiqadi.
**Yechim:** O'sha joyga `[[RASM:2:40-48]]` qo'yildi va tarjimon izohi qoldirildi; tekshirish kerak.

#### IChO2015_preparatory_yechimlar, 3-bet: matndagi formulalar buzilgan
**Muammo:** Bet matnida (pdftotext) yunon harflari va kasr/daraja ifodalari buzilgan (3, 4, 7, 8, 9, 11–14-betlar).
**Yechim:** Formulalar PDF tasvirlaridan (3–5, 7–14, 16-betlar) qayta tiklandi.

#### IChO2015_preparatory_yechimlar, 15-bet: struktura chizmasi ochilmadi
**Muammo:** 9-masala 2-bandidagi mis xlorid komplekslari tuzilishi bet tasvirida ko'rilmadi (faqat matn bo'yicha tavsiflandi).
**Yechim:** `[[RASM:15:22-52]]` qo'yildi; rasm tavsifini tekshirish tavsiya etiladi. 16-betda 10-masala 3-banddagi anion chizmasi keyingi betda (qism chegarasidan tashqari) bo'lishi mumkin.

#### IChO2015_preparatory_yechimlar, 22-bet: 16-masala 3.2a da massada 10 baravar xato
**Muammo:** Manbada 18·375.3/(2·96500) ≈ 0.035 g bo'lishi kerak, lekin "0.0035 g" yozilgan (keyingi qatorda 0.035 g va 0.35 % to'g'ri).
**Yechim:** Asl holicha qoldirildi va tarjimon izohi qo'shildi (25-bet).

#### IChO2015_preparatory_yechimlar, 17–37-betlar: struktura/sxema rasmlarining o'rni va tavsifi
**Muammo:** 17–20 va 26–37-betlarda ko'p struktura chizmalari bor; 26–37-betlar tasviri ochilmadi (tejamkor rejim), rasm o'rinlari matndagi bo'sh joylardan taxminan belgilandi, rasm tavsiflari umumiy.
**Yechim:** `[[RASM:N:y0-y1]]` belgilari qo'yildi; yig'uvchi skript kesishda y0-y1 oraliqlarini tekshirish tavsiya etiladi (ayniqsa 26–37-betlar).

#### IChO2015_preparatory_yechimlar, 18-bet: 12-masala 1-band izomerlar chizmasi
**Muammo:** Beshta geometrik izomer faqat rasm sifatida berilgan (bet 30–85 % oralig'i bo'sh matnli).
**Yechim:** `[[RASM:18:22-80]]` qo'yildi.

#### IChO2015_preparatory_yechimlar, 39–47-betlar: struktura/sxema rasmlari
**Muammo:** 23–26-masalalar yechimlarida ko'plab struktura va sxemalar rasm sifatida berilgan; ularning aniq o'rni va mazmuni matnda yo'q (39, 40, 45–47-betlar tasviri ochilmadi).
**Yechim:** `[[RASM:N:y0-y1]]` belgilari matn oralig'idagi bo'sh joylardan taxminan qo'yildi; rasm tavsiflari umumiy. Kesilgan rasmlarni tekshirish tavsiya etiladi.

#### IChO2015_preparatory_yechimlar, 55-bet: 31-masala YaMR ma'lumotida CHOH signali
**Muammo:** Manbada "4.75 (t, 2H, J=7.3 Hz, CHOH)" — CHOH uchun 1H bo'lishi kerak.
**Yechim:** Asl holicha qoldirildi, tarjimon izohi qo'shildi.

#### IChO2015_preparatory_yechimlar, 41–44, 48–51-betlar: matnda formulalar buzilgan
**Muammo:** Inline-tasvirdagi formulalar bet matnida yo'q.
**Yechim:** Formulalar PDF tasvirlaridan tiklandi.


### IChO 2014

#### IChO2014_preparatory_masalalar, 83-bet: manbada ifoda tushib qolgan
**Muammo:** 5.4-savolda uchinchi grafik ifodasi matnda yo'q ("and vs. t").
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2014_preparatory_masalalar, 80-bet: manbada formula xatosi
**Muammo:** "Pure salicylic acid CH3CO2C6H4CO2H" — bu atsetilsalitsil kislota formulasi.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2014_preparatory_yechimlar, 24-bet: tuzilish formulalari (I)-(IV) chizilmagan
**Muammo:** 9-masalada 1- va 2-bandlarda faqat belgilangan katakchalar bor, tuzilishlar yo'q.
**Yechim:** Javoblar tasvirdan olindi: 1 — (IV), 2 — (I).

#### IChO2014_preparatory_yechimlar, 28/32/33/35-betlar: manbadagi bosmaxatolar
**Muammo:** 10-masala 1.1 koeffitsiyentlari, 11-masala (2.06e-8 va 2.06e-6, K_sp 2.22 va 2.25, "2S? S" buzilgan ifoda), 12-masala (336.6 K / 336.3 K) nomuvofiqliklari.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2014_preparatory_yechimlar, 41-60-betlar: tuzilish va sxemalar
**Muammo:** Bu betlarda deyarli barcha javoblar struktura formulalari va reaksiya sxemalari ko'rinishida; matnda faqat tushuntirishlar bor. Rasm o'rni taxminiy belgilandi (betlar tasviri ochilmadi).
**Yechim:** Barcha chizmalar [[RASM]] bilan berildi; yig'ishda o'rinlarni tekshirish tavsiya etiladi (ayniqsa 43, 45, 46, 47, 49-53, 55-59-betlar).

#### IChO2014_preparatory_yechimlar, 39-bet: manbadagi hisob xatosi
**Muammo:** Al-Al masofasi hisobida "×772" (0.772 emas) va 5.32/5.23 ×10^-4 nomuvofiqligi.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2014_preparatory_yechimlar, 61-73-betlar: tuzilish va sxemalar
**Muammo:** Sintez sxemalari, mexanizmlar va tuzilish formulalari matnda to'liq ifodalanmaydi (bet tasvirlari ochilmadi).
**Yechim:** [[RASM]] bilan berildi; o'rinlar taxminiy, yig'ishda tekshirish tavsiya etiladi.

#### IChO2014_preparatory_yechimlar, 78-79-betlar: manbadagi hisob nomuvofiqliklari
**Muammo:** NaOH konsentratsiyasi hisobida 5.0e-3 (5e-4 bo'lishi kerak) va k=0.056 min^-1 uchun t1/2=17.85 min (ln2/k=12.4 min).
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi. 80-bet oxiridagi jumla 81-betga davom etadi (bu qismdan tashqarida).


### IChO 2013

#### IChO2013_preparatory_masalalar, 56-bet: S 45 ifodasi manbada kesilgan
**Muammo:** S 45 ifodasi oxirida "(show the label a" deb tugamagan holda kesilgan.
**Yechim:** S 44 dagi standart ifoda bo'yicha to'ldirildi va [Tarjimon izohi] qo'shildi.

#### IChO2013_preparatory_masalalar, 72-bet: ko'rsatma raqamlarida xato havolalar
**Muammo:** Manbada "ii. b) – d)", "i. 2" kabi noaniq/ortiqcha havolalar (74–77-betlar), PMAA o'rniga "PMMA" bosmaxatosi (76-bet).
**Yechim:** Asl holicha qoldirilib, [Tarjimon izohi] qo'shildi.

#### IChO2013_preparatory_yechimlar, 10-bet: formuladagi belgi xatosi
**Muammo:** 8-masala 2-bandida oxirgi formulada topilgan harorat *T*~0~ deb yozilgan (T bo'lishi kerak); 6-masalada ehtimoliy sxema nomuvofiqligi yo'q.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2013_preparatory_yechimlar, 5-bet: 5-masala rasmlari (6-band va 4-5-bandlar) joylashuvi taxminiy
**Muammo:** Strukturalar matn bilan chalkash joylashgan, rasmlar va ularning band raqamlariga mosligi aniq emas.
**Yechim:** [[RASM]] bloklari taxminiy y-oraliqlarda berildi; yig'uvchi tekshirsin.

#### IChO2013_preparatory_yechimlar, 21-bet: ishora bosmaxatosi
**Muammo:** 13-masala 3-bandda "T = 273 + ΔT = … = –257.5 K = –15.5 °C" — manbada ishora xatosi (257.5 K bo'lishi kerak).
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2013_preparatory_yechimlar, 24-bet: ΔG°' ishorasi
**Muammo:** ΔG°' = –nFE°' formulasi bo'yicha qiymat manfiy chiqishi kerak, manbada +220 kJ/mol berilgan.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2013_preparatory_yechimlar, 19-35-betlar: ko'p rasmli sxemalar
**Muammo:** Ko'p strukturalar (12, 16, 18, 19-masalalar) matnda yo'q.
**Yechim:** [[RASM]] bloklari taxminiy y-oraliqlar bilan berildi; yig'uvchi tekshirsin.

#### IChO2013_preparatory_yechimlar, 44-bet: jadvaldagi tuzilish formulalari
**Muammo:** 23-masala 2-bandidagi jadvalning katakchalarida aminokislota struktura formulalari bor; pipe-jadvalga rasmni joylashtirish qiyin.
**Yechim:** Katakchalarda "(tuzilishi quyidagi rasmda)" deb yozildi, butun jadval alohida [[RASM:44:9-49]] sifatida berildi.

#### IChO2013_preparatory_yechimlar, 46-bet: rangli ketma-ketlik
**Muammo:** RNK ketma-ketligida qizil/sariq rang bilan ajratilgan joylar bor, matnda rang saqlanmaydi.
**Yechim:** Ketma-ketlik oddiy matn sifatida berildi, [Tarjimon izohi] bilan ranglar tavsiflandi.

#### IChO2013_preparatory_yechimlar, 36-48-betlar: ko'p strukturali sxemalar
**Muammo:** 20-24-masalalarda ko'plab sxemalar matn bilan ifodalanmaydi.
**Yechim:** [[RASM]] bloklari taxminiy y-oraliqlarda va qisqa izoh bilan berildi.

#### IChO2013_preparatory_yechimlar, 52-bet: manbadagi izoh xatosi
**Muammo:** 25-masala 2-bandida x va y "C va D dagi atomlar soni" deb yozilgan (aslida A va B kislotalaridagi).
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2013_preparatory_yechimlar, 50-bet: "metilselenid" atamasi
**Muammo:** Manbada CH3SeH "methylselenide" deb nomlangan (to'g'risi metilselenol).
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2013_preparatory_yechimlar, 59-bet: A2 tuzilishi va nomi
**Muammo:** Matnda "poly(chlorodimethylsiloxane)" deyilgan, rasmdagi A2 esa ClCH2-Si(CH3)Cl2.
**Yechim:** Tarjimada asl nom saqlandi; rasm tavsifi tekshirilsin.

#### IChO2013_preparatory_yechimlar, 49-65-betlar: ko'p sxema va grafiklar
**Muammo:** Ko'plab struktura va grafiklar matn bilan ifodalanmaydi.
**Yechim:** [[RASM]] bloklari taxminiy y-oraliqlarda berildi.

#### IChO2013_preparatory_yechimlar, 74-bet: PMMA/PMAA nomuvofiqligi
**Muammo:** manbada izohlarda "PMMA", jadval va matnda "PMAA" yozilgan; 32-masalada "PhNhNH2" bosmaxatosi.
**Yechim:** asl holicha qoldirildi, tarjimon izohi qo'shildi.


### IChO 2012

#### IChO2012_preparatory_masalalar, 24-bet: diazoniy ionlari jadvali
**Muammo:** jadvaldagi diazoniy ionlari faqat rasm sifatida berilgan, o'rinbosar o'rinlari matn qatlamida yo'q.
**Yechim:** tasvirsiz taxminiy sarlavhalar berildi va tarjimon izohi bilan tekshirish talab qilindi.

#### IChO2012_preparatory_masalalar, 27-bet: to'lqin uzunligi formulasi
**Muammo:** matn qatlamida "λ = nL/2" ko'rinishida chiqqan (to'g'risi odatda λ = 2L/n); tasvir ochilmadi.
**Yechim:** tarjimada $\lambda = 2L/n$ yozildi va tarjimon izohi qo'shildi; PDF dan tekshirish tavsiya etiladi.

#### IChO2012_preparatory_masalalar, 25-bet va 27-bet: manbadagi nomuvofiqliklar
**Muammo:** naycha diametri 3.6 cm, radiusi ham 3.6 cm deb berilgan; 18-ii bandda "1,3,5-hexadiene" (to'g'risi hexatriene).
**Yechim:** asl holicha qoldirildi, tarjimon izohi qo'shildi.

#### IChO2012_preparatory_masalalar, 54-bet: tiosulfat formulasidagi bosmaxato
**Muammo:** manbada "Na2S2O5·5H2O" yozilgan (to'g'risi Na2S2O3·5H2O).
**Yechim:** asl holicha qoldirildi, tarjimon izohi qo'shildi.

#### IChO2012_preparatory_masalalar, 39-bet: karben tuzilishlari I–IV
**Muammo:** I–IV tuzilishlar faqat rasmda; matnda raqamlari ko'rinmaydi, tarjimada rasm izohi qo'shildi.
**Yechim:** [[RASM]] bilan berildi; tasvir ochilmadi.

#### IChO2012_preparatory_masalalar, 63-bet: 0.010 mmol / 0.010 mol nomuvofiqligi
**Muammo:** "bittasi qattiq, bittasi suyuq" bandida manbada 0.010 mmol yozilgan, boshqa joylarda 0.010 mol.
**Yechim:** asl holicha qoldirildi, tarjimon izohi qo'shildi.

#### IChO2012_preparatory_masalalar, 60-bet: S/R-iboralar jadvali
**Muammo:** jadval katakchalari matn qatlamida ikki qatorga bo'lingan, ba'zi kodlar (metanolning S-iboralari) noaniq.
**Yechim:** kodlar matn bo'yicha birlashtirildi, tarjimon izohi bilan tekshirish talab qilindi; tasvir ochilmadi.


### IChO 2011

#### IChO2011_preparatory_masalalar, 13-bet: 5b va 5f bandlarida manba xatosi
**Muammo:** 5b da "rux va ammiak o'rtasidagi reaksiya" (nitrat bo'lishi kerak), 5f da "(d) bandda tavsiflangan aralashma" ((e) bo'lishi kerak).
**Yechim:** Asl holicha tarjima qilindi, `[Tarjimon izohi]` qo'shildi.

#### IChO2011_preparatory_masalalar, 1-bet: bet matni bo'sh
**Muammo:** Muqova sahifasi skanerlangan/matnsiz.
**Yechim:** `[[RASM:1:0-100]]` bilan berildi, tasvir ochilmadi (tejamkor rejim).

#### IChO2011_preparatory_masalalar, 19-bet: 10b bandida manba xatosi
**Muammo:** 10b da "(b) bandagi qiymatdan boshlab" deyilgan, aslida (a) bo'lishi kerak.
**Yechim:** Asl holicha tarjima qilindi, `[Tarjimon izohi]` qo'shildi.

#### IChO2011_preparatory_masalalar, 32-36-betlar: matnda yo'qolgan formula va tuzilishlar
**Muammo:** 32-bet (E~n~, ΔE formulalari), 34-bet (yadro reaksiyalari) matnda buzilgan.
**Yechim:** PDF tasviridan (32-36-betlar) tiklandi; chizmalar `[[RASM]]` bilan berildi.

#### IChO2011_preparatory_masalalar, 38-40-betlar: YaMR spektrlari (26-masala)
**Muammo:** A-F birikmalarning ^1^H- va ^13^C-YaMR spektrlari rasm shaklida, matnda faqat signal belgilari bor.
**Yechim:** Spektrlar `[[RASM]]` bilan berildi, belgilar (integral, multiplet) izohda sanab o'tildi; tasvir 37-40-betlardan tekshirildi.

#### IChO2011_preparatory_masalalar, 41-50-betlar: ko'p reaksiya sxemalari
**Muammo:** 27-30-masalalardagi reaksiya sxemalari va tuzilishlar matnda buzilgan.
**Yechim:** Tasvirlardan o'qildi, sxemalar `[[RASM]]` bilan berildi, reagent yozuvlari izohda tarjima qilindi.

#### IChO2011_preparatory_masalalar, 59-bet: 33-masala A.1 da gidrat nomi nomuvofiq
**Muammo:** "mis(II) sulfat geksagidrat, CuSO4.5H2O" — nomi va formulasi mos emas (formula pentagidrat).
**Yechim:** Asl holicha tarjima qilindi, `[Tarjimon izohi]` qo'shildi.

#### IChO2011_preparatory_masalalar, 61-bet: 34-masala reaktivlar ro'yxatida formula xatosi
**Muammo:** Salitsil kislota uchun CH3CO2C6H4CO2H (atsetilsalitsil kislota formulasi) berilgan.
**Yechim:** Asl holicha qoldirildi, izoh qo'shildi.

#### IChO2011_preparatory_masalalar, 64-bet: 35-masala Na2S2O3 konsentratsiyasi nomuvofiq
**Muammo:** Reaktivlarda 0.050 M, A qism 4-bosqichda 0.020 M.
**Yechim:** Asl holicha qoldirildi, izoh qo'shildi.

#### IChO2011_preparatory_yechimlar, 12-20-betlar: yechim formulalari matnda buzilgan
**Muammo:** Hisob-kitoblardagi belgilar (Δ, ×, kasrlar, indekslar) pdftotext'da yo'qolgan.
**Yechim:** 9-20-betlar tasvirdan o'qildi va LaTeX/Markdown'da tiklandi.

#### IChO2011_preparatory_yechimlar, 16-bet: 4h yechimida ishora tushib qolgan
**Muammo:** w = −PΔV = 1.54 atm·L = 157 J (kengayish ishi manfiy bo'lishi kerak).
**Yechim:** Asl holicha qoldirildi, `[Tarjimon izohi]` qo'shildi.

#### IChO2011_preparatory_yechimlar, 16-18-betlar: 5b, 5f, 5h manba xatolari
**Muammo:** 5b va 5f shartlaridagi noaniqliklar (masalalar kitobidagidek), 5h da w_max ishorasi.
**Yechim:** Asl holicha qoldirildi, izoh qo'shildi.

#### IChO2011_preparatory_yechimlar, 27-bet: (c) bandining javobi o'rniga (f) javobi
**Muammo:** Manbada 9-masala (c) bandining javob katagiga (f) bandining javobi ko'chirib qo'yilgan.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2011_preparatory_yechimlar, 29-bet: (b) bandida "(b) bandidagi qiymat" havolasi
**Muammo:** Manbada 10-masala (b) bandi o'ziga havola qiladi; mazmuniga ko'ra (a) bo'lishi kerak.
**Yechim:** Tarjimon izohi bilan asl holicha qoldirildi.

#### IChO2011_preparatory_yechimlar, 30-bet: 10(e) yechim katagi kesilgan
**Muammo:** Asl PDFda javob katagining oxirgi qatori ("The range of pH is 7.95-12.00") kesilgan.
**Yechim:** Oxirgi qator matn qatlamidan tiklandi.

#### IChO2011_preparatory_yechimlar, 33-bet: 12(e) reaksiya tenglamasi tenglashtirilmagan
**Muammo:** Cr(OH)~3~ ⇌ Cr^3+^ + OH^−^ da 3 OH^−^ bo'lishi kerak.
**Yechim:** Asl holicha qoldirildi, izoh qo'shildi.

#### IChO2011_preparatory_yechimlar, 37-bet: 14(b) formula va birlik xatolari
**Muammo:** C~6~H~8~O~8~ (to'g'risi C~6~H~8~O~6~), tezlik birligi M^−1^·s^−1^ (to'g'risi M·s^−1^).
**Yechim:** Asl holicha qoldirildi, izoh qo'shildi.

#### IChO2011_preparatory_yechimlar, 40-bet: 15(c) hajm 97.74 L manbasi noma'lum
**Muammo:** V = 97.74 qayerdan olingani ko'rsatilmagan.
**Yechim:** Asl holicha qoldirildi, izoh qo'shildi.

#### IChO2011_preparatory_yechimlar, 41–42-bet: 16-masalada [B] o'rniga [B~2~]
**Muammo:** Tezlik qonunida bosmaxato; 42-betda yechim kesilib, 43-betga davom etadi.
**Yechim:** Asl holicha qoldirildi, izoh qo'shildi.

#### IChO2011_preparatory_yechimlar, 44-bet: 17(a) va (b) da bosmaxatolar
**Muammo:** Formulada "8.314 × 8.314" (to'g'risi 8.314 × 1100); (b) jadvalida 2x o'rniga "4x^2^".
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2011_preparatory_yechimlar, 49-bet: 19(c) "stirol" molyar massasi
**Muammo:** Manbada "stirol" deb yozilgan, lekin 62.5 g/mol vinilxloridga mos.
**Yechim:** Asl holicha qoldirildi, izoh qo'shildi.

#### IChO2011_preparatory_yechimlar, 57-bet: ε~1~ qiymati nomuvofiqligi
**Muammo:** 56-betda 4.3103×10^−20^ J, 57-bet jadvalida 4.3108×10^−20^ J.
**Yechim:** Ikkalasi ham asl holicha qoldirildi, izoh qo'shildi.

#### IChO2011_preparatory_yechimlar, 60-bet: 22(e) 6 × 139 = 840
**Muammo:** Hisobda 139 pm yozilgan, to'g'risi 140 pm.
**Yechim:** Asl holicha qoldirildi, izoh qo'shildi.

#### IChO2011_preparatory_yechimlar, 62-bet: yechim 23(d) da kesilgan
**Muammo:** Bet oxirida 23(d) yechimi tugallanmagan; davomi keyingi betda.
**Yechim:** Bet chegarasida to'xtatildi.

#### IChO2011_preparatory_yechimlar, 63-bet: 23(d) yechimida bosmaxato
**Muammo:** A~umumiy~ ifodasida ikkinchi qo'shiluvchi A~32~ deb yozilgan (to'g'risi A~33~).
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2011_preparatory_yechimlar, 66–81-betlar: struktura formulalar va YaMR spektrlari
**Muammo:** 25–29-masalalar javoblari (struktura formulalar, reaksiya sxemalari, YaMR spektrlari) matn sifatida ifodalab bo'lmaydi.
**Yechim:** [[RASM]] bilan berildi; rasm ostidagi izohlar struktura turini qisqacha tavsiflaydi (aniq stereokimyo rasmdan olinadi). 26-masala (A–F izomerlari) javobi matn jadvali sifatida ham berildi. 27–29-masalalarda tavsif izohlari taxminiy, aniq struktura rasmdan tekshirilsin.

#### IChO2011_preparatory_yechimlar, 82–87-betlar: struktura formulalar va reaksiya sxemalari
**Muammo:** 29–30-masalalar javoblari (β-laktam tuzilishlari, kokcinellin sintezi, mexanizm) matn bilan to'liq ifodalanmaydi.
**Yechim:** [[RASM]] bilan berildi; rasm ostidagi qisqa tavsiflar taxminiy, aniq struktura va stereokimyo rasmdan tekshirilsin.

#### IChO2011_preparatory_yechimlar, 92-bet: o'nli ajratgich va belgilash nomuvofiqligi
**Muammo:** Jadvalda o'nli vergul, ln(A~t~/A~0~) va ln(A~0~/A~i~) belgilari aralash.
**Yechim:** Asl holicha qoldirildi, izoh qo'shildi.

#### IChO2011_preparatory_yechimlar, 95-bet: HCl konsentratsiyasi va CaCO~3~ agregat holati
**Muammo:** Tavsifda 3.00 M HCl, javobda 2.0 M; CaCO~3~(g) deb xato.
**Yechim:** Asl holicha qoldirildi, izoh qo'shildi.

#### IChO2011_preparatory_yechimlar, 98–101-betlar: formula/nom xatolari
**Muammo:** «CuSO~4~·5H~2~O geksagidrat» (98-bet); 34-masalada salitsil kislota formulasi atsetilsalitsil kislotaniki kabi yozilgan (101-bet).
**Yechim:** Asl holicha qoldirildi, izoh qo'shildi.

#### IChO2011_preparatory_yechimlar, 104–109-betlar: reagent konsentratsiyasi va hajmlarda nomuvofiqliklar
**Muammo:** 34-masala yechimida 40 mL NaOH (tavsifda 20 mL); 35-masalada tiosulfat 0.050 M (reagentlar ro'yxati) va 0.020 M (A qismi); javobda ikkala qiymat aralash.
**Yechim:** Asl holicha qoldirildi, [Tarjimon izohi] qo'shildi.

#### IChO2011_preparatory_yechimlar, 112-bet: 36-masala unum hisobi
**Muammo:** 0.081 g/(0.001 mol × 132.6) × 100 = 61.1 %, manbada 61.3 %.
**Yechim:** Asl holicha qoldirildi, izoh qo'shildi.

#### IChO2011_preparatory_yechimlar, 112–113-betlar: rasmlar (YuQX plastinkasi, flesh kolonka)
**Muammo:** Sxemalar matn bilan to'liq ifodalanmaydi.
**Yechim:** [[RASM]] va qisqa tavsif berildi.
