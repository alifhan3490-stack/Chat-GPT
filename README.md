# PMGSY Jammu & Kashmir GIS Mapping

A reproducible GIS project for district-wise mapping of PMGSY roads, habitations, package/phase information, and bridges across all 20 districts of Jammu & Kashmir.

## Project status

**Repository initialized; authoritative source-data acquisition and verification are still required.** This repository must not be represented as a completed or verified district GIS dataset until source records, geometries, attributes, and validation reports have been populated.

No road alignment, village coordinate, bridge location, package number, completion status, or phase is to be invented. Unknown or unverified values must remain blank and be listed as data gaps.

## Intended deliverables

- District-wise GIS layers for all 20 J&K districts.
- Village/habitation point layer and associated PMGSY road connectivity.
- Road centreline layer with phase/package/status attributes and consistent phase styling.
- Bridge point layer distinguishing completed, under-construction, and planned works.
- Package-level inventory and source/provenance register.
- GeoPackage master dataset, QGIS project, and KMZ/KML export where geometry and licensing permit.
- Excel/CSV audit tables, data-quality report, and final ZIP release.

## Required attribute model

### Roads

road_id, district, block, package_id, road_name, phase, sanction_year, length_km, status, connected_habitation, source_id, verification_status.

### Habitations

habitation_id, district, block, habitation_name, population, latitude, longitude, connected_road_id, source_id, verification_status.

### Bridges

bridge_id, district, block, package_id, bridge_name, status (completed / under_construction / planned), latitude, longitude, source_id, verification_status.

### Source register

source_id, publisher, document_or_dataset, url_or_reference, retrieval_date, coverage, license_or_terms, notes.

## Verification rules

1. Prefer official PMGSY/NRIDA, Jammu & Kashmir government, district administration, and other authoritative public records.
2. Preserve the original source identifier and source reference for every feature.
3. Distinguish sanctioned, tendered, ongoing, and completed statuses; do not collapse them into one status.
4. Record the date and scope of every source.
5. Do not derive exact road geometry from a village point or textual road name.
6. Mark geometry as verified only when supported by an authoritative spatial source or documented, reviewable digitization.
7. Keep unresolved conflicts and missing data visible in the audit report.

## Planned repository structure

- data/raw/ — original source files; never silently modified
- data/interim/ — normalized intermediate datasets
- data/processed/ — validated GIS layers and tables
- data/templates/ — empty attribute templates
- docs/sources.md — source inventory and provenance
- docs/methodology.md — processing and verification methodology
- docs/data_dictionary.md — field definitions and allowed values
- qgis/ — QGIS project, created after valid data is available
- exports/kmz/ and exports/reports/ — final exports and audit reports
- scripts/ — reproducible build and validation scripts

## Build approach

1. Acquire authoritative source records and spatial data.
2. Register each source in docs/sources.md.
3. Normalize district, block, package, phase, and work-status fields.
4. Validate geometries, coordinate reference systems, duplicate IDs, and attribute completeness.
5. Produce the master GeoPackage and QGIS project.
6. Export KMZ and audit workbooks only from validated layers.
7. Package outputs with a reproducibility and data-gap report.

## Coverage

The target is all 20 districts of Jammu & Kashmir. Coverage is not complete merely because a district boundary or label is present; roads, habitations, packages, and bridges must each have a documented coverage status.

## License and attribution

Source-data licensing and attribution must be checked individually before redistribution. Do not bundle restricted datasets or imply that third-party data is openly licensed without evidence.