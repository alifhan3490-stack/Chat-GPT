# Data acquisition guide — PMGSY Jammu & Kashmir

## 1. District reference boundaries

Run:

```powershell
python -m pip install -r requirements.txt
python scripts/acquire_boundaries.py
```

This downloads the public ArcGIS FeatureServer district polygon layer to
`data/raw/reference/jk_district_boundaries.geojson`. It is a reference layer,
not a legally authoritative boundary. Check district names/count against the
current J&K government notification before official use.

## 2. PMGSY road GIS (priority)

Official GeoSadak open data: https://geosadak-pmgsy.nic.in/opendata

The published GeoSadak FAQ says the open-data workflow requires selecting a
state and layer, entering CAPTCHA, accepting terms, and downloading a ZIP.
It also says shapefiles are downloaded block-wise, not for all districts in one
operation. Therefore this step requires a human to complete the portal's
CAPTCHA/terms workflow; the project does not bypass it.

For each available J&K block/layer:
1. Select Jammu & Kashmir.
2. Select the available road/habitation/other layer.
3. Complete CAPTCHA and accept the portal terms.
4. Download the ZIP.
5. Preserve the original ZIP unchanged in `data/raw/geosadak/`.
6. Record the district, block, layer name, retrieval date and terms in
   `data/raw/acquisition_log.csv`.

Do not rename source fields or edit source shapefiles in place.

## 3. OMMAS package and progress tables

Official portal: https://pmgsy.dord.gov.in/dbweb

The Ministry of Rural Development states that phase-wise, state-wise and
district-wise sanctioned/completed/under-construction road length and connected
habitations are available publicly through OMMAS. Export available J&K
district/road/package/bridge reports where the portal offers them. Save original
CSV/XLSX files under `data/raw/ommas/`; retain report filters and as-of date.

## 4. Build

```powershell
python scripts/build_gis.py
```

Outputs:
- `data/processed/pmgsy_jammu_kashmir.gpkg`
- `data/processed/district_coverage.csv`
- `data/processed/layer_inventory.csv`
- `data/processed/ommas_combined_review.csv` (if OMMAS CSVs supplied)
- `exports/pmgsy_jk_interactive_map.html`
- `exports/build_report.json`
- `exports/checksums.csv`
- `exports/PMGSY_JK_GIS_build.zip`

## 5. Release gate

A generated map/ZIP is not automatically a verified PMGSY release. Validate
the road schema, package IDs, phase labels, status dates, district assignment,
coordinate reference systems and feature provenance. Verify bridge records
individually. Keep missing or ambiguous information blank and list it in the
coverage report.
