# 🏨 Konaklama Atlası

**Dil / Language:** [Türkçe](#tr) | [English](#en)

---

<a id="tr"></a>

## Türkçe

Türkiye'deki konaklama tesislerini keşfetmek için ücretsiz, mobil uyumlu bir açık veri rehberi. Otelleri, pansiyonları, apart otelleri, öğretmenevlerini, polisevlerini, kamu misafirhanelerini, bungalovları ve kamp alanlarını tek bir arayüzde bulmayı hedefler.

**[Konaklama Atlası'nı aç →](https://cisey.github.io/konaklama/index.html)** · [Resmî konaklama kaynakları](https://cisey.github.io/konaklama/resmi-konaklama.html)

> **Geliştirme aşaması:** Kocaeli ve Sakarya pilotu. Deneme yayını `pilot-kocaeli-sakarya` dalından yapılır. Uygulama henüz `main` dalına birleştirilmedi ve 81 ile genişletilmedi.

### 📚 Proje rehberi — buradan devam et

**[PROJECT_GUIDE.md — Proje rehberi, kararlar ve sıradaki işler](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/PROJECT_GUIDE.md)**

Yeni sohbette veya farklı bir yapay zekâ ile devam ederken ilk okunacak belge. [Geliştirme protokolü (AGENTS.md)](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/AGENTS.md) · [81 il otomasyon sözleşmesi](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/AUTOMATION.md).

### Özellikler

- İl, ilçe ve tesis türüne göre filtreleme; tesis adına göre arama
- Kaynak konumlarıyla harita, tesis bazlı Google Haritalar arama bağlantıları
- Kaynakta bulunan adres, telefon ve web sitesi bilgileri
- Favoriler, açık/koyu tema, mobil ve masaüstüne uyumlu tasarım
- Otel yıldızı filtresi (yalnızca kaynakta yıldızı belirtilen kayıtlar)
- Öğrenci yurtları için ayrı kategori
- Resmî kurum bağlantıları dizini; gerçek ve örnek veriler için ayrı modlar

### Pilot veri durumu

23 Aralık 2026 tarihli OSM pilot envanteri:

| İl | Aday tesis | İlçesi eşleştirilen | Adres alanı | Telefon | Web sitesi |
|---|---:|---:|---:|---:|---:|
| Kocaeli | 100 | 94 | 31 | 31 | 32 |
| Sakarya | 70 | 70 | 28 | 22 | 28 |
| **Toplam** | **170** | **164** | **59** | **53** | **60** |

Dokuz kayıtta OSM yıldız etiketi bulunuyor. Bu yıldızlar Google değerlendirme puanı veya Bakanlık tarafından doğrulanmış sınıflandırma değildir. Kayıtların konumu, iletişim bilgileri, faaliyette olması ve misafir kabul koşulları bağımsız saha doğrulamasından geçmemiştir. Olası tekrarlar inceleme için işaretlenir. Kayıt bulunmaması o bölgede tesis bulunmadığını göstermez.

### Veri kaynakları ve lisans

- [OpenStreetMap](https://www.openstreetmap.org/copyright): ODbL lisanslı tesis ve iletişim verileri.
- [Topografya](https://github.com/topografya/veri): OSM tabanlı, sürümü sabitlenmiş ilçe sınırları.
- Resmî kurumlar: Kültür ve Turizm Bakanlığı, MEB, EGM ve diğer kurumların ilgili bağlantıları. Yeniden kullanım izni belirsiz tesis listeleri kopyalanmaz.
- Google Haritalar bağlantıları doğrulama ve arama içindir. Google puanları ve yorumları topluca alınmaz veya yayımlanmaz.

Bu proje bir rezervasyon platformu değildir; canlı fiyat, müsaitlik veya misafir kabulü garantisi vermez.

### Teknik yapı ve geliştirme

HTML, CSS ve JavaScript ile oluşturulan statik GitHub Pages uygulaması; il bazlı JSON verileri, Python veri işleme araçları ve GitHub Actions kalite kontrolleri kullanır. Ücretli API veya servis gerekmez. Yalnızca seçili ilin veri dosyası yüklenir. Harita zemini internet bağlantısı gerektirir.

Pilot dalını klonlayıp yerel olarak çalıştırmak için:

```bash
git clone -b pilot-kocaeli-sakarya https://github.com/cisey/konaklama.git
cd konaklama
python -m http.server 8000
```

Ardından [localhost:8000](http://localhost:8000/) adresini açın.

Veri şeması ve JavaScript kontrolü için `python scripts/validate.py` ve `node --check app.js`; ağsız kalite raporu için `python scripts/audit.py`. Gerçek veri aktarımı `python scripts/import_osm.py` ile yürütülür; aday veriler inceleme yapılmadan yayımlanmaz.

### Yol haritası ve belgeler

- [Güncel durum](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/STATUS.md)
- [Yol haritası](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/ROADMAP.md)
- [Kaynaklar ve lisanslar](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/SOURCES.md)
- [Veri sözleşmesi](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/DATA.md)
- [81 il yayılım ve otomasyon sözleşmesi](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/AUTOMATION.md)
- [Pilot geliştirme PR'ı](https://github.com/cisey/konaklama/pull/1)

Pilot veri kalitesi ve kullanıcı deneyimi doğrulandıktan sonra kontrollü il gruplarıyla genişleme ve [Türkiye Atlası](https://cisey.github.io/turkiye-atlasi/) entegrasyonu planlanmaktadır. Ana atlas ve diğer kaynak projeler bağımsız tutulur.

---

<a id="en"></a>

## English

A free, mobile-friendly open-data guide for discovering accommodation facilities in Türkiye. It aims to bring hotels, guesthouses, aparthotels, teachers' guesthouses, police guesthouses, public-sector guesthouses, bungalows and campsites together in one interface.

**[Open Accommodation Atlas →](https://cisey.github.io/konaklama/index.html)** · [Official accommodation sources](https://cisey.github.io/konaklama/resmi-konaklama.html)

> **Development stage:** Kocaeli and Sakarya pilot. The test deployment is published from the `pilot-kocaeli-sakarya` branch. The application has not yet been merged into `main` or expanded to all 81 provinces.

### 📚 Project guide — continue here

**[PROJECT_GUIDE.md — Project guide, decisions and next steps](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/PROJECT_GUIDE.md)**

The first document to read when continuing in a new chat or with a different AI. [Development protocol (AGENTS.md)](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/AGENTS.md) · [81-province automation contract](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/AUTOMATION.md).

### Features

- Filter by province, district and facility type; search by facility name
- Map with source locations and facility-specific Google Maps search links
- Address, phone and website information available in the source
- Favorites, light/dark theme and mobile- and desktop-friendly design
- Hotel star filter (only records with stars specified in the source)
- Separate category for student dormitories
- Directory of official institution links; separate modes for real and sample data

### Pilot data status

OSM pilot inventory dated 23 December 2026:

| Province | Candidate facilities | District matched | Address field | Phone | Website |
|---|---:|---:|---:|---:|---:|
| Kocaeli | 100 | 94 | 31 | 31 | 32 |
| Sakarya | 70 | 70 | 28 | 22 | 28 |
| **Total** | **170** | **164** | **59** | **53** | **60** |

Nine records have an OSM star tag. These stars are not Google review ratings or a classification verified by the Ministry. The locations, contact details, operational status and guest acceptance conditions of the records have not undergone independent field verification. Potential duplicates are flagged for review. An absence of records does not indicate an absence of facilities in the area.

### Data sources and license

- [OpenStreetMap](https://www.openstreetmap.org/copyright): ODbL-licensed facility and contact data.
- [Topografya](https://github.com/topografya/veri): version-pinned OSM-based district boundaries.
- Official institutions: relevant links from the Ministry of Culture and Tourism, Ministry of National Education (MEB), General Directorate of Security (EGM), and other institutions. Facility lists with uncertain reuse permission are not copied.
- Google Maps links are for verification and search. Google ratings and reviews are not collected or published in bulk.

This project is not a booking platform; it provides no guarantee of live prices, availability or guest acceptance.

### Technical structure and development

A static GitHub Pages application built with HTML, CSS and JavaScript, using province-based JSON data, Python data processing tools and GitHub Actions quality checks. No paid API or service is required. Only the selected province's data file is loaded. The map background requires an internet connection.

To clone the pilot branch and run it locally:

```bash
git clone -b pilot-kocaeli-sakarya https://github.com/cisey/konaklama.git
cd konaklama
python -m http.server 8000
```

Then open [localhost:8000](http://localhost:8000/).

Use `python scripts/validate.py` and `node --check app.js` for the data schema and JavaScript checks, and `python scripts/audit.py` for the offline quality report. Real data import is carried out through `python scripts/import_osm.py`; candidate data is not published without review.

### Roadmap and documents

- [Current status](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/STATUS.md)
- [Roadmap](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/ROADMAP.md)
- [Sources and licenses](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/SOURCES.md)
- [Data contract](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/DATA.md)
- [81-province rollout and automation contract](https://github.com/cisey/konaklama/blob/pilot-kocaeli-sakarya/docs/AUTOMATION.md)
- [Pilot development PR](https://github.com/cisey/konaklama/pull/1)

After pilot data quality and user experience have been verified, expansion in controlled groups of provinces and integration with [Türkiye Atlası](https://cisey.github.io/turkiye-atlasi/) are planned. The main atlas and other source projects remain independent.
