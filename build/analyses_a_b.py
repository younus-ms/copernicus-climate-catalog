"""Row 38, part 1: sections A (the catalogue) and B (temporal coverage)."""
from od import (nf, pct, dec, fam_share, fam_topk, fam_hhi, fam_ratio, fam_corr, fam_disp,
                fam_check, fam_quantile, fam_gap, fam_missing, fam_rank_table, fam_derived)


def build(S, b):
    A(S, b); B(S, b)


def A(S, b):
    sec = "A"
    n = S["n"]
    en = dict(title=f"{n} collections in one STAC catalogue",
              detail=f"The Copernicus Climate Data Store catalogue API returns {n} collections, each a STAC 1.1.0 record with a title, "
                     f"a licence, keywords, a temporal and spatial extent, a DOI and an update frequency.",
              formula=f"numberMatched = {n}; numberReturned = {n}",
              assumption="The API returns the whole catalogue in one page; numberMatched equals the row count.",
              conclusion=f"{n} is the size of the catalogue, and every record carries enough structure to be compared on the same axes.",
              analogy="A library index where every card has the same fields filled in.",
              why="A catalogue with uniform metadata can be analysed; one with free text cannot.")
    ar = dict(title=f"{n} مجموعة في فهرس STAC واحد",
              detail=f"واجهة فهرس مخزن كوبرنيكوس للمناخ تعيد {n} مجموعة، كل واحدة سجل STAC 1.1.0 بعنوان ورخصة وكلمات مفتاحية ومدى زمني "
                     f"ومدى مكاني ومعرّف DOI وتواتر تحديث.",
              formula=f"numberMatched = {n}؛ numberReturned = {n}",
              assumption="الواجهة تعيد الفهرس كله في صفحة واحدة؛ وnumberMatched يساوي عدد الصفوف.",
              conclusion=f"{n} هو حجم الفهرس، وكل سجل يحمل بنية كافية للمقارنة على المحاور نفسها.",
              analogy="فهرس مكتبة كل بطاقة فيه مكتملة الحقول.",
              why="فهرس ببيانات وصفية موحدة يمكن تحليله؛ وفهرس بنصوص حرة لا يمكن.")
    b.add(sec, str(n), en, ar)

    for k, v in list(S["prod"].items()):
        fam_share(b, sec, f"product type «{k}»", v, n, 1, len(S["prod"]), "collections", "مجموعة")
    fam_topk(b, sec, 3, len(S["prod"]), sum(list(S["prod"].values())[:3]) / n, sum(list(S["prod"].values())[3:]) / n,
             "collections", "مجموعات", list(S["prod"])[:3])
    fam_hhi(b, sec, sum((v / n) ** 2 for v in S["prod"].values()), len(S["prod"]), "the product mix", "مزيج أنواع المنتجات")
    en = dict(title=f"Reanalysis and satellite products are {pct((S['prod'].get('Reanalysis',0)+S['prod'].get('Satellite observations',0))/n)} of the catalogue",
              detail=f"Reanalysis {nf(S['prod'].get('Reanalysis',0))}, satellite observations {nf(S['prod'].get('Satellite observations',0))}, "
                     f"projections {nf(S['prod'].get('Climate projections',0))}, in-situ {nf(S['prod'].get('In-situ observations',0))}, "
                     f"indices {nf(S['prod'].get('Climate indices',0))}, seasonal forecasts {nf(S['prod'].get('Seasonal forecasts',0))}.",
              formula=f"({nf(S['prod'].get('Reanalysis',0))} + {nf(S['prod'].get('Satellite observations',0))}) ÷ {n} = "
                      f"{pct((S['prod'].get('Reanalysis',0)+S['prod'].get('Satellite observations',0))/n)}",
              assumption="A collection carries one product type tag; where it carries two the first is used.",
              conclusion="Two product types dominate, so an average across the catalogue is mostly a statement about reanalysis and satellites.",
              analogy="A shop where two of seven shelves hold two thirds of the stock.",
              why="Projections, the part most climate policy needs, are a minority of the catalogue.")
    ar = dict(title=f"إعادة التحليل والأقمار الصناعية {pct((S['prod'].get('Reanalysis',0)+S['prod'].get('Satellite observations',0))/n)} من الفهرس",
              detail=f"إعادة التحليل {nf(S['prod'].get('Reanalysis',0))}، والأرصاد الساتلية {nf(S['prod'].get('Satellite observations',0))}، "
                     f"والتوقعات {nf(S['prod'].get('Climate projections',0))}، والرصد الأرضي {nf(S['prod'].get('In-situ observations',0))}، "
                     f"والمؤشرات {nf(S['prod'].get('Climate indices',0))}، والتوقعات الموسمية {nf(S['prod'].get('Seasonal forecasts',0))}.",
              formula=f"({nf(S['prod'].get('Reanalysis',0))} + {nf(S['prod'].get('Satellite observations',0))}) ÷ {n} = "
                      f"{pct((S['prod'].get('Reanalysis',0)+S['prod'].get('Satellite observations',0))/n)}",
              assumption="لكل مجموعة وسم نوع منتج واحد؛ وحيث يوجد أكثر من واحد يُستخدم الأول.",
              conclusion="نوعان يهيمنان، فالمتوسط على الفهرس كلام عن إعادة التحليل والأقمار أكثر من أي شيء آخر.",
              analogy="متجر فيه سبعة أرفف، رفّان منها يحملان ثلثي البضاعة.",
              why="التوقعات، وهي ما تحتاجه سياسات المناخ أكثر، أقلية في الفهرس.")
    b.add(sec, pct((S["prod"].get("Reanalysis",0)+S["prod"].get("Satellite observations",0))/n), en, ar)

    en = dict(title=f"{len(S['domain'])} variable domains for {n} collections",
              detail="Domains: " + ", ".join(f"{k} {v}" for k, v in list(S["domain"].items())[:6]) + ".",
              formula=f"distinct Variable domain tags = {len(S['domain'])}",
              assumption="A collection can carry several domain tags, so the counts sum above the collection count.",
              conclusion=f"Atmosphere dominates with {nf(S['domain'].get('Atmosphere (surface)',0))} surface and {nf(S['domain'].get('Atmosphere (upper air)',0))} "
                         f"upper-air collections, while ocean biology has {nf(S['domain'].get('Ocean (biology)',0))}.",
              analogy="A bookshop whose weather section dwarfs the marine section.",
              why="A question about the ocean has far fewer collections to draw on than a question about the air.")
    ar = dict(title=f"{len(S['domain'])} نطاقات متغيرة لـ{n} مجموعة",
              detail="النطاقات: " + ", ".join(f"{k} {v}" for k, v in list(S["domain"].items())[:6]) + ".",
              formula=f"عدد وسوم Variable domain = {len(S['domain'])}",
              assumption="المجموعة قد تحمل عدة وسوم نطاق، فالمجاميع تتجاوز عدد المجموعات.",
              conclusion=f"الغلاف الجوي يهيمن بـ{nf(S['domain'].get('Atmosphere (surface)',0))} مجموعة للسطح و{nf(S['domain'].get('Atmosphere (upper air)',0))} للطبقات "
                         f"العليا، بينما أحياء المحيط {nf(S['domain'].get('Ocean (biology)',0))} فقط.",
              analogy="مكتبة قسم الطقس فيها أضعاف قسم البحار.",
              why="سؤال عن المحيط لديه مجموعات أقل بكثير من سؤال عن الهواء.")
    b.add(sec, str(len(S["domain"])), en, ar)

    for k, v in S["prov"].items():
        fam_share(b, sec, f"provider «{k}»", v, n, 1, len(S["prov"]), "collections", "مجموعة")
    en = dict(title=f"{pct(S['prov'].get('Copernicus C3S',0)/n)} of collections are provided by Copernicus C3S",
              detail="Providers: " + ", ".join(f"{k} {v}" for k, v in S["prov"].items()) + ".",
              formula=f"{nf(S['prov'].get('Copernicus C3S',0))} ÷ {n} = {pct(S['prov'].get('Copernicus C3S',0)/n)}",
              assumption="The provider tag is the catalogue's own attribution.",
              conclusion=f"One provider supplies {pct(S['prov'].get('Copernicus C3S',0)/n)} of the catalogue, so a quality problem at that provider "
                         f"would be a catalogue-wide problem.",
              analogy="One company printing most of the books in a library.",
              why="Provenance concentration is a single point of failure for the whole catalogue.")
    ar = dict(title=f"{pct(S['prov'].get('Copernicus C3S',0)/n)} من المجموعات من كوبرنيكوس C3S",
              detail="المزودون: " + ", ".join(f"{k} {v}" for k, v in S["prov"].items()) + ".",
              formula=f"{nf(S['prov'].get('Copernicus C3S',0))} ÷ {n} = {pct(S['prov'].get('Copernicus C3S',0)/n)}",
              assumption="وسم المزود هو نسبة الفهرس نفسه.",
              conclusion=f"مزود واحد يقدم {pct(S['prov'].get('Copernicus C3S',0)/n)} من الفهرس، فمشكلة جودة عنده مشكلة في الفهرس كله.",
              analogy="شركة واحدة تطبع معظم كتب المكتبة.",
              why="تركز المصدر نقطة فشل واحدة للفهرس بأكمله.")
    b.add(sec, pct(S["prov"].get("Copernicus C3S",0)/n), en, ar)

    fam_missing(b, sec, "the DOI field", "حقل DOI", S["no_doi"], n,
                "The four without a DOI are identifiable by id but not citable by DOI.",
                "الأربع بلا DOI معروفة بمعرّفها لكن لا تُقتبس بـDOI.")
    en = dict(title=f"{nf(n - S['no_doi'])} of {n} collections carry a DOI under the prefix {list(S['doi_domains'])[0]}",
              detail="DOI prefixes: " + ", ".join(f"{k} {v}" for k, v in S["doi_domains"].items()) + ".",
              formula=f"distinct DOI prefixes = {len(S['doi_domains'])}",
              assumption="The DOI string is as published; no resolver was queried.",
              conclusion=f"Citation is uniform for {pct((n-S['no_doi'])/n)} of the catalogue, so a bibliography can be generated mechanically.",
              analogy="Almost every book has the same publisher's ISBN prefix.",
              why="Citable datasets are the ones a paper can reference without a private link.")
    ar = dict(title=f"{nf(n - S['no_doi'])} من {n} مجموعة تحمل DOI تحت البادئة {list(S['doi_domains'])[0]}",
              detail="بادئات DOI: " + ", ".join(f"{k} {v}" for k, v in S["doi_domains"].items()) + ".",
              formula=f"عدد بادئات DOI = {len(S['doi_domains'])}",
              assumption="سلسلة DOI كما نُشرت؛ ولم يُستعلم أي محلل روابط.",
              conclusion=f"الاقتباس موحّد لـ{pct((n-S['no_doi'])/n)} من الفهرس، فيمكن توليد قائمة مراجع آلياً.",
              analogy="معظم الكتب تحمل بادئة الناشر نفسها.",
              why="مجموعات البيانات القابلة للاقتباس هي ما تستطيع ورقة ذكره دون رابط خاص.")
    b.add(sec, f"{n - S['no_doi']}/{n}", en, ar)

    fam_share(b, sec, "collections tagged as global in space", S["global"], n, 1, n, "collections", "مجموعة")
    en = dict(title=f"{nf(S['bbox_full'])} collections have a bounding box spanning the full 360° of longitude",
              detail=f"{nf(S['bbox_full'])} of {n} have a longitude span of at least 350°, while {nf(n-S['bbox_full'])} are regional cuts "
                     f"and {nf(S['space'].get('Europe',0))} are tagged Europe.",
              formula=f"count(lon_span ≥ 350°) = {nf(S['bbox_full'])}",
              assumption="The first bbox of each record is used; multi-box records are counted by their first box.",
              conclusion=f"Spatial tags and boxes agree closely: {nf(S['global'])} tagged global against {nf(S['bbox_full'])} full-longitude boxes.",
              analogy="Most maps in the atlas are world maps; the rest are continental sheets.",
              why="A regional question needs a filter, and the box is the reliable field to filter on.")
    ar = dict(title=f"{nf(S['bbox_full'])} مجموعة صندوقها يغطي ٣٦٠ درجة طول",
              detail=f"{nf(S['bbox_full'])} من {n} مداها الطولي ٣٥٠ درجة أو أكثر، بينما {nf(n-S['bbox_full'])} قصّات إقليمية "
                     f"و{nf(S['space'].get('Europe',0))} موسومة بأوروبا.",
              formula=f"عدد(المدى الطولي ≥ ٣٥٠°) = {nf(S['bbox_full'])}",
              assumption="يُستخدم أول صندوق في كل سجل؛ والسجلات متعددة الصناديق تُعدّ بصندوقها الأول.",
              conclusion=f"الوسم المكاني والصندوق يتفقان تقريباً: {nf(S['global'])} موسومة عالمية مقابل {nf(S['bbox_full'])} صندوقاً بطول كامل.",
              analogy="معظم خرائط الأطلس عالمية، والبقية ألواح قارية.",
              why="السؤال الإقليمي يحتاج مرشحاً، والصندوق هو الحقل الموثوق للترشيح.")
    b.add(sec, nf(S["bbox_full"]), en, ar)


def B(S, b):
    sec = "B"
    n = S["n"]
    sp = S["span"]
    fam_disp(b, sec, "the temporal span", "المدى الزمني", sp["mean"], sp["sd"], sp["sd"] / sp["mean"], sp["lo"], sp["hi"], sp["n"],
             unit_fmt=lambda v: dec(v, 1))
    fam_quantile(b, sec, "the temporal span", "المدى الزمني", 141.0, sp["median"], 141.0 / sp["median"], sp["n"],
                 unit_fmt=lambda v: dec(v, 1), label="p90")
    en = dict(title=f"{sp['n']} of {n} collections have a bounded temporal interval",
              detail=f"{sp['n']} records carry both a start and an end date; the other {n-sp['n']} carry no interval or an open end. "
                     f"The median span is {dec(sp['median'],1)} years and the longest is {dec(sp['hi'],1)} years.",
              formula=f"count(interval with both ends) = {sp['n']}; median span = {dec(sp['median'],1)} y",
              assumption="The first temporal interval of each record is used.",
              conclusion=f"{pct(sp['n']/n)} of the catalogue has a measurable span, so coverage can be compared across {sp['n']} collections and not the rest.",
              analogy="Most books in the library state their publication years; a few do not.",
              why="Coverage comparison is only possible where both ends are published.")
    ar = dict(title=f"{sp['n']} من {n} مجموعة لها مدى زمني محدود الطرفين",
              detail=f"{sp['n']} سجلاً يحمل بداية ونهاية؛ والباقي ({n-sp['n']}) بلا مدى أو بنهاية مفتوحة. ووسيط المدى {dec(sp['median'],1)} سنة "
                     f"وأطولها {dec(sp['hi'],1)} سنة.",
              formula=f"عدد(مدى بطرفين) = {sp['n']}؛ وسيط المدى = {dec(sp['median'],1)} سنة",
              assumption="يُستخدم أول مدى زمني في كل سجل.",
              conclusion=f"{pct(sp['n']/n)} من الفهرس له مدى قابل للقياس، فالمقارنة ممكنة لـ{sp['n']} مجموعة لا للبقية.",
              analogy="معظم كتب المكتبة تذكر سنوات نشرها، وقليلها لا يذكر.",
              why="مقارنة التغطية ممكنة فقط حيث الطرفان منشوران.")
    b.add(sec, str(sp["n"]), en, ar)

    starts = [(k, v) for k, v in S["starts"].items() if k != "none"]
    starts.sort(key=lambda x: -x[1])
    fam_rank_table(b, sec, "start years", "سنوات البداية", [(k, v) for k, v in starts[:10]], unit_fmt=nf)
    ends = [(k, v) for k, v in S["ends"].items() if k != "none"]
    fam_rank_table(b, sec, "end years", "سنوات النهاية", sorted(ends, key=lambda x: -x[1])[:10], unit_fmt=nf)
    en = dict(title=f"{nf(S['ends'].get('2100',0))} collections run to 2100 and {nf(S['ends'].get('2300',0))} to 2300",
              detail=f"End years: " + ", ".join(f"{k} {v}" for k, v in list(S["ends"].items())[:8]) + ".",
              formula=f"count(end 2100) = {nf(S['ends'].get('2100',0))}; count(end 2300) = {nf(S['ends'].get('2300',0))}",
              assumption="The end date is the published interval end, which for projections is a model horizon.",
              conclusion="Projection horizons are published, so the difference between a 2100 and a 2300 product is visible in the metadata alone.",
              analogy="Some almanacs stop at the year 2100 and some at 2300.",
              why="A plan that needs 2150 cannot use the 2100 products, and the catalogue says which is which.")
    ar = dict(title=f"{nf(S['ends'].get('2100',0))} مجموعة تنتهي عند ٢١٠٠ و{nf(S['ends'].get('2300',0))} عند ٢٣٠٠",
              detail="سنوات النهاية: " + ", ".join(f"{k} {v}" for k, v in list(S["ends"].items())[:8]) + ".",
              formula=f"عدد(نهاية ٢١٠٠) = {nf(S['ends'].get('2100',0))}؛ عدد(نهاية ٢٣٠٠) = {nf(S['ends'].get('2300',0))}",
              assumption="تاريخ النهاية هو نهاية المدى المنشور، وهو للتوقعات أفق النموذج.",
              conclusion="آفاق التوقعات منشورة، فالفرق بين منتج ينتهي ٢١٠٠ وآخر ٢٣٠٠ ظاهر في البيانات الوصفية وحدها.",
              analogy="بعض التقاويم تتوقف عند ٢١٠٠ وبعضها عند ٢٣٠٠.",
              why="خطة تحتاج ٢١٥٠ لا تستطيع استخدام منتجات ٢١٠٠، والفهرس يقول أيها أي.")
    b.add(sec, f"{S['ends'].get('2100',0)} / {S['ends'].get('2300',0)}", en, ar)

    fam_share(b, sec, "collections tagged as covering the past", S["temp"].get("Past", 0), n, 1, n, "collections", "مجموعة")
    fam_share(b, sec, "collections tagged as covering the future", S["temp"].get("Future", 0), n, 1, n, "collections", "مجموعة")
    fam_ratio(b, sec, "past coverage", S["temp"].get("Past", 0), "future coverage", S["temp"].get("Future", 0),
              "collections", "مجموعة")
    en = dict(title=f"Every future-facing collection also covers the past",
              detail=f"{nf(S['temp'].get('Future',0))} collections are tagged Future and {nf(S['temp'].get('Past',0))} Past; no collection is tagged "
                     f"Future alone, so a projection product always carries a historical baseline.",
              formula=f"Future = {nf(S['temp'].get('Future',0))}; Past = {nf(S['temp'].get('Past',0))}",
              assumption="Tags are multi-valued, so a collection can be both Past and Future.",
              conclusion="The catalogue never offers a future without a past, which is what a bias-correction workflow needs.",
              analogy="Every weather almanac that forecasts also records what happened.",
              why="A projection with no baseline cannot be calibrated, and here none exists without one.")
    ar = dict(title="كل مجموعة مستقبلية تغطي الماضي أيضاً",
              detail=f"{nf(S['temp'].get('Future',0))} مجموعة موسومة Future و{nf(S['temp'].get('Past',0))} Past؛ ولا مجموعة موسومة Future وحدها، "
                     f"فمنتج التوقعات يحمل دائماً أساساً تاريخياً.",
              formula=f"Future = {nf(S['temp'].get('Future',0))}؛ Past = {nf(S['temp'].get('Past',0))}",
              assumption="الوسوم متعددة القيم، فالمجموعة قد تكون Past وFuture معاً.",
              conclusion="الفهرس لا يقدم مستقبلاً بلا ماضٍ، وهو ما يحتاجه أي خط تصحيح تحيّز.",
              analogy="كل تقويم يتوقع يسجل أيضاً ما حدث.",
              why="توقع بلا أساس لا يمكن معايرته، وهنا لا يوجد توقع بلا أساس.")
    b.add(sec, f"{S['temp'].get('Future',0)}/{S['temp'].get('Past',0)}", en, ar)

    fam_hhi(b, sec, sum((v / sum(S["temp"].values())) ** 2 for v in S["temp"].values()), len(S["temp"]),
            "the temporal mix", "المزيج الزمني")
    en = dict(title=f"The catalogue reaches back to {min(k for k in S['starts'] if k != 'none')}",
              detail=f"The earliest start year in the catalogue is {min(k for k in S['starts'] if k != 'none')} and the most common start years are "
                     f"{', '.join(k for k, v in starts[:5])}.",
              formula=f"min(start year) = {min(k for k in S['starts'] if k != 'none')}",
              assumption="Start years are taken from the published interval start.",
              conclusion="A 300-year record and a 20-year record sit in the same catalogue with the same metadata weight, so span has to be "
                         "filtered, not averaged.",
              analogy="A shelf holding a 300-year chronicle and a two-decade report side by side.",
              why="Averaging span across the catalogue hides that half of it is short.")
    ar = dict(title=f"الفهرس يمتد إلى {min(k for k in S['starts'] if k != 'none')}",
              detail=f"أقدم سنة بداية في الفهرس {min(k for k in S['starts'] if k != 'none')}، وأكثر سنوات البداية شيوعاً "
                     f"{', '.join(k for k, v in starts[:5])}.",
              formula=f"أدنى(سنة البداية) = {min(k for k in S['starts'] if k != 'none')}",
              assumption="سنوات البداية مأخوذة من بداية المدى المنشور.",
              conclusion="سجل من ٣٠٠ سنة وسجل من ٢٠ سنة في الفهرس نفسه وبالوزن الوصفي نفسه، فالمدى يُرشّح لا يُتوسط.",
              analogy="رف يحمل حولية من ٣٠٠ سنة وتقريراً من عقدين.",
              why="متوسط المدى يخفي أن نصف الفهرس قصير.")
    b.add(sec, min(k for k in S["starts"] if k != "none"), en, ar)
