# Davom ettirish prompti (yangi Claude sessiyasiga bering)

Quyidagi matnni yangi Claude sessiyasiga to'liq nusxalab bering. Barcha fayllar yopiq GitHub repo `sbegimqulov07-dot/olimpiada-arxivi` da turibdi (https://github.com/sbegimqulov07-dot/olimpiada-arxivi).

## Fayllarni yuklab olish (birinchi qadam)

Sessiyaga `sbegimqulov07-dot/olimpiada-arxivi` reposini ulang (repo yopiq, shu GitHub hisobi kerak). Keyin:

```bash
git clone --depth 1 https://github.com/sbegimqulov07-dot/olimpiada-arxivi ~/olimpiada
ROOT=~/olimpiada
```

Repo ichida (~740 MB):
- `Olimpiada_arxivi/`: asl IChO 1968–2026 va IMChO 1997–2019 PDF'lari, README va TOPILMAGANLAR.
- `Olimpiada_arxivi_UZ/`: tarjimalar (docx/md), lug'at, muammolar va `_ish/` ish papkasi.
- `IChO2026_chiroyli/`: IChO 2026 masalalarining chiroyli docx/pdf tarjimasi.
- `DAVOM_ETTIRISH_PROMPTI.md`: shu fayl.

Natijada `$ROOT/Olimpiada_arxivi` va `$ROOT/Olimpiada_arxivi_UZ` yonma-yon turadi; pastdagi "Yo'llarni moslash" qadamini shu `$ROOT` bilan bajaring.

---

Salom. Men IChO 2027 ga tayyorlanyapman. Kimyo olimpiadalari arxivini (IChO 1968–2026 inglizcha, IMChO 1997–2019 ruscha/inglizcha) professional o'zbek tiliga (lotin yozuvi) tarjima qilish loyihasi boshqa sessiyada boshlangan. Uni qolgan joyidan davom ettirishing kerak. Sening vazifang: qolgan qismlarni tarjima qilish, ularni md va docx fayllarga yig'ish, va har bir muammoni yechimi bilan MUAMMOLAR.md ga yozib borish.

## Fayllar

- `Olimpiada_arxivi_UZ.zip` ni oching. Ichida:
  - `IChO/<yil>/<stem>_UZ.docx`, `_UZ.md` va `_UZ_rasmlar/`: tayyor natijalar (IChO 2010–2026 nazariy va amaliy, 76 ta docx).
  - `ATAMALAR_LUGATI.md`: lug'at (2114 atama). `MUAMMOLAR.md`: muammolar va yechimlar (402 yozuv).
  - `_ish/`: ish papkasi.
    - `navbat.json`: 633 qism. Har element `[id, stem, manba_pdf, bet_boshi, bet_oxiri, matn_papka]`. Tartib: avval IChO≥2010, keyin IChO<2010, keyin IMChO.
    - `holat/<id>.lock` va `<id>.done`: 319 qism tayyor (`.done`). Qolgan 314 qismning boshlanishi `320_IChO2010_preparatory_masalalar_p021-038`.
    - `qismlar/<id>.md`: har bir qismning tarjimasi.
    - `matn/<stem>/p0001.txt`: PDF betlarining `pdftotext -layout` bilan olingan matni (hamma 633 qism uchun tayyor).
    - `atamalar/`, `muammolar/`: har qism uchun yangi atamalar va muammolar.
    - `TARJIMON_KORSATMASI.md`: tarjima qoidalari va format. Buni albatta o'qi va unga qat'iy amal qil.
    - `skript/ol.py`: navbatdagi bo'sh qismni atomar `mkdir` qulfi bilan oladi va JSON chiqaradi.
    - `skript/yigish.py`: barcha qismlari `.done` bo'lgan stem'larni bitta `_UZ.md` va `_UZ.docx` ga yig'adi (pandoc, `[[RASM:bet:y0-y1]]` o'rniga asl PDF'dan kesilgan rasm qo'yadi). Bu skript uzoq ishlaydi (10 daqiqadan ko'p), uni fonda ishga tushir.
    - `skript/birlashtir.py`: `muammolar/` va `atamalar/` dan MUAMMOLAR.md va ATAMALAR_LUGATI.md ni qayta yaratadi.
    - `tekshirish.txt`: keyinroq asl PDF tasviri bilan solishtirish kerak bo'lgan joylar.
    - `manba/IChO2005_ilova1..5.pdf`: IChO2005 PDF paketidan ajratilgan ilovalar.

## Yo'llarni moslash (birinchi qadam)

Skriptlar, `navbat.json`, `fayllar.json` va `TARJIMON_KORSATMASI.md` ichida yo'llar `/mnt/project-files/Olimpiada_arxivi_UZ` va `/mnt/project-files/Olimpiada_arxivi` deb yozilgan. Ikkala papkani bitta ildizga qo'y (masalan, `$ROOT/Olimpiada_arxivi_UZ` va `$ROOT/Olimpiada_arxivi`), keyin:

```bash
cd "$ROOT/Olimpiada_arxivi_UZ/_ish"
sed -i "s#/mnt/project-files#$ROOT#g" navbat.json fayllar.json TARJIMON_KORSATMASI.md skript/*.py
```

Kerakli dasturlar: python3, pandoc, poppler-utils (pdftoppm, pdftotext), Python PIL (Pillow).

## Ish tartibi

1. `TARJIMON_KORSATMASI.md` ni o'qi. Qoidalar: Pandoc Markdown, har bet boshida `<!-- sahifa N -->`, formulalar `H~2~SO~4~` / `Fe^3+^`, matematik ifodalar LaTeX `$...$` (`\ce{}` ishlatma), rasmlar `[[RASM:N:y0-y1]]`, lug'at atamalari aynan, raqamlar va ballar o'zgarmaydi, hech narsa qisqartirilmaydi.
2. TEJAMKOR REJIM majburiy: asosan `matn/` dagi bet matnidan ishla. PDF tasvirini faqat bet skanerlangan, formula buzilgan, javob belgilari (✓, katakcha) matnda ko'rinmagan yoki rasm o'rnini aniqlash kerak bo'lgan hollarda och. Javob belgilarini hech qachon taxmin qilma.
3. Qism olish: `python3 _ish/skript/ol.py`, tarjimani `qismlar/<id>.md` ga yoz, tugagach `touch holat/<id>.done`.
4. Agar subagent ishlatsang: bir vaqtda ko'pi bilan 1–2 ta, arzon model (Sonnet), har biriga 5 qism. Men limitga juda sezgirman: oldin 15 ta parallel agent 5 soatlik limitni 18 daqiqada tugatgan. Katta hajmdagi ishni boshlashdan oldin taxminiy limit sarfini ayt.
5. Limit yoki uzilishdan keyin: `.done` si yo'q `.lock` larni o'chir (va o'sha id ning `qismlar/`, `muammolar/`, `atamalar/` fayllarini ham), keyin davom et.
6. Vaqti-vaqti bilan `yigish.py` (fonda) va `birlashtir.py` ni ishga tushir.
7. Oxirida `tekshirish.txt` dagi joylarni asl PDF tasviri bilan tekshir, hammasini qayta yig'.

## Ma'lum faktlar

- `IChO2025_nazariy_yechimlar.pdf` aslida faqat sxemalar kitobchasi, to'liq yechimlar emas.
- `IChO2016_preparatory_yechimlar.pdf` ning mazmuni aslida 2008-yil Budapesht IChO tayyorlov masalalari.
- Qolgan navbat: IChO 2010 tayyorlov masalalari, keyin IChO 2009–1968, keyin IMChO 1997–2019.
- Yangi tayyor bo'lgan IChO 2011–2016 tayyorlov qismlari hali docx ga yig'ilmagan: birinchi imkoniyatda `yigish.py` ni ishga tushir.

Men o'zbek tilida yozaman, javoblaringni ham o'zbekcha ber. Agar "to'xtat" desam, darhol hamma ishni to'xtat.
