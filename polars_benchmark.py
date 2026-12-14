import time
import pandas as pd
import polars as pl

SID = "2026201228"
ORDERS_FILE = f"orders_{SID}.csv"
CUSTOMERS_FILE = f"customers_{SID}.jsonl"

city_map = {
    "bakı": "Bakı", "baki": "Bakı", "baku": "Bakı",
    "gəncə": "Gəncə", "gence": "Gəncə", "ganja": "Gəncə",
    "sumqayıt": "Sumqayıt", "sumgait": "Sumqayıt",
    "lənkəran": "Lənkəran", "lankaran": "Lənkəran",
}

def run_pandas():
    cust = pd.read_json(CUSTOMERS_FILE, lines=True).drop_duplicates(subset=["customer_id"], keep="first")
    cust["city"] = (
        cust["city"].astype(str).str.strip().str.lower().map(city_map).fillna(cust["city"])
    )
    cust = cust[["customer_id", "city"]]

    ords = pd.read_csv(ORDERS_FILE, na_values=["N/A", "-", "null", ""])
    ords = ords.drop_duplicates(subset=["order_id"], keep="first")
    ords = ords.dropna(subset=["amount"])
    ords = ords[ords["amount"] > 0]
    ords["status"] = ords["status"].astype(str).str.strip().str.lower()
    ords["order_date"] = pd.to_datetime(ords["order_date"], format="%d.%m.%Y", errors="coerce")
    ords = ords[(ords["status"] == "completed") & (ords["order_date"] <= pd.Timestamp("2026-12-31"))]
    ords["month"] = ords["order_date"].dt.to_period("M").astype(str)

    merged = ords.merge(cust, on="customer_id", how="inner")
    pivot_df = merged.pivot_table(
        index="city", columns="month", values="amount", aggfunc="sum", fill_value=0
    ).round(2)
    return pivot_df

def build_polars_lazy():
    q_cust = (
        pl.scan_ndjson(CUSTOMERS_FILE)
        .unique(subset=["customer_id"], keep="first")
        .with_columns(
            pl.col("city")
            .cast(pl.Utf8)
            .str.strip_chars()
            .str.to_lowercase()
            .replace(city_map)
            .alias("city")
        )
        .select(["customer_id", "city"])
    )

    q_ords = (
        pl.scan_csv(ORDERS_FILE, null_values=["N/A", "-", "null", ""])
        .unique(subset=["order_id"], keep="first")
        .filter(pl.col("amount").is_not_null() & (pl.col("amount") > 0))
        .with_columns([
            pl.col("status").cast(pl.Utf8).str.strip_chars().str.to_lowercase(),
            pl.col("order_date").str.to_date("%d.%m.%Y", strict=False),
        ])
        .filter(
            (pl.col("status") == "completed") &
            (pl.col("order_date") <= pl.date(2026, 12, 31))
        )
        .with_columns(pl.col("order_date").dt.strftime("%Y-%m").alias("month"))
    )

    q_agg = (
        q_ords.join(q_cust, on="customer_id", how="inner")
        .group_by(["city", "month"])
        .agg(pl.col("amount").sum().round(2).alias("revenue"))
    )
    return q_agg

pd_durations = []
for _ in range(3):
    t0 = time.perf_counter()
    pd_res = run_pandas()
    pd_durations.append(time.perf_counter() - t0)

pl_durations = []
for _ in range(3):
    t0 = time.perf_counter()
    pl_long = build_polars_lazy().collect()
    pl_durations.append(time.perf_counter() - t0)

pl_pivot = pl_long.pivot(on="month", index="city", values="revenue").fill_null(0).sort("city")

pd_avg_ms = (sum(pd_durations) / 3) * 1000
pl_avg_ms = (sum(pl_durations) / 3) * 1000

print("=== 5. PANDAS VS POLARS LAZY MÜQAYİSƏ (3 ÖLÇMƏNİN ORTASI) ===")
print(f"pandas ölçmələri (ms): {[round(x*1000, 2) for x in pd_durations]} -> Orta: {pd_avg_ms:.2f} ms")
print(f"Polars lazy ölçmələri (ms): {[round(x*1000, 2) for x in pl_durations]} -> Orta: {pl_avg_ms:.2f} ms")
if pl_avg_ms > 0:
    print(f"Sürət nisbəti (pandas / Polars): {pd_avg_ms / pl_avg_ms:.2f}x")

print("\n=== POLARS PIVOT NƏTİCƏSİ ===")
print(pl_pivot)

print("\n=== POLARS EXPLAIN() PLANI ===")
print(build_polars_lazy().explain())
