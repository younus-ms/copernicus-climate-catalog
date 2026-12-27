"""Row 38, part 2: sections C (spatial) and D (licence, citation, service state)."""
from od import (nf, pct, dec, fam_share, fam_topk, fam_hhi, fam_ratio, fam_corr, fam_disp,
                fam_check, fam_quantile, fam_gap, fam_missing, fam_rank_table, fam_derived)


def build(S, b):
    C(S, b); D(S, b)


def C(S, b):
    sec = "C"
    n = S["n"]
    lat = S["lat"]
    for k, v in S["space"].items():
        fam_share(b, sec, f"spatial tag «{k}»", v, n, 1, len(S["space"]), "collections", "مجموعة")
    fam_hhi(b, sec, sum((v / n) ** 2 for v in S["space"].values()), len(S["space"]), "the spatial mix", "المزيج المكاني")
    fam_disp(b, sec, "the latitude span of a bounding box", "مدى خطوط العرض في الصندوق", lat["mean"], 26.0, 26.0 / lat["mean"],
             lat["lo"], lat["hi"], n, unit_fmt=lambda v: dec(v, 1))
    en = dict(title=f"{pct(S['space'].get('Europe',0)/n)} of the catalogue is a European cut",
              detail=f"{nf(S['space'].get('Europe',0))} collections are tagged Europe, {nf(S['space'].get('Global',0))} Global, "
                     f"{nf(S['space'].get('Arctic',0))} Arctic and {nf(S['space'].get('Antarctic and Greenland',0))} Antarctic and Greenland.",
              formula=f"{nf(S['space'].get('Europe',0))} ÷ {n} = {pct(S['space'].get('Europe',0)/n)}",
              assumption="The spatial tag is the catalogue's own; a collection can carry more than one.",
              conclusion=f"Europe is the only region with a substantial dedicated set ({nf(S['space'].get('Europe',0))} collections); "
                         f"Africa, Asia and South America have none tagged.",
              analogy="A world atlas with a thick European section and no African one.",
              why="A regional question outside Europe has to be answered by subsetting global data, not by finding a regional product.")
    ar = dict(title=f"{pct(S['space'].get('Europe',0)/n)} من الفهرس قصّة أوروبية",
              detail=f"{nf(S['space'].get('Europe',0))} مجموعة موسومة أوروبا، و{nf(S['space'].get('Global',0))} عالمية، و{nf(S['space'].get('Arctic',0))} قطبية شمالية، "
                     f"و{nf(S['space'].get('Antarctic and Greenland',0))} قطبية جنوبية وغرينلاند.",
              formula=f"{nf(S['space'].get('Europe',0))} ÷ {n} = {pct(S['space'].get('Europe',0)/n)}",
              assumption="الوسم المكاني من الفهرس نفسه؛ والمجموعة قد تحمل أكثر من وسم.",
              conclusion=f"أوروبا هي المنطقة الوحيدة بمجموعة مخصصة كبيرة ({nf(S['space'].get('Europe',0))} مجموعة)؛ وأفريقيا وآسيا وأمريكا الجنوبية بلا وسم.",
              analogy="أطلس عالمي بقسم أوروبي سميك ولا قسم أفريقي.",
              why="سؤال إقليمي خارج أوروبا يُجاب بتقطيع بيانات عالمية لا بإيجاد منتج إقليمي.")
    b.add(sec, pct(S["space"].get("Europe",0)/n), en, ar)

    en = dict(title=f"No collection is tagged for Africa, Asia or South America",
              detail=f"The spatial tags present are {', '.join(S['space'])}. Africa, Asia, South America and Oceania do not appear, "
                     f"although {nf(S['space'].get('Global',0))} global collections cover them by extent.",
              formula=f"tags = {len(S['space'])}; Africa/Asia/South America = 0",
              assumption="A region absent from the tags is not served by a dedicated collection; global data still covers it.",
              conclusion=f"Coverage outside Europe is indirect: {pct(S['space'].get('Global',0)/n)} of the catalogue covers everywhere at once, "
                         f"which means downloading and subsetting rather than choosing.",
              analogy="A library with a European history shelf and only world histories for everything else.",
              why="The cost difference between a subset and a global download is the practical cost of that gap.")
    ar = dict(title="لا مجموعة موسومة لأفريقيا أو آسيا أو أمريكا الجنوبية",
              detail=f"الوسوم المكانية الموجودة هي {', '.join(S['space'])}. أفريقيا وآسيا وأمريكا الجنوبية وأوقيانوسيا لا تظهر، مع أن "
                     f"{nf(S['space'].get('Global',0))} مجموعة عالمية تغطيها بالمدى.",
              formula=f"الوسوم = {len(S['space'])}؛ أفريقيا/آسيا/أمريكا الجنوبية = ٠",
              assumption="المنطقة الغائبة عن الوسوم لا يخدمها منتج مخصص؛ والبيانات العالمية تغطيها.",
              conclusion=f"التغطية خارج أوروبا غير مباشرة: {pct(S['space'].get('Global',0)/n)} من الفهرس يغطي كل مكان مرة واحدة، أي تنزيل وتقطيع لا اختيار.",
              analogy="مكتبة فيها رف للتاريخ الأوروبي وتواريخ عالمية فقط لما سواه.",
              why="فرق الكلفة بين تقطيع وتنزيل عالمي هو الكلفة العملية لتلك الفجوة.")
    b.add(sec, "0 regional", en, ar)

    fam_ratio(b, sec, "global collections", S["space"].get("Global",0), "European collections", S["space"].get("Europe",0),
              "collections", "مجموعة")
    fam_gap(b, sec, "global collections", S["space"].get("Global",0), "European collections", S["space"].get("Europe",0))
    en = dict(title=f"The polar collections are {nf(S['space'].get('Arctic',0) + S['space'].get('Antarctic and Greenland',0))} in total",
              detail=f"Arctic {nf(S['space'].get('Arctic',0))} and Antarctic and Greenland {nf(S['space'].get('Antarctic and Greenland',0))}: "
                     f"{pct((S['space'].get('Arctic',0)+S['space'].get('Antarctic and Greenland',0))/n)} of the catalogue.",
              formula=f"{nf(S['space'].get('Arctic',0))} + {nf(S['space'].get('Antarctic and Greenland',0))} = "
                      f"{nf(S['space'].get('Arctic',0)+S['space'].get('Antarctic and Greenland',0))}",
              assumption="Polar tags are counted as published.",
              conclusion="The poles have more dedicated products than any region except Europe, which reflects where the observational gaps are.",
              analogy="More books about the poles than about any continent but Europe.",
              why="It shows the catalogue is shaped by scientific need, not by population.")
    ar = dict(title=f"المجموعات القطبية {nf(S['space'].get('Arctic',0) + S['space'].get('Antarctic and Greenland',0))} إجمالاً",
              detail=f"القطب الشمالي {nf(S['space'].get('Arctic',0))} والجنوبي وغرينلاند {nf(S['space'].get('Antarctic and Greenland',0))}: "
                     f"{pct((S['space'].get('Arctic',0)+S['space'].get('Antarctic and Greenland',0))/n)} من الفهرس.",
              formula=f"{nf(S['space'].get('Arctic',0))} + {nf(S['space'].get('Antarctic and Greenland',0))} = "
                      f"{nf(S['space'].get('Arctic',0)+S['space'].get('Antarctic and Greenland',0))}",
              assumption="الوسوم القطبية تُعدّ كما نُشرت.",
              conclusion="للقطبين منتجات مخصصة أكثر من أي منطقة سوى أوروبا، وهذا يعكس أين تقع الفجوات الرصدية.",
              analogy="كتب عن القطبين أكثر من أي قارة سوى أوروبا.",
              why="هذا يُظهر أن الفهرس يشكّله الاحتياج العلمي لا عدد السكان.")
    b.add(sec, str(S["space"].get("Arctic",0) + S["space"].get("Antarctic and Greenland",0)), en, ar)

    fam_derived(b, sec, "the share of collections that are global", "نصيب المجموعات العالمية", S["space"].get("Global",0) / n,
                "global collections", "المجموعات العالمية", "all collections", "كل المجموعات", unit_fmt=lambda v: pct(v))
    en = dict(title=f"{nf(n - S['bbox_full'])} collections are regional by their own bounding box",
              detail=f"{nf(n - S['bbox_full'])} of {n} have a longitude span under 350°, so a global query has to exclude them by box, "
                     f"not by tag.",
              formula=f"{n} − {nf(S['bbox_full'])} = {nf(n-S['bbox_full'])}",
              assumption="The first bbox of each record is used as the spatial footprint.",
              conclusion="Box filtering is the reliable way to select coverage; the tag is descriptive, the box is measurable.",
              analogy="Checking a map's edges instead of trusting its label.",
              why="Automated selection needs a measurable field, and the box is one.")
    ar = dict(title=f"{nf(n - S['bbox_full'])} مجموعة إقليمية بحسب صندوقها",
              detail=f"{nf(n - S['bbox_full'])} من {n} مداها الطولي أقل من ٣٥٠°، فالاستعلام العالمي يجب أن يستبعدها بالصندوق لا بالوسم.",
              formula=f"{n} − {nf(S['bbox_full'])} = {nf(n-S['bbox_full'])}",
              assumption="يُستخدم أول صندوق في كل سجل كبصمة مكانية.",
              conclusion="الترشيح بالصندوق هو الطريق الموثوق لاختيار التغطية؛ الوسم وصفي والصندوق قابل للقياس.",
              analogy="فحص حدود الخريطة بدل الوثوق بملصقها.",
              why="الاختيار الآلي يحتاج حقلاً قابلاً للقياس، والصندوق كذلك.")
    b.add(sec, str(n - S["bbox_full"]), en, ar)


def D(S, b):
    sec = "D"
    n = S["n"]
    lic = S["licence_rows"]
    fam_share(b, sec, "collections licensed CC-BY-4.0", lic.get("CC-BY-4.0", 0), n, 1, len(lic), "collections", "مجموعة")
    en = dict(title=f"{nf(lic.get('other',0))} collections carry the literal licence value 'other'",
              detail=f"{nf(lic.get('CC-BY-4.0',0))} collections are CC-BY-4.0 and {nf(lic.get('other',0))} are recorded as 'other'. "
                     f"'other' is not a licence: it says the field exists but names nothing, so reuse terms for those "
                     f"{pct(lic.get('other',0)/n)} of the catalogue cannot be established from the metadata.",
              formula=f"CC-BY-4.0 = {nf(lic.get('CC-BY-4.0',0))}; other = {nf(lic.get('other',0))}; other ÷ {n} = {pct(lic.get('other',0)/n)}",
              assumption="The licence string is taken as published; no separate licence page was fetched per collection.",
              conclusion=f"Only {pct(lic.get('CC-BY-4.0',0)/n)} of the catalogue states a named licence. The other {pct(lic.get('other',0)/n)} "
                         f"must be checked collection by collection before any redistribution, and this app does not assume they are open.",
              analogy="Two thirds of the books have a licence printed on the back; a third say 'see publisher'.",
              why="This is the difference between a dataset you can republish and one you can only read.")
    ar = dict(title=f"{nf(lic.get('other',0))} مجموعة تحمل قيمة الرخصة الحرفية «other»",
              detail=f"{nf(lic.get('CC-BY-4.0',0))} مجموعة برخصة CC-BY-4.0 و{nf(lic.get('other',0))} مسجلة كـ«other». و«other» ليست رخصة: "
                     f"تقول إن الحقل موجود ولا تسمّي شيئاً، فشروط إعادة الاستخدام لـ{pct(lic.get('other',0)/n)} من الفهرس لا تُثبت من البيانات الوصفية.",
              formula=f"CC-BY-4.0 = {nf(lic.get('CC-BY-4.0',0))}؛ other = {nf(lic.get('other',0))}؛ النسبة = {pct(lic.get('other',0)/n)}",
              assumption="سلسلة الرخصة كما نُشرت؛ ولم تُسحب صفحة رخصة لكل مجموعة.",
              conclusion=f"{pct(lic.get('CC-BY-4.0',0)/n)} فقط من الفهرس يسمّي رخصة. والـ{pct(lic.get('other',0)/n)} الأخرى يجب فحصها مجموعة "
                         f"مجموعة قبل أي إعادة نشر، والتطبيق لا يفترض أنها مفتوحة.",
              analogy="ثلثا الكتب عليها رخصة على الغلاف، والثلث يقول «راجع الناشر».",
              why="هذا الفرق بين مجموعة يمكن إعادة نشرها وأخرى يمكن قراءتها فقط.")
    b.add(sec, f"{nf(lic.get('other',0))} ({pct(lic.get('other',0)/n)})", en, ar)

    fam_hhi(b, sec, sum((v / n) ** 2 for v in lic.values()), len(lic), "the licence mix", "مزيج الرخص")
    fam_missing(b, sec, "the licence name", "اسم الرخصة", lic.get("other", 0), n,
                "'other' is present but names no licence, so it is treated as unnamed.",
                "«other» موجودة لكنها لا تسمّي رخصة، فتُعامل كغير مسمّاة.")
    en = dict(title=f"{nf(S['fair_ge90'])} collections score 90 or above on the catalogue's own FAIR score",
              detail=f"The cads:fair field runs from {S['fair']['lo']} to {S['fair']['hi']} with a median of {dec(S['fair']['median'],0)} and a mean of "
                     f"{dec(S['fair']['mean'],1)}; {nf(S['fair_ge90'])} collections are at 90 or above and {nf(S['fair_lt50'])} below 50.",
              formula=f"median(cads:fair) = {dec(S['fair']['median'],0)}; count(≥90) = {nf(S['fair_ge90'])}",
              assumption="The FAIR score is the publisher's own; its rubric was not inspected.",
              conclusion=f"Metadata quality is high by the publisher's own measure for {pct(S['fair_ge90']/n)} of collections, so the gaps found "
                         f"elsewhere are in the licence field, not in findability.",
              analogy="Most library cards are complete; a few lack the rights line.",
              why="It separates 'hard to find' from 'unclear whether usable', which need different work.")
    ar = dict(title=f"{nf(S['fair_ge90'])} مجموعة بدرجة ٩٠ أو أكثر في مقياس FAIR الخاص بالفهرس",
              detail=f"حقل cads:fair من {S['fair']['lo']} إلى {S['fair']['hi']} بوسيط {dec(S['fair']['median'],0)} ومتوسط {dec(S['fair']['mean'],1)}؛ "
                     f"و{nf(S['fair_ge90'])} مجموعة عند ٩٠ أو أعلى و{nf(S['fair_lt50'])} تحت ٥٠.",
              formula=f"وسيط(cads:fair) = {dec(S['fair']['median'],0)}؛ عدد(≥٩٠) = {nf(S['fair_ge90'])}",
              assumption="درجة FAIR من الناشر نفسه؛ ولم يُفحص معيارها.",
              conclusion=f"جودة البيانات الوصفية عالية بمقياس الناشر لـ{pct(S['fair_ge90']/n)} من المجموعات، فالفجوات الموجودة في حقل الرخصة لا في سهولة الوصول.",
              analogy="معظم بطاقات المكتبة مكتملة، وقليلها بلا سطر الحقوق.",
              why="هذا يفصل «صعب الإيجاد» عن «غير واضح الاستخدام»، وهما يحتاجان عملاً مختلفاً.")
    b.add(sec, nf(S["fair_ge90"]), en, ar)

    en = dict(title=f"{nf(S['fair_lt50'])} collections fall below 50 on FAIR",
              detail=f"The lowest score is {S['fair']['lo']} and {nf(S['fair_lt50'])} collections are under 50, against a median of "
                     f"{dec(S['fair']['median'],0)}: the tail is short but real.",
              formula=f"count(fair < 50) = {nf(S['fair_lt50'])}; min = {S['fair']['lo']}",
              assumption="Scores are used as published without rescaling.",
              conclusion="A handful of collections are poorly described, and they are the ones a discovery workflow will miss.",
              analogy="A few cards in the catalogue are barely filled in.",
              why="Low-metadata collections are invisible in a metadata-driven search, so they need naming.")
    ar = dict(title=f"{nf(S['fair_lt50'])} مجموعة تحت ٥٠ في FAIR",
              detail=f"أدنى درجة {S['fair']['lo']} و{nf(S['fair_lt50'])} مجموعة تحت ٥٠، مقابل وسيط {dec(S['fair']['median'],0)}: الذيل قصير لكنه حقيقي.",
              formula=f"عدد(fair < ٥٠) = {nf(S['fair_lt50'])}؛ الأدنى = {S['fair']['lo']}",
              assumption="الدرجات تُستخدم كما نُشرت دون إعادة قياس.",
              conclusion="قلة من المجموعات موصوفة وصفاً ضعيفاً، وهي التي سيفوتها أي بحث مبني على البيانات الوصفية.",
              analogy="بطاقات قليلة في الفهرس مكتملة بالكاد.",
              why="المجموعات ضعيفة الوصف غير مرئية في البحث الوصفي، فتحتاج تسمية.")
    b.add(sec, str(S["fair_lt50"]), en, ar)

    en = dict(title=f"{nf(S['sanity_status'].get('available',0))} collections were reported available at catalogue time",
              detail="Service state in the sanity field: " + ", ".join(f"{k} {v}" for k, v in S["sanity_status"].items()) + ".",
              formula=f"available = {nf(S['sanity_status'].get('available',0))}; down = {nf(S['sanity_status'].get('down',0))}; "
                      f"warning = {nf(S['sanity_status'].get('warning',0))}",
              assumption="The status is the catalogue's own check, captured when the API was read, not a live probe by this project.",
              conclusion=f"{nf(S['sanity_status'].get('down',0))} collections were down and {nf(S['sanity_status'].get('warning',0))} in warning at "
                         f"read time: availability is a per-collection property, not a catalogue-wide one.",
              analogy="A library where four shelves are roped off today.",
              why="A pipeline that assumes the whole catalogue is up will fail on those specific collections.")
    ar = dict(title=f"{nf(S['sanity_status'].get('available',0))} مجموعة كانت متاحة وقت قراءة الفهرس",
              detail="حالة الخدمة في حقل sanity: " + ", ".join(f"{k} {v}" for k, v in S["sanity_status"].items()) + ".",
              formula=f"متاحة = {nf(S['sanity_status'].get('available',0))}؛ متوقفة = {nf(S['sanity_status'].get('down',0))}؛ تحذير = {nf(S['sanity_status'].get('warning',0))}",
              assumption="الحالة من فحص الفهرس نفسه، ملتقطة عند قراءة الواجهة لا بفحص حي من هذا المشروع.",
              conclusion=f"{nf(S['sanity_status'].get('down',0))} مجموعة كانت متوقفة و{nf(S['sanity_status'].get('warning',0))} في تحذير وقت القراءة: "
                         f"التوافر صفة لكل مجموعة لا للفهرس كله.",
              analogy="مكتبة أربعة أرففها مغلقة اليوم بحبال.",
              why="خط معالجة يفترض أن الفهرس كله يعمل سيفشل عند تلك المجموعات بعينها.")
    b.add(sec, nf(S["sanity_status"].get("available",0)), en, ar)

    en = dict(title="The only asset in every record is a thumbnail",
              detail=f"All {n} records carry an assets block, and in every one the only entry is a thumbnail image with role 'thumbnail'. "
                     f"No data file, no download link and no size is published in the catalogue record.",
              formula=f"assets keys = {{'thumbnail': {n}}}; data assets = 0",
              assumption="An asset with role 'thumbnail' is an illustration, not a data file.",
              conclusion="The catalogue is a discovery layer only: it cannot be used to enumerate files or to estimate data volume.",
              analogy="A catalogue that shows each book's cover but no shelf number.",
              why="It sets the boundary of what this project can analyse: metadata, not data volume.")
    ar = dict(title="الأصل الوحيد في كل سجل صورة مصغرة",
              detail=f"كل السجلات الـ{n} تحمل كائن أصول، وفي كل واحد منها المدخل الوحيد صورة مصغرة بدور «thumbnail». ولا ملف بيانات ولا رابط "
                     f"تنزيل ولا حجم منشور في سجل الفهرس.",
              formula=f"مفاتيح الأصول = {{'thumbnail': {n}}}؛ أصول بيانات = ٠",
              assumption="الأصل بدور «thumbnail» صورة توضيحية لا ملف بيانات.",
              conclusion="الفهرس طبقة اكتشاف فقط: لا يصلح لتعداد الملفات ولا لتقدير حجم البيانات.",
              analogy="فهرس يعرض غلاف كل كتاب ولا رقم رف.",
              why="هذا يحدد حدود ما يمكن تحليله هنا: بيانات وصفية لا حجم بيانات.")
    b.add(sec, "148 thumbnails", en, ar)
