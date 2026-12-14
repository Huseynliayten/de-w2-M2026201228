import pandas as pd

SID = "2026201228"
ORDERS_FILE = f"orders_{SID}.csv"
CUSTOMERS_FILE = f"customers_{SID}.jsonl"

orders_raw = pd.read_csv(ORDERS_FILE, na_values=["N/A", "-", "null", ""])
customers_raw = pd.read_json(CUSTOMERS_FILE, lines=True)

print("=== 1. TANIMA: ORDERS ===")
print("Shape:", orders_raw.shape)
print(orders_raw.info())
print("\nOrders boşluqlar:\n", orders_raw.isna().sum())
print("\nOrders status value_counts:\n", orders_raw["status"].value_counts(dropna=False))

print("\n=== 1. TANIMA: CUSTOMERS ===")
print("Shape:", customers_raw.shape)
print(customers_raw.info())
print("\nCustomers boşluqlar:\n", customers_raw.isna().sum())
print("\nCustomers city value_counts:\n", customers_raw["city"].value_counts(dropna=False))

print("\n=== TƏSADÜFİ 15 SƏTİR (ORDERS) ===")
print(orders_raw.sample(15, random_state=1))

print("\n=== 2. ALTI KEYFİYYƏT ÖLÇÜSÜ ===")
# 1. Tamlıq (completeness)
missing_email = customers_raw["email"].isna().sum()
missing_amount = orders_raw["amount"].isna().sum()
print(f"Tamlıq (completeness): customers email boş = {missing_email}, orders amount boş = {missing_amount}")

# 2. Unikallıq (uniqueness)
dup_cust = customers_raw.duplicated(subset=["customer_id"]).sum()
dup_ord = orders_raw.duplicated(subset=["order_id"]).sum()
print(f"Unikallıq (uniqueness): customers dublikat = {dup_cust}, orders dublikat = {dup_ord}")

# 3. Düzgünlük (validity)
neg_amount = (orders_raw["amount"] < 0).sum()
q1, q3 = orders_raw["amount"].quantile([0.25, 0.75])
iqr = q3 - q1
high_fence = q3 + 1.5 * iqr
outliers_cnt = (orders_raw["amount"] > high_fence).sum()
print(f"Düzgünlük (validity): mənfi məbləğ = {neg_amount}, IQR outlier (>{high_fence:.2f}) = {outliers_cnt}")

# 4. Ardıcıllıq (consistency)
print("Ardıcıllıq (consistency) - şəhər variantları:", customers_raw["city"].unique().tolist())
print("Ardıcıllıq (consistency) - status variantları:", orders_raw["status"].unique().tolist())

# 5. Vaxtında olma (timeliness)
parsed_dates = pd.to_datetime(orders_raw["order_date"], format="%d.%m.%Y", errors="coerce")
future_dates = (parsed_dates > pd.Timestamp("2026-12-31")).sum()
print(f"Vaxtında olma (timeliness): 2026-dan sonrakı tarixlər = {future_dates}")

# 6. Dəqiqlik / istinad bütövlüyü (accuracy)
orphan_orders = (~orders_raw["customer_id"].isin(customers_raw["customer_id"])).sum()
print(f"Dəqiqlik (accuracy): müştəri cədvəlində olmayan customer_id-li sifarişlər = {orphan_orders}")
