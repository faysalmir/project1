import json
from pathlib import Path
import openpyxl
import pandas as pd

RAW = Path(r"C:\agy\Project1\FastPayment_Portable_Project\workspace\agy\FPS-002\raw")

print("=== 1. ZENODO 19952672 ===")
d = json.loads((RAW / "zenodo_19952672/metadata.json").read_text(encoding="utf-8"))
m = d.get("metadata", {})
print("Title:", m.get("title"))
print("DOI:", d.get("doi"))
print("PubDate:", m.get("publication_date"))
print("Access:", m.get("access_right"))
print("License:", m.get("license"))
print("Description:", (m.get("description") or "")[:1200])
for f in d.get("files", []):
    print("  FILE:", f.get("key"), "size=", f.get("size"), "checksum=", f.get("checksum"), "url=", f.get("links", {}).get("self"))

for fn in ["zenodo_search_sovereign_cds.json", "zenodo_search_cds_5y.json"]:
    print(f"\n=== ZENODO SEARCH: {fn} ===")
    s = json.loads((RAW / fn).read_text(encoding="utf-8"))
    print("Total hits:", s.get("hits", {}).get("total"))
    for h in s.get("hits", {}).get("hits", []):
        hm = h.get("metadata", {})
        fls = [(x.get("key"), x.get("size")) for x in h.get("files", [])]
        lic = (hm.get("license") or {}).get("id")
        print(f"  [{h.get('id')}] {hm.get('publication_date')} | {hm.get('access_right')} | lic={lic} | {str(hm.get('title'))[:90]} | files={fls[:5]}")

print("\n=== 2. MENDELEY vkpwndz8wr METADATA & RAW DATA ===")
mv = json.loads((RAW / "mendeley_vkpwndz8wr/metadata.json").read_text(encoding="utf-8"))
print("Data licence:", mv.get("data_licence"))
print("Publish date:", mv.get("publish_date"))
print("Description:", mv.get("description"))
print("Method:", mv.get("method"))
df_v = pd.read_excel(RAW / "mendeley_vkpwndz8wr/1-ARCH Equations.xlsx", sheet_name="1-Raw Data", header=[0, 1])
print("Shape:", df_v.shape)
print("Columns:", list(df_v.columns))
print("Head:\n", df_v.head(3))
print("Tail:\n", df_v.tail(3))

print("\n=== 3. MENDELEY 5j2xtjv7mt STATA FILES ===")
m5 = json.loads((RAW / "mendeley_5j2xtjv7mt/metadata.json").read_text(encoding="utf-8"))
print("Data licence:", m5.get("data_licence"))
for fn in ["cds_mex_cleaned.dta", "cds_cleaned.dta"]:
    p = RAW / "mendeley_5j2xtjv7mt" / fn
    print(f"\n--- {fn} ---")
    try:
        reader = pd.read_stata(p, iterator=True)
        print("Variable labels:", reader.variable_labels())
        df = pd.read_stata(p)
        print("Shape:", df.shape)
        print("Dtypes:\n", df.dtypes)
        print("Head:\n", df.head(5))
        print("Tail:\n", df.tail(5))
        for col in df.columns:
            if df[col].dtype == "object" or str(df[col].dtype) == "category":
                u = df[col].dropna().unique()
                print(f"  Unique {col} ({len(u)}): {u[:20]}")
    except Exception as e:
        print("ERROR reading dta:", type(e).__name__, e)

print("\n=== 4. GITHUB JFernandoGR/CDS5Y EXCEL ===")
wb = openpyxl.load_workbook(RAW / "github_CDS5Y/Sovereign_Bonds_Ratings.xlsx", read_only=True, data_only=True)
print("Sheets:", wb.sheetnames)
for sn in wb.sheetnames:
    ws = wb[sn]
    print(f"  [{sn}] max_row={ws.max_row} max_col={ws.max_column}")
    for i, r in enumerate(ws.iter_rows(values_only=True)):
        if i < 5:
            print("   ", r[:15])
        else:
            break
wb.close()
