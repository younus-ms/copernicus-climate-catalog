# فهرس مجموعات بيانات المناخ من كوبرنيكوس — ١٤٨ مجموعة، مقيسة · Copernicus Climate Datasets Catalogue — 148 collections, measured

**أسئلة يجيبها:** أي المجموعات أطول سجلًا؟ وكم مجموعة تسمّي ترخيصها «أخرى»؟
**Questions it answers:** Which collections run longest, and how many label their licence only as other?

**الصف ٣٨ في قائمة المية فهرس كامل نشرته واجهة CDS بصيغة STAC، فقيس بدل أن يُتصفح: كم يمتد كل منتج، وأين يغطي، وبأي رخصة، وكم مرة يُعاد بناؤه.**
**Covers catalogue row 38** (Copernicus Climate Datasets Catalog).

![الشاشة الرئيسية — Overview](screenshot-overview-ar.png)

## ما يحتويه المجلد
`index.html` (ملف واحد يعمل دون إنترنت، عربي/إنجليزي، RTL) · `README.md` · `LOG.md` · `CODE-GUIDE.md` · `source.zip` (سجلات الفهرس الـ١٤٨، وصفحة الفهرس، وسكربتات الحساب والبناء والتحقق، و`fetch.sh`) · `screenshots/` (١٤ صورة، سبع شاشات بلغتين).

## الشاشات السبع
نظرة عامة · البيانات · السلاسل · التحليلات (106 تحليلاً في ثمانية أقسام) · المحاكاة (تضييق الشروط، درجة FAIR، عيّنة المدى) · المصادر · المنهج.

## الأرقام
| البند | القيمة |
|---|---|
| مجموعات | 148 |
| رخصة مسمّاة CC-BY-4.0 | 95 (64.2٪) |
| رخصة «other» بلا اسم | 53 (35.8٪) |
| مدى زمني محدود الطرفين | 129 (وسيط 45.9 سنة، أطولها 451.0) |
| عالمية / أوروبية | 97 / 38 |
| توقعات مناخية | 30، منها 15 أوروبية |
| بلا تحديث مخطط | 40 |
| وسيط FAIR | 92 (91 عند ٩٠+) |
| متاحة وقت القراءة | 140؛ متوقفة 4 |

**الرخصة:** لكل مجموعة رخصتها كما نشرها الفهرس: 95 برخصة CC-BY-4.0 و53 بقيمة «other» التي لا تسمّي رخصة. التطبيق لا يعدّ الثانية مفتوحة، ولا يعيد ترخيص أي بيانات.

## ما وجدناه
- **ثلث الفهرس لا يسمّي رخصة:** «other» قيمة حرفية لا رخصة؛ فإعادة النشر تحتاج فحصاً لكل مجموعة.
- **لا تغطية إقليمية مخصصة خارج أوروبا:** أفريقيا وآسيا وأمريكا الجنوبية وأوقيانوسيا لا تظهر في أي وسم مكاني، وتغطيها المجموعات العالمية فقط.
- **نصف التوقعات أوروبية:** 15 من 30.
- **الفهرس طبقة اكتشاف فقط:** الأصل الوحيد في كل سجل صورة مصغرة، ولا ملفات بيانات ولا أحجام.
- **الصيانة غير متساوية:** 40 بلا تحديث مخطط، و14 فقط يومي.
- **حالة الخدمة متفاوتة:** 4 مجموعات كانت متوقفة وقت قراءة الفهرس.

## التحقق
**16/16 رقماً** أعيد حسابها بسكربت مستقل (`source.zip/verify/recompute.py`) يقرأ الفهرس بكوده الخاص ويقارن بالصفحة المعروضة في كروم بلا واجهة. والفحص كشف خطأين حقيقيين أثناء البناء (شكل رقم في تحليل الرخصة، وخلط بين «بلا بداية زمنية» و«بلا مدى محدود») وصُلحا.

## الحدود
- لا أحجام بيانات في الفهرس، فلا يقيس المشروع حجماً.
- «other» ليست رخصة مفتوحة هنا.
- حالة الخدمة لقطة وقت القراءة لا فحص حي.
- درجة FAIR من الناشر ولم يُفحص معيارها.

---

# Copernicus Climate Datasets Catalogue — 148 collections, measured

**Catalogue row 38 is the Copernicus climate datasets catalogue, published by the CDS API as 148 STAC records. That makes it measurable rather than browsable: how long each product runs, where it covers, under what licence, and how often it is rebuilt.**
**Covers catalogue row 38.**

## What is in the folder
`index.html` (single offline file, AR+EN, RTL) · `README.md` · `LOG.md` · `CODE-GUIDE.md` · `source.zip` (the 148 catalogue records, the catalogue page, build and verify scripts, `fetch.sh`) · `screenshots/` (14 captures).

## The seven screens
Overview · Data · Series · Analyses (106 numbered analyses in eight sections) · Simulation (filter narrowing, FAIR bands, span sampling) · Sources · Method.

## Headline figures
148 collections · 95 CC-BY-4.0 and 53 carrying the literal value 'other' · 129 with a bounded interval, median 45.9 years · 97 global and 38 European · 30 projection collections, 15 of them European · 40 with no planned update · FAIR median 92 · 140 available and 4 down at read time.

**Licence:** each collection carries its own licence as published: 95 CC-BY-4.0 and 53 'other', which names nothing. The app never treats 'other' as open and relicenses nothing.

## What we found
- A third of the catalogue names no licence, so redistribution needs a per-collection check.
- No dedicated regional coverage outside Europe: Africa, Asia, South America and Oceania appear in no spatial tag and are served only by global collections.
- Half the projection products are European: 15 of 30.
- The catalogue is discovery only: every record's sole asset is a thumbnail, with no data files or sizes.
- Maintenance is uneven: 40 collections are static by declaration and only 14 move daily.
- Service state varies: 4 collections were down when the catalogue was read.

## Verification
16/16 figures recomputed by an independent script (`source.zip/verify/recompute.py`) that reloads the catalogue with its own code and compares against the rendered page in headless Chrome. The check caught two real errors during the build (a figure attached to the wrong licence record, and a confusion between 'no start date' and 'no bounded span'), both fixed.

## Limits
- No data volumes in the catalogue, so nothing here measures size.
- 'other' is not treated as an open licence.
- Service state is a snapshot at read time, not a live probe.
- The FAIR score is the publisher's own and its rubric was not inspected.

## لينكس / Linux

```bash
bash run.sh
```

يقدّم السكربت التطبيق على منفذ محلي (بايثون 3، بلا أي اعتماد آخر) ويطبع الرابط في الطرفية؛ افتح `dist/index.html` في المتصفح.

```bash
bash run.sh
```

The script serves the app on a local port (python 3, nothing else to install) and prints the URL; open `dist/index.html` in the browser.
