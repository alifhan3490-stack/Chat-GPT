# Data dictionary

All fields below are proposed normalized fields. Preserve source-native fields in addition to these.

## Common provenance fields

| Field | Type | Meaning |
|---|---|---|
| feature_id | text | Stable project identifier |
| source_id | text | Key into docs/sources.md / source inventory |
| source_record_id | text | Identifier in the source system |
| source_url | text | Exact record or dataset URL where available |
| source_date | date/text | Date of source record or dataset |
| retrieved_at | date | Date acquired |
| verification_status | text | verified / needs_review / unverified |
| verification_notes | text | Reviewer notes and limitations |

## Roads

road_id, district, block, package_id, road_name, road_code, phase, vertical, sanction_year, work_order_date, length_km_source, length_km_gis, raw_status, normalized_status, connected_habitation_id, geometry_method, source_id, source_record_id, verification_status.

## Habitations

habitation_id, district, block, habitation_name, census_or_ommas_code, population, latitude, longitude, connected_road_id, connectivity_status, source_id, source_record_id, verification_status.

## Bridges

bridge_id, district, block, package_id, bridge_name, raw_status, normalized_status, status_as_of, latitude, longitude, geometry_method, source_id, source_record_id, verification_status.

## Districts

district_id, district_name, source_id, source_date, boundary_version, verification_status.

## Allowed normalized statuses

Use only when supported by source evidence: proposed, sanctioned, tendered, under_construction, completed, dropped, unknown. Keep the original source status in raw_status. A planned bridge must not be inferred from an unawarded proposal unless the source explicitly identifies it as planned.
