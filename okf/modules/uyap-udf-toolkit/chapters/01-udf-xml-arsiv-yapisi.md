# UYAP .UDF Format Mühendisliği
UYAP Doküman Formatı (`.udf`), standart ZIP algoritması ile sıkıştırılmış bir XML (`content.xml`) arşividir.
- Python'un `zipfile` ve `xml.etree.ElementTree` modülleriyle harici bağımlılık olmadan metin ayıklanabilir.
- Çok sayfalı TIFF taramaları ve UDF belgeleri ön işleme hattından geçirilerek aranabilir PDF ve Markdown formatına dönüştürülür.
