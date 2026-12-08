#!/usr/bin/env python3
"""Build a PMGSY GIS GeoPackage, Leaflet map, audit workbook and ZIP.

Drop official GeoSadak block-wise ZIP downloads (after CAPTCHA/terms acceptance)
under data/raw/geosadak/ and OMMAS exports under data/raw/ommas/.
No PMGSY road or bridge features are synthesized by this script.
"""
from pathlib import Path
from datetime import datetime, timezone
import json, zipfile, hashlib, shutil
import pandas as pd
import geopandas as gpd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw"
OUT = ROOT / "data/processed"
EXPORTS = ROOT / "exports"
GPKG = OUT / "pmgsy_jammu_kashmir.gpkg"
DISTRICTS = [
"Anantnag","Bandipora","Baramulla","Budgam","Doda","Ganderbal","Jammu","Kathua",
"Kishtwar","Kulgam","Kupwara","Poonch","Pulwama","Rajouri","Ramban","Reasi",
"Samba","Shopian","Srinagar","Udhampur"
]
PHASE_COLORS = {"PMGSY-I":"#2563eb","PMGSY-II":"#16a34a","PMGSY-III":"#ea580c",
                "RCPLWEA":"#9333ea","PM-JANMAN":"#0891b2"}
STATUS_COLORS = {"completed":"#16a34a","under_construction":"#f59e0b",
                 "planned":"#64748b","sanctioned":"#2563eb","unknown":"#9ca3af"}

def sha256(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def normalize_columns(gdf):
    gdf.columns=[str(c).strip().lower().replace(" ","_") for c in gdf.columns]
    return gdf

def extract_archives():
    target=RAW/"geosadak_extracted"
    target.mkdir(parents=True,exist_ok=True)
    for archive in (RAW/"geosadak").rglob("*.zip"):
        folder=target/archive.stem
        if not folder.exists():
            folder.mkdir(parents=True,exist_ok=True)
            with zipfile.ZipFile(archive) as z: z.extractall(folder)
    return target

def load_spatial_files(folder):
    items=[]
    for path in folder.rglob("*"):
        if path.suffix.lower() not in {".shp",".geojson",".gpkg"}: continue
        try:
            if path.suffix.lower()==".gpkg":
                layers=gpd.list_layers(path)
                for layer in layers["name"]:
                    gdf=gpd.read_file(path,layer=layer)
                    if len(gdf): items.append((f"{path.stem}_{layer}",gdf,path))
            else:
                gdf=gpd.read_file(path)
                if len(gdf): items.append((path.stem,gdf,path))
        except Exception as exc:
            print(f"SKIP {path}: {exc}")
    return items

def main():
    OUT.mkdir(parents=True,exist_ok=True); EXPORTS.mkdir(parents=True,exist_ok=True)
    if GPKG.exists(): GPKG.unlink()
    coverage=[]
    district_file=RAW/"reference/jk_district_boundaries.geojson"
    if district_file.exists():
        districts=gpd.read_file(district_file)
        districts.to_file(GPKG,layer="district_boundaries",driver="GPKG")
        coverage.append({"layer":"district_boundaries","features":len(districts),
                         "status":"reference_boundary_loaded","source":str(district_file.relative_to(ROOT))})
    else:
        coverage.append({"layer":"district_boundaries","features":0,
                         "status":"missing_run_acquire_boundaries","source":""})

    extracted=extract_archives()
    spatial=load_spatial_files(extracted)
    layer_summaries=[]
    for idx,(name,gdf,source) in enumerate(spatial):
        gdf=normalize_columns(gdf)
        safe=("pmgsy_"+name.lower().replace(" ","_").replace("-","_"))[: fifty:=48]
        if not gdf.crs:
            layer_summaries.append({"layer":name,"features":len(gdf),"status":"rejected_missing_crs",
                                    "source":str(source.relative_to(ROOT))})
            continue
        gdf["source_file"]=str(source.relative_to(ROOT))
        gdf["geometry_verification"]="source_geometry_not_independently_field_verified"
        gdf.to_file(GPKG,layer=safe,driver="GPKG",mode="a" if GPKG.exists() else "w")
        layer_summaries.append({"layer":safe,"features":len(gdf),"status":"imported_review_required",
                                "source":str(source.relative_to(ROOT)),"crs":str(gdf.crs)})
    coverage.extend(layer_summaries)

    ommas_rows=[]
    for csv in (RAW/"ommas").rglob("*.csv"):
        try:
            df=pd.read_csv(csv,dtype=str).fillna("")
            df["source_file"]=str(csv.relative_to(ROOT))
            ommas_rows.append(df)
        except Exception as exc: print(f"SKIP {csv}: {exc}")
    if ommas_rows:
        ommas=pd.concat(ommas_rows,ignore_index=True,sort=False)
        ommas.to_csv(OUT/"ommas_combined_review.csv",index=False)
        coverage.append({"layer":"ommas_tabular_records","features":len(ommas),
                         "status":"combined_not_spatially_joined","source":"data/raw/ommas"})

    district_status=[]
    for district in DISTRICTS:
        district_status.append({"district":district,
            "boundary_loaded":district_file.exists(),
            "pmgsy_spatial_data":"not_assessed_without_validated_district_field",
            "roads":"not_verified","habitations":"not_verified","bridges":"not_verified",
            "packages_phases":"not_verified"})
    pd.DataFrame(district_status).to_csv(OUT/"district_coverage.csv",index=False)
    pd.DataFrame(coverage).to_csv(OUT/"layer_inventory.csv",index=False)

    # Interactive overview map: boundaries plus every imported spatial layer.
    try:
        import folium
        from folium.plugins import Fullscreen, MiniMap, MeasureControl
        center=[33.8,75.2]
        m=folium.Map(location=center,zoom_start=7,tiles="CartoDB positron",control_scale=True)
        Fullscreen(position="topright").add_to(m)
        MiniMap(toggle_display=True).add_to(m)
        MeasureControl(position="topleft").add_to(m)
        if district_file.exists():
            for _,row in districts.iterrows():
                name=str(row.get("NAME","District"))
                folium.GeoJson(row.geometry.__geo_interface__,
                    name=f"District: {name}",
                    style_function=lambda feat:{"color":"#334155","weight":1.2,"fillColor":"#cbd5e1","fillOpacity":0.12},
                    tooltip=name).add_to(m)
        for name,gdf,source in spatial:
            # Avoid drawing enormous layers by default; layer remains toggleable.
            if len(gdf)>25000: continue
            try:
                view=gdf.to_crs(4326) if gdf.crs and str(gdf.crs)!="EPSG:4326" else gdf
                folium.GeoJson(view.__geo_interface__,name=name,
                    style_function=lambda feat:{"color":"#2563eb","weight":2,"fillOpacity":0.08},
                    tooltip=folium.GeoJsonTooltip(fields=[c for c in view.columns if c!="geometry"][:5])
                    if len([c for c in view.columns if c!="geometry"]) else None).add_to(m)
            except Exception as exc: print(f"Map skip {name}: {exc}")
        folium.LayerControl(collapsed=False).add_to(m)
        m.save(str(EXPORTS/"pmgsy_jk_interactive_map.html"))
    except Exception as exc:
        print("Map generation unavailable:",exc)

    report={
      "generated_utc":datetime.now(timezone.utc).isoformat(),
      "districts_targeted":len(DISTRICTS),
      "districts":DISTRICTS,
      "gpkg_created":GPKG.exists(),
      "spatial_layers_imported":len([x for x in layer_summaries if x["status"]=="imported_review_required"]),
      "ommas_csv_files":len(ommas_rows),
      "critical_note":"This build is not a completed PMGSY inventory. Imported source layers require field/schema review and district coverage validation. No road/bridge attributes are invented.",
      "inputs":{"geosadak":"data/raw/geosadak/","ommas":"data/raw/ommas/","district_boundary":str(district_file.relative_to(ROOT))}
    }
    (EXPORTS/"build_report.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    # Hash inventory
    files=[p for p in [GPKG,OUT/"district_coverage.csv",OUT/"layer_inventory.csv",
                       OUT/"ommas_combined_review.csv",EXPORTS/"pmgsy_jk_interactive_map.html",
                       EXPORTS/"build_report.json"] if p.exists()]
    pd.DataFrame([{"file":str(p.relative_to(ROOT)),"sha256":sha256(p),"bytes":p.stat().st_size}
                  for p in files]).to_csv(EXPORTS/"checksums.csv",index=False)
    bundle=EXPORTS/"PMGSY_JK_GIS_build.zip"
    if bundle.exists(): bundle.unlink()
    with zipfile.ZipFile(bundle,"w",zipfile.ZIP_DEFLATED) as z:
        for p in files+[EXPORTS/"checksums.csv"]:
            if p.exists(): z.write(p,p.relative_to(ROOT))
    print(json.dumps(report,indent=2))
    print("ZIP:",bundle)

if __name__=="__main__": main()
