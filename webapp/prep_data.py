import csv, json, collections

BASE = r"C:\project\Real-Time Pharma Analytics Dashboard\Real-Time Pharma Analytics Dashboard"
OUT = BASE + r"\webapp\data.js"

# ---- 1. Sales data (full, ~small) ----
sales = []
with open(BASE + r"\Sample_Pharmaceutical_Drug_Sales.csv", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        sales.append({
            "drug": row["Drug Name"],
            "mfr": row["Manufacturer"],
            "form": row["Dosage Form"],
            "strength": row["Strength"],
            "pack": row["Package Size"],
            "units": int(row["Units Sold"]),
            "revenue": int(row["Revenue"].replace("$", "").replace(",", "")),
            "date": row["Sale Date"],
            "region": row["Region"],
            "rep": row["Sales Representative"],
            "cust": row["Customer Type"],
        })

# ---- 2. Indian pharma products: keep essential columns, filter discontinued ----
products = []
tc_count = collections.Counter()
form_count = collections.Counter()
mfr_count = collections.Counter()
top_by_tc = collections.defaultdict(lambda: collections.Counter())

with open(BASE + r"\indian_pharmaceutical_products_clean.csv", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        if row["is_discontinued"].strip().lower() == "true":
            continue
        p = {
            "id": row["product_id"],
            "name": row["brand_name"],
            "mfr": row["manufacturer"],
            "price": float(row["price_inr"] or 0),
            "form": row["dosage_form"],
            "pack": (row["pack_size"] or "") + " " + (row["pack_unit"] or ""),
            "ingredient": row["primary_ingredient"],
            "strength": row["primary_strength"],
            "tc": row["therapeutic_class"],
        }
        products.append(p)
        tc_count[p["tc"]] += 1
        form_count[p["form"]] += 1
        mfr_count[p["mfr"]] += 1
        top_by_tc[p["tc"]][p["name"]] += 1

# poore active products — koi sample nahi
print("Active products to write:", len(products))

agg = {
    "tc": dict(tc_count.most_common()),
    "form": dict(form_count.most_common(30)),
    "mfr": dict(mfr_count.most_common(40)),
}

with open(OUT, "w", encoding="utf-8") as f:
    f.write("const SALES = " + json.dumps(sales, ensure_ascii=False) + ";\n")
    f.write("const PRODUCTS = " + json.dumps(products, ensure_ascii=False) + ";\n")
    f.write("const AGG = " + json.dumps(agg, ensure_ascii=False) + ";\n")
print("written — sales:", len(sales), "| products:", len(products))
