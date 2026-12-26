# Konaklama Atlası

Türkiye'nin konaklama tesislerini ücretsiz ve rezervasyonsuz keşfetme rehberi. **81 il** kapsamı; kompakt mobil liste ve üstte yatay harita, altta iki sütunlu masaüstü çalışma düzeni (`Mobil / Masaüstü` görünüm seçici). 10.274 OSM kaynak adayı ve 10.138 normal görünür aday (30 ayrı inceleme adayı, 105 kapsam dışı yurt, 1 resmî hariç tutma). [Deneme yayını](https://cisey.github.io/konaklama/index.html) (ana dal ile birleştirilmemiştir). İşletme durumu ve konumlar fiziksel olarak doğrulanmadı. Örnek kayıtlar ayrı modda ve gerçek tesis değildir.

## Proje rehberi — buradan devam et

**[Proje rehberi, kararlar ve sıradaki işler](docs/PROJECT_GUIDE.md)** — yeni bir sohbet veya geliştirici için tek giriş noktası. [Geliştirme protokolü](AGENTS.md) · [81 il otomasyon sözleşmesi](docs/AUTOMATION.md).

[Nihai bağımsız denetim (235ac24)](docs/DOT_FINAL_AUDIT.md) · [İlk ulusal denetim](docs/DOT_NATIONAL_AUDIT.md) · [Güncel bakım planı](docs/NATIONAL_MAINTENANCE.md)

## Çalıştırma

`python -m http.server 8000` → http://localhost:8000/ (veya GitHub Actions'taki tek dosyalı önizleme artefaktı). GitHub Pages'a uyumlu göreli yollar. Sadece seçili ilin JSON'u okunur.

[Durum](docs/STATUS.md) · [Yol haritası](docs/ROADMAP.md) · [Kaynaklar ve lisanslar](docs/SOURCES.md) · [Veri sözleşmesi](docs/DATA.md)

## Geliştirme

`python scripts/validate.py` ve `node --check app.js`. PR denetimi ayrıca Chromium ile arayüzü sınar. Ulusal kaynak yenileme henüz onaylı değildir; ilk rollout tarihsel bir işlemdir. Mevcut onaylı kaynak dosyaları yeni veri için ayrı insan onayı ve dış yönetici onay zinciri doğrulanana kadar sabittir. Gerçek ve demo verileri ayrı dizinlerdedir. Resmî kaynaklar sadece bağlantı olarak sunulur. Google verisi kullanılmaz.

[Resmî konaklama kaynakları dizini](https://cisey.github.io/konaklama/resmi-konaklama.html): Kurumların izinli bağlantıları; tesis bazlı resmî katalog yol haritasındadır.

## Yayılım otomasyonu
[81 il otomasyon sözleşmesi](docs/AUTOMATION.md) · Ağsız kalite raporu: `python scripts/audit.py`. GitHub Actions aday verisini yayınlamaz; mevcut baz ile karşılaştırır ve rapor artefaktı üretir.

Genişleme öncesi [uyumluluk denetimi ve Türkiye Atlası entegrasyon sınırları](docs/INTEGRATION_AUDIT.md).

[26 Aralık bağımsız denetim düzeltme ve açık kaynak teyitleri](docs/AUDIT_FOLLOWUP_20261226.md). Ana dal ayrı; bu çalışma pilot tabanındadır.
