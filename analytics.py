import pandas as pd

df = pd.read_csv("clean_merged.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

# 4(a) Şəhər x ay gəlir pivot cədvəli (yalnız tamamlanmış sifarişlər)
completed = df[df["status"] == "completed"].copy()
completed["month"] = completed["order_date"].dt.to_period("M").astype(str)

pivot_rev = completed.pivot_table(
    index="city",
    columns="month",
    values="amount",
    aggfunc="sum",
    fill_value=0
).round(2)

print("=== 4(a) ŞƏHƏR x AY GƏLİR PİVOT CƏDVƏLİ (COMPLETED) ===")
print(pivot_rev)

# 4(b) Müştərinin 1-ci və 2-ci sifarişi arasındakı günlərin medianası
sorted_df = df.sort_values(["customer_id", "order_date", "order_id"]).copy()
sorted_df["order_no"] = sorted_df.groupby("customer_id").cumcount() + 1
sorted_df["days_since_prev"] = sorted_df.groupby("customer_id")["order_date"].diff().dt.days

second_orders = sorted_df[sorted_df["order_no"] == 2]
median_days = second_orders["days_diff"] if "days_diff" in second_orders else second_orders["days_since_prev"]
print(f"\n=== 4(b) 1-Cİ VƏ 2-Cİ SİFARİŞ ARASINDAKI GÜNLƏRİN MEDİANASI ===")
print(f"Təkrar sifariş (2-ci sifariş) edən müştəri sayı: {len(second_orders)}")
print(f"Gün fərqinin medianası: {median_days.median()} gün")

# 4(c) Gəlirin ən çox olduğu ay və şəhər
city_totals = completed.groupby("city")["amount"].sum().round(2)
month_totals = completed.groupby("month")["amount"].sum().round(2)

top_city = city_totals.idxmax()
top_city_val = city_totals.max()
top_month = month_totals.idxmax()
top_month_val = month_totals.max()

print(f"\n=== 4(c) ƏN ÇOX GƏLİR OLAN ŞƏHƏR VƏ AY ===")
print(f"Ən çox gəlirli şəhər: {top_city} ({top_city_val} AZN)")
print(f"Ən çox gəlirli ay: {top_month} ({top_month_val} AZN)")
