# 🏨 Konaklama Atlası

**Dil / Language:** [Türkçe](#tr) | [English](#en)

---

<a id="tr"></a>

## Türkçe

Türkiye çapında ücretsiz, mobil uyumlu konaklama rehberi.

**[Konaklama Atlası'nı aç →](https://cisey.github.io/konaklama/)**

- 81 ilde Local Radar'dan derlenen 13.303 görünür tesis adayı.
- İl, ilçe, tesis türü, puan ve yorum sayısı filtreleri; isimle arama, harita, favoriler.
- Açık/koyu tema; mobil ve masaüstü görünümleri.
- Sol menüden Türkiye, Gezi, Lezzet ve Yakıt ve Şarj Atlaslarına erişim.

### Veri ve kapsam

Yayınlanan kayıtlar geçmiş Local Radar çıktılarından derlenmiştir; canlı Google sorgusu yapılmaz. Puan ve yorum sayıları tarihsel kaynak değerleridir. Tesis kimliği, faaliyeti, gösterilen kaynak konumu ve giriş noktası bağımsız olarak doğrulanmış sayılmaz. Resmî yıldız eşleşmesi yalnız doğrulanmış kayıtlar için gösterilir. Kaynağın yeniden kullanım izni ayrıca değerlendirilmelidir. Eski OSM konaklama envanteri tarihsel ayrı katmandır; yeni konaklama kaynak taraması yapılmaz. OSM harita zemini ve sınır atıfları harita için korunur.

Rezervasyon, güncel fiyat veya müsaitlik garantisi verilmez. Türkiye Atlası'na sol menü bağlantısı vardır; ortak veri/rota entegrasyonu ayrı iştir.

### Geliştirme ve yayın

Ana üretim dalı **main**. GitHub Actions testleri geçtikten sonra yalnız main'den aynı GitHub Pages adresine yayın yapılır. Pilot dalı geçmiş ve QA için korunur.

```bash
git clone https://github.com/cisey/konaklama.git
cd konaklama
python -m http.server 8000
```

[Proje rehberi](docs/PROJECT_GUIDE.md) · [Geliştirme protokolü](AGENTS.md) · [Durum](docs/STATUS.md) · [Yol haritası](docs/ROADMAP.md) · [Kaynaklar ve lisanslar](docs/SOURCES.md) · [Veri sözleşmesi](docs/DATA.md) · [Otomasyon](docs/AUTOMATION.md) · [Entegrasyon denetimi](docs/INTEGRATION_AUDIT.md) · [Resmî kaynaklar](https://cisey.github.io/konaklama/resmi-konaklama.html).

---

<a id="en"></a>

## English

A free, mobile-friendly accommodation guide covering Türkiye.

**[Open Accommodation Atlas →](https://cisey.github.io/konaklama/)**

- 13,303 visible accommodation candidates compiled from Local Radar across 81 provinces.
- Province, district, accommodation type, rating and review count filters; name search, map and favorites.
- Light/dark themes; mobile and desktop layouts.
- Access to Türkiye, Travel, Food, and Fuel & Charging Atlases from the side menu.

### Data and scope

Published records were compiled from historical Local Radar outputs; there are no live Google queries. Ratings and review counts are historical source values. Facility identity, operational status, displayed source location and access point have not been independently verified. Official star classifications are shown only for verified matches. Source reuse permission requires separate assessment. The older OSM accommodation inventory is a historical separate layer; no new accommodation source scan is performed. OSM map tiles and boundary attribution are retained for mapping.

No reservation, current price or availability guarantee is provided. The side menu links to Türkiye Atlas; shared data and route integration are separate work.

### Development and deployment

The production branch is **main**. After GitHub Actions checks pass, deployment is made from main only to the same GitHub Pages address. The pilot branch is retained for history and QA.

```bash
git clone https://github.com/cisey/konaklama.git
cd konaklama
python -m http.server 8000
```

[Project guide](docs/PROJECT_GUIDE.md) · [Development protocol](AGENTS.md) · [Status](docs/STATUS.md) · [Roadmap](docs/ROADMAP.md) · [Sources and licenses](docs/SOURCES.md) · [Data contract](docs/DATA.md) · [Automation](docs/AUTOMATION.md) · [Integration audit](docs/INTEGRATION_AUDIT.md) · [Official sources](https://cisey.github.io/konaklama/resmi-konaklama.html).
