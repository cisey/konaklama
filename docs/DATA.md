# Konaklama veri sözleşmesi v1

Her il bir JSON nesnesi: schema_version, province_code, province, dataset, retrieved_at, records. OSM ve demo ayrı. İleri entegrasyonda ayrı sözleşme gerekir; mevcut köprü adayları route_eligible=false ve lat/lon null, kaynak konumu ayrı; demo asla aktarılmaz.

Kimlik OSM için osm:node/way/relation:ID. OSM geometrisi değişirse kimlik değişebilir; elle onaylı kümülatif retirement/alias kaydı favorileri korur; otomatik yönlendirme yok. Kaynaklar arası kimlikler otomatik birleştirilmez. Konum durumları unknown/source_unverified/verified; verified yalnız belgeli fiziksel doğrulama ile. Null bilinmiyor, boolean false olumsuz doğrulanmış bilgi; civilian_access unknown/public/restricted. Belge ve açık olma farklıdır. last_verified sadece gerçek doğrulama tarihi, retrieved_at yalnız veri çekim zamanı. Telefon ve site kamusal kurumsal kaynakta mevcutsa; kişisel iletişim/şüpheli bağlantıları yayımlamadan önce temizle. OSM atfı ve lisansı her veri katmanında belirtilir. İlçe isimleri Türkçe normalize edilerek kanonik seçici değerlerine eşlenir.

OSM adaylarında `duplicate_review=true` aynı normalize ad ve ilçe kümesinde birden çok kaynak nesnesi bulunduğunu gösterir. Her biri kendi kaynak kimliğini korur; gerçek aynı tesis olup olmadığı manuel doğrulanır.

## Alan kaynağı ve idari eşleştirme
OSM adaptörü (`scripts/adapters/osm.py`) yalnız tesis nesnesindeki seçili etiketleri okur. `field_sources` adres/telefon/site için kullanılan OSM etiketlerinin listesidir. `district_source` dosya düzeyinde ODbL Topografya sürümü; `district_assignment` kayıt düzeyinde polygon_match / boundary_review / outside_boundary / unknown, sınıra uzaklık, varsa OSM ilçe etiketi ve çelişki işareti. 30 m çevresinde veya dışarıda kesin ilçe atanmaz. Giriş konumu doğrulanmış sayılmaz. Resmî bağlantılar `data/official-links.json` ve salt bağlantı adaptöründe; tesis deposuna kopyalanmaz. Demo ayrı tutulur. Google Maps arama URL'si arayüzde OSM adı/adresi/ilçesinden üretilir; Google kimliği, puanı veya yorum sayısı alınmaz.

PBF iletişim yenilemesinde `contact_source` dosya düzeyinde sağlayıcı, indirme URL'si, ODbL lisansı ve snapshot tarihi içerir; kayıt kaynağındaki OSM nesne kimliği ve konum alma tarihi değişmez. Adres alanı yalnız mevcut addr:* parçalarıdır, eksiksiz posta adresi garantisi değildir.

### Pilot v0.3 alanları
OSM kaydında `osm_tourism` orijinal kaynak sınıfıdır; `type: yurt` açık öğrenci yurdu/KYK ifadesi olan hostel kaydının atlas sınıfıdır. Kimliği ve misafir kabul durumu değişmez. `hotel_stars` null veya 1–5 tamsayı; `hotel_stars_source` null veya `osm:stars` (teyitsiz). İlk pilotun bu evresinde yıldızlar bilinmiyordu. Güncel ulusal OSM yıldız etiketi yalnız izinli türlerde ve teyitsizdir. Resmî sınıflandırma ile kullanıcı değerlendirme puanını karıştırma.

### Pilot v0.4
Açık tür adı (öğretmenevi, polisevi, misafirhane/konukevi, bungalov, apart otel, butik otel, pansiyon) alanı uygun kaynak türü ile birlikte aday atlas sınıfına dönüştürülebilir. Karma otel/pansiyon ifadesinde kaynak türü korunur. `osm_tourism` değişmez; sivil kabul ve belge durumu ad üzerinden tahmin edilmez. Yıldız alanı yalnız OSM hotel etiketi ve otel/butik/apart atlas türü için kabul edilir.
Yıldız etiketi PBF anlık görüntüsünde 9 tesiste bulundu. `contact_source.snapshot` bu aday yenilemesinin de kaynak tarihidir. Kaynak OSM sınıflandırmasıdır; Bakanlık belge türü/durumu bundan çıkarılmaz.

### İl dizini ve editoryal katman
`data/provinces.json` il adı, ilçe, merkez ve `osm_available`, `demo_available`, `review_available` boolean alanlarını içerir. Ana ve resmî kaynak dizini bu konfigürasyondan il seçeneklerini üretir. `data/reviews/{code}.json` OSM verisi dışındaki editoryal kararlar içindir; kimlik, durum, olgu özeti, URL ve inceleme tarihi. `not_lodging` normal liste/haritadan ayırır; favori kimliği, OSM ham veri ve lisansı korunur. Ayrı kaynak katmanı hiçbir zaman OSM kaydına resmî tesis verisi kopyalamaz.

### Aday yayın doğrulaması
OSM katmanındaki sivil kabul, belge, fiziksel konum doğrulaması, son doğrulama tarihi ve olanak iddiası mevcut adaptörde bilinmiyor kalır; yeni doğrulanmış bilgi ayrı izinli kaynak modeli gerektirir. Metadata zaman dilimli kaynak tarihi ve onaylı bölgesel sağlayıcı/lisans/URL ile; etiket listeleri adaptör izin listesiyle uyumlu olmalıdır. Baz ve aday SHA-256 ile rapora bağlanır; alan kaybı ve kaynak tarihi gerilemesi inceleme engelidir.

### Hizmet ve yemek paketi ayrımı
Opsiyonel `osm_services` nesnesi ham izinli OSM etiketlerini içerir: breakfast=yes/no, internet_access=yes/no/wlan, wheelchair=yes/no/limited. Alan yoksa bilinmiyor; bu bilgiler tesis düzeyinde, teyitsizdir. Kahvaltı sunuluyor ifadesi oda+kahvaltı paketi anlamına gelmez. Eski JSON'lar geçerlidir. Aday kalite raporu etiket değerlerine göre sayım ve kayıp kontrolü yapar. Polisevlerine hizmet verisi eklenmez.

Oda/paket için gelecekte ayrı kaynak katmanı tasarımı: tesis kaynak kimliği, oda türü (veya açıkça tüm odalar), plan kodu (room_only/bed_breakfast/half_board/full_board/all_inclusive/other), geçerlilik/koşul, kaynak URL/lisans/kanıt tarihi; bir tesiste birden fazla seçenek olabilir. Belirtilmemiş oda veya geçerlilik tüm odalara/dönemlere genişletilmez. Bu paketler OSM'deki breakfast=yes değerinden türetilmez, fiyat alanı yoktur. İzinli doğrulanmış veri sağlanmadan üretim paketi/filtre yayımlanmaz.

Tesis olanağı filtresi yalnız seçili ilin listelenebilir gerçek kayıtlarında bulunan OSM etiketlerinden seçenek üretir. Wi-Fi yalnız `wlan`, internet erişimi `yes` veya `wlan`, tam tekerlekli sandalye erişimi yalnız `yes`, sınırlı erişim yalnız `limited`, kahvaltı yalnız `yes` ile eşleşir. `no` ve bilinmeyen değerler olumlu filtreye girmez; demo ve polisevi kayıtları da girmez. Kahvaltı filtresi kaynakta `yes` yoksa gösterilmez. Filtre il/örnek veri değişince sıfırlanır; diğer filtrelerle birlikte çalışır ve liste/harita/favori eşleşmelerini aynı anda etkiler. OSM bilgisi bağımsız teyit veya oda paketi garantisi değildir.

Carbon sonrası: kanonik merkez ilçe `Merkez` (Topografya `<İl> Merkez`), `osm_student_evidence` yalnız açık `amenity=student_accommodation` / `building=dormitory` kanıtı varsa; salt bina kaydı tourism etiketi olmadan içeri alınmaz. `tatil_koyu` için kaynak yıldızı, `internet_access=wired|wlan;wired|wired;wlan` geçerli, Wi-Fi seçimi yalnız WLAN içeren değerleri kabul eder. OSM geometrisi yok veya il dışıysa yayın kalite kapısı reddeder; yakın sınır belirsizliği ayrı işaretlenir.

Askerî tesisler kullanıcı kapsam kararıyla veri katmanı dışında; askerî konaklama türü eklenmez. `civilian_access: unknown` ve `certificate_status: null` değerleri veri sözleşmesinde kalır, kartta bilinmiyor satırı oluşturmaz. Genel doğrulanmamış kaynak açıklaması footer/kapalı ayrıntıda korunur.

### OSM aday inceleme katmanı — v1
`data/quality-index.json` ODbL-1.0, il ve OSM ID başına opsiyonel `type` (yurt yorumu), `flags` (closure_hint, subpoi_hint, nonlodging_hint, camp_point_hint), `duplicate_reasons` (audit nedenleri). Kaynak dosyalarının SHA-256 eşleşmesi CI'da zorunlu; yalnız var olan OSM kayıtlarına türetilir. Kesin sınıf/faaliyet/saha kanıtı değildir. Ham JSON ve kalıcı ID değişmez. Köprü teşhis dosyası bu katmanın hash'ini ve riskli aday hariç tutmalarını taşır; hiçbir rota yetkisi yoktur.

### Yayın ve eski favori kimlikleri
`data/favorite-retirements.json` yalnız onaylı eski OSM ID, il kodu, opsiyonel güncel aynı-il replacement_id içerir. Adres/koordinat/telefon içermez; kayıt kaldırılması fiziksel kapanma kanıtı değildir. `data/refresh-release.json` yerel/CI onay manifestidir, Pages sitesine paketlenmez. Dış admin değişkeni tam Git revizyonunu onaylar, mevcut kaynak SHA'ları ve kararlar yeniden doğrulanır.

## 26 Aralık 2026 — Denetim v2 alanları
- Yeni OSM adaptör çıktısında opsiyonel district_assignment.osm_declared_source (addr:district, addr:city veya null); eski kayıtlarda yoksa kaynak bilinmiyor. İl adı tek başına Merkez ilçesi sayılmaz. Tarihsel adayları değiştirme.
- quality-index method osm-name-and-audit-v2; review_hints ayrı uyarı dizisidir, flags ile aynı değildir. school_pension_hint, apart_spelling_hint ve teacher_spelling_hint isim kanıtıdır, gerçek sınıf veya erişim kanıtı değildir.
- Aday köprü konaklama-atlas-integration-candidates-v2 duplicate_reasons ve review_hints taşır. publication_approved=false; bu aday JSON'u canlı Atlas'a yükleme. Normal üyeliği ve kimlikler sabit; gerçek kategori/erişim/konum bağımsız teyit gerektirir.
