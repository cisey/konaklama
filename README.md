# 🏨 Konaklama Atlası

Türkiye'deki konaklama tesislerini keşfetmek için ücretsiz, mobil uyumlu bir açık veri rehberi. Otelleri, pansiyonları, apart otelleri, öğretmenevlerini, polisevlerini, kamu misafirhanelerini, bungalovları ve kamp alanlarını tek bir arayüzde bulmayı hedefler.

**[Konaklama Atlası'nı aç →](https://cisey.github.io/konaklama/index.html)** · [Resmî konaklama kaynakları](https://cisey.github.io/konaklama/resmi-konaklama.html)

> **Geliştirme aşaması:** Kocaeli ve Sakarya pilotu. Deneme yayını `pilot-kocaeli-sakarya` dalından yapılır. Uygulama henüz `main` dalına birleştirilmedi ve 81 ile genişletilmedi.

## 📚 Proje rehberi — buradan devam et

**[PROJECT_GUIDE.md — Proje rehberi, kararlar ve sıradaki işler](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/PROJECT_GUIDE.md)**

Yeni sohbette veya farklı bir yapay zekâ ile devam ederken ilk okunacak belge. [Geliştirme protokolü (AGENTS.md)](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/AGENTS.md) · [81 il otomasyon sözleşmesi](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/AUTOMATION.md).

## Özellikler

- İl, ilçe ve tesis türüne göre filtreleme; tesis adına göre arama
- Kaynak konumlarıyla harita, tesis bazlı Google Haritalar arama bağlantıları
- Kaynakta bulunan adres, telefon ve web sitesi bilgileri
- Favoriler, açık/koyu tema, mobil ve masaüstüne uyumlu tasarım
- Otel yıldızı filtresi (yalnızca kaynakta yıldızı belirtilen kayıtlar)
- Öğrenci yurtları için ayrı kategori
- Resmî kurum bağlantıları dizini; gerçek ve örnek veriler için ayrı modlar

## Pilot veri durumu

23 Aralık 2026 tarihli OSM pilot envanteri:

| İl | Aday tesis | İlçesi eşleştirilen | Adres alanı | Telefon | Web sitesi |
|---|---:|---:|---:|---:|---:|
| Kocaeli | 100 | 94 | 31 | 31 | 32 |
| Sakarya | 70 | 70 | 28 | 22 | 28 |
| **Toplam** | **170** | **164** | **59** | **53** | **60** |

Dokuz kayıtta OSM yıldız etiketi bulunuyor. Bu yıldızlar Google değerlendirme puanı veya Bakanlık tarafından doğrulanmış sınıflandırma değildir. Kayıtların konumu, iletişim bilgileri, faaliyette olması ve misafir kabul koşulları bağımsız saha doğrulamasından geçmemiştir. Olası tekrarlar inceleme için işaretlenir. Kayıt bulunmaması o bölgede tesis bulunmadığını göstermez.

## Veri kaynakları ve lisans

- [OpenStreetMap](https://www.openstreetmap.org/copyright): ODbL lisanslı tesis ve iletişim verileri.
- [Topografya](https://github.com/topografya/veri): OSM tabanlı, sürümü sabitlenmiş ilçe sınırları.
- Resmî kurumlar: Kültür ve Turizm Bakanlığı, MEB, EGM ve diğer kurumların ilgili bağlantıları. Yeniden kullanım izni belirsiz tesis listeleri kopyalanmaz.
- Google Haritalar bağlantıları doğrulama ve arama içindir. Google puanları ve yorumları topluca alınmaz veya yayımlanmaz.

Bu proje bir rezervasyon platformu değildir; canlı fiyat, müsaitlik veya misafir kabulü garantisi vermez.

## Teknik yapı ve geliştirme

HTML, CSS ve JavaScript ile oluşturulan statik GitHub Pages uygulaması; il bazlı JSON verileri, Python veri işleme araçları ve GitHub Actions kalite kontrolleri kullanır. Ücretli API veya servis gerekmez. Yalnızca seçili ilin veri dosyası yüklenir. Harita zemini internet bağlantısı gerektirir.

Pilot dalını klonlayıp yerel olarak çalıştırmak için:

```bash
git clone -b pilot-kocaeli-sakarya https://github.com/cisey/konaklama.git
cd konaklama
python -m http.server 8000
```

Ardından [localhost:8000](http://localhost:8000/) adresini açın.

Veri şeması ve JavaScript kontrolü için `python scripts/validate.py` ve `node --check app.js`; ağsız kalite raporu için `python scripts/audit.py`. Gerçek veri aktarımı `python scripts/import_osm.py` ile yürütülür; aday veriler inceleme yapılmadan yayımlanmaz.

## Yol haritası ve belgeler

- [Güncel durum](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/STATUS.md)
- [Yol haritası](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/ROADMAP.md)
- [Kaynaklar ve lisanslar](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/SOURCES.md)
- [Veri sözleşmesi](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/DATA.md)
- [81 il yayılım ve otomasyon sözleşmesi](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/AUTOMATION.md)
- [Pilot geliştirme PR'ı](https://github.com/cisey/konaklama/pull/1)

Pilot veri kalitesi ve kullanıcı deneyimi doğrulandıktan sonra kontrollü il gruplarıyla genişleme ve [Türkiye Atlası](https://cisey.github.io/turkiye-atlasi/) entegrasyonu planlanmaktadır. Ana atlas ve diğer kaynak projeler bağımsız tutulur.

---

## English

**Accommodation Atlas** is a free, mobile-friendly, open-data lodging directory for Türkiye. It brings accommodation categories, province/district filters, map links and available contact information together without a booking system. The current pilot covers Kocaeli and Sakarya using OpenStreetMap data. Facility details are not independently verified; official sources are provided as reference links. Nationwide coverage and integration with Türkiye Atlası are planned after pilot approval.

[Live pilot](https://cisey.github.io/konaklama/index.html) · [Data sources and licensing](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/SOURCES.md)
