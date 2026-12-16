"""Bundle the two supplied validated tables and offline application."""
import csv
import json
from pathlib import Path
from decimal import Decimal

root = Path(__file__).resolve().parent
def read(name):
    with (root.parent / "data" / ("MapleCore_" + name + ".csv")).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

rows = []
for r in read("Procurement_Cleaned"):
    rows.append(dict(id=r["PO_ID"], supplier=r["Supplier"].replace("_"," "), date=r["Order_Date"], delivery=r["Delivery_Date"], category=r["Item_Category"], status=r["Order_Status"], qty=int(r["Quantity"]), unit=int(Decimal(r["Unit_Price"])*100), deal=int(Decimal(r["Negotiated_Price"])*100), defects=int(float(r["Defective_Units"])) if r["Defective_Units"] else None, days=int(float(r["Delivery_Days"])) if r["Delivery_Days"] else None, compliance=r["Compliance"]))
profiles = read("Supplier_Performance")
for p in profiles:
    for k,v in p.items():
        try: p[k] = float(v)
        except ValueError: p[k] = v.replace("_"," ")
assets = root / "src"
html = (assets/"template.html").read_text(encoding="utf-8-sig")
for name, data in {"STYLE":(assets/"style.css").read_text(encoding="utf-8-sig"),"DATA":json.dumps([rows,profiles],separators=(",",":")).replace("<","\\u003c"),"MODEL":(assets/"model.js").read_text(encoding="utf-8-sig"),"APP":(assets/"app.js").read_text(encoding="utf-8-sig")}.items():
    html = html.replace("%%"+name+"%%",data)
(root/"dist").mkdir(exist_ok=True)
(root/"dist/index.html").write_text(html,encoding="utf-8")
print(f"Built standalone dashboard with {len(rows)} purchase orders and {len(profiles)} historical profiles.")
