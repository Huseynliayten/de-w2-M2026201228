# Qərarlar Jurnalı (DECISIONS.md) — Tələbə ID: M2026201228

## 1. Boş məbləğlər (`amount` = `N/A` / `NaN`)
- **Qərar:** 178 boş `amount` sətri silindi.
- **Rədd edilən alternativ:** Boş dəyərləri orta/median məbləğ və ya `0` ilə doldurmaq.
- **Səbəb:** Gəlir və orta çek hesablamalarını təhrif etməmək, uydurma məbləğ yaratmamaq üçün silinmə seçildi.

## 2. Mənfi məbləğlər
- **Qərar:** 295 mənfi `amount` sətri təmizləmə zamanı çıxarıldı.
- **Rədd edilən alternativ:** Mənfi məbləğləri modulunu alaraq müsbətə çevirmək (`abs()`).
- **Səbəb:** Mənfi məbləğlərin xüsusi qaytarma/əməliyyat kodu kimi təsdiqi olmadığı üçün gəlir analitikasında yanlış nəticə verməməsi məqsədilə silindi.

## 3. Gələcək tarixlər (`> 2026-12-31`)
- **Qərar:** 2026 hesabat dövründən kənar 133 ədəd `15.03.2027` tarixli sətir kənarlaşdırıldı.
- **Rədd edilən alternativ:** Tarixi `2026` ili çərçivəsindəki hər hansı tarixə uyğunlaşdırmaq.
- **Səbəb:** Hesabat dövrü 2026-cı ili əhatə etdiyindən dövrdənkənar qeydlərin aylıq analitikaya daxil edilməsi doğru deyil.

## 4. IQR yuxarı outlier-lər (`> 113.99`)
- **Qərar:** 3,825 yuxarı outlier sətir silinmədi, `is_outlier=True` bayrağı ilə saxlanıldı.
- **Rədd edilən alternativ:** Bütün IQR outlier-ləri birbaşa silmək və ya yuxarı sərhədə `clip` etmək.
- **Səbəb:** Yüksək məbləğlər real böyük/korporativ sifariş ola biləcəyindən həm tam gəliri, həm də bayraq vasitəsilə süzülmüş analizi qorumaq daha etibarlıdır.

## 5. İstinad bütövlüyü (`left_only` / yetim `customer_id`)
- **Qərar:** `left` merge (`_merge == "left_only"`) ilə tapılan 846 müştərisiz sifariş analitik nəticədən çıxarıldı (yekunda 59,776 sətir).
- **Rədd edilən alternativ:** Müştəri məlumatı olmadan anonim/naməlum müştəri kimi saxlamaq və ya `inner` merge əvəzinə dublikatlı/yoxlanmamış birləşmə etmək.
- **Səbəb:** Şəhər üzrə analitikada müştəri cədvəli ilə uyğunlaşmayan sətirlərin şəhər bölgüsü olmur.

## 6. Şəhər və status standartlaşdırılması
- **Qərar:** Şəhər adları (`Bakı`, `Gəncə`, `Sumqayıt`, `Lənkəran`) və `status` dəyərləri NFC normallaşdırma, `strip`/`lower` və mapping ilə vahid formaya salındı.
- **Rədd edilən alternativ:** Hər fərqli yazılışı (`BAKU`, `baki`, ` Bakı `, `Completed` və s.) ayrı kateqoriya kimi saxlamaq.
- **Səbəb:** Eyni mahiyyətli dəyərlərin `groupby` və pivot cədvəllərində parçalanmasının qarşısını almaq.
