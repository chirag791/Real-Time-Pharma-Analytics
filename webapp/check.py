import csv
BASE = r"C:\project\Real-Time Pharma Analytics Dashboard\Real-Time Pharma Analytics Dashboard"
rows = list(csv.DictReader(open(BASE + r"\indian_pharmaceutical_products_clean.csv", encoding="utf-8-sig")))
print("Total rows:", len(rows))
print("Active:", sum(1 for r in rows if r["is_discontinued"].strip().lower() == "false"))
print("Discontinued:", sum(1 for r in rows if r["is_discontinued"].strip().lower() == "true"))
