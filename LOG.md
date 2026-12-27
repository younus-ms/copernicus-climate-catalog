# LOG — how project 38 was built

## 2026-12-27 · 13:53 · the source
- Catalogue row 38 is *Copernicus Climate Datasets Catalog*: `https://climate.copernicus.eu/climate-datasets`.
- That page routes to the CDS catalogue. Its API (`cds.climate.copernicus.eu/api/catalogue/v1/collections`) returned 148 STAC 1.1.0 records with `numberMatched = 148`, so the whole catalogue is in one page.
- Both the API response and the catalogue page were stored unmodified; sha256 of each is in `fetch.sh` and on the Sources screen.

## 13:59 · what the records contain
- Facets are carried as `Facet: value` keyword strings (product type, temporal coverage, spatial coverage, variable domain, provider), not as a schema: every record's `summaries` block is empty.
- Licences: 95 `CC-BY-4.0`, 53 the literal value `other`. `other` names no licence, so those 53 are treated as unnamed everywhere in the app and never as open.
- Every record carries an `assets` block whose only entry is a thumbnail image: the catalogue is a discovery layer with no data files or sizes.
- One collection (`provider-c3s-data-rescue-without`) carries no keyword; three records have no temporal start date.

## 14:01 · computations
- `build/stats.py` parses the facets, computes temporal spans, bounding-box spans, licence and DOI counts, update-frequency, publication and update years, the FAIR distribution and the service-state counts, and writes `stats.json`.

## 14:04 · the analyses
- 106 numbered analyses in eight sections, generated from `stats.json` through the shared analysis families.
- Two errors found and fixed after the data was inspected: the assets record first said the assets block was empty (it is not: it holds a thumbnail), and a figure on the licence record printed the CC-BY share on the 'other' record.

## 14:08 · verification
- `verify/recompute.py` reloads the catalogue with its own parser, recomputes 16 figures its own way and reads them back from the rendered page: **16/16 match**.
- The check itself caught two further problems: a substring match pointed at the wrong analysis, and "records with no start date" (3) had been conflated with "records with no bounded span" (19). Both were corrected rather than papered over.

## 14:09 · packaging
- 14 screenshots (7 screens × 2 languages), `source.zip` with the catalogue, the page, scripts and `fetch.sh`, then upload to the Open Data Drive folder.

## Decisions worth keeping
- **'other' is not a licence.** The app reports 64.2% named-CC-BY and never counts the rest as open; the selection section counts only named licences.
- **Metadata is the subject.** With no assets in the catalogue, no data volume is claimed anywhere.
- **Tags are labels, boxes are measurements.** Where the two disagree the app says so and filters on the box.
