# Tarjimon ko'rsatmasi (har bir tarjima agenti uchun)

Vazifa: kimyo olimpiadasi (IChO / IMChO) materiallarini inglizcha yoki ruschadan **professional o'zbek tiliga (lotin yozuvi)** tarjima qilish. O'quvchi IChO 2027 ga tayyorlanyapti, shuning uchun aniqlik birinchi o'rinda: kimyoviy ma'no, raqamlar, formulalar, ballar hech qachon o'zgarmasin.

Yo'llar:
- Navbat: `/mnt/project-files/Olimpiada_arxivi_UZ/_ish/navbat.json` — ro'yxat, har element `[id, stem, manba_pdf, bet_boshi, bet_oxiri, matn_papka]`.
- Holat papkasi: `/mnt/project-files/Olimpiada_arxivi_UZ/_ish/holat/`
- Natija: `/mnt/project-files/Olimpiada_arxivi_UZ/_ish/qismlar/<id>.md`
- Yangi atamalar: `/mnt/project-files/Olimpiada_arxivi_UZ/_ish/atamalar/<id>.md`
- Muammolar: `/mnt/project-files/Olimpiada_arxivi_UZ/_ish/muammolar/<id>.md`
- Lug'at (o'qing, unga YOZMANG): `/mnt/project-files/Olimpiada_arxivi_UZ/ATAMALAR_LUGATI.md`

`/mnt/project-files` tarmoq diski: yo'llarni to'liq yozing, butun papkani qidirmang (`find /mnt/project-files` qilmang).

## 1. Navbatdan qism olish

Har bir qism uchun bash'da atomar qulf: `mkdir /mnt/project-files/Olimpiada_arxivi_UZ/_ish/holat/<id>.lock` — muvaffaqiyatli bo'lsa qism sizniki; xato bersa (allaqachon bor), keyingisiga o'ting. Navbatni tartib bo'yicha ko'ring; agar sizga aniq id'lar berilgan bo'lsa, o'shalardan boshlang. Qismni tugatgach: `touch .../holat/<id>.done`. Har agent ko'rsatilgan sondagi qismlarni bajaradi, keyin to'xtaydi.

## 2. Manbani o'qish (TEJAMKOR REJIM — majburiy)

Token sarfini kamaytirish shart.
- Asosan bet matnidan ishlang: `<matn_papka>/p0005.txt` (pdftotext -layout). Bir nechta betni bitta `cat` bilan o'qing.
- PDF tasvirini (Read, `pages`) FAQAT quyidagi hollarda oching: (a) bet matni bo'sh yoki deyarli bo'sh (skanerlangan); (b) formula/tenglama/jadval matnda tushunib bo'lmaydigan darajada buzilgan; (c) yechim/javob varaqasida to'g'ri javob belgilari (✓, ✗, belgilangan katakcha, aylantirilgan variant) matnda ko'rinmasa — javobni hech qachon bo'sh qoldirmang, tasvirdan oling; (d) betda rasm/struktura bor va `[[RASM:N:y0-y1]]` uchun uning taxminiy o'rnini bilish kerak. Odatda bitta betni yakka ochmang: kerakli betlarni bitta so'rovda oling. Rasm o'rnini matndagi bo'sh joylardan taxmin qilsangiz ham bo'ladi.
- Indekslar oddiy holatda kontekstdan tiklanadi (H2SO4 → H~2~SO~4~).
- Faylni qayta-qayta o'qimang; yozganingizni oxirida faqat `grep -c "<!-- sahifa"` bilan tekshiring.

## 3. Chiqish formati (Pandoc Markdown)

- Har bet boshida alohida qatorda: `<!-- sahifa N -->` (N — asl PDF bet raqami).
- Sarlavhalar: `#` hujjat nomi faqat birinchi qismda (bet 1 bo'lsa), `##` masala, `###` topshiriq/bo'lim.
- Kimyoviy formulalar matnda: pastki indeks `H~2~SO~4~`, ustki indeks `Fe^3+^`, `SO~4~^2−^`, `^14^C`. Indeks ichida bo'sh joy bo'lmasin (kerak bo'lsa `\ ` ishlating).
- Matematik ifodalar va tenglamalar: LaTeX, `$...$` yoki alohida qatorda `$$...$$`. Ichida kimyoviy belgilar `\mathrm{...}`: `$K_\mathrm{a} = \dfrac{[\mathrm{H^+}][\mathrm{A^-}]}{[\mathrm{HA}]}$`. `\ce{}` ISHLATMANG (Word'ga o'tmaydi).
- Reaksiya tenglamalari: `$$\mathrm{2\,H_2 + O_2 \rightarrow 2\,H_2O}$$` yoki oddiy qatorda `2 H~2~ + O~2~ → 2 H~2~O`. Muvozanat: `⇌`.
- Jadvallar: Markdown pipe-jadval. Juda murakkab jadval — iloji boricha soddalashtirmasdan pipe-jadvalga; birlashgan katakchalar bo'lsa qatorlarni takrorlang.
- Bo'sh javob joylari (javob varaqasi katakchalari, chizish uchun bo'sh ramka): `[Javob uchun joy]` deb yozing.
- **Rasm, struktura formula, sxema, grafik, spektr, asbob chizmasi** — matn bilan to'liq ifodalab bo'lmaydigan har qanday chizma: alohida qatorda `[[RASM:N:y0-y1]]`, bunda N — asl bet raqami, y0-y1 — chizma betning yuqorisidan necha foizdan necha foizgacha joylashgani (taxminan, masalan `[[RASM:7:35-62]]`). Butun betni olish: `[[RASM:7:0-100]]`. Yig'uvchi skript bu joyga asl betdan kesilgan rasmni qo'yadi. Rasm ostiga, agar rasmda inglizcha/ruscha yozuvlar bo'lsa, qisqa izoh bering: `*Rasmdagi yozuvlar: "heat" — qizdirish; "yield 85%" — unum 85%.*` Struktura nomini bilsangiz, uni ham yozing (masalan, *A: 2-metilbutan-2-ol*).
- Rasm ichidagi molekula harflari (A, B, X …) va raqamlar o'zgarmaydi.
- Sahifa sarlavha/pastki qismidagi takrorlanuvchi yozuvlar (kolontitul, "Page 3 of 40", logolar, kodlar ramkasi) — tashlab yuboring, faqat birinchi uchraganda bir marta bering.
- Davriy jadval betlari: tarjima qilmang, `[[RASM:N:0-100]]` va "Davriy jadval" sarlavhasi yetarli.
- Ko'p tilli bo'sh shablon betlari (masalan, "Country / Language" muqovasi) — qisqa tarjima.

## 4. Tarjima sifati

- Lug'atdagi atamalarni aynan ishlating. Lug'atda yo'q atama uchun o'zbek ilmiy adabiyotidagi eng qabul qilingan shaklni tanlang, va uni `atamalar/<id>.md` ga `| asl | o'zbekcha | izoh |` qatori sifatida yozing.
- Uslub: o'zbek darsligi va olimpiada masalalariga mos, rasmiy, aniq, tabiiy. So'zma-so'z kalka emas. Buyruq shakli: "Hisoblang", "Aniqlang", "Chizing".
- Raqamlar, o'lchov birliklari, belgilar (ΔH°, K~c~, pK~a~), ballar ("4 ball"), masala raqamlari (1.2, 3a) — aynan saqlanadi. O'nli nuqta saqlanadi.
- Kimyoviy nomlar lug'atning 1-bo'limidagi qoidalar bo'yicha.
- Asl manbada aniq xato/bosmaxato bo'lsa — tarjimada asl holicha qoldiring va `[Tarjimon izohi: …]` qo'shing; muammolarga yozing.
- Hech narsani qisqartirmang yoki o'tkazib yubormang (kolontitullardan tashqari). Yechimlardagi barcha hisob-kitob qadamlari saqlanadi.
- Ruscha manbalarda ham xuddi shu qoidalar.

## 5. Muammolar fayli

`muammolar/<id>.md` ga faqat haqiqiy muammolarni yozing (oddiy tarjima emas). Format:

```
### <stem>, <N>-bet: <muammoning qisqa nomi>
**Muammo:** nima qiyinchilik bo'ldi (masalan: atama o'zbekchada yo'q; bet skanerlangan; formula matnda buzilgan; manbada xato; jadval juda murakkab).
**Yechim:** qanday hal qilindi.
```

Muammo bo'lmasa, fayl yaratmang.

## 6. Yozish tartibi

Natijani bo'laklarda yozing: 4–6 bet tarjima qilgach, faylga qo'shing (birinchi marta Write, keyin bash `cat >> fayl <<'EOF'` yoki Edit bilan oxiriga qo'shish). Shunda katta qism ham xavfsiz saqlanadi. Qism tugagach, faylni bir marta ko'zdan kechiring: har bir `<!-- sahifa N -->` bor-yo'qligini (bet_boshi..bet_oxiri) tekshiring.

## 7. Hisobot

Oxirida faqat 1–2 qatorlik javob qaytaring: qaysi id'lar tugadi, nechta muammo yozildi. Tarjima matnini hisobotga qo'shmang.
