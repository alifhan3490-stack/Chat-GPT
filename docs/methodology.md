# GIS methodology and QA

## Scope

Target coverage: all 20 districts of the Union Territory of Jammu & Kashmir. The map is intended to show administrative context, PMGSY road alignments, connected habitations, phase/package attributes, and bridges with verified work status.

## Evidence hierarchy

1. Official PMGSY/NRIDA OMMAS work records and GeoSadak spatial road data.
2. Official J&K government and district records for administrative and habitation references.
3. Government/academic GIS services for contextual layers, subject to metadata and license checks.
4. OpenStreetMap or other volunteered data only as contextual reference, never as proof of PMGSY package identity or construction status.

## Geometry rules

- Never create road geometry by joining village points, tracing a basemap without documenting digitization, or guessing coordinates from place names.
- Preserve original geometry and coordinate reference system metadata.
- Record any reprojection and its source/target CRS.
- Digitized geometry must include operator, date, scale/resolution, imagery/source, and review status.
- A point location is not a substitute for a road centreline.
- Bridge points must be supported by a source record or documented field verification.

## Status rules

Keep source terminology in a raw field. A normalized status may be added only with a documented mapping. Do not equate sanctioned/proposed/tendered/ongoing/completed. Store status date and source reference.

## Phase styling

Phase labels must be sourced from the underlying PMGSY record. The QGIS/KML styling should be generated from the actual phase attribute values present in the validated dataset; do not infer phase from sanction year alone.

## QA checklist

- All expected districts represented, with explicit per-layer coverage.
- Unique stable feature IDs and source record IDs where available.
- No null/invalid geometries in published spatial layers.
- CRS declared; coordinate ranges checked.
- Duplicate and near-duplicate road/bridge records reviewed.
- Package, phase, district and status values cross-checked against source records.
- Every feature has provenance and verification status.
- Data gaps, inaccessible portals and licensing restrictions reported.
- Output GeoPackage, QGIS project, KMZ and audit tables reopened and checked after export.

## Release gate

Do not label a release complete until the source inventory, feature coverage report, validation report, and output checksums are included. Any unverified feature must be visibly distinguished or excluded from authoritative layers.
