# Həftə 2 Yekun Hesabat (REPORT.md) — Tələbə ID: M2026201228

## 1. Xam Data və 6 Keyfiyyət Ölçüsü
- **Xam həcm:** `orders_2026201228.csv` — 61,598 sətir, 5 sütun; `customers_2026201228.jsonl` — 2,259 sətir, 4 sütun.
- **Tamlıq:** 106 boş `email` (`customers`), 178 boş `amount` (`orders`).
- **Unikallıq:** 31 dublikat `customer_id`, 370 dublikat `order_id`.
- **Düzgünlük:** 295 mənfi `amount`, 3,873 ilkin IQR yuxarı outlier (`> 113.86`, təmizləmə sonrası mərhələdə 3,825 sətir `> 113.99`).
- **Ardıcıllıq:** 11 fərqli şəhər yazılış variantı və 4 fərqli `status` dəyəri (`new`, `Completed`, `completed`, `cancelled`).
- **Vaxtında olma:** 133 ədəd 2026-dan sonrakı tarix (`15.03.2027`).
- **Dəqiqlik:** `merge` sonrası 846 yetim (`left_only`) sifariş; təmiz birləşmiş nəticə: **59,776 sətir**.

## 2. Analitik Nəticələr (`completed` sifarişlər və təkrar sifarişlər)
- **Şəhər x Ay pivot cədvəli:** 4 şəhər (`Bakı`, `Gəncə`, `Lənkəran`, `Sumqayıt`) və 12 ay (`2026-01`–`2026-12`) üzrə tamamlanmış sifariş gəlirləri hesablandı.
- **1-ci və 2-ci sifariş arası günlərin medianası:** **8.0 gün** (2,228 müştəri üzrə).
- **Ən çox gəlir verən şəhər:** **Bakı** (761,142.51 AZN).
- **Ən çox gəlir verən ay:** **2026-10** (332,008.86 AZN).

## 3. `pandas` vs `Polars lazy API` Müqayisəsi (3 Ölçmənin Ortası)
- **pandas:** 80.30 ms (`[84.73, 79.13, 77.06]` ms).
- **Polars lazy API:** 34.42 ms (`[48.43, 27.60, 27.21]` ms) — **2.33x sürət üstünlüyü**.
- **`explain()` müşahidəsi:** Lazy plan filtrləri və sütun seçimini (`PROJECT 2/4 COLUMNS`) erkən tətbiq edərək `INNER JOIN` və `AGGREGATE` əməliyyatlarını birləşdirir.
