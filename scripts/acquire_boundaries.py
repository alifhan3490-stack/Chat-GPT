#!/usr/bin/env python3
"""Download J&K district polygons from a public ArcGIS Feature Service.

The service is a cartographic/reference source, not a legal boundary authority.
The output records source URL and retrieval timestamp in its attributes.
"""
from datetime import datetime, timezone
from pathlib import Path
import json
import requests
import geopandas as gpd

SERVICE = "https://services3.arcgis.com/iuNbZYJOrAYBrPyC/ArcGIS/rest/services/Jammu_and_Kashmir_Final_Project_WFL1/FeatureServer/10"
OUT = Path("data/raw/reference/jk_district_boundaries.geojson")
EXPECTED = {
    "Anantnag", "Bandipora", "Baramulla", "Budgam", "Doda",
    "Ganderbal", "Jammu", "Kathua", "Kishtwar", "Kulgam",
    "Kupwara", "Poonch", "Pulwama", "Rajouri", "Ramban",
    "Reasi", "Samba", "Shopian", "Srinagar", "Udhampur",
}

def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    params = {
        "where": "1=1",
        "outFields": "NAME,DIS_ID,STATE_UT,C_CODE11",
        "returnGeometry": "true",
        "outSR": "4326",
        "f": "geojson",
    }
    response = requests.get(SERVICE + "/query", params=params, timeout=120)
    response.raise_for_status()
    payload = response.json()
    if payload.get("error"):
        raise RuntimeError(payload["error"])
    features = payload.get("features", [])
    if not features:
        raise RuntimeError("ArcGIS query returned no district features")
    gdf = gpd.GeoDataFrame.from_features(features, crs="EPSG:4326")
    name_col = "NAME" if "NAME" in gdf.columns else None
    if not name_col:
        raise RuntimeError(f"NAME field missing; fields={list(gdf.columns)}")
    gdf["source_url"] = SERVICE
    gdf["retrieved_utc"] = datetime.now(timezone.utc).isoformat()
    gdf["source_quality"] = "reference_only_not_legal_boundary"
    found = set(gdf[name_col].dropna().astype(str).str.strip())
    print("District features returned:", len(gdf))
    print("Names:", ", ".join(sorted(found)))
    print("Expected names not found:", ", ".join(sorted(EXPECTED - found)) or "none")
    print("Unexpected names:", ", ".join(sorted(found - EXPECTED)) or "none")
    gdf.to_file(OUT, driver="GeoJSON")
    (OUT.parent / "district_boundary_source.json").write_text(
        json.dumps({"service": SERVICE, "retrieved_utc": datetime.now(timezone.utc).isoformat(),
                    "feature_count": len(gdf), "district_names": sorted(found),
                    "expected_names_missing": sorted(EXPECTED - found),
                    "limitations": "Reference boundary service; confirm against official J&K notifications."},
                   indent=2), encoding="utf-8")
    print("Wrote", OUT)

if __name__ == "__main__":
    main()
