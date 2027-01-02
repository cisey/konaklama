## 1 Ocak 2027 - oval başlık adayı

- Kullanıcı bütün Atlas sayfalarında 12px oval başlık istedi. Mevcut normal ve alternatif Konaklama girişleri ile eski/resmî sayfaların ortak CSS başlığında 1px tema kenarlığı; mobil ana girişte 8px kenar boşluğu, masaüstünde mevcut 24px hizası. Veri, gezinme, tema ve favoriler değişmedi. Yerel Chromium 320/390/1366 ana giriş ve eş girişte açık/koyu 12/12, başlık bağlantısı ve menü çalıştı; CI ve canlı dağıtımı ayrı doğrulanır.

## 1 Ocak 2027 — aktif yayın ve ana dal kararı

- Canlı adres: https://cisey.github.io/konaklama/
- Son doğrulanan pilot yayın: [09137d3](https://github.com/cisey/konaklama/commit/09137d3002a9ec86a646ff6368d984d09083fc01), [Actions 53149901784](https://github.com/cisey/konaklama/actions/runs/53149901784). Ayrı açılış ekranı kaldırıldı.
- Kullanıcı kararı: main üretim dalı; pilot dalı korunur. Yayın workflow'u yalnız main'den dağıtım yapar. Aynı adres ve mevcut 81 il/13.303 görünür Local Radar kaydı korunur.
- Konaklama sol menüsünde Türkiye Atlası bağlantısı ilk sırada. Karşılıklı bağlantı ayrı veri ve rota entegrasyonundan farklıdır.
- Konum/kimlik, yorum/puan güncelliği ve kaynak yeniden kullanım izni bağımsız doğrulanmış değildir. Aşağıdaki eski OSM ve pilot belgeleri tarihsel kayıttır; yeni OSM konaklama taraması yoktur.

# Durum — 23.12.2026

## 29 Aralık 2026 — Aktif filtre etiketleri

- Kullanıcı onaylı taslak: il değişmeden ilçe, tür, yıldız, hizmet, arama ve inceleme seçimi görünür ve ayrı kaldırılabilir. Sıfırla yalnız bu filtreleri sıfırlar, liste/harita mevcut çizim yolunu kullanır. Tema değişkenleri ve mobil dokunma alanı korunur; veri ve favoriler değiştirilmedi. Test: JS sözdizimi, hedefli Chromium UI smoke CI adımları.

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
- İlk pilot: Kocaeli (41), Sakarya (54); güncel kapsam 81 il (aşağıdaki son duruma bak). KTB/MEB/EGM lisans incelemesi yapıldı; izin belirsiz kaynaklardan tesis verisi alınmadı.
- İkinci [GitHub çekimi](https://github.com/cisey/konaklama/actions/runs/51295787412) başarılı: Kocaeli 100, Sakarya 70 OSM kaynak kaydı. Veri tarihi 23.12.2026 09:16:06 UTC. Toplam 170 **aday kayıt**; fiziksel teyit yok. Aday artefaktı 17645857987 indirildi, yerelde şema denetimi yapıldı ve pilot ODbL katmanına alındı; dört aynı ad/ilçe grubundaki sekiz kayıt olası tekrar olarak işaretlendi. Bunları otomatik birleştirmedik.
- İlçe bilgisi eksik: Kocaeli 91/100, Sakarya 54/70. Koordinat mevcut: 170/170; tamamı kaynak konumu, doğrulanmadı. Adres, telefon, web sitesi, belge ve son fiziksel doğrulama alanları henüz işlenmedi (170/170 null); bunların kaynakta hiç olmadığı anlamına gelmez. Sivil kabul bilinmiyor.
- Demo: Kocaeli 3, Sakarya 3; gerçek veri ile ayrı tutuldu.
- Türkiye Atlası, Gezi, Yemek, Akaryakıt/Şarj README'leri; Türkiye Atlası mimari ve kaynak sözleşmesi salt okunur incelendi. İl bazlı JSON, kaynak kimliği, seçili il yükleme ve tarayıcı favorileri benimsendi. Var olan repo verisi aktarılmadı.
- İlk CI: veri şeması ve JS geçti, Chromium runner uyumsuzluğu düzeltildi. [İkinci PR denetimi](https://github.com/cisey/konaklama/actions/runs/51295798217): veri, JS, önizleme ve Chromium smoke testi başarılı. Gerçek kayıt eklemesi sonrası güncel PR denetimi ayrıca çalışır.
- Pilot PR kullanıcı onayına tabidir. Boş repo nedeniyle main'e sadece başlangıç README'si oluşturuldu. Uygulama dalda; yayın, merge, 81 il genişlemesi yok.

## Pilot v0.2 — ilçe ve kaynak adaptörleri
- Local Radar salt okunur inceleme: [classify.py](https://github.com/cisey/local-radar/blob/main/local_radar/classify.py) konaklama arama sözcükleri otel/pansiyon/apart, sınıflandırma öğretmenevi/konukevi/hostel/uygulama oteli de içerir; kamp gezi kuralında, polisevi ve bungalov ayrı kapsanmıyor. [ilce_ata.py](https://github.com/cisey/local-radar/blob/main/ilce_ata.py) geoBoundaries, STRtree, 250 m yakın/1000 m uzak eşiği ve onaylı yayın akışı. Google tabanlı çıktısı otomatik atlas girdisi yapılmaz. Gece taraması ve yemek yayını değiştirilmedi.
- Topografya ODbL sınırları sabitlendi. Mevcut 170 kaynak noktasının 164 tanesi tek ilçe içinde ve 30 m dışında; 6 tanesi sınır incelemesi için ayrıldı. OSM iletişim etiketleri yeni aday çekiminde işlenir.
- Pages için yayın kaynağı pilot-kocaeli-sakarya, /(root), .nojekyll; Settings → Pages ayarından etkinleştirilir. Ana dal ve Türkiye Atlası değişmez.
- PR QA #8 başarıyla tamamlandı (5 adaptör/geometri testi, veri doğrulaması, uygulama sözdizimi, Chromium smoke). Overpass iletişim yenilemesi başarısız (HTTP/JSON erişim hatası); Marmara ODbL PBF alternatifine geçildi. Pages /index.html ve 41/54 JSON dosyaları HTTP 200 ile doğrulandı.

- Marmara PBF aday aktarımı [Actions #9](https://github.com/cisey/konaklama/actions/runs/51299280039) başarılı; 170/170 kimlik ve ad/tür eşleşti. OSM kaynak anlık görüntüsü 2026-12-23T03:02:50Z. Kocaeli: adres 31, telefon 31, site 32; Sakarya: adres 28, telefon 22, site 28. Yerel doğrulama ardından kimlikler ve koordinatlar değişmeden ODbL katmanına alındı. Adresler kaynak parçası olabilir; iletişim sahipliği ve tesisin açık olması bağımsız doğrulanmadı.

## Pilot v0.3 — telefon geri bildirimi
- Favorilerin gerçek telefonda çalıştığı kullanıcı tarafından bildirildi.
- OSM hostel kayıtlarından açık öğrenci yurdu veya KYK adlandırmalı üç kayıt (Kocaeli 2, Sakarya 1) yurt olarak ayrıldı. OSM özgün tourism etiketi korunur; 170 kimlik ve favoriler değişmez.
- Leaflet 1.9.4 yerel BSD-2-Clause dosyaları; eski CDN CSS bütünlük özeti hatalıydı, ayrıca LayerGroup üzerinde bulunmayan getBounds çağrısı düzeltildi. Harita tercihi saklanır; OSM harita zemini internet bağlantısı gerektirir. Zemin hatası işaretçileri ve listeyi kaldırmaz.
- Otel yıldızı alanı henüz tüm pilot kayıtlarında bilinmiyor; OSM stars adaptörü hazır, filtre doğrulanabilir veri geldiğinde açılacak.
- Resmî kaynaklar dizini (resmi-konaklama.html) bağlantı tabanlı ilk aşama; tesis kataloğu izin incelemesine bağlı. Yol haritasında kalıcı olarak belirtildi.

## Pilot v0.4 — liste ve sınıflandırma
- Kullanıcı telefonunda harita görüntülendi. Liste açılışta 20 kartla sınırlı; "20 kayıt daha göster" ile artar. Filtre, il, Keşfet/Favoriler ve örnek modu değişince 20'ye döner. Harita ve arama bütün eşleşmeleri içerir.
- 25 OSM kaydı, adındaki açık tesis türü ifadesiyle öğretmenevi, polisevi, misafirhane, bungalov, butik, apart veya pansiyon kategorisine ayrıldı. Kaynak tourism etiketi ve kimlik değişmedi; sivil kabul/işletme durumu hâlâ bilinmiyor. Karma "otel ve pansiyon" ifadesinde kaynak türü korundu. Bu kategoriler isimden türetilen aday sınıflardır, resmî sınıflandırma değildir.
- Yıldız alanı için mevcut 170 kimlik üzerinden lisanslı PBF aday yenilemesi planlandı; sonuç doğrulanmadan canlı veriye aktarılmaz.

### Yıldız adayları — 23.12.2026
- [PBF aday yenilemesi #15](https://github.com/cisey/konaklama/actions/runs/51303225063), artefakt 17649274760: 170/170 kimlik, ad ve tür eşleşti. SHA256 8fbc488f712800225210c275ac5521d2d3e7aaef764c009d7643758b2f1eb496 doğrulandı. 9 kayıt stars etiketi içeriyor (Kocaeli 7, Sakarya 2; 5 yıldız 4, 4 yıldız 3, 3 ve 2 yıldız birer). Yalnız yıldız alanları değişti; eski kimlikler, iletişim, koordinatlar korunuyor. Kaynak anlık görüntüsü 2026-12-23T03:02:50Z. Resmî belge teyidi yok; kartlar OSM/teyitsiz etiketi taşır, diğer yıldızlar null kalır.

## Yayılım otomasyonu hazırlığı
- Ağsız kalite raporu (`scripts/audit.py`): 170 kayıt, 6 ilçe inceleme adayı, 5 aynı ad/ilçe çifti (10 kayıt); önceki dört grup ifadesi yerine güncel ölçüm beş gruptur. Silinen kimlik, boş il veya temel kimlik alanı değişimi aday yayını için inceleme gerektirir. Hiçbir kayıt birleştirilmedi/silinmedi.
- GitHub Actions kalite raporu artefaktı ve aday/baz karşılaştırması eklendi; veri şeması denetimi Türkiye geneli kaba koordinat sınırını ve ilçe poligonunu ayrı denetler. Overpass kaynak zaman damgası yoksa aday alımı durur.
- [Otomasyon sözleşmesi](AUTOMATION.md): bölgesel PBF ilk çıkarım, il seçici/genel konfigürasyon ve onaylı bölgesel yayılım planı. Yeni il çekilmedi, ana dala/Türkiye Atlası'na dokunulmadı.

## Proje hafızası ve devir — 23.12.2026
- [Proje rehberi](PROJECT_GUIDE.md) ve [geliştirme protokolü](../AGENTS.md) eklendi; README başından bağlantılı. Kararlar, öncelikli kalan işler, komutlar, kapsam/onay, kaynak ilkeleri ve her iş paketinde güncelleme kuralı kalıcıdır.
- Önceki otomasyon PR QA [#20](https://github.com/cisey/konaklama/actions/runs/51304729457) başarılı. Bu iş yalnız dokümantasyon; tesis verisi ve arayüz değişmedi.

## Pilot kalite ve konfigürasyon
- [İstisna kararları](REVIEW_DECISIONS.md): 6 sınır adayına tahmini ilçe verilmedi; 5 mükerrer çiftin adı, kaynak kimliği, mesafesi ve iletişim eşleşmesi incelendi. Kesin olmayan hiçbir eşleşme birleştirilmedi.
- Kocaeli İl Emniyeti açıklaması tekrar incelendi; polisevi kaydı ayrı editoryal kaynak bağlantısı ile konaklama dışı, normal Kocaeli 99 (ham 100). 170 ham kaynak kimliği korunuyor.
- Ana sayfa ve resmî dizin il seçicileri data/provinces.json üzerinden dinamik; osm_available, demo_available ve review_available ile yalnız seçili il ve mevcut dosyalar istenir. Yeni il çekilmedi.
- Yerelde 10 Python testi, şema, ağsız rapor ve JS sözdizimi başarılı. Yeni arayüz için PR Chromium testi ayrıca çalışır.

## Bölgesel PBF ilk keşif — pilot hazırlığı
- `scripts/discover_pbf.py` ve Actions PBF discovery adımı eklendi. Önceki PBF yöntemi sadece bilinen kimlikleri güncelliyordu; yeni yöntem konaklama adaylarını doğrudan kaynak geometrisinden çıkarır. Poligon kapsamı 41/54 ve aday diziniyle sınırlı, eksik referans/örtüşme/dış sınırda yeni tesis atanmaz. Gerçek çekim kalite raporu yayın kararı değildir.
- 14 yerel test başarılı (4 yeni sentetik geometri/çıktı kapsamı testi); mevcut 170 ham kayıt ağsız raporla doğrulandı. Gerçek PBF Actions ölçümü bu commit sonrasında yapılır. Yeni il ve polisevi özel araştırması yapılmadı.

- Gerçek [Actions #24](https://github.com/cisey/konaklama/actions/runs/51313948071) PBF keşfi ve Chromium dahil QA başarılı. Aday artefaktı 17654177553 SHA256 doğrulandı. Her iki ilde 170/170 kimlik birebir eşleşti, yeni/silinen 0. 14 merkez yuvarlama farkı en fazla 0,0111 m; anlamlı alan değişimi yok. Adayları canlıya alma gereksiz.
- Ağsız audit'e 2 cm altı/denk yalnız koordinat farkı için ayrı rapor alanı eklendi, diğer kimlik ve ilçe güveni değişimleri blokör. Aynı artefakt tekrar indirilmeden denetlendi: 14 yuvarlama, 0 blokör, 6 sınır, 5 potansiyel tekrar çifti. 16 yerel test başarılı. Kullanıcıya pilot onayından önce yeni il çekilmedi.

## Bölgesel otomasyon paketi — 23.12.2026

- `data/regions.json` + `scripts/regions.py`: izinli bölge/il kapsamı ve PBF kaynak planı; yalnız 41/54. 34, bilinmeyen bölge ve tekrarlı seçimler reddedilir.
- Tek/çok il keşfi ve kapsamlı baz kimlik kontrolü, aday dizini koruması, Python aşaması zaman/RSS ölçümü ve Actions çalışma modu ayrımı.
- Yerel doğrulama: 20 birim testi, şema kontrolü ve önceki gerçek [Actions #24](https://github.com/cisey/konaklama/actions/runs/51313948071) artefaktı ile üç ağsız kalite raporu başarılı. 100/70 kayıt, 0 sert engel; 6 ilçe/5 mükerrer aday çifti değişmedi. Sentetik tek/çok il JSON eşitliği doğrulandı.
- PBF yeniden indirilmedi; yeni workflow ile gerçek indirme/çıkarım, büyük ölçek performansı ve kullanıcı pilot genişleme onayı açık. Canlı JSON, UI, main ve diğer depolar değiştirilmedi. Polisevleri ayrı iş.

## Yayın inceleme paketi — 23.12.2026

Önceki [bölgesel QA](https://github.com/cisey/konaklama/actions/runs/51317878829) başarılı. Bu pakette kaynak alanı kaybı / eski anlık görüntü / karışık checksum kontrolleri, PBF metadata ve OSM etiket izin kontrolü, doğrulanmamış iddia koruması, üretim yollarına yazma engeli ve SHA-256 bağlı Markdown + JSON inceleme özeti eklendi. 27 yerel test ve önceki gerçek aday artefaktı ile ağsız şema/fark kontrolü başarılı: 170 kayıt, 0 kimlik ve iletişim/yıldız değeri farkı, 14 yuvarlama, 6 ilçe ve 5 tekrar adayı, 0 sert engel. Yeni indirme ve yayın yapılmadı; veri/UI değişmedi. İlk grup genişleme onayı ve büyük grup ölçümü açık. Polisevleri ayrı sonraki çalışma.

## Genişleme öncesi entegrasyon ve arayüz denetimi — 23.12.2026

[INTEGRATION_AUDIT.md](INTEGRATION_AUDIT.md) ayrıntıları. Türkiye Atlası aktif c50fef7 ve diğer atlaslar salt okunur incelendi. Nötr açık/koyu renkler, kompakt kart, masaüstü sağ harita, iki sayfada ortak footer, Web Locks ile favori veri kaybı engeli, bozuk depoda yazma koruması, il/katman şema kontrolü. Ayrı yayın kapalı entegrasyon provası 170 ham / 169 aday / 0 doğrulanmış rota hedefi; 29 yerel birim testi, JS sözdizimi ve önizleme üretimi başarılı. Yerel Chromium binary eksik; tam tarayıcı testi Actions ile. Canlı tesis JSON, main ve diğer atlaslar değiştirilmedi.

## Mobil bilgi alanı sadeleştirmesi — 23.12.2026

Normal OSM liste/harita görünümünde iki geniş bilgi kutusu kaldırıldı; kaynak ve editoryal açıklamalar alt kısımdaki varsayılan kapalı Veri bilgisi ve resmî kaynaklar bölümüne taşındı. Hata, boş veri, demo ve favori uyarıları gerektiğinde görünür kalır. Polisevleri özel araştırması ve veri güncellemesi kullanıcı yeniden istemedikçe askıda; mevcut editoryal hariç tutma ve favoriler korunur. Tesis JSON, kapsam, diğer atlaslar ve main değişmedi.

## Öğretmenevi kapsamı ve hizmet alanları — 23.12.2026
MEB pilot listesinde beşer kurum, mevcut OSM'de birer aday. Bağımsız Öğretmenevine.com kullanım şartı toplu otomatik çekimi ve izinsiz yeniden yayımı yasaklıyor; sadece iki pilot şehir bağlantısı. MEB ve rehberden veri/fiyat kopyalanmadı. OSM breakfast/internet_access/wheelchair allowlist'i ile tesis düzeyinde hizmet adayı, şema ve kalite fark kontrolü; kahvaltının odaya dahil olduğu varsayılmaz. Gelecek oda/paket sözleşmesi DATA.md'de. Öğretmenevi filtresi seçildiğinde kaynak bağlantıları görünür. Polisevleri askıda. 31 yerel test ve mevcut şema kontrolü başarılı. [Actions 51326976835](https://github.com/cisey/konaklama/actions/runs/51326976835) aday artefaktı 17658369051 SHA256 bb799af8adefa3460fdfca02e73d1b949d0cb2593b17268e9a4da6e9b23db4e7 doğrulandı. Aynı kaynak snapshot, 170/170 ID, hizmet dışı alanlar birebir aynı, 0 sert inceleme engeli. Yalnız 44 tesiste 50 açık OSM hizmet etiketi pilot veri alanına aktarıldı (41: 22, 54: 22). 21 WLAN, 18 genel internet, 6 wheelchair=yes, 4 limited, 1 no, 0 breakfast. Kahvaltı/oda paketi bilgisi çıkarılmadı; polisevleri değişmedi.

## Tesis olanağı filtresi — 23.12.2026

Seçili ildeki mevcut OSM hizmet etiketlerinden kompakt tek seçici: Wi-Fi (wlan), internet (yes/wlan), tam tekerlekli sandalye erişimi (yes), sınırlı erişim (limited) ve ancak olumlu kaynak etiketi varsa kahvaltı. Bilinmeyen/no, örnek ve polisevi kayıtları olumlu filtreye dahil edilmez; kartlarda açık no bilgisi ayrı belirtilir. İl veya örnek modu değişiminde sıfırlanır, ilçe/tür/yıldız/arama/favori ile kesişir, görünür kart sayısını 20’ye çeker ve harita tüm filtrelenmiş sonuçları gösterir. Kaynak verisi/kimlikler ve kapsam değişmedi. Kahvaltı paketi veya resmî erişim garantisi verilmez. Bağımsız denetim ve gerçek telefon kontrolü bekleniyor; yeni il, main ve Türkiye Atlası değişmedi.

## Carbon bağımsız denetim paketi — 23.12.2026

Denetim tabanı: [96781db](https://github.com/cisey/konaklama/commit/96781db267d88ccea465c5c8766306b5a1a75c5d). Ayrıntılı bulgu durumları: [CARBON_REVIEW.md](CARBON_REVIEW.md).
Ağsız pilot: 170 ham kimlik, 169 görünür aday; 6 sınır incelemesi, 9 muhtemel mükerrer/ortak iletişim uyarısı (önceki 5 aynı-ad çiftine ek), 12 dağ evi içeren 1 yoğun küme; 0 sert engel. İki pansiyon öğrenci yurdu, bir otel apart olarak kaynak adıyla yeniden sınıflandırıldı, ID ve diğer kaynak verileri korundu. 39 Python testi (8 yeni hedefli regresyon), şema, JS sözdizimi başarılı. Yeni il, yeni ağ çekimi, polisevi araştırması, ana dal birleştirmesi veya diğer atlas değişikliği yok.

Pilot Pages push ile tetiklendi. Aynı pilot PR + push çifte QA yerine pilot push QA tutuldu; diğer PR ve manuel QA kapsamda. Yerel Chromium paketindeki çalıştırılabilir dosya eksik olduğundan gerçek UI testleri Actions üzerinde doğrulanacak.

## Genişleme otomasyonu — 23.12.2026

Önceki [pilot QA](https://github.com/cisey/konaklama/actions/runs/51354588789) ve Pages başarılı. Topografya sabit commit kaynak manifesti metadata (81 blob/boyut) doğrulandı, pilot 41/54 blobları birebir eşleşti. Otomatik indirici sadece açıkça onaylanan kodları, üretim dışına, hash/boyut/geometri kontrolüyle indirir ve cache eder. QA 3 ayrı geometri doğrulamasından 1 ortak geçişe indirildi; bbox mesafe alt sınırı ve mekânsal isim grupları. 43 Python testi başarılı; 170 gerçek pilot noktası + 50 sentetik koordinat referansla aynı, 0 sert engel / 9 mükerrer uyarısı. Yeni il geometrisi/tesis verisi yok. Bir defalık CI pilot sınır indirme ve cache testi çalışacak; 81 il gerçek ölçek ölçümü yeni grup onayı sonrası.

### Carbon son bağımsız denetimi

[6246dbf](https://github.com/cisey/konaklama/commit/6246dbfcdd7a3f1eec12322a95e7e6bc5045fa9d) üzerindeki rapor B-01–B-14 kapalı, ilk kontrollü grup için hazır sonucunu verdi. [QA 51360405307](https://github.com/cisey/konaklama/actions/runs/51360405307) başarılı; otomatik sınır çekimi/cache dahil. İki operasyon notu: pilot.yml main'de yok (404), onaydan sonra kontrollü çalışma; ilçe menüsü Türkçe sıralandı. Yeni il/çekim, main veya Türkiye Atlası değişikliği yok; kullanıcının kapsam onayı bekleniyor.

### Kullanıcı kapsam ve kart sadeleştirme kararı — 23.12.2026

Askerî konaklama tesisleri ayrı kategori yerine public liste, harita, favori görünümü ve Türkiye Atlası aday köprüsü kapsamı dışında tutuluyor. Yeni kaynak araştırması yapılmadı. Önceden yayınlı pilotta açık ad işaretleriyle 2 kayıt çıkartıldı (Kocaeli 98 ham, Sakarya 70; toplam 168 ham, 167 görünür). Diğer kimlikler ve mevcut editoryal hariç tutma korunuyor; Git geçmişi yeniden yazılmadı. PBF/Overpass aday üretimi, adaptör ve şema kapısı açık askerî ad/işletmeci/etiket işaretlerini reddediyor; eşleşme sayısı dışında dışlanan tesis ayrıntısı raporlanmıyor. Kaynak etiketi eksikse otomatik saptama garanti değildir. Kartta sivil kabul ve belge bilinmiyorsa satır gösterilmez; doğrulanmış bilgi varsa yalnız mevcut alanı göster, genel teyit açıklaması alt kaynak bölümünde kalır. 46 Python testi başarılı; 168 ham kayıt, 6 sınır incelemesi, 9 mükerrer uyarısı, 0 sert engel. Yeni il, main, Türkiye Atlası ve polisevi çalışması değişmedi.

### İlk kontrollü Marmara grubu — 23.12.2026

Kullanıcı ilk grup aday toplamasını onayladı: Yalova (77), Bilecik (11), Bursa (16), Tekirdağ (59). `.github/workflows/marmara-group-01.yml` tek seferlik açık commit koşusuyla runner içinde sabit sınırları hazırlayıp bir Marmara PBF indirir; dört ili aday dizininde denetler, SHA raporu ve süre/pik RSS/disk metriklerini artefakt olarak saklar. Geçici konfigürasyon yayın dalına aktarılmaz; üretim il JSON'ları değişmez. Askerî kapsam dışı ve ertelenen polisevi adayları filtrelenir. Sonuç ve kullanıcı yayın onayı bekleniyor.

**Grup 01 sonucu:** [Actions 51408871839](https://github.com/cisey/konaklama/actions/runs/51408871839) başarılı; [aday artefaktı 17695975396](https://github.com/cisey/konaklama/actions/runs/51408871839/artifacts/17695975396), ZIP SHA-256 `dcde051a09509a16c1e9f00225796edd11e544ed9e2193d28f7bd677940d04db` yerelde doğrulandı. Onay raporu SHA-256 `7d45de172137de3a5ebd2763727c97cd9ebf3a650a826fcf045dd7142b27c06f`; dört aday ve mevcut iki baz dosya hash'i birebir. İzole kopyada promote DRY RUN başarılı ve hiçbir üretim dosyası yazılmadı. Kaynak snapshot 2026-12-23T03:02:50Z, PBF MD5 eb68cb09bee159e79f915ee033a907f1.

| İl | Aday | İlçe incelemesi | Adres | Telefon | Web | Yıldız |
|---|---:|---:|---:|---:|---:|---:|
| Bilecik | 17 | 0 | 5 | 3 | 1 | 0 |
| Bursa | 128 | 4 | 43 | 30 | 27 | 7 |
| Tekirdağ | 108 | 2 | 31 | 26 | 21 | 6 |
| Yalova | 48 | 3 | 14 | 14 | 15 | 5 |
| Toplam | 301 | 9 | 93 | 73 | 64 | 18 |

10 olası mükerrer uyarısı, 0 sert engel, 0 kayıp/taşınan kimlik. İlçe bilgisi 8 kayıtta belirsiz, bir ek çelişki inceleme bayraklı. Konumlar kaynak adayları, fiziksel doğrulama değil. 17 kapsam dışı işaretli aday çalışma kesitinde elendi (dört ile özgü sayı değildir); dış kapsamdan yeni kayıt aktarılmadı. Resmî belge ve sivil kabul teyidi yok. 6 öğretmenevi kaynak adayı, MEB tam kapsamı değil.

PBF 175.225.166 bayt, indirme 5,43 s, osmium extract 11,22 s / 4.043.804 KiB pik RSS, tags-filter 4,38 s / 1.537.696 KiB, Python çıkarım 0,3265 s / 27.976 KiB. Disk yaklaşık 168+141+2,5 MiB. Grup job ~40 s; darboğaz Osmium kesimi, Python değil. Daha büyük bölgesel grupları bellek ölçümüyle seç; gerçek 81 il maliyetini varsayma. Aday artefaktı 14 günlük; yayın onayından önce süresini kontrol et. Mevcut 167 görünür pilot tesis ve il seçenekleri değişmedi. Bir sonraki adım kullanıcının 301 adayın aktarım onayı; ardından hash bağlı publish, ayrı QA.


### İlk grup — onaylı yayın aktarımı

Kullanıcı 301 adayın yayınını onayladı. [Aday Actions koşusu](https://github.com/cisey/konaklama/actions/runs/51408871839), artefakt 17695975396; onaylı rapor SHA-256 `7d45de172137de3a5ebd2763727c97cd9ebf3a650a826fcf045dd7142b27c06f`. Prepare/promote gerçek uygulaması ve aday/baz hash kontrolü başarılı. Dört il sınırları ve aday JSON dosyaları eklendi; eski iki ilin kaynak kayıtları değişmedi. 469 ham/468 görünür, 19 tekrar ve 15 ilçe inceleme uyarısı, 0 sert engel. 46 Python testi ve JS sözdizimi başarılı; yeni commit CI/Pages sonucu ayrı kontrol edilecek. Kocaeli açılış varsayılanı korundu; yeni il seçimi, kayıt sayısı ve Merkez menüsü UI regresyonuna eklendi. Fiziksel teyit yok, askerî kapsam dışı, polisevi askıda. Başka il çekilmedi; main ve Türkiye Atlası değişmedi.


### Marmara grup 02 — aday kapsamı

Grup 01 yayın [0ba5d15](https://github.com/cisey/konaklama/commit/0ba5d15b5deaec53f6ffa18e6b7c538cde34d84a), [QA 51411107648](https://github.com/cisey/konaklama/actions/runs/51411107648) ve [Pages 51411104689](https://github.com/cisey/konaklama/actions/runs/51411104689) başarılı. Ağsız baz denetimi 469 ham, 468 görünür, 0 sert engel. Kullanıcı Marmara'nın kalan illerinin aday toplanmasını onayladı: Balıkesir (10), Çanakkale (17), Edirne (22), İstanbul (34), Kırklareli (39). Grup 01 pik RAM ölçümüne dayanarak bu defa bölgesel PBF doğrudan tags-filter ile işlenir; aradaki bbox PBF kesimi kaldırıldı, aynı Python seçili poligon kapısı ve SHA denetimi korunur. Gerçek süre/RAM ve aday kalite raporu bekleniyor; yeni iller yayınlanmadı.


**Grup 02 sonuç:** [Actions 51415767010](https://github.com/cisey/konaklama/actions/runs/51415767010) başarılı; artefakt 17697693291, ZIP SHA-256 `6241fcacafc189d72e7ecab66bfb317028e3f1424a613e7bccbaac60f3380629`, rapor SHA-256 `24d245ee008d4be0d9d349dfb5f4a0550c71f1760239bdc662d2e15d7547ae1d`. Adaylar, altı baz ve çıkarım özeti hash'leri ve izole promote DRY RUN doğrulandı. Kaynak snapshot önceki grupla aynı (2026-12-23T03:02:50Z, PBF MD5 eb68cb09bee159e79f915ee033a907f1).

| İl | Aday | İlçe uyarısı | Adres | Telefon | Web | Yıldız |
|---|---:|---:|---:|---:|---:|---:|
| Balıkesir | 283 | 8 | 103 | 91 | 79 | 7 |
| Çanakkale | 336 | 13 | 36 | 72 | 48 | 5 |
| Edirne | 78 | 0 | 23 | 33 | 24 | 0 |
| İstanbul | 2108 | 23 | 1292 | 611 | 435 | 97 |
| Kırklareli | 78 | 7 | 24 | 14 | 9 | 1 |
| Toplam | 2883 | 51 | 1478 | 821 | 595 | 110 |

248 olası mükerrer çift, bir yoğun küme, 51 ilçe bayrağı; 0 sert engel, 0 kayıp/taşınan ID ve 15 öğretmenevi kaynak adayı. Tesislerin açık olma, resmî belge/sivil kabul ve fiziksel doğrulaması yok. 20 kapsam dışı işaret tüm bölgesel kesitte elendi; yeni polisevi/askerî çalışma yok. PBF indirme 5,92 s, doğrudan tags-filter 12,96 s / 1.600.844 KiB, Python 1,155 s / 51.012 KiB, disk 168+3 MiB. Önceki 4.043.804 KiB pik RSS'ye göre yaklaşık %60 azalma; bbox extract kaldırıldı. Yerel Chromium çalıştırıcısı binary eksikliği nedeniyle açılamadı, ayrı tek seferlik scale-ui koşusu aynı aday artefaktını yeniden PBF indirmeden runner'da test eder. Mevcut altı il değişmedi. Yayın ayrı onay bekler.

**Grup 02 ölçek UI:** [Actions 51416484223 / scale-ui](https://github.com/cisey/konaklama/actions/runs/51416484223) — onaylı artefakt SHA ile geçici runner staging; veri tekrar indirilmedi. 360×800 Chromium mobil görünümde İstanbul 2108 kayıt: il seçimi ve ilk 20 kart 111 ms, tüm 2108 SVG harita işareti 152 ms, otel filtresi ve 1732 işaret 89 ms. Yatay taşma veya JS sayfa hatası yok. OSM zemin istekleri testte engellendi; gerçek mobil donanım/ağ performansı bu ölçümden çıkarılamaz. 248 mükerrer ve 51 ilçe uyarısı korunur. Kullanıcı yayın onayı bekleniyor.


### Marmara grup 02 — onaylı yayın aktarımı

Kullanıcı 2883 adayın aktarımını onayladı. Aday artefaktı 17697693291 ve rapor SHA-256 `24d245ee008d4be0d9d349dfb5f4a0550c71f1760239bdc662d2e15d7547ae1d`; prepare/promote gerçek uygulaması başarılı. Eski altı il kaynağı hash'e bağlı korunur. 11 il, 3352 ham/3351 görünür, 267 olası mükerrer çift, 66 ilçe inceleme uyarısı, 0 sert engel. 46 yerel Python testi başarılı; aday ölçek testi [51416484223](https://github.com/cisey/konaklama/actions/runs/51416484223) başarılı. Yeni commit QA ve Pages kontrol edilecek. Fiziksel doğrulama yapılmadı. Yeni PBF indirilmedi; kapsam dışı kayıtlar yayımlanmadı. Main ve Türkiye Atlası değişmez.

**Marmara yayın doğrulaması:** [c9ca799](https://github.com/cisey/konaklama/commit/c9ca799070298bfdc09bbfe62bb428abb25c5174), [QA 51417576019](https://github.com/cisey/konaklama/actions/runs/51417576019) ve [Pages 51417572127](https://github.com/cisey/konaklama/actions/runs/51417572127) başarılı; 11 il ve 3351 görünür kaynak adayı pilot yayında. Python, veri QA, köprü provası, Chromium testleri ve Pages başarılı. Gerçek telefon ve fiziksel tesis teyidi ayrı; yeni bölge onayı bekleniyor.


### Ege grup 01 — aday kapsamı

Kullanıcı Ege'nin sekiz ilinde aday toplama onayı verdi: Afyonkarahisar (03), Aydın (09), Denizli (20), İzmir (35), Kütahya (43), Manisa (45), Muğla (48), Uşak (64). Mevcut 11 il QA/Pages [51417815009](https://github.com/cisey/konaklama/actions/runs/51417815009) / [51417810676](https://github.com/cisey/konaklama/actions/runs/51417810676) başarılı; hash doğrulanmış yerel baz 3352 ham/3351 görünür, 0 sert engel. [OSM France Türkiye kaynak dizini](https://download.openstreetmap.fr/extracts/europe/turkey/) Ege PBF, MD5 ve state dosyalarını listeliyor (`aegean`, yaklaşık 86 MiB). Aynı tek bölgesel tags-filter ve seçili il poligon kapısı, geçici runner hazırlığı; üretim config ve verileri değişmez. Aday raporu, ölçüm, hash ve ayrı yayın onayı bekleniyor.

**Ege 01 sonucu:** [Actions 51427422819](https://github.com/cisey/konaklama/actions/runs/51427422819) başarılı. Artefakt 17700459925 ZIP SHA-256 `d7f330b29eed67b4944aae8846708abb32bf02ab0083b77519157e059079b720`; rapor SHA-256 `792c556bcc6cbb861679070393492211a30aad28db4c71b8be08135967af50b8`. Sekiz aday, 11 baz, çıkarım özeti SHA ve izole prepare/promote DRY RUN doğrulandı; üretim dosyası değişmedi. Kaynak 2026-12-23T03:02:50Z, PBF MD5 edb898c8764c06e7c1d8b58ec998a419.

| İl | Aday | İlçe uyarısı | Adres | Telefon | Web | Yıldız |
|---|---:|---:|---:|---:|---:|---:|
| Afyonkarahisar | 45 | 0 | 11 | 8 | 3 | 2 |
| Aydın | 160 | 2 | 34 | 29 | 36 | 12 |
| Denizli | 121 | 2 | 20 | 23 | 21 | 5 |
| İzmir | 438 | 24 | 134 | 98 | 98 | 36 |
| Kütahya | 20 | 0 | 5 | 4 | 2 | 1 |
| Manisa | 27 | 0 | 8 | 4 | 4 | 1 |
| Muğla | 1132 | 36 | 226 | 228 | 193 | 49 |
| Uşak | 25 | 0 | 2 | 0 | 0 | 0 |
| Toplam | 1968 | 64 | 440 | 394 | 357 | 106 |

90 olası mükerrer çift, 2 yoğun küme, 64 ilçe uyarısı, 0 sert engel, 0 kayıp/taşınan kimlik; tüm adaylarda koordinat var ancak fiziksel teyit yok. 19 öğretmenevi OSM adayı, MEB tam liste değil. Uşak'ta kaynak telefon/site alanı yok; veriler yalnız kaynak kapsamı, eksiksiz tesis sayımı değil. 12 kapsam dışı aday filtrelendi (bölgesel toplam, ayrıntı yok), 17 seçili poligon dışında. PBF 90.628.927 bayt; indirme 3,43 s; doğrudan tags-filter 3,10 s / 1.507.420 KiB pik RSS; Python 2,469 s / 42.044 KiB; disk 87+2,4 MiB. En büyük il 1132 aday (Muğla), önceki 2108 İstanbul ölçek testinin altında; yeni tam ölçek koşusu gereksiz, yayın CI yeni illeri sınar. Yayın onaylanırsa 19 il, 5320 ham/5319 görünür; şu an 11 il yayında.


### Kullanıcı toplu kapsam onayı

Kullanıcı kalan işleri tek tek onay istemeden tamamlamamızı istedi. Bu onay yalnız mevcut ODbL konaklama kapsamının 81 ile aday toplama ve kalite kapısından geçen yayın aktarımı içindir. Main, Türkiye Atlası ve diğer depolar değişmeyecek; askerî konaklama kapsam dışı, polisevi çalışması askıda. Ege artefaktı yeniden kullanılır, diğer beş bölgede bir PBF/region, 62 yeni il ve sekiz Ege adayı; ulusal birleşik denetim, eski 11 il hash kontrolü, tek staging ve ref doğrulaması. Başarısız kalite kapısı yayın engelidir.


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

### Ulusal Dot denetimi — düzeltme paketi 1
Tam [rapor](DOT_NATIONAL_AUDIT.md) ve [bakım planı](NATIONAL_MAINTENANCE.md) kaydedildi. Kaynak şema izin listesi, sabit 81 il Git snapshot CI koruması, promosyon öncesi birleşik denetim, yeni polis adayı varsayılan dışlama, açık atıf ve mükerrer inceleme terminolojisi. Yerelde hedefli sentetik testler başarılı; 81 il CI sonucu ayrı doğrulanacak. Mevcut ham veri dosyaları değişmedi. Pages yayın kapısı, gerçek yenileme yetkilendirmesi, editoryal aday sınıflandırması ve entegrasyon henüz tamamlanmadı.

### Ulusal Dot denetimi — düzeltme paketi 2
İlk paket [51436271204](https://github.com/cisey/konaklama/actions/runs/51436271204) ulusal CI başarılı. Önceki 7 bölge artefaktlarından kaynak hash'leri doğrulanarak 81 il yerelde yeniden kuruldu; 10.274 ham kimlik, 657 inceleme girdisi, 196 ilçe uyarısı aynı. Yeni PBF/Overpass çekimi yapılmadı. Ayrı ODbL `data/quality-index.json` yalnız OSM ad/etiket ve audit gerekçesi içerir: 924 mükerrer inceleme kimliği (önceki 328 eksik dahil), 29 yurt kategori yorumu, 31 şüpheli tesis/nokta. Normal liste ve köprü 10.242 aday (1 resmî hariç + 31 inceleme) gösterir; inceleme adayları ayrı kutucukla listelenir, favoriler korunur, harita/telefon/yönlendirme yok, OSM kaynak linki var. Bu saha doğrulaması veya kesin kapanma kararı değildir. CI kaynak hash'lerine bağlı dizini yeniden hesaplar. Fiziksel cihaz testi ve bölgesel yenileme onayı açık; yerel Chromium çalıştırıcısı eksik olduğu için UI sonucu CI'da doğrulanacak.

**İkinci paket yerel ulusal doğrulama:** 50/50 Python testi (49,936 sn) ve JS sözdizimi kontrolü başarılı. Ege eski arşivinden yeniden kullanılabilir ağsız bölgesel yenileme provası 81 il / 10.274 / 0 sert engel / 0 kayıp, SHA-256 `53a126155e1c1e720b12a0824e7c8cce21387e95664a1006ba7a705d3fd6dfb9`. Yeni gerçek kaynak edinimi/yayın yapılmadı. Chromium yerelde başlatılamadı (çalıştırılabilir dosya eksik); hedefli UI testini Actions çalıştıracak.

### Paket 3 — 24.12.2026
Paket 2 [ulusal QA / UI 51437457698](https://github.com/cisey/konaklama/actions/runs/51437457698) başarılı. Onaylı Git revizyonu için dış repository variable, tam bölge yeni snapshot/fark/karar manifesti ve staging, kümülatif favori tombstone+isteğe bağlı doğrulanmış alias ve QA sonrası yalnız izinli Git dosyalarıyla Pages workflow eklendi. Kaynak verisi aynıdır; gerçek onay ve yeni PBF yoktur. Pages kaynağı/ortam/değişken yönetici ayarı doğrulanmadan eski dal yayını QA'ya bağlanmış sayılmaz. Yerel sentetik yeni snapshot, onaysız silme, onaylı tombstone, yanlış alias, kısmi bölge ve Pages allowlist testleri başarılı; yeni tam CI bekleniyor.


### Pages kaynak geçişi — 24.12.2026
Kullanıcının giriş onayından sonra yönetim ekranında `Source: GitHub Actions` kaydedildi; `KONAKLAMA_PAGES_ACTIONS_ENABLED=true` depo değişkeni doğrulandı. `github-pages` ortamı zaten yalnız `pilot-kocaeli-sakarya` dalına izin veriyordu, koruma değiştirilmedi. `KONAKLAMA_APPROVED_DATA_REVISION` tanımlanmadı; başlangıç kaynak kilidi korunuyor. [Önceki ulusal QA](https://github.com/cisey/konaklama/actions/runs/51438688137) başarılı; bu doküman commit'i yeni kontrollü deploy'u tetikler. Canlı release.json ve deploy sonucu ayrı doğrulanır.

## 24.12.2026 — nihai denetim düzeltme dalı
- [Nihai bağımsız denetim](DOT_FINAL_AUDIT.md) sabit 235ac24; mevcut canlı 104 hash manifesti, 54 Python test CI, ham 10.274 kimlik. Gözlenen olumsuz senaryo geçmiş kaybı gizleyebiliyordu.
- Dış yönetici onay geçmişi ve her bağlantının QA/retirement denetimi eklendi, eski genişleme/Overpass iş akışları kapatıldı. Yönetici vars ve yayın ayarı değiştirilmedi. Gerçek yeni veri yok.
- Beş güçlü şüpheli ad ayrı inceleme; 36 inceleme ve 10.237 normal aday, 29 yurt yorumu ve 924 mükerrer kimlik korunur. Ham OSM ve sınırlar değişmedi.
- İstemci release manifest ve seçili il/kalite SHA eşitliği, uyumsuzlukta güvenli reload, Web Locks olmayan favori yazımı koruması. Tek dosya preview üretim doğrulaması.
- Hedefli yerel testler: önceki onaysız ara commit, geçerli onay zinciri, eski Overpass ağdan önce reddi, editoryal ve Node release-consistency. Bu dalın CI/yayın durumu ayrı doğrulanır. Türkiye Atlası entegrasyonu, gerçek bölge yenileme ve fiziksel telefon testi halen açık.

## 24.12.2026 — kompakt tasarım, masaüstü görünüm ve son hal paketi
- PR #2 (`nihai-denetim-guvenlik` @ `867aaa238a8001d9ccb820b2ff8a2f3c6b410bc5`) `pilot-kocaeli-sakarya` dalına fast-forward edildi; onay zinciri, `release.json` SHA-256 doğrulaması ve 36 inceleme adayı korundu. `data/`, `scripts/` ve `.github/` dosyalarında değişiklik yapılmadı.
- Kardeş atlaslarla uyumlu `Mobil / Masaüstü` görünüm anahtarı (`data-layout="mobile" | "desktop"`, `localStorage` `konaklama:layout`, `min-width: 960px` eşiği, dar ekranda açık masaüstü için `width=1200` viewport, otomatik `matchMedia` ve `resize` -> `map.invalidateSize()` yenilemesi) `index.html` ve `resmi-konaklama.html` sayfalarına eklendi.
- `style.css` yeniden düzenlendi: masaüstünde tek ince üst bar (~46 px), yapışkan `236px` sol filtre paneli, harita kapalıyken yoğun çok sütunlu kart ızgarası, harita açıkken bölünmüş liste + yapışkan sağ `#mapPanel`; mobilde `max-width: 600px`, sıkıştırılmış üst alan ve bitişik tek sütun satır listesi.
- `app.js` ve `official.js`: normal kartlardaki yinelenen "Konum doğrulanmadı" satırı kaldırıldı (bilinmiyor/doğrulandı korunur), adres tek satır ellipsis + `title` ile sınırlandı, rozetler `.badges` içinde yan yana dizildi, kısa çiplerde tam `aria-label` değerleri korundu. `drawMap()` içine `markersById` ve `focusMarker(id)` eklendi. `release.json` isteği `cache: "no-store"` kaldı; SHA-256 doğrulamalı veri okumalarında `cache: "no-cache"` ve maks. 4 illik sekme içi doğrulanmış LRU önbelleği kullanıldı. `#scope` "81 il · Açık veri rehberi", `resmi-konaklama.html` alt başlığı "Konaklama Atlası · 81 il" oldu.
- Depo kökünde `.gitignore` güncellendi (`__pycache__/`, `*.pyc`, `preview.html`, `candidates/`, `node_modules/`, `konaklama-pilot.html`). `tests/release-consistency.cjs` (`no-store`/`no-cache`, LRU sınırı ve taze uyuşmazlık) ile `tests/audit-ui.cjs` (`data-layout`, `map-pin-btn`, iki sayfada `Mobil <-> Masaüstü` kalıcılığı ve `scrollWidth <= innerWidth`) genişletildi.
- Yerel doğrulama: `published_baseline.py` geçti, `unittest` 57/57 (118,504 sn), `qa_data.py` 81 il / 10.274 ham / 196 ilçe uyarısı / 657 mükerrer inceleme / 0 sert engel / köprü 10.237 aday / 0 rota uygun (16,629 sn), `node --check app.js && node --check official.js` OK, `tests/release-consistency.cjs` OK, `preview.py` OK. Actions Chromium QA ve Pages yayını bu push sonrası doğrulanacak.
- Kalan riskler/açık işler: fiziksel Android/iOS telefon testi, saha/işletme doğrulaması, gelecekteki gerçek bölgesel kaynak yenilemesi onayı, `main` birleştirmesi ve ayrı Türkiye Atlası PR'ı.


## 24.12.2026 — kart ve masaüstü geri bildirimi
24.12.2026: Kullanıcı kararıyla yurtlar (ham türü veya kalite dizininde yorumlanan `yurt`) rehberden, filtrelerden, haritadan, favori görünümünden ve aday entegrasyon köprüsünden çıkarıldı; ham OSM kimlikleri ve mevcut favori deposu silinmez. Normal kartlarda yalnız Google arama bağlantısı ve favori düğmesi; şüpheli/resmî hariç adaylara Google bağlantısı verilmez. ODbL atfı ve kaynak veri korunur. Masaüstünde sol filtre paneli, içerik sütununun üstünde yatay harita, altında iki sütun kart; mobil düzen korunur. Ham 10.274 kayıt; 105 yurt kapsam dışı (99 normal, 6 şüpheli), 10.138 normal, 30 ayrı inceleme, 1 resmî hariç. 0 rota uygun.
- Önceki paket [QA ve Pages #51536195024](https://github.com/cisey/konaklama/actions/runs/51536195024) başarılı. Bu pakette yerel Node sözdizimi, release-consistency ve 2 Python köprü testi geçti; 81 il ham SHA-256 özetleri güncel kalite diziniyle eşleşti. Güncel CI ve Pages sonucu push sonrası doğrulanacak; fiziksel cihaz testi bekliyor.

## 24.12.2026 — kompakt kart metni
- Kart konum satırı yalnız il · ilçe; açık adres ve tesis olanakları kartlarda gösterilmez, kaynak verileri ve olanak filtreleri korunur. Google Haritalar arama bağlantısının görünen etiketi `Konum ↗`; aday/istisna güvenlik uyarıları korunur.
- Önceki [QA ve Pages #51633915716](https://github.com/cisey/konaklama/actions/runs/51633915716) başarılı. Yerel JS sözdizimi ve release-consistency geçti. Bu paket için güncel Chromium regresyonu, QA ve yayın sonucu push sonrası doğrulanır.

## 24.12.2026 — örnek düğmesi
- Örnekleri göster kontrolü canlı site ve taşınabilir önizlemede varsayılan gizli; örnek kayıtların ayrı test modu yalnız localhost geliştirme ortamında etkin. Üretimde gerçek verilerle devam edilir.
- Kamuya açık kaynak dosyaları, favoriler ve 81 il kapsamı değişmedi. Yerel Node regresyonu örnek düğmesinin canlıda gizli/kapalı ve localhost'ta etkin olduğunu doğruladı. Güncel QA ve Pages sonucu push sonrası doğrulanır.

## 24.12.2026 — Konum bağlantısı ve Anibal geri bildirimi
- Konum bağlantısı favori düğmesinin yanında kartın üstündedir. Google Haritalar URL sorgusu tesis adı, türü, ilçe ve il ile üretilir; teyitsiz OSM sokak/kapı numarası aramaya eklenmez. Bu bir işletme araması, doğrulanmış Google Place ID veya giriş konumu değildir. Demo, şüpheli ve resmî hariç adaylara bağlantı verilmez.
- Kullanıcı Anibal için lokanta eşleşmesi gördü. OSM node `2379571788` (Kocaeli/Gebze, adres no 147) ile [tesisin kendi web sitesi](https://www.anibalhotel.com/) (no 127; kaynak telefon eşleşiyor) arasında adres farkı var. Sadece bağlantı stratejisi değişti; adres, koordinat veya yıldız saha teyidi yapılmadı, ham kayıt değişmedi. Google Maps [URL sözleşmesi](https://developers.google.com/maps/documentation/urls/get-started) kullanılır, API gerekmez. 10.138 normal aday ve 30 ayrı inceleme adayı korunur.
- Önceki [QA ve Pages #51636205857](https://github.com/cisey/konaklama/actions/runs/51636205857) başarılı. Bu pakette Anibal adlı test kaydı için sorgu ve kart üstü eylem yerleşimi Chromium regresyonuna eklendi. Push sonrası QA/Pages kontrol edilir.

## 30.12.2026 — Atlas ailesi tema tercihi
- Ana ve resmî sayfa, diğer Atlasların mevcut düz metin tema anahtarını kullanır; eski JSON tema tercihi yalnız ortak değer yoksa taşınır. Açık sekme ve geri dönüş eşitlenir. Kaynak verileri, yayın katmanı, favoriler ve tarama çıktıları değişmez. Tema düğmeleri ve yayın testleri ayrı doğrulanır.

## 02.01.2027 — Üst şehir seçicisi tema uyumu
- Aktif Local Radar sayfalarında şehir seçicisinin krem/gri özel renkleri kaldırıldı; mevcut card2/line/ink tema değişkenleri kullanılıyor. Geometri, odak, veri, arama ve favori davranışları aynı. 320/360/390/1366 px açık/koyu tema renk ve odak regresyonu eklendi; CI/Pages doğrulaması yayın sonrası kaydedilir.
