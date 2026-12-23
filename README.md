# Konaklama Atlası

Türkiye'nin konaklama tesislerini ücretsiz ve rezervasyonsuz keşfetme rehberi. İlk pilot: Kocaeli ve Sakarya. **Pilot deneme yayını:** [Konaklama Atlası](https://cisey.github.io/konaklama/index.html) (ana dal ile birleştirilmemiştir). 170 OSM aday kaydı (Kocaeli 100, Sakarya 70); 164 ilçe eşleştirmesi, 59 adres alanı, 53 telefon ve 60 web sitesi; işletme durumu ve konumlar fiziksel olarak doğrulanmadı. Örnek kayıtlar ayrı modda ve gerçek tesis değildir.

## Proje rehberi — buradan devam et

**[Proje rehberi, kararlar ve sıradaki işler](docs/PROJECT_GUIDE.md)** — yeni bir sohbet veya geliştirici için tek giriş noktası. [Geliştirme protokolü](AGENTS.md) · [81 il otomasyon sözleşmesi](docs/AUTOMATION.md).

## Çalıştırma

`python -m http.server 8000` → http://localhost:8000/ (veya GitHub Actions'taki tek dosyalı önizleme artefaktı). GitHub Pages'a uyumlu göreli yollar. Sadece seçili ilin JSON'u okunur.

[Durum](docs/STATUS.md) · [Yol haritası](docs/ROADMAP.md) · [Kaynaklar ve lisanslar](docs/SOURCES.md) · [Veri sözleşmesi](docs/DATA.md)

## Geliştirme

`python scripts/validate.py` ve `node --check app.js`. PR denetimi ayrıca Chromium ile arayüzü sınar. OSM aktarımı yalnız pilot illeri için `python scripts/import_osm.py`; sonuçları ve riskleri incelemeden repoya aktarma. Gerçek ve demo verileri ayrı dizinlerdedir. Resmî kaynaklar sadece bağlantı olarak sunulur. Google verisi kullanılmaz.

[Resmî konaklama kaynakları dizini](https://cisey.github.io/konaklama/resmi-konaklama.html): Kurumların izinli bağlantıları; tesis bazlı resmî katalog yol haritasındadır.

## Yayılım otomasyonu
[81 il otomasyon sözleşmesi](docs/AUTOMATION.md) · Ağsız kalite raporu: `python scripts/audit.py`. GitHub Actions aday verisini yayınlamaz; mevcut baz ile karşılaştırır ve rapor artefaktı üretir.

Genişleme öncesi [uyumluluk denetimi ve Türkiye Atlası entegrasyon sınırları](docs/INTEGRATION_AUDIT.md).
