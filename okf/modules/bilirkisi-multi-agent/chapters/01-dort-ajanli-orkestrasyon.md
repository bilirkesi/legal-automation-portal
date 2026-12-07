# Multi-Agent Bilirkişi İş Akışı ve NotebookLM Bilgi Odası
1. **Ajan 1 (Tasnif & Dönüştürücü):** Mahkeme bazlı (`IST_13_ATM/2025_129_E/`) gelen UDF/TIFF dosyalarını PDF'e çevirir ve `YYYYAAGG_SSDK.csv` logunu işler.
2. **Ajan 2 (Analist):** Dava Kimlik Kartı ve kronoloji tablosunu çıkarır.
3. **Ajan 3 (Mevzuat & Çapraz Sorgu):** NotebookLM Bilgi Odası üzerinden beyan-log çelişkilerini ve TTK/HMK maddelerini denetler.
4. **Ajan 4 (Rapor Yazarı):** HMK m. 279 formatında taslak raporu üretir.
