# AGENTS.md — Açık Hukuk Otomasyonu Geliştirme ve İçerik Kuralları

1. **Mimari Akış:** Tüm içerikler önce `okf/modules/<modul>/chapters/*.md` altında yapılandırılır, ardından `scripts/build_data.py` ile `data/<modul>/` altına derlenir.
2. **Yargı Çevresi:** Tüm hukuki değerlendirmelerde Türkiye Cumhuriyeti mevzuatı (6098 s. TBK, 6102 s. TTK, 6100 s. HMK, 6698 s. KVKK, 6769 s. SMK) esas alınır.
3. **Minimum Yetki & Loglama:** Bilirkişi otomasyonunda tüm işlemler `00_Sistem_Loglari/YYYY/YYYYAAGG_SSDK.csv` formatında zaman damgalı olarak kaydedilir.
4. **İnsan Denetimi:** Üretilen her hukuki/teknik analiz çıktısı taslak niteliğindedir ve nihai imza/kanaat yetkisi hukukçuya/bilirkişiye aittir.
