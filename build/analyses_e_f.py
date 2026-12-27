"""Row 38, part 3: sections E (products and providers) and F (maintenance)."""
from od import (nf, pct, dec, fam_share, fam_topk, fam_hhi, fam_ratio, fam_corr, fam_disp,
                fam_check, fam_quantile, fam_gap, fam_missing, fam_rank_table, fam_derived)


def build(S, b):
    E(S, b); F(S, b)


def E(S, b):
    sec = "E"
    n = S["n"]
    pd_ = S["prod_detail"]
    for k in ["Reanalysis", "Satellite observations", "Climate projections", "In-situ observations", "Climate indices", "Seasonal forecasts"]:
        d = pd_.get(k)
        if not d: continue
        en = dict(title=f"{k}: {nf(d['n'])} collections, median span {dec(d['median_span'],1)} years",
                  detail=f"{k} holds {nf(d['n'])} collections ({pct(d['n']/n)}), with a median temporal span of "
                         f"{dec(d['median_span'],1)} years; {nf(d['glob'])} are global and {nf(d['eu'])} are European cuts.",
                  formula=f"{nf(d['n'])} ÷ {n} = {pct(d['n']/n)}; median span {dec(d['median_span'],1)} y",
                  assumption="A collection is counted once per product tag it carries.",
                  conclusion=f"{k} collections are {dec(d['n']/n*100,1)}% of the catalogue and run for {dec(d['median_span'],1)} years at the "
                             f"median, so their coverage is {'long' if d['median_span'] > 60 else 'short'} relative to the catalogue median of "
                             f"{dec(S['span']['median'],1)}.",
                  analogy=f"A shelf of {nf(d['n'])} books averaging {dec(d['median_span'],0)} years of history each.",
                  why="It tells a user what to expect before filtering: the type decides the span more than the collection does.")
        ar = dict(title=f"{k}: {nf(d['n'])} مجموعة ووسيط مدى {dec(d['median_span'],1)} سنة",
                  detail=f"{k} تحمل {nf(d['n'])} مجموعة ({pct(d['n']/n)}) بوسيط مدى زمني {dec(d['median_span'],1)} سنة؛ منها {nf(d['glob'])} عالمية "
                         f"و{nf(d['eu'])} قصّة أوروبية.",
                  formula=f"{nf(d['n'])} ÷ {n} = {pct(d['n']/n)}؛ وسيط المدى {dec(d['median_span'],1)} سنة",
                  assumption="المجموعة تُعدّ مرة لكل وسم منتج تحمله.",
                  conclusion=f"مجموعات {k} تمثل {dec(d['n']/n*100,1)}٪ من الفهرس وتمتد {dec(d['median_span'],1)} سنة عند الوسيط، فمداها "
                             f"{'طويل' if d['median_span'] > 60 else 'قصير'} مقابل وسيط الفهرس {dec(S['span']['median'],1)}.",
                  analogy=f"رف فيه {nf(d['n'])} كتاباً بمتوسط {dec(d['median_span'],0)} سنة تاريخ لكل منها.",
                  why="هذا يقول للمستخدم ما يتوقعه قبل الترشيح: النوع يحدد المدى أكثر من المجموعة.")
        b.add(sec, f"{nf(d['n'])} / {dec(d['median_span'],1)} y", en, ar)

    fam_ratio(b, sec, "climate indices", pd_["Climate indices"]["median_span"], "seasonal forecasts", pd_["Seasonal forecasts"]["median_span"],
              "median span years", "وسيط المدى بالسنوات", fmt=lambda v: dec(v, 1))
    fam_ratio(b, sec, "climate projections", pd_["Climate projections"]["median_span"], "satellite observations",
              pd_["Satellite observations"]["median_span"], "median span years", "وسيط المدى بالسنوات", fmt=lambda v: dec(v, 1))
    en = dict(title=f"Satellite collections are the most global: {pct(pd_['Satellite observations']['glob']/pd_['Satellite observations']['n'])} are worldwide",
              detail=f"Global share by type: satellite {pct(pd_['Satellite observations']['glob']/pd_['Satellite observations']['n'])}, "
                     f"reanalysis {pct(pd_['Reanalysis']['glob']/pd_['Reanalysis']['n'])}, projections "
                     f"{pct(pd_['Climate projections']['glob']/pd_['Climate projections']['n'])}, in-situ "
                     f"{pct(pd_['In-situ observations']['glob']/pd_['In-situ observations']['n'])}.",
              formula=f"{nf(pd_['Satellite observations']['glob'])} ÷ {nf(pd_['Satellite observations']['n'])} = "
                      f"{pct(pd_['Satellite observations']['glob']/pd_['Satellite observations']['n'])}",
              assumption="Global means the collection carries a Global spatial tag.",
              conclusion=f"Projections are half global and half European, while satellites are almost entirely global: the type predicts the "
                         f"spatial footprint.",
              analogy="Satellites see the whole planet; projections are often run for one continent.",
              why="A user wanting a non-European regional cut is better served by a satellite or reanalysis product.")
    ar = dict(title=f"المجموعات الساتلية هي الأكثر عالمية: {pct(pd_['Satellite observations']['glob']/pd_['Satellite observations']['n'])} منها عالمية",
              detail=f"نصيب العالمية حسب النوع: ساتلي {pct(pd_['Satellite observations']['glob']/pd_['Satellite observations']['n'])}، وإعادة تحليل "
                     f"{pct(pd_['Reanalysis']['glob']/pd_['Reanalysis']['n'])}، وتوقعات {pct(pd_['Climate projections']['glob']/pd_['Climate projections']['n'])}، "
                     f"ورصد أرضي {pct(pd_['In-situ observations']['glob']/pd_['In-situ observations']['n'])}.",
              formula=f"{nf(pd_['Satellite observations']['glob'])} ÷ {nf(pd_['Satellite observations']['n'])} = "
                      f"{pct(pd_['Satellite observations']['glob']/pd_['Satellite observations']['n'])}",
              assumption="«عالمية» تعني حمل وسم Global المكاني.",
              conclusion=f"التوقعات نصفها عالمي ونصفها أوروبي، والساتلية عالمية تقريباً بالكامل: النوع يتنبأ بالبصمة المكانية.",
              analogy="الأقمار ترى الكوكب كله؛ والتوقعات تُشغّل لقارة واحدة غالباً.",
              why="من يريد تقطيعاً إقليمياً خارج أوروبا يخدمه منتج ساتلي أو إعادة تحليل أكثر.")
    b.add(sec, pct(pd_["Satellite observations"]["glob"]/pd_["Satellite observations"]["n"]), en, ar)

    fam_ratio(b, sec, "projections tagged Europe", pd_["Climate projections"]["eu"], "satellite collections tagged Europe",
              pd_["Satellite observations"]["eu"], "collections", "مجموعة")
    en = dict(title=f"{nf(pd_['Climate projections']['eu'])} of {nf(pd_['Climate projections']['n'])} projection collections are European",
              detail=f"Projections: {nf(pd_['Climate projections']['eu'])} European, {nf(pd_['Climate projections']['glob'])} global, "
                     f"of {nf(pd_['Climate projections']['n'])} in total. No satellite collection is tagged Europe.",
              formula=f"{nf(pd_['Climate projections']['eu'])} ÷ {nf(pd_['Climate projections']['n'])} = {pct(pd_['Climate projections']['eu']/pd_['Climate projections']['n'])}",
              assumption="Europe means the collection carries a Europe spatial tag.",
              conclusion="Half the projection products are regional to Europe, so a non-European impact study has half as many products to choose from.",
              analogy="Half the future scenarios in the library are written for one continent.",
              why="It is the sharpest regional gap in the catalogue.")
    ar = dict(title=f"{nf(pd_['Climate projections']['eu'])} من {nf(pd_['Climate projections']['n'])} مجموعة توقعات أوروبية",
              detail=f"التوقعات: {nf(pd_['Climate projections']['eu'])} أوروبية و{nf(pd_['Climate projections']['glob'])} عالمية من {nf(pd_['Climate projections']['n'])}. "
                     f"ولا مجموعة ساتلية موسومة أوروبا.",
              formula=f"{nf(pd_['Climate projections']['eu'])} ÷ {nf(pd_['Climate projections']['n'])} = {pct(pd_['Climate projections']['eu']/pd_['Climate projections']['n'])}",
              assumption="أوروبا تعني حمل وسم Europe المكاني.",
              conclusion="نصف منتجات التوقعات إقليمية لأوروبا، فدراسة تأثير خارج أوروبا أمامها نصف الخيارات.",
              analogy="نصف سيناريوهات المستقبل في المكتبة مكتوبة لقارة واحدة.",
              why="هذه أحدّ فجوة إقليمية في الفهرس.")
    b.add(sec, f"{pd_['Climate projections']['eu']}/{pd_['Climate projections']['n']}", en, ar)

    fam_share(b, sec, "collections from EUMETSAT SAF", S["prov"].get("EUMETSAT SAF", 0), n, 1, len(S["prov"]), "collections", "مجموعة")
    fam_share(b, sec, "collections from ESA CCI", S["prov"].get("ESA CCI", 0), n, 1, len(S["prov"]), "collections", "مجموعة")
    en = dict(title=f"{len(S['prov'])} providers, one of them supplying {pct(S['prov'].get('Copernicus C3S',0)/n)}",
              detail="Providers: " + ", ".join(f"{k} {v}" for k, v in S["prov"].items()) + ".",
              formula=f"distinct providers = {len(S['prov'])}",
              assumption="Provider is the catalogue's attribution field.",
              conclusion="Provider diversity is low: one body supplies four fifths, so the catalogue's breadth is breadth of products, not of sources.",
              analogy="A bookshop with four suppliers where one delivers most of the shelves.",
              why="It matters for continuity: if one provider changes terms, most of the catalogue changes with it.")
    ar = dict(title=f"{len(S['prov'])} مزودون، أحدهم يقدم {pct(S['prov'].get('Copernicus C3S',0)/n)}",
              detail="المزودون: " + ", ".join(f"{k} {v}" for k, v in S["prov"].items()) + ".",
              formula=f"عدد المزودين = {len(S['prov'])}",
              assumption="المزود هو حقل النسبة في الفهرس.",
              conclusion="تنوع المزودين منخفض: جهة واحدة تقدم أربعة أخماس، فاتساع الفهرس اتساع منتجات لا مصادر.",
              analogy="مكتبة بأربعة موردين، أحدهم يملأ معظم الأرفف.",
              why="يهم للاستمرارية: إذا غيّر مزود شروطه تغيّر معظم الفهرس معه.")
    b.add(sec, str(len(S["prov"])), en, ar)

    fam_derived(b, sec, "collections per provider", "المجموعات لكل مزود", n / len(S["prov"]),
                "collections", "المجموعات", "providers", "المزودون", unit_fmt=lambda v: nf(v, 1))


def F(S, b):
    sec = "F"
    n = S["n"]
    freq = S["freq"]
    for k, v in list(freq.items())[:6]:
        fam_share(b, sec, f"update frequency «{k}»", v, n, 1, len(freq), "collections", "مجموعة")
    en = dict(title=f"{nf(freq.get('Not planned',0))} collections have no planned update",
              detail="Update frequencies: " + ", ".join(f"{k} {v}" for k, v in freq.items()) + ".",
              formula=f"Not planned = {nf(freq.get('Not planned',0))} of {n} = {pct(freq.get('Not planned',0)/n)}",
              assumption="The frequency field is the publisher's stated plan, not an observed update history.",
              conclusion=f"{pct(freq.get('Not planned',0)/n)} of the catalogue is static by declaration, so freshness is a property of the "
                         f"minority that is routinely rebuilt.",
              analogy="A third of the library is archival and never reissued.",
              why="A pipeline that expects every product to refresh will wait forever on a third of them.")
    ar = dict(title=f"{nf(freq.get('Not planned',0))} مجموعة بلا تحديث مخطط",
              detail="تواتر التحديث: " + ", ".join(f"{k} {v}" for k, v in freq.items()) + ".",
              formula=f"Not planned = {nf(freq.get('Not planned',0))} من {n} = {pct(freq.get('Not planned',0)/n)}",
              assumption="حقل التواتر خطة الناشر لا تاريخ تحديث مرصود.",
              conclusion=f"{pct(freq.get('Not planned',0)/n)} من الفهرس ثابت بإعلانه، فالحداثة صفة الأقلية التي تُعاد بناؤها دورياً.",
              analogy="ثلث المكتبة أرشيف لا يُعاد طبعه.",
              why="خط يتوقع تحديث كل منتج سينتظر للأبد على ثلثها.")
    b.add(sec, nf(freq.get("Not planned", 0)), en, ar)

    daily = freq.get("Daily", 0)
    fam_share(b, sec, "collections updated daily", daily, n, 1, n, "collections", "مجموعة")
    en = dict(title=f"{nf(daily)} collections are rebuilt daily and {nf(freq.get('Monthly',0))} monthly",
              detail=f"Daily {nf(daily)}, monthly {nf(freq.get('Monthly',0))}, semiannual {nf(freq.get('Semiannual',0))}, annual {nf(freq.get('Annual',0))}, "
                     f"irregular {nf(freq.get('Irregular',0))}.",
              formula=f"daily {nf(daily)}; monthly {nf(freq.get('Monthly',0))}",
              assumption="Frequencies are as declared in the field.",
              conclusion=f"Only {pct(daily/n)} of the catalogue moves daily, so near-real-time work depends on a small set.",
              analogy="A few newspapers daily, most journals monthly.",
              why="It sets expectations for how fresh a downstream product can be.")
    ar = dict(title=f"{nf(daily)} مجموعة تُبنى يومياً و{nf(freq.get('Monthly',0))} شهرياً",
              detail=f"يومي {nf(daily)}، شهري {nf(freq.get('Monthly',0))}، نصف سنوي {nf(freq.get('Semiannual',0))}، سنوي {nf(freq.get('Annual',0))}، "
                     f"غير منتظم {nf(freq.get('Irregular',0))}.",
              formula=f"يومي {nf(daily)}؛ شهري {nf(freq.get('Monthly',0))}",
              assumption="التواترات كما هي معلنة في الحقل.",
              conclusion=f"{pct(daily/n)} فقط من الفهرس يتحرك يومياً، فالعمل شبه اللحظي يعتمد على مجموعة صغيرة.",
              analogy="صحف قليلة يومية ومجلات معظمها شهرية.",
              why="هذا يحدد ما يمكن أن تكون عليه حداثة منتج لاحق.")
    b.add(sec, nf(daily), en, ar)

    fam_hhi(b, sec, sum((v / n) ** 2 for v in freq.values()), len(freq), "the update-frequency mix", "مزيج تواتر التحديث")
    fam_derived(b, sec, "collections per update band", "المجموعات لكل فئة تحديث", n / len(freq),
                "collections", "المجموعات", "update bands", "فئات التحديث", unit_fmt=lambda v: nf(v, 1))
    pub = S["pub_years"]
    fam_rank_table(b, sec, "publication years", "سنوات النشر", [(k, v) for k, v in list(pub.items())[:8] if k], unit_fmt=nf)
    en = dict(title=f"{nf(pub.get('2021',0))} collections were published in 2021, the single busiest year",
              detail="Publication years: " + ", ".join(f"{k} {v}" for k, v in list(pub.items())[:8] if k) + ".",
              formula=f"max publication year count = {nf(max(v for k, v in pub.items() if k))}",
              assumption="The published field is the catalogue entry date, not the data's first release.",
              conclusion=f"The catalogue grew unevenly, with {nf(pub.get('2021',0))} entries in 2021 alone, so age is not a proxy for "
                         f"how current a collection is.",
              analogy="A library that added a whole shelf in one year.",
              why="Newness of the record and newness of the data are different things.")
    ar = dict(title=f"{nf(pub.get('2021',0))} مجموعة نُشرت في ٢٠٢١، أكثر سنة واحدة",
              detail="سنوات النشر: " + ", ".join(f"{k} {v}" for k, v in list(pub.items())[:8] if k) + ".",
              formula=f"أقصى عدد في سنة = {nf(max(v for k, v in pub.items() if k))}",
              assumption="حقل published هو تاريخ إدخال السجل لا أول إصدار للبيانات.",
              conclusion=f"نما الفهرس بلا انتظام، بـ{nf(pub.get('2021',0))} سجلاً في ٢٠٢١ وحدها، فالعمر ليس بديلاً عن مدى حداثة المجموعة.",
              analogy="مكتبة أضافت رفاً كاملاً في سنة واحدة.",
              why="حداثة السجل وحداثة البيانات شيئان مختلفان.")
    b.add(sec, nf(pub.get("2021", 0)), en, ar)

    upd = S["upd_years"]
    en = dict(title=f"{nf(upd.get('2026',0))} of {n} records were last updated in 2026",
              detail="Last-updated years: " + ", ".join(f"{k} {v}" for k, v in upd.items()) + ".",
              formula=f"updated 2026 = {nf(upd.get('2026',0))} of {n}",
              assumption="The updated field is the record's last edit, not a data rebuild.",
              conclusion=f"{pct(upd.get('2026',0)/n)} of the records are current, so the metadata itself is maintained even where the "
                         f"data is not.",
              analogy="Cards re-stamped this year even for books that never change.",
              why="It separates a stale catalogue from stale data.")
    ar = dict(title=f"{nf(upd.get('2026',0))} من {n} سجلاً آخر تحديث لها في ٢٠٢٦",
              detail="سنوات آخر تحديث: " + ", ".join(f"{k} {v}" for k, v in upd.items()) + ".",
              formula=f"تحديث ٢٠٢٦ = {nf(upd.get('2026',0))} من {n}",
              assumption="حقل updated هو آخر تعديل للسجل لا إعادة بناء البيانات.",
              conclusion=f"{pct(upd.get('2026',0)/n)} من السجلات حديثة، فالبيانات الوصفية مصانة حتى حيث لا تُحدَّث البيانات.",
              analogy="بطاقات تُختم هذا العام لكتب لا تتغير.",
              why="هذا يفصل فهرساً قديماً عن بيانات قديمة.")
    b.add(sec, nf(upd.get("2026", 0)), en, ar)

    fam_missing(b, sec, "the update frequency", "تواتر التحديث", n - sum(freq.values()), n,
                f"{n - sum(freq.values())} records carry no update frequency.",
                f"{n - sum(freq.values())} سجلاً بلا تواتر تحديث.")
    en = dict(title=f"{nf(len(S['disabled']))} collection is disabled",
              detail=f"The catalogue marks {nf(len(S['disabled']))} collection as disabled: {', '.join(S['disabled'])}.",
              formula=f"count(disabled) = {nf(len(S['disabled']))}",
              assumption="The disabled reason field is the catalogue's own.",
              conclusion="One record is visible but not usable, which is exactly the kind of entry a naive count overstates.",
              analogy="One book on the shelf is a placeholder card.",
              why="A count of the catalogue should say whether disabled entries are included.")
    ar = dict(title=f"{nf(len(S['disabled']))} مجموعة معطّلة",
              detail=f"الفهرس يعلّم {nf(len(S['disabled']))} مجموعة كمعطّلة: {', '.join(S['disabled'])}.",
              formula=f"عدد(المعطلة) = {nf(len(S['disabled']))}",
              assumption="حقل سبب التعطيل من الفهرس نفسه.",
              conclusion="سجل واحد مرئي وغير قابل للاستخدام، وهو بالضبط ما يبالغ فيه عدّ ساذج.",
              analogy="كتاب على الرف بطاقة بديلة.",
              why="عدّ الفهرس يجب أن يقول هل المعطل داخل العدد.")
    b.add(sec, str(len(S["disabled"])), en, ar)
