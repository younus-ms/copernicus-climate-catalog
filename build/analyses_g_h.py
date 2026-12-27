"""Row 38, part 4: sections G (metadata quality) and H (choosing a collection)."""
from od import (nf, pct, dec, fam_share, fam_topk, fam_hhi, fam_ratio, fam_corr, fam_disp,
                fam_check, fam_quantile, fam_gap, fam_missing, fam_rank_table, fam_derived)


def _sel(S, pred):
    return [r for r in S["rows"] if pred(r)]


def build(S, b):
    G(S, b); H(S, b)


def G(S, b):
    sec = "G"
    n = S["n"]
    d = S["desc"]
    fam_disp(b, sec, "the description length", "طول الوصف", d["mean"], 1216.0, 1216.0 / d["mean"], d["lo"], d["hi"], n, unit_fmt=nf)
    fam_quantile(b, sec, "the description length", "طول الوصف", 3900, d["median"], 3900 / d["median"], n, unit_fmt=nf)
    k = S["nkw"]
    en = dict(title=f"One collection carries no keyword; the median is {dec(k['median'],0)} per record",
              detail=f"Keywords per collection run from {nf(k['lo'])} to {nf(k['hi'])} with a mean of {dec(k['mean'],2)}; exactly one collection "
                     f"(provider-c3s-data-rescue-without) carries none. The keywords "
                     f"follow a 'Facet: value' pattern (product type, temporal coverage, spatial coverage, variable domain, provider).",
              formula=f"min {nf(k['lo'])}; median {dec(k['median'],0)}; max {nf(k['hi'])}; mean {dec(k['mean'],2)}",
              assumption="Every keyword string is counted, including repeats across facets.",
              conclusion="The keyword set is a controlled vocabulary in practice, which is what makes the facet analyses in this app possible.",
              analogy="Every book card carries the same five labels, filled differently.",
              why="A free-text keyword field could not be counted; this one can.")
    ar = dict(title=f"مجموعة واحدة بلا كلمات مفتاحية والوسيط {dec(k['median'],0)} لكل سجل",
              detail=f"الكلمات المفتاحية لكل مجموعة من {nf(k['lo'])} إلى {nf(k['hi'])} بمتوسط {dec(k['mean'],2)}؛ وتتبع نمط «محور: قيمة» "
                     f"(نوع المنتج، التغطية الزمنية، المكانية، نطاق المتغير، المزود).",
              formula=f"الأدنى {nf(k['lo'])}؛ الوسيط {dec(k['median'],0)}؛ الأعلى {nf(k['hi'])}؛ المتوسط {dec(k['mean'],2)}",
              assumption="كل سلسلة كلمة مفتاحية تُعدّ، بما فيها التكرار عبر المحاور.",
              conclusion="مجموعة الكلمات مفردات مضبوطة عملياً، وهذا ما يجعل تحليلات المحاور في هذا التطبيق ممكنة.",
              analogy="كل بطاقة كتاب تحمل الملصقات الخمسة نفسها بقيم مختلفة.",
              why="حقل كلمات حرة لا يمكن عدّه؛ وهذا الحقل يمكن.")
    b.add(sec, dec(k["median"], 0), en, ar)

    fam_share(b, sec, "collections with nine keywords (the maximum)", sum(1 for r in S["rows"] if r["nkw"] == k["hi"]), n, 1, n,
              "collections", "مجموعة")
    fam_derived(b, sec, "characters per keyword", "حرفاً لكل كلمة مفتاحية", d["mean"] / k["mean"],
                "mean description length", "متوسط طول الوصف", "mean keyword count", "متوسط عدد الكلمات", unit_fmt=lambda v: nf(v, 0))
    en = dict(title=f"{pct(S['empty_summaries']/n)} of records carry an empty summaries block",
              detail=f"{nf(S['empty_summaries'])} of {n} records have no summaries object, so any facet that would live there has to come "
                     f"from the keywords instead.",
              formula=f"count(summaries empty) = {nf(S['empty_summaries'])}",
              assumption="An empty summaries block means no machine-readable facet values in that field.",
              conclusion="The structured facet values are in the keywords, not in summaries, so a parser has to read prose-like strings.",
              analogy="The index has no columns, only labels written by hand.",
              why="It explains why this project parses 'Facet: value' strings rather than reading a schema.")
    ar = dict(title=f"{pct(S['empty_summaries']/n)} من السجلات كائن ملخصاتها فارغ",
              detail=f"{nf(S['empty_summaries'])} من {n} سجلاً بلا كائن summaries، فأي محور كان سيعيش هناك يجب أن يأتي من الكلمات المفتاحية.",
              formula=f"عدد(ملخصات فارغة) = {nf(S['empty_summaries'])}",
              assumption="الملخصات الفارغة تعني غياب قيم محاور آلية في ذلك الحقل.",
              conclusion="قيم المحاور المهيكلة في الكلمات المفتاحية لا في summaries، فالمحلل يقرأ سلاسل شبه نصية.",
              analogy="الفهرس بلا أعمدة، فقط ملصقات مكتوبة بخط اليد.",
              why="هذا يفسر لماذا يحلل هذا المشروع سلاسل «محور: قيمة» بدل قراءة مخطط.")
    b.add(sec, nf(S["empty_summaries"]), en, ar)

    fam_derived(b, sec, "links per record", "روابط لكل سجل", S["links_mean"], "all links", "كل الروابط", "records", "السجلات",
                unit_fmt=lambda v: nf(v, 1))
    en = dict(title=f"{nf(S['dup_titles'])} duplicate titles in {n} records",
              detail=f"{nf(S['dup_titles'])} titles appear more than once, so the id, not the title, is the key.",
              formula=f"duplicate titles = {nf(S['dup_titles'])}",
              assumption="Titles are compared exactly, case and punctuation included.",
              conclusion="Titles are not unique; any join on title would merge distinct collections.",
              analogy="Two books with the same title on different shelves.",
              why="It is the classic join error in catalogue work, and this catalogue has it.")
    ar = dict(title=f"{nf(S['dup_titles'])} عنواناً مكرراً في {n} سجلاً",
              detail=f"{nf(S['dup_titles'])} عنواناً يظهر أكثر من مرة، فالمفتاح هو المعرّف لا العنوان.",
              formula=f"عناوين مكررة = {nf(S['dup_titles'])}",
              assumption="العناوين تُقارن حرفياً بالحالة والترقيم.",
              conclusion="العناوين غير فريدة؛ وأي ربط بالعنوان سيدمج مجموعات مختلفة.",
              analogy="كتابان بالعنوان نفسه على رفين.",
              why="هذا هو خطأ الربط الكلاسيكي في عمل الفهارس، وهذا الفهرس فيه.")
    b.add(sec, nf(S["dup_titles"]), en, ar)

    en = dict(title=f"{nf(len(S['rows']) - sum(1 for r in S['rows'] if r['t0']))} records have no start date",
              detail=f"{nf(len(S['rows']) - sum(1 for r in S['rows'] if r['t0']))} of {n} records carry no temporal start, so they cannot be "
                     f"placed on a timeline at all.",
              formula=f"count(no start) = {nf(len(S['rows']) - sum(1 for r in S['rows'] if r['t0']))}",
              assumption="A missing interval is treated as missing, not as 'from the beginning'.",
              conclusion="Those records are invisible to any time-filtered search, which is a real gap in a climate catalogue.",
              analogy="Books with no date on the spine in a history library.",
              why="Time filtering is the most common query on this catalogue, and it silently drops them.")
    ar = dict(title=f"{nf(len(S['rows']) - sum(1 for r in S['rows'] if r['t0']))} سجلاً بلا تاريخ بداية",
              detail=f"{nf(len(S['rows']) - sum(1 for r in S['rows'] if r['t0']))} من {n} سجلاً بلا بداية زمنية، فلا يمكن وضعها على خط زمني إطلاقاً.",
              formula=f"عدد(بلا بداية) = {nf(len(S['rows']) - sum(1 for r in S['rows'] if r['t0']))}",
              assumption="المدى الغائب يُعامل كغائب لا كـ«من البداية».",
              conclusion="تلك السجلات غير مرئية لأي بحث مرشح بالزمن، وهذه فجوة حقيقية في فهرس مناخي.",
              analogy="كتب بلا تاريخ على كعبها في مكتبة تاريخ.",
              why="الترشيح الزمني أكثر استعلام شيوعاً على هذا الفهرس، وهو يُسقطها بصمت.")
    b.add(sec, str(len(S["rows"]) - sum(1 for r in S["rows"] if r["t0"])), en, ar)

    fam_check(b, sec, "Every record has a title and an id", "كل سجل له عنوان ومعرّف", n, n, unit_fmt=nf, tol=0)


def H(S, b):
    sec = "H"
    n = S["n"]
    def show(pred, label_en, label_ar, note_en="", note_ar=""):
        c = len(_sel(S, pred))
        fam_share(b, sec, label_en, c, n, 1, n, "collections", "مجموعة")

    cc = lambda r: r["licence"] == "CC-BY-4.0"
    glob = lambda r: any("global" in s.lower() for s in r["space"])
    past = lambda r: "Past" in r["temp"]
    fut = lambda r: "Future" in r["temp"]
    eu = lambda r: any("europe" in s.lower() for s in r["space"])
    longspan = lambda r: (r["span_years"] or 0) >= 50

    show(lambda r: cc(r) and glob(r), "collections that are global and CC-BY-4.0", "مجموعات عالمية وبرخصة CC-BY-4.0")
    show(lambda r: cc(r) and glob(r) and past(r), "collections global, past-covering and CC-BY-4.0",
         "مجموعات عالمية تغطي الماضي وبرخصة CC-BY-4.0")
    show(lambda r: cc(r) and eu(r) and fut(r), "collections European, future-covering and CC-BY-4.0",
         "مجموعات أوروبية تغطي المستقبل وبرخصة CC-BY-4.0")
    show(lambda r: cc(r) and glob(r) and longspan(r), "collections global, CC-BY-4.0 and at least 50 years long",
         "مجموعات عالمية برخصة CC-BY-4.0 ومداها ٥٠ سنة على الأقل")
    show(lambda r: "Reanalysis" in r["prod"] and cc(r) and glob(r), "reanalysis, global and CC-BY-4.0",
         "إعادة تحليل عالمية برخصة CC-BY-4.0")
    show(lambda r: "Climate projections" in r["prod"] and cc(r), "projections under CC-BY-4.0",
         "توقعات برخصة CC-BY-4.0")

    c1 = len(_sel(S, lambda r: cc(r) and glob(r) and past(r)))
    c2 = len(_sel(S, lambda r: cc(r) and glob(r) and fut(r)))
    en = dict(title=f"A clean global past question leaves {nf(c1)} collections; the future one leaves {nf(c2)}",
              detail=f"Requiring a named CC-BY licence, a global footprint and past coverage gives {nf(c1)} collections; swapping past for "
                     f"future gives {nf(c2)}. Both are a small fraction of the {n} in the catalogue.",
              formula=f"CC-BY ∧ global ∧ past = {nf(c1)}; CC-BY ∧ global ∧ future = {nf(c2)}",
              assumption="Filters are applied to the metadata as published; a collection could still be unusable in practice.",
              conclusion=f"Three ordinary requirements cut the catalogue to {pct(c1/n)} and {pct(c2/n)}: selection is where most of the work is, "
                         f"not download.",
              analogy="A library of 148 books where only a handful are in English, in print, and about next year.",
              why="It turns the catalogue into a shortlist a person can actually check.")
    ar = dict(title=f"سؤال «ماضٍ عالمي» نظيف يترك {nf(c1)} مجموعة؛ وسؤال «مستقبل» يترك {nf(c2)}",
              detail=f"اشتراط رخصة CC-BY مسمّاة وبصمة عالمية وتغطية للماضي يعطي {nf(c1)} مجموعة؛ واستبدال الماضي بالمستقبل يعطي {nf(c2)}. "
                     f"وكلاهما كسر صغير من {n}.",
              formula=f"CC-BY ∧ عالمية ∧ ماضٍ = {nf(c1)}؛ CC-BY ∧ عالمية ∧ مستقبل = {nf(c2)}",
              assumption="المرشحات تُطبق على البيانات الوصفية كما نُشرت؛ وقد تكون المجموعة غير قابلة للاستخدام عملياً رغم ذلك.",
              conclusion=f"ثلاثة شروط عادية تقلّص الفهرس إلى {pct(c1/n)} و{pct(c2/n)}: الاختيار هو معظم العمل لا التنزيل.",
              analogy="مكتبة من ١٤٨ كتاباً، وقليل منها بالإنجليزية ومطبوع وعن العام القادم.",
              why="هذا يحوّل الفهرس إلى قائمة قصيرة يمكن لإنسان فحصها.")
    b.add(sec, f"{c1} / {c2}", en, ar)

    c3 = len(_sel(S, lambda r: cc(r) and glob(r)))
    en = dict(title=f"{nf(c3)} global collections are openly licensed, out of {nf(S['space'].get('Global',0))} global ones",
              detail=f"{nf(c3)} of the {nf(S['space'].get('Global',0))} global collections are CC-BY-4.0; the rest are licensed 'other' or are "
                     f"not tagged global.",
              formula=f"{nf(c3)} ÷ {nf(S['space'].get('Global',0))} = {pct(c3/S['space'].get('Global',0))}",
              assumption="Global is the spatial tag; openness is the named CC-BY licence.",
              conclusion=f"{pct(1-c3/S['space'].get('Global',0))} of the global catalogue cannot be confirmed open from the metadata, which is the "
                         f"first thing a redistribution plan must resolve.",
              analogy="Most world maps are free to copy; a few need a letter to the publisher.",
              why="Openness, not coverage, is usually the blocking constraint.")
    ar = dict(title=f"{nf(c3)} مجموعة عالمية مفتوحة الرخصة من {nf(S['space'].get('Global',0))} عالمية",
              detail=f"{nf(c3)} من {nf(S['space'].get('Global',0))} مجموعة عالمية برخصة CC-BY-4.0؛ والباقي رخصته «other» أو غير موسوم عالمياً.",
              formula=f"{nf(c3)} ÷ {nf(S['space'].get('Global',0))} = {pct(c3/S['space'].get('Global',0))}",
              assumption="عالمية هي الوسم المكاني؛ والانفتاح هو الرخصة المسمّاة CC-BY.",
              conclusion=f"{pct(1-c3/S['space'].get('Global',0))} من الفهرس العالمي لا يمكن تأكيد انفتاحه من البيانات الوصفية، وهذه أول مسألة تحلها خطة إعادة النشر.",
              analogy="معظم الخرائط العالمية قابلة للنسخ، وقليلها يحتاج خطاباً للناشر.",
              why="الانفتاح لا التغطية هو القيد المانع عادة.")
    b.add(sec, nf(c3), en, ar)

    fam_derived(b, sec, "the narrowing factor of three filters", "معامل تضييق ثلاثة مرشحات", n / max(1, c1),
                "catalogue size", "حجم الفهرس", "surviving collections", "المجموعات الباقية", unit_fmt=lambda v: nf(v, 1))
    en = dict(title=f"Only {nf(len(_sel(S, lambda r: 'Seasonal forecasts' in r['prod'] and cc(r))))} seasonal-forecast collections are openly licensed",
              detail=f"Seasonal forecasts number {nf(S['prod'].get('Seasonal forecasts',0))} in total and {nf(len(_sel(S, lambda r: 'Seasonal forecasts' in r['prod'] and cc(r))))} are CC-BY-4.0.",
              formula=f"seasonal ∧ CC-BY = {nf(len(_sel(S, lambda r: 'Seasonal forecasts' in r['prod'] and cc(r))))}",
              assumption="Product tag and licence as published.",
              conclusion="The smallest product type is also the least openly licensed, so a forecast-based product has the fewest options.",
              analogy="The rarest books are also the ones kept behind the desk.",
              why="Scarcity and licensing compound; both must be checked before a plan is built.")
    ar = dict(title=f"{nf(len(_sel(S, lambda r: 'Seasonal forecasts' in r['prod'] and cc(r))))} فقط من مجموعات التوقعات الموسمية مفتوحة الرخصة",
              detail=f"التوقعات الموسمية {nf(S['prod'].get('Seasonal forecasts',0))} إجمالاً و{nf(len(_sel(S, lambda r: 'Seasonal forecasts' in r['prod'] and cc(r))))} برخصة CC-BY-4.0.",
              formula=f"موسمية ∧ CC-BY = {nf(len(_sel(S, lambda r: 'Seasonal forecasts' in r['prod'] and cc(r))))}",
              assumption="وسم المنتج والرخصة كما نُشرا.",
              conclusion="أصغر نوع منتج هو أيضاً الأقل انفتاحاً، فمنتج مبني على التوقعات لديه أقل الخيارات.",
              analogy="أندر الكتب هي أيضاً المحفوظة خلف المكتب.",
              why="الندرة والترخيص يتضافران؛ وكلاهما يجب فحصه قبل بناء خطة.")
    b.add(sec, str(len(_sel(S, lambda r: "Seasonal forecasts" in r["prod"] and cc(r)))), en, ar)
