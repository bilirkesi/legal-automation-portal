# Açık Hukuk Otomasyonu Portalı (`legal-automation-portal`)

Türk Hukuk Teknolojileri, **Claude for Legal TR Adaptasyonu**, **Yargı MCP Ekosistemi**, **UYAP .UDF Ön İşleme Hattı** ve **Multi-Agent Bilirkişi İş Akışları** için statik, çevrimdışı çalışabilen modüler çalışma ve simülasyon portalı.

## Dizin Yapısı
- `okf/`: Markdown tabanlı ham bilgi tabanı (Open Knowledge Format)
- `data/`: Ön yüz uygulamasını besleyen yapılandırılmış JSON veri havuzu
- `skills/`: İndirilebilir ve doğrudan ajanlara yüklenebilir `CLAUDE.md` ve `SKILL.md` şablonları
- `scripts/`: OKF -> JSON derleme betikleri (`build_data.py`)
- `site/`: Harici derleyici gerektirmeyen (Vanilla HTML/CSS/JS) çalışma ve simülasyon arayüzü
- `.github/workflows/deploy.yml`: GitHub Pages otomatik dağıtım iş akışı

## Kurulum ve Çalıştırma
1. Yerelde çalıştırmak için `site/index.html` dosyasını tarayıcıda açabilir veya `python -m http.server 8080 -d site` komutunu çalıştırabilirsiniz.
2. GitHub Pages üzerinde yayınlamak için depoyu GitHub'a yükleyin ve **Settings > Pages > Source** ayarını **GitHub Actions** olarak seçin.
