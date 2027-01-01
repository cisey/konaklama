## 1 Ocak 2027 — aktif yayın ve ana dal kararı

- Canlı adres: https://cisey.github.io/konaklama/
- Son doğrulanan pilot yayın: [09137d3](https://github.com/cisey/konaklama/commit/09137d3002a9ec86a646ff6368d984d09083fc01), [Actions 53149901784](https://github.com/cisey/konaklama/actions/runs/53149901784). Ayrı açılış ekranı kaldırıldı.
- Kullanıcı kararı: main üretim dalı; pilot dalı korunur. Yayın workflow'u yalnız main'den dağıtım yapar. Aynı adres ve mevcut 81 il/13.303 görünür Local Radar kaydı korunur.
- Konaklama sol menüsünde Türkiye Atlası bağlantısı ilk sırada. Karşılıklı bağlantı ayrı veri ve rota entegrasyonundan farklıdır.
- Konum/kimlik, yorum/puan güncelliği ve kaynak yeniden kullanım izni bağımsız doğrulanmış değildir. Aşağıdaki eski OSM ve pilot belgeleri tarihsel kayıttır; yeni OSM konaklama taraması yoktur.

# Konaklama Atlası — proje rehberi ve devam noktası

## 26 Aralık 2026 — Denetim düzeltmeleri (aday)

[K01–K09 durum tablosu ve kalan gerçek kaynak teyitleri](AUDIT_FOLLOWUP_20261226.md). 81 ham il dosyası ve gerçek kayıt üyeliği değişmedi; görünürlük/alias kararları, ilçe kaynağı, resmî sayfa hash doğrulaması ve tema rengi düzeltildi. Taslak inceleme; yayın ve fiziksel kabul ayrı.

## 26 Aralık 2026 — Atlas ailesi tasarım sistemi v1 (taslak)

- Canlı `index.html` ve `style.css` SHA256 değerleri pilot-kocaeli-sakarya
  tabanı `526637c` ile byte eşleşti; main/staging değil.
- `style.css`, tema meta rengi için tek `app.js` sabiti: ortak nötr yüzey,
  15px başlık, 12px meta, 44px kontroller; sıcak amber konaklama rengi,
  mevcut kompakt liste, masaüstü çalışma alanı ve kaynak sınırları korunur.
- Görsel kontrol: 360/390/1366 px Chromium açık/koyu (6/6), gerçek pilot
  girişinde sabit kaynak hash doğrulaması + favori aç/kapat; mevcut demo
  kartları ile ekran görüntüsü. 0 yatay taşma / sayfa hatası, kapsam 3/3
  (UTF-8 Python), JS sözdizimi geçti. Windows CRLF checkout farkı nedeniyle
  tarayıcı fixture'ında Git blob baytları kullanıldı, veri değişmedi.
- `atlas-theme-v1` ayrı taslak; fiziksel cihaz/canlı yayın ve dış harita
  servisleri yeniden doğrulanmadı. Main veya Pages değiştirilmedi.

## Güncel devam noktası — 24.12.2026

**Son kullanıcı kararı:** 24.12.2026: Kullanıcı kararıyla yurtlar (ham türü veya kalite dizininde yorumlanan `yurt`) rehberden, filtrelerden, haritadan, favori görünümünden ve aday entegrasyon köprüsünden çıkarıldı; ham OSM kimlikleri ve mevcut favori deposu silinmez. Normal kartlarda yalnız Google arama bağlantısı ve favori düğmesi; şüpheli/resmî hariç adaylara Google bağlantısı verilmez. ODbL atfı ve kaynak veri korunur. Masaüstünde sol filtre paneli, içerik sütununun üstünde yatay harita, altında iki sütun kart; mobil düzen korunur. Ham 10.274 kayıt; 105 yurt kapsam dışı (99 normal, 6 şüpheli), 10.138 normal, 30 ayrı inceleme, 1 resmî hariç. 0 rota uygun.

**Kart sadeleştirme:** Kart konum satırı yalnız il · ilçe; açık adres ve tesis olanakları kartlarda gösterilmez, kaynak verileri ve olanak filtreleri korunur. Google Haritalar arama bağlantısının görünen etiketi `Konum ↗`; aday/istisna güvenlik uyarıları korunur.

**Örnek modu:** Örnekleri göster kontrolü canlı site ve taşınabilir önizlemede varsayılan gizli; örnek kayıtların ayrı test modu yalnız localhost geliştirme ortamında etkin. Üretimde gerçek verilerle devam edilir.

**Konum bağlantısı:** Konum bağlantısı favori düğmesinin yanında kartın üstündedir. Google Haritalar URL sorgusu tesis adı, türü, ilçe ve il ile üretilir; teyitsiz OSM sokak/kapı numarası aramaya eklenmez. Bu bir işletme araması, doğrulanmış Google Place ID veya giriş konumu değildir. Demo, şüpheli ve resmî hariç adaylara bağlantı verilmez.

Önceki paket (tarihsel):

**Kompakt tasarım, masaüstü görünüm ve son hal paketi — 24.12.2026:** PR #2 (`nihai-denetim-guvenlik` @ `867aaa238a8001d9ccb820b2ff8a2f3c6b410bc5`) `pilot-kocaeli-sakarya` dalına fast-forward edildi ([235ac24 nihai bağımsız denetim](DOT_FINAL_AUDIT.md) onay zinciri, `release.json` SHA-256 doğrulaması ve 36 inceleme adayı korundu). Ham 10.274 benzersiz OSM kimliği, 81 il, 196 ilçe uyarısı, 657 mükerrer inceleme girdisi (924 kimlik), 29 yurt yorumu, 36 ayrı şüpheli aday, 1 resmî hariç, 10.237 normal aday ve 0 rota uygun sabit kaldı; veri/kaynak dosyalarına dokunulmadı. Her iki sayfaya (`index.html`, `resmi-konaklama.html`) kardeş atlaslarla uyumlu `data-layout` (`Mobil / Masaüstü`, `konaklama:layout`) görünüm anahtarı, yapışkan `236px` sol filtre panelli masaüstü çalışma düzeni, kompakt mobil bitişik liste ve kart diyeti, harita-kart `focusMarker` odağı, `no-cache` + sekme içi maks. 4 illik doğrulanmış bellek önbelleği (`release.json` hâlâ `no-store`) ve kök `.gitignore` güncellendi. Yerel doğrulama geçti (57/57 Python testi, `qa_data.py`, `node --check`, `release-consistency.cjs`, `preview.py`); Actions Chromium QA ve Pages yayını push sonrası doğrulanır. Açık kalanlar: fiziksel telefon testi, gerçek yeni bölgesel kaynak yenilemesi onayı, `main` birleştirmesi ve ayrı Türkiye Atlası PR'ı. **Yeni veri çekimi, main birleştirme, polisevi/askerî araştırma yok.** Tarihsel pilot ve ulusal genişleme notları aşağıda geçmiş kanıttır.


Bu belge, sohbet geçmişini tekrar okumadan projenin güncel durumunu anlamak, doğru dosyayı bulmak ve en az işlemle devam etmek için hazırlanmıştır. **Tek giriş noktasıdır**; ayrıntılı kanıtlar ilgili uzmanlık belgelerinde tutulur. Geliştikçe bu rehberin devam noktası güncellenir.

## 1. Amaç ve değişmez kararlar

Türkiye'nin 81 ilinde ücretsiz, mobil öncelikli, güvenilir bir konaklama rehberi; rezervasyon platformu değil. Otel/motel/apart/butik, pansiyon/hostel (öğrenci yurtları kapsam dışı), öğretmenevi/polisevi/misafirhane/sosyal tesis, bungalov/dağ evi, kamp/karavan vb. ayrı kategoriler. Gelecekte Türkiye Atlası Keşfet ve Yolculuk ile uyum; pilot onaylanmadan entegrasyon yok.

- **Çalışma kapsamı:** Kullanıcı onaylı 81 il OSM kaynak adayları. Dal: [pilot-kocaeli-sakarya](https://github.com/cisey/konaklama/tree/pilot-kocaeli-sakarya), [PR #1](https://github.com/cisey/konaklama/pull/1). Kullanıcı onayı olmadan diğer iller çekilmez, main ile birleştirilmez, diğer atlaslar değiştirilmez.
- **Önizleme:** [index.html](https://cisey.github.io/konaklama/index.html), [resmî kaynaklar](https://cisey.github.io/konaklama/resmi-konaklama.html). Pages pilot dalını yayınlar; onaylı ana sürüm anlamına gelmez.
- **Mimari:** statik HTML/CSS/JS ve yerel Leaflet; il bazlı JSON, tek il yükleme, 20 kart ve daha fazla göster, harita tüm eşleşmeleri içerir, kalıcı kaynak kimlikli favoriler.
- **Lisans:** OSM/ODbL ayrı katman; izin belirsiz kamu verisi sadece kaynak bağlantısı, Google sadece arama URL'si. Tesis yıldızı kullanıcı puanı değildir. Veri için ücretli API/servis kullanılmaz.

## 2. İlk pilot tarihsel ölçümü (23.12.2026, genişleme ve kapsam düzeltmelerinden önce)

| Ölçü | Kocaeli | Sakarya | Toplam |
|---|---:|---:|---:|
| OSM aday kaydı | 100 | 70 | 170 |
| İlçe eşleşmesi | 94 | 70 | 164 |
| İlçe inceleme adayı | 6 | 0 | 6 |
| OSM adres alanı | 31 | 28 | 59 |
| OSM telefon | 31 | 22 | 53 |
| OSM web sitesi | 32 | 28 | 60 |
| OSM yıldız etiketi | 7 | 2 | 9 |
| Aynı isim/ilçe aday çifti | 3 | 2 | 5 |

Kaynak işletme durumu, sivil kabul ve resmî belge bağımsız olarak doğrulanmadı. 5 çift (10 kayıt) potansiyel tekrar; otomatik birleştirilmedi. Kocaeli Polis Evi ayrı editoryal kayıtla konaklama dışı işaretlendi; normal listede Kocaeli 99, Sakarya 70, ham OSM toplamı 170. Harita koordinatları ve iletişim alanları kaynak bilgisi, fiziksel doğrulama değil. Bu tablo anlık ölçümdür, kalıcı gerçek kaynağı il JSON'ları ve otomatik rapordur.

Tarihsel pilot veri yenilemesi [PBF #15](https://github.com/cisey/konaklama/actions/runs/51303225063); son önceki doğrulanmış bölgesel QA [bölgesel QA](https://github.com/cisey/konaklama/actions/runs/51317878829) başarılı. Önceki commit [60d412e](https://github.com/cisey/konaklama/commit/60d412e396fd532159cddfb8018fa122a225ae19). Yeni işte en güncel CI'ı ayrıca kontrol et.

## 3. Dosya rehberi

| Dosya | Ne zaman okunur? |
|---|---|
| [STATUS.md](STATUS.md) | Yapılan işler, kanıtlar, ölçümler, telefon geri bildirimi ve geçmiş |
| [ROADMAP.md](ROADMAP.md) | Tamamlanan ve kalan işler, genişleme onayı |
| [AUTOMATION.md](AUTOMATION.md) | İl işleme, kalite kapısı, PBF, istisna raporları ve kota stratejisi |
| [SOURCES.md](SOURCES.md) | Lisanslar, resmî sorgular, kaynağın yeniden kullanım kararı |
| [DATA.md](DATA.md) | JSON alanları, kimlik, bilinmeyen değer, OSM atfı ve ilçe eşleştirme |
| [AGENTS.md](../AGENTS.md) | Her geliştirici/AI ajanının uyması gereken çalışma protokolü |
| [scripts/audit.py](../scripts/audit.py) | Ağsız kalite raporu, olası tekrarlar ve eski/yeni veri farkı |
| [scripts/adapters/osm.py](../scripts/adapters/osm.py) | OSM izinli alanlar, Türkçe normalleştirme ve kategori kuralları |
| [scripts/boundaries.py](../scripts/boundaries.py) | Sabit sürümlü Topografya OSM ilçe poligonları |
| [scripts/import_osm.py](../scripts/import_osm.py) / [enrich_pbf.py](../scripts/enrich_pbf.py) | Pilot aday çekimi / bilinen kimliklerin PBF zenginleştirmesi |
| [pilot.yml](../.github/workflows/pilot.yml) | Actions QA ve aday veri işleri |
| [data/provinces.json](../data/provinces.json) | İl/ilçe konfigürasyonu (81 il) |
| [index.html](../index.html), [app.js](../app.js), [style.css](../style.css) | Ana arayüz; her il için ortak |
| [resmi-konaklama.html](../resmi-konaklama.html), [data/official-links.json](../data/official-links.json) | Kaynak bağlantı dizini; tesis bazlı resmî veri henüz yok |

## 4. En az eforla güvenli devam

Önce ağsız rapor ve mevcut Actions sonuçları, sonra yalnız gerekli veri/arayüz değişikliği:

```sh
python scripts/audit.py --output candidates/quality-report.json
python -m unittest discover -s tests -p 'test_*.py'
python scripts/validate.py
node --check app.js
```

Aday veri bulunduğunda (üretim JSON'una kopyalamadan önce):

```sh
python scripts/audit.py --input candidates --baseline data/osm --output candidates/quality-report.json
```

Çıkış 2: boş il, silinen kimlik ya da temel kimlik/güven alanı değişikliği; dur ve incele. 2 cm’ye kadar salt koordinat yuvarlaması ayrı bilgi alanıdır. Şema hataları ve yinelenen kimlik de engeldir. Sınır ve mükerrer adayları rapora düşer; sıfır engel bulunması veri fiziksel olarak doğrulandı demek değildir. Aday artefaktı Actions sayfasından incelenir, ham PBF/XML public repoya yüklenmez. PBF/Overpass tekrar çekimini sırf kontrol için çalıştırma.

Arayüz önizlemesi: `python -m http.server 8000`; otomatik Chromium testi Actions üzerinde. Yalnız dokümantasyon değiştiyse veri indirme ve gereksiz yerel tarayıcı testi yapılmaz. PR'ın mevcut otomatik QA sonucu bir defa kontrol edilir.

## 5. Sıralı kalan işler

| Öncelik | İş | Bitti sayılması için |
|---|---|---|
| 1 | Pilot kalite istisnaları — ilk inceleme yapıldı | [REVIEW_DECISIONS.md](REVIEW_DECISIONS.md): 6 sınır ve 5 çift korunur; kesin teyit ve alias kararı hâlâ açık. |
| 1 | Kocaeli polisevi — çözüldü | Resmî açıklama yeniden incelendi; normal listeden/haritadan ayrıldı, favori ve ham kimlik korundu. |
| 2 | Dinamik il konfigürasyonu — hazır | İl seçiciler JSON konfigürasyonundan; veri/demolar yoksa istem yapılmaz; yeni il eklenmedi. |
| 2 | Bölgesel PBF ilk çıkarım | Pilot gerçek PBF keşfi [#24](https://github.com/cisey/konaklama/actions/runs/51313948071) başarılı: 170/170 aynı ID, 14 yuvarlama, 0 yeni/silinen. Bölge seçimi ve ölçek ölçümü sonraki adım; otomatik yayın yok. |
| 2 | Kalite kapısı ve kimlik sürekliliği | İlk çekim ve sonraki çekim arasında kayıp/taşınmış kaynak ID'leri; alias ve kontrollü karar yöntemi. |
| 3 | Resmî kaynak kataloğu | KTB/MEB/EGM/kurumsal kaynakların izin durumuna göre yalnız bağlantı veya izinli ayrı tesis katmanı. Yıldız ve misafir kabul teyidi ayrıca. Kültür Portalı mantığı unutulmaz. Polisevlerinin ayrı araştırması kullanıcı talebiyle sonraya bırakıldı. |
| Onay sonrası | İlk bölge ve kalan iller | Pilot kullanıcı onayı, bölgesel aday üretimi, tek kalite özeti, sorunlu istisnalar ve onaylı yayın. 81 il için yeni kod/sohbet yok. |
| Ayrı onay | Türkiye Atlası entegrasyonu | Veri sözleşmesi ve ayrı PR; diğer projelere zarar vermeden. |

## 6. Her çalışma sonunda nasıl kayıt tutulur?

- STATUS.md: tarihle bir iş paketi, ne değişti, hangi kanıt/test var, kalan risk.
- ROADMAP.md: yalnız tamamlanmış ve doğrulanmış adımı işaretle; eksik işi koru.
- PROJECT_GUIDE.md: değişmişse güncel devam noktası/ölçüm/öncelik; ayrıntıların asıl belgesiyle çelişmesin.
- SOURCES.md veya DATA.md: yeni kaynak/lisans veya veri alanı kararı geldiğinde güncelle.
- Commit/PR: aynı iş paketinde ilgili dokümantasyonu da gönder. Başarısız denemeyi de gerekçesiyle kayda geçir; tekrar aynı hatayı yaşama.

**Kota ilkesi:** tekrarlanan mekanik işleri scriptlere devret; sadece yeni karar, risk ve istisnaları görüş. Kullanıcıdan her küçük adım için tekrar devam komutu istemek yerine onaylı kapsamda mantıklı iş paketleriyle ilerle.

### Güncel devir notu — bölgesel grup altyapısı

Bölge seçimi `data/regions.json`, plan ve kapsam kontrolü `scripts/regions.py`; yalnız Marmara 41/54. Aday keşfi, seçili il denetimi, baz çapraz kimlik kontrolü ve Linux çıkarım metrikleri hazır. Önceki gerçek artefaktla ağsız 100 + 70 kayıt denetimi, sentetik tek/çok il eşitliği ve 20 birim testi başarılı. Yeni PBF indirmesi yapılmadı. Sıradaki karar kullanıcıdan pilot ve ilk il grubu için açık onay; onaydan sonra sınır/kaynak doğrulaması ve gerçek grup koşusu. Polisevleri ayrı sonraki çalışma. Main ve Türkiye Atlası değişmez. Ayrıntılar [AUTOMATION.md](AUTOMATION.md).

### Güncel devir notu — yayın incelemesi

İl grubu için tek Markdown özeti ve JSON fark/ SHA-256 raporu; kaynak metadata, alan kaybı, eski/karışık snapshot ve üretim dizini koruması hazır. 27 yerel test, eski gerçek adayla 170 kayıt / 0 kimlik ve alan değeri farkı / 0 sert engel. Yeni il çekmeden önce açık kullanıcı onayı gerekli. Onay geldiğinde izinli sınır/kaynak doğrulama ve ilk grup aday koşusu. Ayrıntı [AUTOMATION.md](AUTOMATION.md).

### Genişleme öncesi uyumluluk denetimi

[INTEGRATION_AUDIT.md](INTEGRATION_AUDIT.md): Türkiye Atlası salt okunur sözleşme farkları ve çözüm. Ortak nötr temalar, footer, masaüstü yan harita, favori çoklu sekme kilidi; aday köprü 170 ham/169 aday/0 doğrulanmış rota. Türkiye Atlası entegrasyonu gerçekleşmedi, yalnız yerel prova. Kullanıcı pilot onayı bekleniyor.

23.12.2026 kullanıcı kararı: Polisevleri çalışmaları tekrar açıkça istenene kadar askıda. Mevcut editoryal hariç tutma korunur. Normal ana görünümde uzun veri açıklamaları yok; sayfa altındaki kapalı Veri bilgisi ve resmî kaynaklar bölümünde okunabilir.

Öğretmenevi kapsamı: MEB ve bağımsız rehber link-only; izin olmadan tesis alanları çekilmez. Pilot MEB beşer, OSM birer aday; oda/paket ve tesis hizmetleri ayrı sözleşme. Bkz. SOURCES.md / DATA.md. Polisevleri askıda.

Gerçek pilot hizmet ölçümü: 44 tesis, 50 OSM hizmet etiketi; kahvaltı bilgisi yok. Hizmet dışı alanlar/kimlik/snapshot değişmedi. [Actions 51326976835](https://github.com/cisey/konaklama/actions/runs/51326976835).

Tesis olanağı seçicisi: Wi-Fi, genel internet (Wi-Fi dahil), tam/sınırlı sandalye erişimi ve kaynakta varsa kahvaltı için olumlu OSM etiketiyle eşleşme. Seçenekler ilgili ildeki teyitsiz kaynak verisine göre görünür; il/örnek modu değişiminde temizlenir. Diğer filtrelerle AND birleşimi, kart sayısı ve harita/favoriler aynı eşleşme kümesi. 44 tesis/50 hizmet etiketi değişmedi; bilinmeyen veya olumsuz etiketler olumlu sayılmaz. Bağımsız denetim ve pilot kullanıcı onayı sırada, yeni il/merge yok.

**Tarihsel devir (Carbon):** [CARBON_REVIEW.md](CARBON_REVIEW.md) bulgu ve düzeltme matrisi; 170 ham /169 görünür aday, 6 sınır incelemesi, 9 mükerrer/ortak iletişim uyarısı ve 1 yoğun küme. 39 Python testi başarılı; gerçek cihaz ve ilk yeni grup onayı bekliyor. Eski commit-mesajı ile PBF çekimi kaldırıldı; manuel Actions yalnız. `scripts/manage_provinces.py` varsayılan dry run, aday ve baz SHA sözleşmesi. Kullanıcı onayı olmadan yeni il, main merge veya Türkiye Atlası değişikliği yok.

**Son otomasyon paketi:** sabit Topografya commit + manifest, seçili onaylı kodların otomatik/cached edinimi, `qa_data.py` ile tek geometri geçişli kalite ve köprü; yalnız veri JSON/docs değişikliğinde UI tekrarını azalt. Pilot 43 Python testi, 170 ham/169 aday ve 0 sert engel. Ağ indirme komutu yalnız pilot iki il için bir defalık CI doğrulamasına alınacak. Gerçek yeni il grubu ve saha/telefon doğrulaması, Carbon son bağımsız incelemesi hâlâ açık.

**Son bağımsız karar:** Carbon 6246dbf üzerinde 14/14 bulguyu kapattı; QA başarılı. İlk kontrollü yeni grup için hazır, ancak 77/11/16/59 önerisi henüz kullanıcı onaylı değil. Main'de workflow olmadığı için onay sonrası kontrollü tek seferlik pilot Actions veya yerel çıkarım gerekir. Türkçe ilçe sırası düzeltildi. Bkz. CARBON_REVIEW.md. Gerçek PBF ağ/süre/RAM ve saha doğrulaması açık.

**Kapsam kararı:** Askerî konaklama tesisleri (açık askerî işaretli orduevi/misafirhane vb.) kamu rehberi dışında; ayrı kategori veya araştırma yok. Mevcut pilotta 2 kayıt kapsam dışına çıkarıldı; 168 ham/167 görünür aday. Sivil kabul ve belge bilinmiyorsa kart satırı gizli; şema ve alt kaynak açıklaması korunur.

**İlk genişleme:** Kullanıcı 77/11/16/59 aday toplamasına onay verdi. Tek seferlik Marmara grup 01 workflow; il hazırlığı runner'da geçici, aday/kalite ve ölçüm artefaktı ayrı, yayın onayı hâlâ gerekli. Yeni polisevi ve askerî adaylar kapsam dışı. Diğer iller henüz onaylı değil.

**Grup 01 ölçüm:** 77/11/16/59 aday koşusu başarılı, 301 aday, 9 ilçe incelemesi, 10 mükerrer uyarısı, 0 sert engel. ZIP/hash doğrulandı; izole promote dry run başarılı. [Actions 51408871839](https://github.com/cisey/konaklama/actions/runs/51408871839); rapor SHA ve gerçek performans STATUS.md'de. 301 aday henüz yayınlanmadı; kullanıcı aktarım onayı bekleniyor.


**Güncel devir — grup 01 yayın aktarımı:** Kullanıcı onayıyla dört yeni ilin 301 adayı hash bağlı prepare/promote ile aktarıldı. Altı il 469 ham/468 görünür; Bilecik 17, Bursa 128, Tekirdağ 108, Yalova 48, Kocaeli 97 görünür, Sakarya 70. 0 sert engel; 19 mükerrer ve 15 ilçe inceleme uyarısı. Kocaeli açılış varsayılanı korundu; 46 yerel Python testi ve JS sözdizimi başarılı. CI/Pages yeni commit üzerinden kontrol edilmeli. Sonraki grup için ayrı kullanıcı onayı ve grup raporu; main/Türkiye Atlası değişmez.

**Güncel sıradaki iş:** Grup 01 QA ve Pages başarılı. Kullanıcı kalan Marmara illerinde yalnız aday toplama (10/17/22/34/39) onayladı; tek seferlik grup 02 workflow. Üretim altı il olarak kalır. Onceki ölçüme göre doğrudan bölgesel tags-filter, seçili poligonla kesme; sonuç ölçülecek. Yayın için ayrı rapor onayı gerekir.

**Grup 02 sonuç:** 2883 aday, 0 sert engel; 248 mükerrer çift ve 51 ilçe inceleme uyarısı. Aday/ZIP/baz hash ve promote dry run başarılı. Bellek pik yaklaşık %60 azaldı; İstanbul 2108 kayıt olduğundan aday ölçek tarayıcı testi ayrı koşuda. Aktarım/yayın onayı bekliyor. Ayrıntı STATUS.md; mevcut 468 görünür kayıt değişmedi.

**Grup 02 son devir:** İstanbul aday ölçek testi başarılı (2108 işaret, 20 kart, 360×800 viewport). [CI](https://github.com/cisey/konaklama/actions/runs/51416484223). Yayın onaylanırsa 11 il, 3352 ham/3351 görünür kayıt. Şu an altı il yayında; diğer bölge, main ve Türkiye Atlası değişmedi.

**Tarihsel devir — Marmara yayını:** Kullanıcı yayın onayını verdi; grup 02 onaylı 2883 aday hash bağlı prepare/promote ile aktarıldı. 11 il, 3352 ham/3351 görünür; 267 olası mükerrer ve 66 ilçe inceleme uyarısı, 0 sert engel. 46 yerel Python testi başarılı. Önceki altı il aynı baytlarda korunur; CI/Pages sonucu yeni commit üzerinden doğrulanmalı. Sıradaki bölge Ege, yeni kapsam için ayrı kullanıcı onayı gerekli.

**Marmara son durum:** [QA](https://github.com/cisey/konaklama/actions/runs/51417576019) ve [Pages](https://github.com/cisey/konaklama/actions/runs/51417572127) başarılı. 11 il yayında, 3351 görünür. Sıradaki öneri Ege Bölgesi (03/09/20/35/43/45/48/64); veri toplama için ayrıca kullanıcı kapsam onayı gerekir.

**Tarihsel iş — Ege adayları:** Kullanıcı Ege'nin sekiz ilinde aday toplamayı onayladı; `aegean` OSM France kaynak adı doğrulandı. Marmara'nın 11 ili üretimde kalıyor. `aegean-group-01.yml` yalnız açık tek seferlik tetikte, runner içinde geçici il konfigürasyonu ve aday artefaktı üretir. Yayın için ayrı onay gerekir.

**Ege sonuç:** 1968 aday / 8 il, 0 sert engel, 90 mükerrer çift, 64 ilçe uyarısı. Aday ve 11 baz hash'leri doğrulandı, promote dry run başarılı. 90,6 MB PBF / ~1,44 GiB pik RSS. [Actions 51427422819](https://github.com/cisey/konaklama/actions/runs/51427422819), ayrıntı STATUS.md. Ayrı yayın onayı bekleniyor; mevcut 11 il ve diğer atlaslar değişmedi.

**Tarihsel iş:** Kullanıcı kalan 70 il için toplu aday ve kaliteye bağlı pilot yayın onayı verdi. Ege yeniden indirilmez; beş bölge paralel aday çıkarım, ulusal birleşik rapor ve 81 il QA. `national-rollout.yml` sadece tek seferli açık commit koşusunda. Üretim ref şimdilik 11 il, main ve Türkiye Atlası değişmez.


### 81 il — toplu kontrollü aktarım

Kullanıcının toplu kapsam/yayın onayıyla 81 il adayları doğrulandı. 10274 ham, 10273 görünür kaynak adayı; 657 mükerrer çift, 196 ilçe uyarısı, 0 sert engel. Mevcut 11 ilin kaynak baytları korunur. Kaynaklar ODbL, saha doğrulanmadı; askerî konaklama kapsam dışı, polisevi çalışması askıda. [Toplu koşu](https://github.com/cisey/konaklama/actions/runs/51429935271). Staged commit gerçek pilot ref onayı ve Pages sonucuna kadar yayında değildir.

| Bölge | Yeni kaynak adayı | İlçe uyarısı | Mükerrer çift |
|---|---:|---:|---:|
| Ege | 1968 | 64 | 90 |
| Akdeniz | 2669 | 34 | 216 |
| İç Anadolu | 1021 | 8 | 44 |
| Karadeniz | 741 | 15 | 28 |
| Doğu Anadolu | 284 | 2 | 10 |
| Güneydoğu Anadolu | 239 | 7 | 2 |

Birleşik kalite raporu SHA-256: `52c2946ad02b1588551cec9341cfc13cb993c03f117efc2996fde53fb1a887da`.


**Ulusal yayın doğrulaması — 23.12.2026:** [staging QA 51429935271](https://github.com/cisey/konaklama/actions/runs/51429935271), [pilot QA 51430524990](https://github.com/cisey/konaklama/actions/runs/51430524990) ve [Pages 51430522710](https://github.com/cisey/konaklama/actions/runs/51430522710) başarılı. Yayın commit `4cdd68f8a4d2e9232f184f58cb5e4b3d27e90b2a`: 81 il / 10.274 ham / 10.273 görünür aday, 657 muhtemel mükerrer çift, 196 ilçe uyarısı, 0 sert engel. Eski 11 il kaynak blobları aynı; 46 Python testi, 81 il UI, 2.304 Antalya harita işareti, 20 kart ve filtre başarılı. Antalya emüle mobil viewport, tile engelli: 124 ms liste, 119 ms harita, 77 ms filtre; gerçek cihaz/ağ değil. Köprü 10.273 aday ve sıfır rota hedefi. Main/Türkiye Atlası değişmedi. OSM kapsamı tam tesis sayımı değildir (Siirt 1, Kilis 2 aday); saha ve resmî kaynak teyitleri açık. [Deneme](https://cisey.github.io/konaklama/index.html).
