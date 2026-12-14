import unicodedata
import pandas as pd

SID = "2026201228"
ORDERS_FILE = f"orders_{SID}.csv"
CUSTOMERS_FILE = f"customers_{SID}.jsonl"

log_rows = []

def record_step(step, before_n, after_n, reason):
    affected = abs(before_n - after_n)
    log_rows.append({
        "addım": step,
        "əvvəl_sətir": before_n,
        "sonra_sətir": after_n,
        "təsir_edən_sətir": affected,
        "səbəb": reason,
    })
    print(f"[{step}] əvvəl={before_n} -> sonra={after_n} | təsir_edən={affected} | səbəb={reason}")

orders_raw = pd.read_csv(ORDERS_FILE, na_values=["N/A", "-", "null", ""])
customers_raw = pd.read_json(CUSTOMERS_FILE, lines=True)

# --- CUSTOMERS TƏMİZLƏNMƏSİ ---
cust = customers_raw.copy()

b = len(cust)
cust = cust.drop_duplicates(subset=["customer_id"], keep="first")
record_step("Customers: dublikatların silinməsi", b, len(cust), "Eyni customer_id ilə təkrar müştəri sətirləri silindi")

b = len(cust)
city_map = {
    "bakı": "Bakı", "baki": "Bakı", "baku": "Bakı",
    "gəncə": "Gəncə", "gence": "Gəncə", "ganja": "Gəncə",
    "sumqayıt": "Sumqayıt", "sumgait": "Sumqayıt",
    "lənkəran": "Lənkəran", "lankaran": "Lənkəran",
}
cust["city"] = (
    cust["city"]
    .apply(lambda x: unicodedata.normalize("NFC", str(x)).strip().lower())
    .map(city_map)
    .fillna(cust["city"])
)
cust["city"] = cust["city"].astype("category")
cust["phone"] = cust["phone"].str.replace(r"\D", "", regex=True)
cust["email"] = cust["email"].str.strip().str.lower()
cust["email_missing"] = cust["email"].isna()
record_step("Customers: format və bayraq standartlaşdırılması", b, len(cust), "Şəhər adları NFC+map ilə birləşdirildi, telefon rəqəmlərə salındı, email_missing bayrağı əlavə edildi")

# --- ORDERS TƏMİZLƏNMƏSİ ---
ord_df = orders_raw.copy()

b = len(ord_df)
ord_df = ord_df.drop_duplicates(subset=["order_id"], keep="first")
record_step("Orders: dublikatların silinməsi", b, len(ord_df), "Eyni order_id ilə təkrar yüklənmiş sifariş sətirləri silindi")

b = len(ord_df)
ord_df = ord_df.dropna(subset=["amount"])
record_step("Orders: boş məbləğlərin silinməsi", b, len(ord_df), "Məbləği N/A (NaN) olan sifarişlər gəlir hesablamasının dəqiqliyi üçün silindi")

b = len(ord_df)
ord_df = ord_df[ord_df["amount"] > 0]
record_step("Orders: mənfi və sıfır məbləğlərin silinməsi", b, len(ord_df), "Mənfi məbləğli (qaytarma/xəta) sətirlər silindi")

b = len(ord_df)
ord_df["status"] = ord_df["status"].str.strip().str.lower().astype("category")
ord_df["order_date"] = pd.to_datetime(ord_df["order_date"], format="%d.%m.%Y", errors="coerce")
ord_df = ord_df[ord_df["order_date"] <= pd.Timestamp("2026-12-31")]
record_step("Orders: status və gələcək tarixlərin (2027) təmizlənməsi", b, len(ord_df), "Status kiçik hərfə salındı, 2026-dan sonrakı (15.03.2027) gələcək tarixli sətirlər silindi")

b = len(ord_df)
q1, q3 = ord_df["amount"].quantile([0.25, 0.75])
upper_fence = q3 + 1.5 * (q3 - q1)
ord_df["is_outlier"] = ord_df["amount"] > upper_fence
outlier_n = int(ord_df["is_outlier"].sum())
record_step("Orders: IQR outlier-lərin bayraqlanması", b, len(ord_df), f"{outlier_n} ədəd yuxarı outlier (>{upper_fence:.2f}) silinmədi, is_outlier=True bayrağı ilə saxlanıldı")

# --- MERGE (3-CÜ TAPŞIRIQ) ---
b = len(ord_df)
merged = ord_df.merge(cust, on="customer_id", how="left", validate="many_to_one", indicator=True)
unmatched_n = int((merged["_merge"] == "left_only").sum())
print(f"\nMerge _merge paylanması:\n{merged['_merge'].value_counts()}")
print(f"Müştərisi tapılmayan sifarişlərin sayı: {unmatched_n}")

clean_df = merged[merged["_merge"] == "both"].drop(columns=["_merge"]).copy()
record_step("Merge: müştərisi tapılmayan sifarişlərin silinməsi", b, len(clean_df), f"customers cədvəlində qarşılığı olmayan {unmatched_n} sifariş silindi")

log_df = pd.DataFrame(log_rows)
log_df.to_csv("cleaning_log.csv", index=False, encoding="utf-8")
clean_df.to_csv("clean_merged.csv", index=False, encoding="utf-8")
print("\ncleaning_log.csv və clean_merged.parquet yaradıldı.")
