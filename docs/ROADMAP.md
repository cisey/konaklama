# Yol haritası

## 26 Aralık 2026 — Denetim düzeltmeleri (aday)

[K01–K09 durum tablosu ve kalan gerçek kaynak teyitleri](AUDIT_FOLLOWUP_20261226.md). 81 ham il dosyası ve gerçek kayıt üyeliği değişmedi; görünürlük/alias kararları, ilçe kaynağı, resmî sayfa hash doğrulaması ve tema rengi düzeltildi. Taslak inceleme; yayın ve fiziksel kabul ayrı.

## Güncel devam noktası — 24.12.2026

**Son kullanıcı kararı:** 24.12.2026: Kullanıcı kararıyla yurtlar (ham türü veya kalite dizininde yorumlanan `yurt`) rehberden, filtrelerden, haritadan, favori görünümünden ve aday entegrasyon köprüsünden çıkarıldı; ham OSM kimlikleri ve mevcut favori deposu silinmez. Normal kartlarda yalnız Google arama bağlantısı ve favori düğmesi; şüpheli/resmî hariç adaylara Google bağlantısı verilmez. ODbL atfı ve kaynak veri korunur. Masaüstünde sol filtre paneli, içerik sütununun üstünde yatay harita, altında iki sütun kart; mobil düzen korunur. Ham 10.274 kayıt; 105 yurt kapsam dışı (99 normal, 6 şüpheli), 10.138 normal, 30 ayrı inceleme, 1 resmî hariç. 0 rota uygun.

**Kart sadeleştirme:** Kart konum satırı yalnız il · ilçe; açık adres ve tesis olanakları kartlarda gösterilmez, kaynak verileri ve olanak filtreleri korunur. Google Haritalar arama bağlantısının görünen etiketi `Konum ↗`; aday/istisna güvenlik uyarıları korunur.

**Örnek modu:** Örnekleri göster kontrolü canlı site ve taşınabilir önizlemede varsayılan gizli; örnek kayıtların ayrı test modu yalnız localhost geliştirme ortamında etkin. Üretimde gerçek verilerle devam edilir.

**Konum bağlantısı:** Konum bağlantısı favori düğmesinin yanında kartın üstündedir. Google Haritalar URL sorgusu tesis adı, türü, ilçe ve il ile üretilir; teyitsiz OSM sokak/kapı numarası aramaya eklenmez. Bu bir işletme araması, doğrulanmış Google Place ID veya giriş konumu değildir. Demo, şüpheli ve resmî hariç adaylara bağlantı verilmez.

Önceki paket (tarihsel):

**Kompakt tasarım, masaüstü görünüm ve son hal paketi — 24.12.2026:** PR #2 (`nihai-denetim-guvenlik` @ `867aaa238a8001d9ccb820b2ff8a2f3c6b410bc5`) `pilot-kocaeli-sakarya` dalına fast-forward edildi ([235ac24 nihai bağımsız denetim](DOT_FINAL_AUDIT.md) onay zinciri, `release.json` SHA-256 doğrulaması ve 36 inceleme adayı korundu). Ham 10.274 OSM kimliği, 81 il, 196 ilçe uyarısı, 657 mükerrer inceleme girdisi (924 kimlik), 29 yurt yorumu, 36 ayrı şüpheli aday, 1 resmî hariç, 10.237 normal aday ve 0 rota uygun sabit kaldı. `index.html` ve `resmi-konaklama.html` üzerinde `Mobil / Masaüstü` görünüm anahtarı (`data-layout`), yapışkan sol filtre panelli masaüstü çalışma alanı, kompakt mobil satır listesi, kart-harita `focusMarker` odağı ve maks. 4 illik doğrulanmış LRU önbelleği uygulandı. Yerel kontroller geçti (57/57 Python testi, `qa_data.py`, `node --check`, `release-consistency.cjs`, `preview.py`); Actions Chromium QA ve Pages yayını push sonrası doğrulanacak. **Yeni veri çekimi, main birleştirme, polisevi/askerî araştırma yok.** Tarihsel pilot ve ulusal genişleme notları aşağıda geçmiş kanıttır.


1. Kocaeli/Sakarya OSM alımı, ilçesi/konumu bilinmeyenler ve yakın isim çakışmalarını ölç; çıktı ve kaynak lisansını incele.
2. KTB/MEB/EGM ile izinli tesis listesi ve sivil müşteri kabulü koşullarını teyit et. Kaynaklar arası aday eşleşmeleri manuel onayla.
3. Pilot arayüzü gerçek telefonda dene; filtre, favori, erişim durumu, harita, kaynak ve veri hatalarını kontrol et. Kullanıcı onayı olmadan merge/yayın yok.
4. Pilot onaylandıktan sonra 81 il için parçalı yayın ve sürümleme; Türkiye Atlası için ayrı PR ve uyumluluk incelemesi. Rezervasyon, fiyat tahmini veya puan sistemi yok.

## Kullanıcı geri bildirimi — 23.12.2026
- [x] Öğrenci yurtlarını hostel kategorisinden ayır; açık öğrenci yurdu/KYK ifadesi olan mevcut üç kayıt, kimlik korunarak ayrıldı. Genel misafir kabulü bilinmiyor.
- [x] Harita: yerel Leaflet, FeatureGroup, yenileme tercihi, zemin bağlantı hatasında tekrar deneme.
- [ ] Otel yıldızları (1–5 ve bilinmiyor): şema ve OSM stars etiketi adaptörü hazır. İzinli kaynaklardan sınıflandırma ve güncellik kontrolü yap; Bakanlık belgesiyle mümkünse teyit et. Yıldız filtresi hazır; kullanışlı kaynak verisi oluştuğunda kendiliğinden görünür. Otel yıldızı Google yorum puanı değildir.
- [x] Kültür Portalı mantığındaki resmî kaynak dizininin ilk aşaması: resmi-konaklama.html, il/kaynak türü/arama ile yalnızca resmî bağlantılar.
- [ ] Resmî konaklama tesis kataloğu: Gezi Atlası kültur-portali.html örneğindeki il, tür, arama ve bağımsız kaynak kartları; ancak tesis bazlı veriyi izinli kaynağa ve güncellik doğrulamasına bağla. İzin yoksa dizin bağlantı düzeyinde kalır. Ana atlas entegrasyonu ve 81 il, pilot onayından sonra.
- [x] Mobil listeyi 20'şer kart halinde göster; harita tüm filtrelenmiş kayıtları kapsasın.
- [x] Pilot OSM adlarında açık tesis türlerini ayrı kategorilere ayır; belirsiz ve karma durumlarda kaynağı koru.
- [x] Pilot için OSM yıldız etiketi aday yenilemesi ve sınırlı filtre: 9 kaynak kaydı; diğer bilgiler bilinmiyor. Resmî teyit ayrı bir tamamlanmamış iş.
- [x] Pilot derslerini [otomasyon sözleşmesine](AUTOMATION.md) ve tekrar çalıştırılabilir kalite raporuna dönüştür; yeni iller öncesi kimlik değişimi/yayın denetimi.
- [ ] Pilot onayından sonra ilk yeni il grubu; kullanıcı izin vermeden genişleme yapılmaz.
- [x] [Proje hafızası ve devir rehberi](PROJECT_GUIDE.md) oluşturuldu; README ve AGENTS.md üzerinden erişilir. Her iş paketinden sonra güncel tutulacak.
- [x] Pilot kalite istisnalarının ilk incelemesi ve [karar kaydı](REVIEW_DECISIONS.md); kesin konum/alias kanıtı açık.
- [x] Kocaeli polisevinin resmî kaynak çelişkisini ayrı editoryal kararla çöz; ham veri ve favoriyi koru.
- [x] Dinamik il seçici ve veri/demosu olmayan il davranışı (test verisi; yeni il çekilmedi).
- [x] Bölgesel PBF'de ilk aday çıkarım kodu, pilot kapsam filtresi, kaynak checksum ve geometri güvenliği; sentetik testler başarılı.
- [x] Gerçek Marmara pilot aday çekimi sayı ve baz farkı: 170/170 eşleşme, 0 yeni/silinen, 14 santimetre düzeyi yuvarlama. [Actions #24](https://github.com/cisey/konaklama/actions/runs/51313948071); canlı veri değişmedi. Bölge ölçeği süre/pik hacim ölçümü genişleme öncesi halen açık.
- [ ] Polisevleri için ayrıca kaynak/erişim araştırması — ASKIDA; kullanıcı açıkça tekrar istemeden çalışma yapılmayacak.

- [x] Marmara kaynak planı, tek/çok il kapsam kapısı, seçili aday + tüm baz kimlik denetimi ve çıkarım metrikleri; 20 yerel birim testi, önceki gerçek aday JSON ile 100 + 70 kapsam denetimi.
- [ ] Yeni yapılandırma ile onaylı ilk büyük grubun gerçek PBF koşusu ve toplam ağ/disk/RAM/süre ölçümü (henüz yapılmadı).

- [x] Aday onay özeti: kaynak/faydalı alan kaybı kapısı, izinli metadata/etiket denetimi, SHA-256, üretim dizini koruması ve Markdown+JSON artefaktı; önceki gerçek pilot ile ağsız doğrulandı.

- [x] Türkiye Atlası aktif okuyucu/hedef sözleşme farkları belgelenip yayın kapalı ODbL aday köprü provası hazırlandı; 169 aday/0 rota hedefi. Tema/footer uyumu ve çoklu sekme favori güvenliği uygulandı.
- [ ] Kullanıcının mobil/masaüstü görünümü ve pilot onayı; ardından ilk yeni grup. Türkiye Atlası gerçek adaptör, rota ve favori taşıma ayrı onaylı PR.

- [x] Ana görünümdeki uzun kaynak ve editoryal açıklamaları alt taraftaki kapalı veri/kaynak bölümüne taşı; gerçek hata ve örnek modu uyarısı kalır.

- [x] Öğretmenevi türü seçildiğinde MEB resmî liste ve bağımsız rehber bağlantıları, ayrı kaynak/reuse statüsü.
- [x] OSM tesis hizmet etiketleri adaptör, şema, aday fark kontrolü ve kart gösterimi; gerçek pilot koşusunda 44 tesiste 50 etiket, 0 kahvaltı etiketi; yalnız hizmet alanı aktarıldı.
- [ ] MEB/bağımsız rehber için yazılı yeniden dağıtım izni ve sabit kimlikli tesis kaynağı; pilot boşluğunun doğrulanması, ayrı adaptör. Fiyat aktarılmaz.
- [ ] İzinli veri ile oda türüne bağlı öğün/paket seçenekleri; kahvaltı sunulması ile pakete dahil olma ayrı tutulur.

- [x] Tesis olanağı filtre seçicisi: kaynakta bulunan Wi-Fi, genel internet, tam/sınırlı erişim ve varsa kahvaltı etiketi; diğer filtreler, 20 kart, harita/favoriler ile birlikte çalışır. Bilinmeyen/negatif değerler olumlu sayılmaz. Polisevi askıda.

- [x] Carbon B-01/B-02/B-03/B-04/B-05/B-08/B-09 kalite kapıları ve B-11..B-14 arayüz iyileştirmeleri; ayrıntı [CARBON_REVIEW.md](CARBON_REVIEW.md).
- [x] B-06 bbox ön filtresi, B-07 dry-run il hazırlık/onaylı SHA aktarım aracı, B-10 tek QA ve Chromium cache.
- [x] Topografya sabit commit ve hash manifesti, otomatik onaylı sınır edinimi/cache, tek geometri geçişli QA ve veri-özel UI atlama; pilot ağsız regresyonlar başarılı.
- [x] İlk gerçek yeni il grubu ile süre/RAM ölçümü; kullanıcı onaylı kapsam. LAN HTTP favori yazımı bilinçli kapalı.

- [x] Carbon son bağımsız yeniden denetimi: 14/14 bulgu kapalı, ilk kontrollü grup için hazır kararı; Türkçe ilçe menüsü sıralaması.
- [x] Kullanıcının ilk grup (77/11/16/59) onayı; kontrollü PBF koşusu ve aday raporu. Main'de workflow yokken manuel dispatch yerine açık kapsamlı tek seferlik koşu veya yerel çıkarım.

- [x] Askerî konaklamayı kapsam dışı bırak; mevcut pilotu ve otomasyon kapılarını güncelle. Sivil kabul/belge bilinmiyorsa kartta gereksiz satır yok. Yeni il çekimi onay bekliyor.

- [x] İlk kontrollü grup aday toplama onayı: 77/11/16/59. Tek seferlik kontrollü Actions tanımı.
- [x] Aday kalite raporu, gerçek süre ve RAM ölçümü; ayrı kullanıcı yayın onayı. Main ve Türkiye Atlası değişmez.

- [x] Bir Marmara PBF'den 4 il / 301 aday çıkarımı, gerçek süre/RAM ve hash doğrulaması, promote dry run. [Actions 51408871839](https://github.com/cisey/konaklama/actions/runs/51408871839).
- [x] Kullanıcı onayıyla dört ilin hash bağlı yayın aktarımı; 301 aday, altı il, 0 sert engel.
- [ ] Yeni commit CI/Pages ve telefon kontrolü; sonraki onaylı il grubu. Main/Türkiye Atlası değişmez.

- [x] Grup 01 Pages ve otomatik CI: başarı.
- [x] Grup 02 aday kapsam onayı (10/17/22/34/39).
- [x] Grup 02 aday kalite ve RAM/süre ölçümü, kullanıcı yayın onayı.

- [x] Grup 02 aday çıkarımı ve kalite kapısı; 2883 aday, 0 sert engel, hash doğrulandı.
- [x] Büyük il aday harita/liste ölçek testi: İstanbul 2108 işaret, 20 kart.
- [x] Grup 02 için ayrı yayın onayı ve hash bağlı aktarım (11 il).
- [x] Marmara yayın commit QA/Pages (51417576019/51417572127) başarılı.
- [x] Tarihsel Ege kapsam onayı; gerçek telefon denemesi ayrı açık iş.

- [x] Kullanıcı Ege (03/09/20/35/43/45/48/64) aday kapsamını onayladı; ayrı kontrollü koşu.
- [x] Ege aday çıkarımı, kalite ve kaynak kapsamı denetimi; 1968 aday, 0 sert engel, hash/dry run doğrulandı.
- [x] Tarihsel Ege aktarımı ulusal aşamada tamamlandı.

- [x] Kullanıcı kalan 70 il için toplu kapsam/yayın onayı verdi.
- [x] Ulusal aday ve birleşik kalite kontrolü, staged commit, pilot QA/Pages (tarihsel genişleme tamamlandı).

- [x] 81 il aday veri toplama, kalite kapısı ve hash bağlı staged aktarım (10274 ham kayıt); yayın öncesi CI.
- [x] Pilot ref ve Pages yayın doğrulaması — 81 il OSM adayları yayında.
- [ ] Gerçek cihaz ve saha teyidi, izinli resmî veri/öğretmenevi zenginleştirmesi, olası tekrar incelemeleri, Türkiye Atlası ayrı onayı.

- [x] Dot ulusal veri kalitesi — ayrı OSM inceleme katmanı, 924 mükerrer kimlik, 29 yurt yorumu ve 31 şüpheli aday; 50 ulusal Python testi.
- [x] Ağsız bölgesel yenileme hazırlık provası ve birleşik ulusal hash/fark raporu (mevcut Ege snapshot).
- [x] Yenileme onay manifesti, alias/tombstone ve QA'ya bağlı Pages yayın kapısı eklendi; sabit kaynak kilidi korunur.
- [ ] Hedefli UI CI ve gerçek cihaz kabulü; Türkiye Atlası entegrasyonu ayrı onaylı PR.

- [x] Paket 2 ulusal CI ve arayüz: 51437457698.
- [x] Paket 3: hash bağlı staged bölgesel yenileme, dış yönetici Git revizyon onayı, tombstone/alias ve QA sonrası Pages workflow kodu.
- [x] 235ac24 repository Pages ayarı ve canlı release.json doğrulandı (51444116950).
- [ ] İlk gerçek yeni kaynak snapshot'ı ayrı kullanıcı onayı; fiziksel mobil test ve Türkiye Atlası ayrı entegrasyon kararı.

- [x] Nihai denetim raporu (235ac24) ve güvenilir onay zinciri, eski workflow durdurma, hash bağlı istemci ve beş ek inceleme adayı düzeltme kodları PR #2 (`867aaa2`) üzerinden `pilot-kocaeli-sakarya` dalına fast-forward edildi.
- [x] Kompakt mobil liste, `Mobil / Masaüstü` görünüm anahtarı (`data-layout`), yapışkan sol filtre panelli masaüstü çalışma düzeni, kart-harita `focusMarker` odağı, 4 illik doğrulanmış LRU önbelleği ve yerel kontroller (57/57 Python testi, `qa_data.py`, `node --check`, `release-consistency.cjs`, `preview.py`).
- [ ] Push sonrası Actions Chromium QA / Pages yayını doğrulaması ve fiziksel telefon kabulü.
- [ ] Gerçek bölgesel yenileme yalnız yeni kapsam/snapshot için açık onayla; `main` birleştirmesi ve Türkiye Atlası ayrı Keşfet PR (rota false).
