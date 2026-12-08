# Source register

A listed portal is not considered acquired until an actual source file/layer is downloaded, logged, hashed and reviewed.

| ID | Publisher | Source | Use | Status |
|---|---|---|---|---|
| SRC-001 | NRIDA / MoRD | https://pmgsy.nic.in/ | Programme authority and guidance | Reference |
| SRC-002 | OMMAS | https://pmgsy.dord.gov.in/dbweb | Sanctioned/ongoing/completed work and package attributes | Export not yet acquired |
| SRC-003 | GeoSadak | https://geosadak-pmgsy.nic.in/opendata | PMGSY spatial roads, habitations and facilities | Official open data; J&K archive not yet acquired |
| SRC-004 | GeoSadak FAQ | https://geosadak-pmgsy.nic.in/HelpPages/M9%20-%20FAQ.pdf | Portal workflow and download constraints | Reviewed |
| SRC-005 | PIB / MoRD, 22 March 2022 | https://www.pib.gov.in/PressReleasePage.aspx?PRID=1808291&lang=2&reg=48 | Confirms public release of PMGSY GIS data | Reviewed |
| SRC-006 | J&K District Portal | https://jammukashmir.s3waas.gov.in/ | District names and administrative reference | Reference only |
| SRC-007 | University of Jammu GIS Lab | https://gislab2.jammuuniversity.ac.in/server/rest/services/Mosaic_Dataset_of_Jammu_and_Kashmir/MapServer | Contextual boundary/village GIS layers | Metadata and license review pending |
| SRC-008 | Public ArcGIS FeatureServer | https://services3.arcgis.com/iuNbZYJOrAYBrPyC/ArcGIS/rest/services/Jammu_and_Kashmir_Final_Project_WFL1/FeatureServer/10 | Candidate district reference polygons used by downloader | Not yet retrieved/validated; not legal boundary authority |

## Licensing

PIB reports that PMGSY GIS data was released under Government Open Data License - India. Retain source attribution and check the current portal terms before redistribution. This does not automatically license unrelated contextual boundary datasets.

## Acquisition log

Record each original file in `data/raw/acquisition_log.csv`: publisher, exact layer/report, district/block, retrieval date, original filename, terms, SHA-256 and notes. Do not mark a portal as acquired just because it is reachable.
