#!/usr/bin/env python3
"""Validate inventory CSV structure and basic attributes; does not invent geometry."""
import argparse, csv
from pathlib import Path

DISTRICTS = {"Anantnag","Bandipora","Baramulla","Budgam","Doda","Ganderbal","Jammu","Kathua","Kishtwar","Kulgam","Kupwara","Poonch","Pulwama","Rajouri","Ramban","Reasi","Samba","Shopian","Srinagar","Udhampur"}
SCHEMAS = {
 "roads": ("road_id", ["district","package_id","phase","source_id","verification_status"]),
 "habitations": ("habitation_id", ["district","habitation_name","source_id","verification_status"]),
 "bridges": ("bridge_id", ["district","raw_status","source_id","verification_status"]),
}
def check(path, kind):
 errors=[]
 with open(path, newline="", encoding="utf-8-sig") as f:
  reader=csv.DictReader(f)
  if not reader.fieldnames:
   return [f"{path}: missing header"]
  key, required=SCHEMAS[kind]
  for col in [key,*required]:
   if col not in reader.fieldnames: errors.append(f"{path}: missing column {col}")
  seen=set()
  for n,row in enumerate(reader,2):
   value=(row.get(key) or "").strip()
   if not value: errors.append(f"{path}:{n}: blank {key}")
   elif value in seen: errors.append(f"{path}:{n}: duplicate {key}={value}")
   seen.add(value)
   district=(row.get("district") or "").strip()
   if district and district not in DISTRICTS: errors.append(f"{path}:{n}: unknown district {district}")
   status=(row.get("normalized_status") or "").strip()
   if status and status not in {"proposed","sanctioned","tendered","under_construction","completed","dropped","unknown"}: errors.append(f"{path}:{n}: invalid normalized_status {status}")
   if kind in {"habitations","bridges"}:
    for col,lo,hi in (("latitude",-90,90),("longitude",-180,180)):
     v=(row.get(col) or "").strip()
     if v:
      try:
       if not lo <= float(v) <= hi: raise ValueError()
      except ValueError: errors.append(f"{path}:{n}: invalid {col}={v}")
 return errors
def main():
 p=argparse.ArgumentParser(); p.add_argument("--data-dir",default="data/templates"); a=p.parse_args()
 errors=[]
 for kind in SCHEMAS:
  path=Path(a.data_dir)/(kind+".csv")
  if path.exists(): errors += check(path,kind)
 if errors: print("\n".join(errors)); raise SystemExit(1)
 print("CSV schema checks passed. Geographic/source validity is not implied.")
if __name__=="__main__": main()
