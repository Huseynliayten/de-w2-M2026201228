# Həftə 2 Yekun Hesabat — Tələbə ID: M2026201228

## 1. Xam Data və Sətir Sayları
- **Başlanğıc həcm:** `orders_2026201228.csv` — 61,598 sətir, 5 sütun; `customers_2026201228.jsonl` — 2,259 sətir, 4 sütun.
- **Yekun həcm:** Təmizlənmiş və birləşdirilmiş nəticə — **59,776 sətir** (müştərisi uyğunlaşan sifarişlər).

## 2. Altı Keyfiyyət Ölçüsü və Atılan Sətir Qruplarının Səbəbi
- **Tamlıq:** 106 boş `email` (`customers` — məlumat saxlanılıb/bayraqlanıb), 178 boş `amount` (`orders` — məbləğsiz sifariş sətirləri etibarsız sayıldığı üçün çıxarılıb).
- **Unikallıq:** 31 dublikat `customer_id` və 370 dublikat `order_id` — təkrar yükləmə/dublikat qeydlər biznes açarı üzrə təmizlənib.
- **Düzgünlük:** 295 mənfi `amount` — qeyri-mümkün mənfi məbləğ sətirləri silinib.
- **Ardıcıllıq:** 11 şəhər yazılış variantı və 4 `status` dəyəri (`new`, `Completed`, `completed`, `cancelled`) standartlaşdırılıb.
- **Vaxtında olma:** 133 ədəd `15.03.2027` tarixli qeyd — 2026 dövründən kənar olduğu üçün süzülüb/çıxarılıb.
- **Dəqiqlik:** `left` merge (`validate="many_to_one"`, `indicator=True`) nəticəsində 846 `left_only` sifariş aşkarlanıb; müştəri bazasında qarşılığı olmayan sətirlər təmiz analitik nəticəyə daxil edilməyib.

## 3. Outlier-lər üzrə Qərar və Əsaslandırma
- İlkin IQR yuxarı sərhəddən (`> 113.86`) kənarda 3,873 sətir, təmizləmə sonrası mərhələdə isə `> 113.99` həddində 3,825 sətir qeydə alınıb.
- Yüksək məbləğlər açıq texniki səhv kimi təsdiqlənmədiyi üçün (korporativ/böyük sifariş ehtimalı) birbaşa kütləvi silinməyib; qərarın yekun məntiqi `DECISIONS.md` faylında sənədləşdirilib.

## 4. Analitik Nəticələr
- **Şəhər x Ay pivot cədvəli (`completed`):** 4 şəhər (`Bakı`, `Gəncə`, `Lənkəran`, `Sumqayıt`) və 12 ay (`2026-01`–`2026-12`) üzrə gəlir cədvəli qurulub.
- **1-ci və 2-ci sifariş arası günlərin medianası:** **8.0 gün** (2,228 müştəri üzrə).
- **Ən çox gəlir verən şəhər:** **Bakı** (761,142.51 AZN).
- **Ən çox gəlir verən ay:** **2026-10** (332,008.86 AZN).

## 5. `pandas` vs `Polars lazy API` Müqayisəsi (3 Ölçmənin Ortası)
- **pandas:** 80.30 ms (`[84.73, 79.13, 77.06]` ms).
- **Polars lazy API:** 34.42 ms (`[48.43, 27.60, 27.21]` ms) — **2.33x sürət üstünlüyü**.
- **`explain()` planı:** Filtrlər və sütun proyeksiyası (`PROJECT 2/4 COLUMNS`) erkən tətbiq edilir, `INNER JOIN` və `AGGREGATE` planı optimallaşdırılır.

## 6. Əlavə Yoxlamalar və Öyrənilənlər
- **`df.sample(15, random_state=1)` yoxlaması:** Yalnız ilk sətrlərə baxmaq əvəzinə təsadüfi seçmə ilə faylın müxtəlif hissələrindəki format fərqləri, mənfi/boş məbləğlər və status variasiyaları daha real şəkildə müşahidə olundu[cite: 5].
- **`unicodedata.normalize("NFC", s)` və `explain(optimized=True)` yoxlaması:** Azərbaycan hərfləri (`ə`, `ı`, `ğ`, `ş`, `ç`, `ö`, `ü`) olan şəhər adlarında normallaşdırma bayt uyğunsuzluqlarının qarşısını alır, Polars-ın optimallaşdırılmış planı isə süzgəc və sütun seçiminin icradan əvvəl birləşdirildiyini göstərir[cite: 5].
- **Öyrənilən əsas nəticə:** Təmiz və sürətli data emalı yalnız kodun işləməsi ilə deyil, hər mərhələdə sətir saylarını ölçmək, qərarları əsaslandırmaq və lazy optimallaşdırmadan düzgün istifadə etməklə əldə olunur[cite: 5, 8].