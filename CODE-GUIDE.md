# CODE-GUIDE — how the Copernicus catalogue project is built and how to change it

## Files in source.zip
```
raw/cds-collections.json        the catalogue API response, 148 STAC records, unmodified
raw/climate-datasets.html       the catalogue page the hundred-source list names
build/stats.py                  every figure computed once -> build/stats.json
build/analyses_a_b.py           sections A-B: the catalogue, temporal coverage
build/analyses_c_d.py           sections C-D: spatial coverage, licence/citation/service state
build/analyses_e_f.py           sections E-F: products and providers, maintenance
build/analyses_g_h.py           sections G-H: metadata quality, choosing a collection
build/payload.py                assembles meta, KPIs, charts, quality issues, simulations, sources -> dist/index.html
verify/recompute.py             independent recomputation of 16 figures against the rendered page
fetch.sh                        the two URLs and the sha256 of each
_shared/od.py, app.css, app.js  the analysis families and the runtime shared by all Open Data projects
```

## Rebuilding
```bash
bash fetch.sh
python3 build/stats.py
python3 build/payload.py
python3 verify/recompute.py      # needs google-chrome
python3 build/payload.py         # re-run so the Method screen shows the verification table
```

## Where each part lives
| Part | File | Notes |
|---|---|---|
| Header, tabs, language switch | `_shared/app.js` `build()` | reads `?lang=` and `?screen=` first, then `localStorage` |
| Charts | `lineChart`, `barChart`, `groupedBars` | hand-written SVG |
| Simulations | `runThreshold`, `runMonte` | each prints a reverse calculation from a target |
| Styling and RTL | `_shared/app.css` | logical properties only |

## Changing an analysis
Use a family from `_shared/od.py` or write a record with seven fields per language (`title`, `detail`, `formula`, `assumption`, `conclusion`, `analogy`, `why`). Every number must come from `stats.json`; never type one in.

## Adding a facet
Parse the new `Facet: value` prefix in `stats.py` (the `kk()` helper inside the row loop), add it to the row dict and to a `cnt()` counter, then reference it from an analysis module.

## Verification rules
- `verify/recompute.py` imports nothing from `build/`; it re-parses the catalogue itself.
- Checks are located by exact title from `build/payload.json` and compared with the figure read back from the DOM, so a wrong figure on the right analysis fails loudly.
- A failing check prints `MISS` and is stored as `false`, shown on the Method screen as "differs".
