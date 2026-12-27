"""Assemble the payload and write dist/index.html for project 38."""
import json, os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SH = os.path.join(ROOT, "_shared")
sys.path.insert(0, SH); sys.path.insert(0, HERE)
from od import Builder, nf, pct, dec, render

S = json.load(open(os.path.join(HERE, "stats.json"), encoding="utf-8"))
n = S["n"]
b = Builder()
for k, en, ar in [("A", "The catalogue", "الفهرس"), ("B", "Temporal coverage", "التغطية الزمنية"),
                  ("C", "Spatial coverage", "التغطية المكانية"), ("D", "Licence, citation, service state", "الرخصة والاقتباس وحالة الخدمة"),
                  ("E", "Products and providers", "المنتجات والمزودون"), ("F", "Maintenance", "الصيانة"),
                  ("G", "Metadata quality", "جودة البيانات الوصفية"), ("H", "Choosing a collection", "اختيار مجموعة")]:
    b.section(k, en, ar)

import analyses_a_b, analyses_c_d, analyses_e_f, analyses_g_h
analyses_a_b.build(S, b); analyses_c_d.build(S, b); analyses_e_f.build(S, b); analyses_g_h.build(S, b)

rows = S["rows"]
kpis = [
    dict(en="Collections", ar="مجموعة", value=nf(n), sub=dict(en="one STAC catalogue", ar="فهرس STAC واحد")),
    dict(en="Openly licensed", ar="مفتوحة الرخصة", value=pct(S["licence_rows"].get("CC-BY-4.0", 0) / n), sub=dict(en=f"{S['licence_rows'].get('other',0)} say 'other'", ar=f"{S['licence_rows'].get('other',0)} تقول «other»")),
    dict(en="Median span", ar="وسيط المدى", value=f"{dec(S['span']['median'],1)} y", sub=dict(en=f"longest {dec(S['span']['hi'],1)} y", ar=f"أطولها {dec(S['span']['hi'],1)} سنة")),
    dict(en="Global", ar="عالمية", value=pct(S["space"].get("Global", 0) / n), sub=dict(en=f"Europe {S['space'].get('Europe',0)} collections", ar=f"أوروبا {S['space'].get('Europe',0)} مجموعة")),
    dict(en="Projections", ar="توقعات", value=nf(S["prod"].get("Climate projections", 0)), sub=dict(en=f"{S['prod_detail']['Climate projections']['eu']} of them European", ar=f"{S['prod_detail']['Climate projections']['eu']} منها أوروبية")),
    dict(en="No planned update", ar="بلا تحديث مخطط", value=pct(S["freq"].get("Not planned", 0) / n), sub=dict(en=f"daily {S['freq'].get('Daily',0)}", ar=f"يومي {S['freq'].get('Daily',0)}")),
    dict(en="FAIR median", ar="وسيط FAIR", value=dec(S["fair"]["median"], 0), sub=dict(en=f"{S['fair_ge90']} at 90+", ar=f"{S['fair_ge90']} عند ٩٠+")),
    dict(en="Available now", ar="متاحة الآن", value=nf(S["sanity_status"].get("available", 0)), sub=dict(en=f"{S['sanity_status'].get('down',0)} down at read time", ar=f"{S['sanity_status'].get('down',0)} متوقفة وقت القراءة")),
]

span_bands = [(0, 1), (1, 5), (5, 20), (20, 50), (50, 100), (100, 500)]
span_counts = [sum(1 for r in rows if r["span_years"] is not None and lo <= r["span_years"] < hi) for lo, hi in span_bands]
fair_bands = [(0, 50), (50, 70), (70, 85), (85, 90), (90, 95), (95, 100)]
fair_counts = [sum(1 for f in S["fair_vals"] if lo <= f < hi) for lo, hi in fair_bands]
pub = [(k, v) for k, v in S["pub_years"].items() if k]
pub.sort()

SAMPLE_ROWS = []
for _i, _r in enumerate(rows[:12]):
    SAMPLE_ROWS.append([_r["id"][:38], _r["licence"], (_r["prod"] or ["—"])[0], (_r["space"] or ["—"])[0],
                        (dec(_r["span_years"], 1) if _r["span_years"] is not None else "—"), _r["freq"] or "—",
                        (str(S["fair_vals"][_i]) if _i < len(S["fair_vals"]) else "—")])

datasets = [dict(
    id="cds", en="Copernicus Climate Data Store catalogue", ar="فهرس مخزن كوبرنيكوس للمناخ",
    rows=n, cols=17,
    cover=dict(en="Every collection the CDS catalogue API returns, in STAC form: title, licence, DOI, temporal and spatial extent, "
                  "product type, provider, update frequency, FAIR score and service state.",
               ar="كل مجموعة تعيدها واجهة فهرس CDS بصيغة STAC: العنوان والرخصة وDOI والمدى الزمني والمكاني ونوع المنتج والمزود وتواتر التحديث ودرجة FAIR وحالة الخدمة."),
    facts=[dict(en="Temporal span (median)", ar="المدى الزمني (الوسيط)", value=f"{dec(S['span']['median'],1)} years over {S['span']['n']} collections"),
           dict(en="Licences", ar="الرخص", value=", ".join(f"{k} {v}" for k, v in S["licence_rows"].items())),
           dict(en="Product types", ar="أنواع المنتجات", value=", ".join(f"{k} {v}" for k, v in list(S["prod"].items())[:5])),
           dict(en="Spatial tags", ar="الوسوم المكانية", value=", ".join(f"{k} {v}" for k, v in S["space"].items())),
           dict(en="Service state at read", ar="حالة الخدمة عند القراءة", value=", ".join(f"{k} {v}" for k, v in S["sanity_status"].items()))],
    prov=dict(en="cds.climate.copernicus.eu/api/catalogue/v1/collections, read 2026-12-27. Copernicus Climate Change Service (C3S).",
              ar="cds.climate.copernicus.eu/api/catalogue/v1/collections، قُرئ ٢٠٢٦-١٢-٢٧. خدمة كوبرنيكوس لتغير المناخ (C3S)."),
    columns=[dict(name="id", type="string", note=dict(en="collection id, the stable key", ar="معرّف المجموعة، المفتاح الثابت")),
             dict(name="title", type="string", note=dict(en="human title, not unique", ar="عنوان مقروء، غير فريد")),
             dict(name="license", type="string", note=dict(en="CC-BY-4.0 for 95, the literal 'other' for 53", ar="CC-BY-4.0 لـ٩٥ و«other» حرفياً لـ٥٣")),
             dict(name="sci:doi", type="string", note=dict(en="DOI under the 10.24381 prefix for 144", ar="DOI تحت بادئة 10.24381 لـ١٤٤")),
             dict(name="keywords", type="list", note=dict(en="facet strings: product type, temporal, spatial, domain, provider", ar="سلاسل محاور: نوع المنتج والزمن والمكان والنطاق والمزود")),
             dict(name="extent.temporal", type="interval", note=dict(en="start and end; 129 records have both", ar="بداية ونهاية؛ ١٢٩ سجلاً فيهما معاً")),
             dict(name="extent.spatial.bbox", type="bbox", note=dict(en="first box used; 103 span the full longitude", ar="يُستخدم أول صندوق؛ ١٠٣ بطول كامل")),
             dict(name="cads:update_frequency", type="string", note=dict(en="12 distinct values, 'Not planned' for 40", ar="١٢ قيمة، «Not planned» لـ٤٠")),
             dict(name="cads:fair", type="int", note=dict(en="publisher's own FAIR score, 11 to 96", ar="درجة FAIR من الناشر، من ١١ إلى ٩٦")),
             dict(name="cads:sanity_check", type="object", note=dict(en="service state at catalogue time", ar="حالة الخدمة وقت الفهرس")),
             dict(name="assets", type="object", note=dict(en="a thumbnail only, in all 148", ar="صورة مصغرة فقط، في كل الـ١٤٨"))],
    sample=dict(cols=["id", "licence", "product", "space", "span (y)", "freq", "fair"], rows=SAMPLE_ROWS))]

series = [
    dict(id="prod", kind="bar", en="Collections by product type", ar="المجموعات حسب نوع المنتج",
         x=list(S["prod"].keys()), series=[dict(en="collections", ar="مجموعة", values=list(S["prod"].values()))],
         yfmt="int", rotate=True, showValues=True,
         note=dict(en="Reanalysis and satellite products are 66.2% of the catalogue.", ar="إعادة التحليل والمنتجات الساتلية ٦٦٫٢٪ من الفهرس.")),
    dict(id="space", kind="bar", en="Collections by spatial tag", ar="المجموعات حسب الوسم المكاني",
         x=list(S["space"].keys()), series=[dict(en="collections", ar="مجموعة", values=list(S["space"].values()))],
         yfmt="int", rotate=True, showValues=True,
         note=dict(en="No collection is tagged for Africa, Asia or South America.", ar="لا مجموعة موسومة لأفريقيا أو آسيا أو أمريكا الجنوبية.")),
    dict(id="span", kind="bar", en="Temporal span of a collection", ar="المدى الزمني للمجموعة",
         x=[f"{lo}–{hi} y" for lo, hi in span_bands], series=[dict(en="collections", ar="مجموعة", values=span_counts)],
         yfmt="int", showValues=True,
         note=dict(en="129 collections have a bounded interval; the median is 45.9 years.", ar="١٢٩ مجموعة لها مدى محدود الطرفين؛ والوسيط ٤٥٫٩ سنة.")),
    dict(id="lic", kind="bar", en="Licence values as published", ar="قيم الرخصة كما نُشرت",
         x=list(S["licence_rows"].keys()), series=[dict(en="collections", ar="مجموعة", values=list(S["licence_rows"].values()))],
         yfmt="int", showValues=True,
         note=dict(en="'other' names no licence: 35.8% of the catalogue cannot be confirmed open from metadata.", ar="«other» لا تسمّي رخصة: ٣٥٫٨٪ من الفهرس لا يمكن تأكيد انفتاحه من البيانات الوصفية.")),
    dict(id="freq", kind="bar", en="Stated update frequency", ar="تواتر التحديث المعلن",
         x=list(S["freq"].keys()), series=[dict(en="collections", ar="مجموعة", values=list(S["freq"].values()))],
         yfmt="int", rotate=True,
         note=dict(en="40 collections are declared 'Not planned': static by design.", ar="٤٠ مجموعة معلنة «Not planned»: ثابتة بالتصميم.")),
    dict(id="pub", kind="line", en="Records published per year", ar="السجلات المنشورة في كل سنة",
         x=[k for k, v in pub], series=[dict(en="records", ar="سجل", values=[v for k, v in pub])], yfmt="int",
         note=dict(en="2021 alone added 29 records; 2026 has 21 so far.", ar="٢٠٢١ وحدها أضافت ٢٩ سجلاً؛ و٢٠٢٦ فيها ٢١ حتى الآن.")),
    dict(id="fair", kind="bar", en="Distribution of the publisher's FAIR score", ar="توزيع درجة FAIR الخاصة بالناشر",
         x=[f"{lo}–{hi}" for lo, hi in fair_bands], series=[dict(en="collections", ar="مجموعة", values=fair_counts)],
         yfmt="int", showValues=True,
         note=dict(en="91 collections score 90 or above; 3 fall below 50.", ar="٩١ مجموعة عند ٩٠ أو أعلى؛ و٣ تحت ٥٠.")),
]

quality = [
    dict(id="q1", sev="gap", ds="cds",
         en=dict(title="A third of the catalogue names no licence", detail=f"{S['licence_rows'].get('other',0)} of {n} records carry the literal value 'other' instead of a licence."),
         ar=dict(title="ثلث الفهرس لا يسمّي رخصة", detail=f"{S['licence_rows'].get('other',0)} من {n} سجلاً تحمل القيمة الحرفية «other» بدل رخصة."),
         handling=dict(en="Treated as unnamed: the app never reports those collections as open, and the selection section counts only named CC-BY.", ar="تُعامل كغير مسمّاة: التطبيق لا يصف تلك المجموعات كمنفتحة، وقسم الاختيار يعدّ CC-BY المسمّاة فقط.")),
    dict(id="q2", sev="gap", ds="cds",
         en=dict(title="No dedicated coverage outside Europe", detail="Africa, Asia, South America and Oceania appear in no spatial tag; they are covered only by global collections."),
         ar=dict(title="لا تغطية مخصصة خارج أوروبا", detail="أفريقيا وآسيا وأمريكا الجنوبية وأوقيانوسيا لا تظهر في أي وسم مكاني؛ وتغطيها المجموعات العالمية فقط."),
         handling=dict(en="Stated on the spatial screen and in the analyses; the app does not infer regional products that do not exist.", ar="يُعلن في الشاشة المكانية وفي التحليلات؛ ولا يفترض التطبيق منتجات إقليمية غير موجودة.")),
    dict(id="q3", sev="inconsistency", ds="cds",
         en=dict(title="No data assets in the catalogue", detail=f"Every record carries an assets block, but in all {n} the only entry is a thumbnail image; no data files are listed."),
         ar=dict(title="لا أصول بيانات في الفهرس", detail=f"كل سجل يحمل كائن أصول، لكن في كل السجلات الـ{n} المدخل الوحيد صورة مصغرة؛ ولا ملفات بيانات."),
         handling=dict(en="The app analyses metadata only and says so; no data volume is claimed.", ar="التطبيق يحلل البيانات الوصفية فقط ويقول ذلك؛ ولا يدّعي أي حجم بيانات.")),
    dict(id="q4", sev="gap", ds="cds",
         en=dict(title="Titles repeat", detail=f"{S['dup_titles']} titles appear more than once, so the id is the only safe key."),
         ar=dict(title="العناوين تتكرر", detail=f"{S['dup_titles']} عنواناً يظهر أكثر من مرة، فالمعرّف هو المفتاح الآمن الوحيد."),
         handling=dict(en="Every join and count in the app uses the id.", ar="كل ربط وعدّ في التطبيق يستخدم المعرّف.")),
    dict(id="q5", sev="inconsistency", ds="cds",
         en=dict(title="Four collections were down at read time", detail=", ".join(f"{k} {v}" for k, v in S["sanity_status"].items())),
         ar=dict(title="أربع مجموعات كانت متوقفة وقت القراءة", detail=", ".join(f"{k} {v}" for k, v in S["sanity_status"].items())),
         handling=dict(en="Reported as a snapshot of the publisher's own check, not a live probe.", ar="تُعلن كلقطة من فحص الناشر نفسه لا كفحص حي.")),
]

# simulation 1: how many filters a collection survives
conds = [lambda r: r["licence"] == "CC-BY-4.0",
         lambda r: any("global" in s.lower() for s in r["space"]),
         lambda r: "Past" in r["temp"],
         lambda r: (r["span_years"] or 0) >= 50]
surv = collections.Counter(sum(1 for c in conds if c(r)) for r in rows)
surv_counts = [surv.get(i, 0) for i in range(len(conds) + 1)]
sims = [
    dict(id="filters", kind="threshold", en="How far four requirements narrow the catalogue", ar="كم تضيّق أربعة شروط الفهرس",
         desc=dict(en="Each collection is tested against four requirements (named CC-BY licence, global footprint, past coverage, at least "
                       "50 years of span) and counted by how many it meets. The threshold slider keeps collections meeting at least the "
                       "first N of them, in that order.",
                   ar="كل مجموعة تُختبر بأربعة شروط (رخصة CC-BY مسمّاة، بصمة عالمية، تغطية الماضي، مدى ٥٠ سنة على الأقل) وتُعدّ بعدد ما تحققه. "
                      "شريط العتبة يبقي المجموعات التي تحقق أول N شرطاً بهذا الترتيب."),
         data=dict(counts=surv_counts, labels=["0", "1", "2", "3", "4"]),
         params=[dict(id="t", en="Requirements met", ar="الشروط المتحققة", min=1, max=4, step=1, value=4),
                 dict(id="target", en="Target share", ar="النصيب المستهدف", min=0.05, max=0.5, step=0.05, value=0.1)],
         note=dict(en="Measured counts; the requirements themselves are a choice, stated in the text.",
                   ar="أعداد مقيسة؛ والشروط نفسها خيار معلن في النص.")),
    dict(id="fair", kind="threshold", en="Collections at or above a FAIR score", ar="المجموعات عند درجة FAIR أو أعلى",
         desc=dict(en="Measured from the publisher's own cads:fair field, bucketed by score band.",
                   ar="مقيسة من حقل cads:fair الخاص بالناشر، مجمّعة بنطاقات الدرجة."),
         data=dict(counts=fair_counts, labels=[f"{lo}–{hi}" for lo, hi in fair_bands]),
         params=[dict(id="t", en="Score band", ar="نطاق الدرجة", min=1, max=len(fair_bands), step=1, value=4),
                 dict(id="target", en="Target share", ar="النصيب المستهدف", min=0.1, max=1, step=0.05, value=0.9)],
         note=dict(en="The score is the publisher's; its rubric is not inspected here.",
                   ar="الدرجة من الناشر؛ ولم يُفحص معيارها هنا.")),
    dict(id="sample", kind="montecarlo", en="Median span of a random sample of collections", ar="وسيط مدى عيّنة عشوائية من المجموعات",
         desc=dict(en="Draws collections from the measured span distribution (lognormal with the same mean and spread) to show how "
                       "unstable a small sample of a skewed catalogue is.",
                   ar="يسحب مجموعات من توزيع المدى المقيس (لوجاريتمي بنفس المتوسط والتشتت) لبيان هشاشة عيّنة صغيرة من فهرس ملتوٍ."),
         data=dict(mean=round(S["span"]["mean"], 1), sd=round(S["span"]["sd"], 1), seed=20261227, yfmt="dec1"),
         params=[dict(id="n", en="Draws", ar="السحوبات", min=10, max=500, step=10, value=100),
                 dict(id="target", en="Years", ar="سنوات", min=10, max=300, step=10, value=100)],
         note=dict(en="Spans measured; the draws are projected.",
                   ar="المدى مقيس؛ والسحوبات متوقعة.")),
]

sources = [
    dict(name="Copernicus Climate Data Store catalogue API", url="https://cds.climate.copernicus.eu/api/catalogue/v1/collections",
         licence="mixed, per collection: 95 CC-BY-4.0, 53 'other'", retrieved="2026-12-27",
         what=dict(en="148 STAC 1.1.0 collection records with licence, DOI, keywords, extents, update frequency, FAIR score and service state.",
                   ar="١٤٨ سجل مجموعة STAC 1.1.0 بالرخصة وDOI والكلمات المفتاحية والمديات وتواتر التحديث ودرجة FAIR وحالة الخدمة."),
         sha256=S["files"].get("cds-collections.json", {}).get("sha256", ""),
         citation="Copernicus Climate Change Service (C3S) Climate Data Store catalogue, retrieved 2026-12-27."),
    dict(name="Copernicus Climate Datasets page (the catalogue row's own URL)",
         url="https://climate.copernicus.eu/climate-datasets", licence="site terms; the datasets keep their own licences",
         retrieved="2026-12-27",
         what=dict(en="The page the hundred-source list names; it routes to the same catalogue analysed here.",
                   ar="الصفحة التي تسميها قائمة المئة؛ وهي توجّه إلى الفهرس نفسه المحلل هنا."),
         sha256=S["files"].get("climate-datasets.html", {}).get("sha256", ""),
         citation="Copernicus Climate Change Service, 'Climate datasets' page, retrieved 2026-12-27."),
]

verify = {}
vp = os.path.join(HERE, "verify.json")
if os.path.exists(vp):
    verify = json.load(open(vp, encoding="utf-8"))

payload = dict(
    meta=dict(num="38", kind=dict(en="Climate", ar="مناخ"),
              en="Copernicus Climate Datasets Catalogue — 148 collections, measured",
              ar="فهرس مجموعات بيانات المناخ من كوبرنيكوس — ١٤٨ مجموعة، مقيسة",
              sub=dict(en="Every collection in the CDS catalogue: licence, DOI, temporal and spatial extent, product type, update plan.",
                       ar="كل مجموعة في فهرس CDS: الرخصة وDOI والمدى الزمني والمكاني ونوع المنتج وخطة التحديث."),
              what=dict(en="Catalogue row 38 is the Copernicus climate datasets catalogue. The CDS catalogue API publishes it as 148 STAC "
                           "records, so the catalogue can be measured rather than browsed: how long each collection runs, where it covers, "
                           "under what licence, how often it is rebuilt, and how much of it survives three ordinary requirements.",
                        ar="الصف ٣٨ في القائمة هو فهرس مجموعات بيانات المناخ لكوبرنيكوس. واجهة CDS تنشره ١٤٨ سجل STAC، فيمكن قياس الفهرس لا "
                           "تصفحه فقط: كم يمتد كل منتج، وأين يغطي، وبأي رخصة، وكم مرة يُعاد بناؤه، وكم منه يبقى بعد ثلاثة شروط عادية."),
              foot=dict(en="Built 27 December 2026 · offline, single file · catalogue data © Copernicus C3S, licences per collection",
                        ar="بُني ٢٧ ديسمبر ٢٠٢٦ · يعمل دون إنترنت، ملف واحد · بيانات الفهرس © كوبرنيكوس C3S، والرخص لكل مجموعة")),
    kpis=kpis, datasets=datasets, series=series, quality=quality, sims=sims, sources=sources,
    sections=b.sections, analyses=b.analyses,
    method=dict(
        steps=[dict(en="Read the catalogue API the row points at and store all 148 STAC records unmodified.",
                    ar="قراءة واجهة الفهرس التي يشير إليها الصف وحفظ السجلات الـ١٤٨ كاملة دون تعديل."),
               dict(en="Parse the facet keywords into product type, temporal coverage, spatial coverage, variable domain and provider.",
                    ar="تحليل الكلمات المفتاحية إلى نوع المنتج والتغطية الزمنية والمكانية ونطاق المتغير والمزود."),
               dict(en="Compute temporal spans, bounding-box spans, licence and DOI counts, FAIR and service-state distributions into stats.json.",
                    ar="حساب المديات الزمنية ومديات الصناديق وأعداد الرخص وDOI وتوزيعات FAIR وحالة الخدمة في stats.json."),
               dict(en="Recompute a set of figures with an independent script and compare them with the rendered page.",
                    ar="إعادة حساب مجموعة أرقام بسكربت مستقل ومقارنتها بالصفحة المعروضة.")],
        defs=[dict(en="Collection", ar="مجموعة", definition=dict(en="One STAC record in the CDS catalogue: one dataset product.",
                                                                  ar="سجل STAC واحد في فهرس CDS: منتج بيانات واحد.")),
              dict(en="Span", ar="المدى", definition=dict(en="End year minus start year of the published temporal interval, in years.",
                                                           ar="سنة النهاية ناقص سنة البداية للمدى الزمني المنشور، بالسنوات.")),
              dict(en="Named licence", ar="رخصة مسمّاة", definition=dict(en="A licence value that names a licence, such as CC-BY-4.0. The value 'other' is not one.",
                                                                         ar="قيمة رخصة تسمّي رخصة مثل CC-BY-4.0. والقيمة «other» ليست رخصة.")),
              dict(en="FAIR score", ar="درجة FAIR", definition=dict(en="The publisher's own cads:fair number, 11 to 96.",
                                                                   ar="رقم cads:fair الخاص بالناشر، من ١١ إلى ٩٦."))],
        verify=verify,
        limits=[dict(en="The catalogue carries no assets, so this project measures metadata, never data volume.",
                     ar="الفهرس بلا أصول، فهذا المشروع يقيس البيانات الوصفية لا حجم البيانات."),
                dict(en="'other' is not treated as an open licence anywhere in the app.",
                     ar="«other» لا تُعامل كرخصة مفتوحة في أي مكان في التطبيق."),
                dict(en="Service state is a snapshot of the publisher's own check at read time, not a live probe.",
                     ar="حالة الخدمة لقطة من فحص الناشر وقت القراءة لا فحص حي."),
                dict(en="The FAIR score is used as published; its rubric was not inspected.",
                     ar="درجة FAIR تُستخدم كما نُشرت؛ ولم يُفحص معيارها."),
                dict(en="Spatial tags are the catalogue's own labels; a region without a tag is not necessarily uncovered, only not dedicated.",
                     ar="الوسوم المكانية ملصقات الفهرس؛ ومنطقة بلا وسم ليست بالضرورة غير مغطاة، بل بلا منتج مخصص.")]),
)

css = open(os.path.join(SH, "app.css"), encoding="utf-8").read()
js = open(os.path.join(SH, "app.js"), encoding="utf-8").read()
os.makedirs(os.path.join(ROOT, "dist"), exist_ok=True)
size = render(payload, css, js, os.path.join(ROOT, "dist", "index.html"))
json.dump(payload, open(os.path.join(HERE, "payload.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("analyses:", len(b.analyses), [(s["key"], s["count"]) for s in b.sections], "html:", size)
