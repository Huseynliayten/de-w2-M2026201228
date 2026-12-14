# Qərarlar Jurnalı (DECISIONS.md) — Tələbə ID: M2026201228

1. **Boş məbləğlər (`amount` = `N/A` / `NaN`):** 178 sifariş sətri gəlir və orta məbləğ hesablamalarını təhrif etməmək üçün silindi; təsir edən sətir sayı `cleaning_log.csv`-də qeyd olundu.
2. **Mənfi məbləğlər:** 295 mənfi dəyərli sətir etibarlı satış gəliri analitikası üçün təmizləmə mərhələsində çıxarıldı.
3. **Gələcək tarixlər (`> 2026-12-31`):** 2026 hesabat dövründən kənar olan 133 gələcək tarixli (`15.03.2027`) sifariş sətri silindi.
4. **IQR yuxarı outlier-lər (`> 113.99`):** 3,825 yüksək məbləğli sətir real iri sifariş ola biləcəyi üçün silinmədi, `is_outlier=True` sütunu ilə saxlanıldı ki, həm tam dövriyyə, həm də outlier-siz təhlil mümkün olsun.
5. **İstinad bütövlüyü (`left_only` / yetim `customer_id`):** `customers` cədvəlində qarşılığı olmayan 846 sifariş `left join` (`_merge` yoxlaması) vasitəsilə müəyyən edildi və kənarlaşdırıldı; yekunda 59,776 etibarlı sətir qaldı.
6. **Şəhər və status standartlaşdırılması:** `Bakı`/`BAKU`/`baki`/` Bakı `, `Gəncə`/`Gence`/`GANJA`, `Sumqayıt`/`Sumgait`, `Lənkəran`/`Lankaran` və `Completed`/`completed` dəyərləri NFC normallaşdırma və kiçik hərf/mapping ilə vahid formaya gətirildi.
