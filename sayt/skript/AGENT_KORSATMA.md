# Vazifa: IChO 2026 nazariy turi punktlari uchun javob kaliti, ishoralar va tipik xatolar

Kirish fayli: `/home/claude/icho/out/asos_26n.json` — 9 masala, 68 punkt. Har punktda `kod`, `ball`, `kontekst_md`, `shart_md`, `yechim_md` (rasmiy yechim, o'zbekcha).
Masala umumiy matni: `masalalar[i].kirish_md`.

Chiqish: har masala uchun alohida fayl `/home/claude/icho/agent/26n<N>.json` (N = 1..9) — shu masala punktlari ro'yxati (JSON massiv). Masalalarni tartib bilan bajaring, har birini yozgach `python3 -c "import json;json.load(open('<fayl>'))"` bilan tekshiring.

## Har punkt yozuvi (aynan shu kalitlar)

```json
{
  "kod": "26n1.1",
  "maydonlar": [ ... ],
  "javob_md": "Qisqa rasmiy yakuniy javob (o'zbekcha, markdown).",
  "rubrika": [{"ball": 1, "matn": "..."}],
  "rubrika_taklif": false,
  "ishora_1": "...",
  "ishora_2": "...",
  "tipik_xatolar": [{"maydon": "a", "qiymat": 83, "izoh": "..."}],
  "kalit_qadam": {"savol": "...", "variantlar": ["...", "...", "..."], "togri": 0},
  "teglar": ["termodinamika"],
  "yechim_kesish": null,
  "izoh": null
}
```

### `maydonlar` — o'quvchi to'ldiradigan javob maydonlari
Har maydon: `{"id": "a", "nomi": "X", "tur": "...", "ball": 2, ...}`. `id` — a, b, c... Turlar:
- `"son"`: `"qiymat": <son>`, `"birlik": "kJ mol^-1"` (oddiy matn, birliksiz bo'lsa `""`), ixtiyoriy `"chegara_foiz": <son>` (berilmasa sayt o'zi hisoblaydi). Faqat yechimda aniq yakuniy son bo'lsa.
- `"tanlov"`: `"variantlar": ["1","2",...]` (qisqa matnlar: raqam, harf yoki qisqa ibora), `"togri": ["6"]`, `"kop": false|true` (bir nechta belgilash mumkinmi). Yechimdagi ✓ belgilaridan oling.
- `"matn"`: struktura chizish, tenglama, formula, tushuntirish va boshqa avtomatik tekshirib bo'lmaydigan javoblar. `"kutilgan_md": "..."` — kutilgan javob qisqacha (struktura bo'lsa nomi yoki SMILES, tenglama bo'lsa tenglama).
Bir punktda bir nechta maydon bo'lishi mumkin (masalan, A va B katalizator uchun ikki son). Maydon ballari yig'indisi punkt balliga teng bo'lsin (yechimda ball taqsimoti bo'lmasa, mantiqan bo'ling).

### Boshqa maydonlar
- `javob_md`: yakuniy javoblar, 1–4 qator. Formulalar: matnda `H~2~O`, `Fe^3+^`; matematik ifoda `$...$` (LaTeX, `\ce{}` ishlatmang).
- `rubrika`: yechimda ball taqsimoti bo'lsa, aynan undan oling (`rubrika_taklif: false`). Bo'lmasa, yechim qadamlari bo'yicha taklif qiling va `rubrika_taklif: true`. Ballar yig'indisi = punkt balli.
- `ishora_1`: yo'nalish — qaysi tushuncha/qonun kerak. `ishora_2`: birinchi qadam yoki kalit tenglama. Har biri 1–2 jumla, o'zbekcha. **Yakuniy javob yoki yakuniy son ishorada bo'lmasin.**
- `tipik_xatolar`: faqat `son` maydonlari uchun, 0–3 ta. Haqiqatan ehtimoli bor xatoni (koeffitsient unutish, birlik, ishora, noto'g'ri formula) hisoblab, natija sonini va aniq izohini yozing. Hisobni python bilan tekshiring. Ishonchingiz bo'lmasa — bo'sh massiv.
- `kalit_qadam`: takrorlash uchun savol — "Bu punktni yechishda birinchi nima qilinadi?" turidagi savol, 3 variant (to'g'ri qadam + 2 ta ishonarli noto'g'ri), `togri` — to'g'ri variant indeksi (0 dan).
- `teglar`: 1–3 ta, shu ro'yxatdan: termodinamika, kinetika, muvozanat, elektrokimyo, kvant kimyosi, spektroskopiya, koordinatsion kimyo, qattiq jism, elementlar kimyosi, organik sintez, mexanizm, stereokimyo, analitik kimyo, biokimyo, kristallografiya, yadro kimyosi, stexiometriya, kataliz, polimerlar, fotokimyo.
- `yechim_kesish`: `yechim_md` oxirida ba'zan KEYINGI punktning sharti/konteksti takrorlangan bo'ladi (yechim emas, masala matni). Shunday bo'lsa, o'sha takrorlangan matn boshlanadigan joydan **aniq 6–10 so'zni** (yechim_md dagi kabi, belgilar bilan) yozing; sayt shu joydan kesadi. Bo'lmasa `null`.
- `izoh`: tarjima yoki manbada shubha bo'lsa qisqa izoh, aks holda `null`.

## Qoidalar
- Javob qiymatlarini FAQAT `yechim_md` dan oling, hech narsani o'ylab topmang. Yechimda yakuniy son aniq bo'lmasa — `matn` turi.
- Hamma matn o'zbek tilida (lotin).
- Tejamkor ishlang: faylni bir marta o'qing, ortiqcha o'qishlar qilmang.
- Oxirida faqat 1–2 qatorlik hisobot: nechta punkt, nechta `son`/`tanlov`/`matn` maydon, shubhali joylar soni.
