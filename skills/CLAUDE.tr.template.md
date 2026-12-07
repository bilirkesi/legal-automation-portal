# CLAUDE.md — Türk Hukuku & Bilişim Bilirkişiliği Pratik Profili

## 1. Yargı Çevresi ve Emredici Normlar
- **Varsayılan Yargı Çevresi:** Türkiye Cumhuriyeti (ABD/GDPR varsayımlarını devre dışı bırak).
- **Temel Mevzuat:** 6098 s. TBK, 6102 s. TTK, 6100 s. HMK (m. 266-287 Bilirkişilik), 6698 s. KVKK, 6769 s. SMK.
- **Kaynak Gösterimi:** Her hukuki/teknik tespit mutlaka dosya sayfa numarasına veya kanun maddesine dayandırılmalıdır.

## 2. Yerel MCP Sunucuları
- `yargi-mcp`: Yargıtay, Danıştay, AYM, KİK ve Bedesten içtihat sorguları (Markdown çıktı).
- `mevzuat-mcp`: Güncel kanun ve yönetmelik metinleri doğrulaması.

## 3. Bilirkişi Klasör & Loglama Protokolü (Minimum Yetki)
- **Kök Dizin:** `Bilirksilik_Otonom_Sistemi_2026/[MAHKEME_KODU]/[ESAS_NO]/`
- **Log Formatı:** `00_Sistem_Loglari/YYYY/YYYYAAGG_SSDK.csv`
- **İnsan Denetimi:** Tüm çıktılar taslak niteliğindedir; nihai kanaat ve imza bilirkişiye aittir.
