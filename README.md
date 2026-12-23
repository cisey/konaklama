# Konaklama Atlası

Türkiye'nin konaklama tesislerini ücretsiz ve rezervasyonsuz keşfetme rehberi. İlk pilot: Kocaeli ve Sakarya. **Henüz yayın onayı yok.** 170 OSM aday kaydı (Kocaeli 100, Sakarya 70); işletme durumu ve konumlar fiziksel olarak doğrulanmadı. Örnek kayıtlar ayrı modda ve gerçek tesis değildir.

## Çalıştırma

`python -m http.server 8000` → http://localhost:8000/ (veya GitHub Actions'taki tek dosyalı önizleme artefaktı). GitHub Pages'a uyumlu göreli yollar. Sadece seçili ilin JSON'u okunur.

[Durum](docs/STATUS.md) · [Yol haritası](docs/ROADMAP.md) · [Kaynaklar ve lisanslar](docs/SOURCES.md) · [Veri sözleşmesi](docs/DATA.md)

## Geliştirme

`python scripts/validate.py` ve `node --check app.js`. PR denetimi ayrıca Chromium ile arayüzü sınar. OSM aktarımı yalnız pilot illeri için `python scripts/import_osm.py`; sonuçları ve riskleri incelemeden repoya aktarma. Gerçek ve demo verileri ayrı dizinlerdedir. Resmî kaynaklar sadece bağlantı olarak sunulur. Google verisi kullanılmaz.
