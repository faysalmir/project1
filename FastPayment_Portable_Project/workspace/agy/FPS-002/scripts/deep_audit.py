import hashlib
import json
import zipfile
from pathlib import Path
import openpyxl
import pandas as pd

ROOT = Path(r"C:\agy\Project1\FastPayment_Portable_Project")
RAW = ROOT / "workspace/agy/FPS-002/raw"

def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

# 0. Target 45 countries
cm = pd.read_csv(ROOT / "harmonization_audit_20261219/country_month_harmonized.csv", usecols=["iso3"])
target_iso3 = sorted(cm["iso3"].unique().tolist())
print(f"Target ISO3 ({len(target_iso3)}): {target_iso3}")

# 1. Zenodo 19952672 zip
print("\n=== ZENODO 19952672 ZIP ===")
zp = RAW / "zenodo_19952672/Replication_Package.zip"
print("Size:", zp.stat().st_size, "SHA256:", sha256(zp))
with zipfile.ZipFile(zp) as z:
    for info in z.infolist():
        print(f"  {info.filename} | {info.file_size} bytes")
    extract_dir = RAW / "zenodo_19952672/extracted"
    extract_dir.mkdir(exist_ok=True)
    z.extractall(extract_dir)

# Inspect extracted files
for p in sorted((RAW / "zenodo_19952672/extracted").rglob("*")):
    if p.is_file():
        print(f"\n  --- {p.relative_to(RAW)} ({p.stat().st_size} B) ---")
        suf = p.suffix.lower()
        if suf in {".do", ".txt", ".md", ".csv"}:
            print(p.read_text(encoding="utf-8", errors="replace")[:2500])
        elif suf == ".dta":
            r = pd.read_stata(p, iterator=True)
            print("    Var labels:", r.variable_labels())
            df = pd.read_stata(p)
            print("    Shape:", df.shape, "Cols:", list(df.columns))
            print(df.head(5))
            print(df.tail(5))
        elif suf in {".xlsx", ".xls"}:
            wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
            print("    Sheets:", wb.sheetnames)
            for sn in wb.sheetnames:
                ws = wb[sn]
                print(f"    [{sn}] rows={ws.max_row} cols={ws.max_column}")
                for i, row in enumerate(ws.iter_rows(values_only=True)):
                    if i < 5:
                        print("     ", row[:12])
                    else:
                        break
            wb.close()

# 2. Zenodo 24377131 zip listing
print("\n=== ZENODO 24377131 ZIP ===")
zp2 = RAW / "zenodo_24377131/replication_package.zip"
print("Size:", zp2.stat().st_size, "SHA256:", sha256(zp2))
with zipfile.ZipFile(zp2) as z:
    for info in z.infolist():
        print(f"  {info.filename} | {info.file_size} bytes")

# 3. Zenodo 17140316 + extra searches
print("\n=== ZENODO 17140316 ===")
m17 = json.loads((RAW / "zenodo_17140316/metadata.json").read_text(encoding="utf-8"))
print("Title:", m17.get("metadata", {}).get("title"))
print("Desc:", (m17.get("metadata", {}).get("description") or "")[:600])
print("Files:", [(f.get("key"), f.get("size")) for f in m17.get("files", [])])

for fn in ["zenodo_search_credit_default_swap.json", "zenodo_search_em_cds.json"]:
    print(f"\n=== {fn} ===")
    s = json.loads((RAW / fn).read_text(encoding="utf-8"))
    print("Total:", s.get("hits", {}).get("total"))
    for h in s.get("hits", {}).get("hits", []):
        hm = h.get("metadata", {})
        fls = [(x.get("key"), x.get("size")) for x in h.get("files", [])]
        print(f"  [{h.get('id')}] {hm.get('publication_date')} | {hm.get('access_right')} | {(hm.get('license') or {}).get('id')} | {str(hm.get('title'))[:85]} | {fls[:3]}")

# 4. Mendeley 5j2xtjv7mt — sovereign check
print("\n=== MENDELEY 5j2xtjv7mt DETAILS ===")
dc = pd.read_stata(RAW / "mendeley_5j2xtjv7mt/cds_cleaned.dta")
print("cds_cleaned unique regions:", dc["region"].value_counts(dropna=False).to_dict())
sn_u = sorted(dc["shortname"].dropna().unique().tolist())
print(f"cds_cleaned unique shortnames ({len(sn_u)}):", sn_u)
dm = pd.read_stata(RAW / "mendeley_5j2xtjv7mt/cds_mex_cleaned.dta")
print("cds_mex_cleaned non-null counts:\n", dm.notna().sum().to_dict())
print("cds_mex_cleaned sovereign range:", dm.loc[dm["sovereign"].notna(), "time"].min(), "to", dm.loc[dm["sovereign"].notna(), "time"].max())
print("cds_mex_cleaned sovereign summary:\n", dm["sovereign"].describe().to_dict())

# 5. GitHub JFernandoGR/CDS5Y — FULL column audit
print("\n=== GITHUB JFernandoGR/CDS5Y FULL AUDIT ===")
xf = RAW / "github_CDS5Y/Sovereign_Bonds_Ratings.xlsx"
wb = openpyxl.load_workbook(xf, read_only=True, data_only=True)
print("Workbook properties:", wb.properties.creator, wb.properties.title, wb.properties.description, wb.properties.subject)
wb.close()
for sn in ["CDS-5Y", "Classification Test", "CDS - Sovereign Bond Yields"]:
    df = pd.read_excel(xf, sheet_name=sn)
    dcol = df.columns[0]
    df[dcol] = pd.to_datetime(df[dcol], errors="coerce")
    print(f"\n--- Sheet: {sn} | shape={df.shape} | date_col={dcol} | min={df[dcol].min()} | max={df[dcol].max()} ---")
    for c in df.columns[1:]:
        s = pd.to_numeric(df[c], errors="coerce")
        nn = int(s.notna().sum())
        if nn > 0:
            dmin = df.loc[s.notna(), dcol].min()
            dmax = df.loc[s.notna(), dcol].max()
            print(f"  {str(c):25s} | n={nn:4d} | {str(dmin)[:10]}..{str(dmax)[:10]} | min={s.min():.2f} med={s.median():.2f} max={s.max():.2f}")

# 6. Mendeley vkpwndz8wr — workbook metadata & date audit
print("\n=== MENDELEY vkpwndz8wr AUDIT ===")
for fn in ["1-ARCH Equations.xlsx", "2-CIV CIM Causility Analyze.xlsx"]:
    p = RAW / "mendeley_vkpwndz8wr" / fn
    wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
    print(fn, "sheets:", wb.sheetnames, "props:", wb.properties.creator, wb.properties.title, wb.properties.description)
    wb.close()
dv = pd.read_excel(RAW / "mendeley_vkpwndz8wr/1-ARCH Equations.xlsx", sheet_name="1-Raw Data", header=[0, 1])
dcol = dv.columns[0]
dates = pd.to_datetime(dv[dcol], errors="coerce")
print(f"  1-Raw Data dates: n={dates.notna().sum()}, {dates.min()}..{dates.max()}, dup={dates.duplicated().sum()}")
for c in dv.columns[1:]:
    s = pd.to_numeric(dv[c], errors="coerce")
    print(f"  {str(c):35s} | n={int(s.notna().sum()):4d} | min={s.min():.2f} med={s.median():.2f} max={s.max():.2f}")
