"""
Gera data/data.json com todos os agregados usados pelo dashboard.html:
KPIs gerais, série trimestral de receita, desempenho por família de modelo,
status de entrega (bucketizado), forma de pagamento, ranking de vendedores
e ranking de estados.

Uso:
    python scripts/clean_data.py   # gera data/cleaned.csv
    python scripts/build_data.py   # gera data/data.json
"""
import json
import pandas as pd

df = pd.read_csv("data/cleaned.csv")
df["date_parsed"] = pd.to_datetime(df["date_parsed"], errors="coerce")

price = df["SalesPriceSanitized"]
mileage = df["VehicleMileageSanitized"]

kpi = {
    "total_revenue": float(price.sum()),
    "units": int(len(df)),
    "avg_price": float(price.mean()),
    "avg_mileage": float(mileage.mean()),
    "delivered_units": int((df["DeliveryStatusSanitized"] == "Delivered").sum()),
    "cancelled_units": int((df["DeliveryStatusSanitized"] == "Cancelled").sum()),
    "in_progress_units": int(
        ((df["DeliveryStatusSanitized"] != "Delivered") & (df["DeliveryStatusSanitized"] != "Cancelled")).sum()
    ),
    "distinct_salespeople": int(df["salesperson_clean"].nunique()),
    "distinct_states": int(df["StateSanitized"].nunique()),
    "invalid_dates": int((~df["date_valid"]).sum()),
}
kpi["delivered_rate"] = kpi["delivered_units"] / kpi["units"]
kpi["cancelled_rate"] = kpi["cancelled_units"] / kpi["units"]

q = (
    df[df["date_valid"]]
    .groupby("quarter")
    .agg(revenue=("SalesPriceSanitized", "sum"), units=("sale_id", "count"))
    .reset_index()
    .sort_values("quarter")
)
trend = q.to_dict(orient="records")

fam = (
    df.groupby("family")
    .agg(
        units=("sale_id", "count"),
        revenue=("SalesPriceSanitized", "sum"),
        avg_price=("SalesPriceSanitized", "mean"),
        avg_mileage=("VehicleMileageSanitized", "mean"),
    )
    .reset_index()
    .sort_values("revenue", ascending=False)
)
family = fam.to_dict(orient="records")

bucket_counts = df["status_bucket"].value_counts().to_dict()
detail = df.groupby(["status_bucket", "DeliveryStatusSanitized"]).size().reset_index(name="n")
detail_map = {}
for _, r in detail.iterrows():
    detail_map.setdefault(r["status_bucket"], []).append({"status": r["DeliveryStatusSanitized"], "n": int(r["n"])})

pay = df["PayMethodSanitized"].value_counts().reset_index()
pay.columns = ["method", "n"]
payment = pay.to_dict(orient="records")

sp = (
    df.groupby("salesperson_clean")
    .agg(units=("sale_id", "count"), revenue=("SalesPriceSanitized", "sum"))
    .reset_index()
    .sort_values("revenue", ascending=False)
    .head(8)
)
salespeople = sp.to_dict(orient="records")

st = (
    df.groupby("StateSanitized")
    .agg(units=("sale_id", "count"), revenue=("SalesPriceSanitized", "sum"))
    .reset_index()
    .sort_values("units", ascending=False)
    .head(8)
)
states = st.to_dict(orient="records")

out = {
    "kpi": kpi,
    "trend": trend,
    "family": family,
    "bucket_counts": bucket_counts,
    "detail_map": detail_map,
    "payment": payment,
    "salespeople": salespeople,
    "states": states,
}

with open("data/data.json", "w") as f:
    json.dump(out, f, indent=2, default=str)

print("OK — data/data.json gerado.")
