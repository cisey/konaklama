# Pilot dersleri ve 81 il için otomasyon sözleşmesi

## Güncel devam noktası — 24.12.2026

**Nihai denetim ve düzeltme paketi — 24.12.2026:** [235ac24 nihai bağımsız denetim](DOT_FINAL_AUDIT.md); son doğrulanan canlı yayın [release.json](https://cisey.github.io/konaklama/release.json) 235ac24 ve [QA 51444116950](https://github.com/cisey/konaklama/actions/runs/51444116950) (54 Python testi). Bu dalın düzeltme paketi ham 10.274 benzersiz OSM kimliğini, 81 ili, 196 ilçe uyarısını ve 657 mükerrer inceleme girdisini (924 kimlik) korur; 29 yurt yorumu, 36 ayrı şüpheli aday, 1 resmî hariç, 10.237 normal aday, 0 rota uygun. Canlıya yalnız ayrıca onay verilerek alınır. Gelecekte güvenilir dış onay zinciri ve hash bağlı yayın zorunlu; gerçek yeni kaynak snapshot'ı ve fiziksel telefon testi yapılmadı. Türkiye Atlası entegrasyonu ayrı onaylı Keşfet PR ve erişim/rota kanıtına bağlı. **Yeni veri çekimi, main birleştirme, polisevi/askerî araştırma yok.** Tarihsel pilot ve ulusal genişleme notları aşağıda geçmiş kanıttır.


**Yayılım kilidi:** 81 il OSM kapsamı kullanıcı onaylı ve denendi. Yeni veri yenilemesi kaynak ve kalite kapılarına bağlı; main birleştirmesi veya Türkiye Atlası düzenlemesi ayrı onay gerektirir.

## Tekrarlanabilir iş akışı

1. İzin ve kaynak sözleşmesi: OSM/ODbL katmanı dışında kaynağı ayrı adaptörde ve lisansıyla yönet. Belirsiz lisanslı kamu verisi sadece bağlantı; Google puanı/yorum sayısı çekilmez. Ücretli servis yok.
2. İl konfigürasyonu: il kodu, kanonik ilçeler, merkez, sabit sürümlü ve izinli ilçe poligonları. İl adı üzerinden uydurma koordinat/ilçe yok. Yeni il için UI kaynak kodu yerine il tanımı ve JSON hazırlanacak; il seçiciler artık konfigürasyondan dinamik; veri/demolar/reviews kullanılabilirlik alanları ile yönetilir. 81 il sabit kaynak katmanı mevcut.
3. OSM veri alımı: üretimde bölgesel PBF dosyalarını bir kez alıp birden fazla ili aynı çekimden üretmek tercih edilir. Tam bölge PBF discovery ve ağsız regional_refresh/stage yöntemi kullanılabilir; gerçek yeni kaynak için kullanıcı onayı şart. Eski Overpass ve tek seferlik rollout devre dışıdır. Snapshot, checksum, lisans, kaynak nesne ID'si korunur.
4. Normalleştirme: açık tesis türü adı + kaynak etiketi, Türkçe ad/ilçe normalleştirmesi, izinli adres/telefon/site/yıldız etiketi. Belge, erişim, açık olma ve fiziksel doğrulama yalnız kanıtla.
5. İlçe eşleştirme: nokta/poligon kontrolü; 30 m sınır çevresi veya dışına düşenler inceleme adayı. Türkiye genel koordinat kaba kontrolü, asıl il kontrolü ilçe poligonu. Kayıp koordinat uydurulmaz.
6. Kalite raporu: `python scripts/audit.py --input candidates --baseline data/osm --output candidates/quality-report.json`. Yapısal hata, yinelenen kaynak kimliği veya yanlış mükerrer işareti hata ile durur. Boş il, silinen kimlik, ad/tür/ilçe/ilçe güveni veya anlamlı konum değişimi yayımdan önce inceleme gerektirir; yalnız koordinatın 2 cm’ye kadar farkı diğer kimlik ve ilçe güveni alanları aynıysa ayrı yuvarlama uyarısıdır (ham konum otomatik değiştirilmez) (çıkış 2). Eksik alanlar, sınır adayları, aynı normalize ad/ilçe veya 250 m içinde aynı ad çiftleri raporlanır; otomatik birleştirme yok. Yeni il için önce yayımlanmış baz yoktur; baz konfigürasyonunun yeni il dosyası içermemesi normaldir.
7. Çıktı: il bazlı aday JSON + kalite raporu + değişiklik özeti Actions artefaktı. Aday üretimi yayın değildir; denetim ve insan onayı ardından pilot dala kontrollü aktarım, sonra onaylı PR. Kimlik kaldırıldığında açık ID kararı ve kümülatif tombstone/alias gerekir; güvenilir önceki dış onay zincirini doğrula.
8. Arayüz: seçilen il JSON'u, 20 kart, tüm filtrelenmiş noktalar, yerel Leaflet, favoriler, kaynak bağlantısı. Tek kod, tüm iller. UI testini her il için yeniden yazmak yerine şema/rapor iller üzerinde; temel mobil/masaüstü test örnekleri ortak.

## Pilot ölçümü (23.12.2026)

- 170 OSM kayıt; 6 ilçe sınır incelemesi; 5 aynı isim/ilçe aday çifti (10 kayıt). Bunlar doğrulanmış mükerrer değildir.
- 59 adres parçası, 53 telefon, 60 site, 9 yıldız etiketi. Hepsi OSM kaynaklı; resmi belge/sivil erişim teyidi yok.
- Otomatik rapor mevcut veri üzerinde ve aynı baz ile çalışır. Ağ erişimi yok, OSM yeniden indirilmez. Kalite raporu üretmek için AI gerekmez.
- İzin belirsiz kaynak dizini ve Google arama bağlantıları korunur. Yıldızlar kullanıcı puanı değildir.

## Yayılım öncesi tamamlanması gerekenler

- [ ] Pilotun sınır ve mükerrer adayları incelenmiş, kararları ve gerekli alias'lar kaydedilmiş.
- [x] İl seçici ve demo/veri olmayan il davranışı dinamik; 81 ilin tümü aynı anda yüklenmez. Bölgesel kaynak seçimi hazır; yalnız pilot kapsamı onaylı.
- [ ] Bölgesel PBF'den yeni tesis çıkarımı, pik veri hacmi ve işlem süresi ölçülmüş; küçük grup üzerinde onaylı koşu.
- [ ] İl bazında kalite raporu ve kaynak lisansları kontrol edilmiş; kaynak düşüşü veya kimlik değişiminde yayın durur.
- [ ] Kullanıcı pilotu ve ilk bölge grubunu onaylamış. Ardından gruplar halinde aday üretimi; tek inceleme özeti ile onay. Ana Türkiye Atlası entegrasyonu ayrı iş.

Kota stratejisi: her il için yeni sohbet veya yeni UI yok; aynı script/Actions çalışması, değişiklik+istisna raporu. Yeniden indirme yerine aynı doğrulanmış PBF anlık görüntüsü ve artımlı güncelleme. İnsan incelemesini yalnız riskli istisnalara odakla. Tam veri ve gerçek dünya doğruluğu hiçbir açık kaynaktan otomatik garanti edilemez.

## PBF'den ilk tesis keşfi (pilot)

`scripts/discover_pbf.py`: bölgesel PBF'de mevcut kimlik listesine bağımlı olmadan izinli tourism etiketli, adlandırılmış tesisleri keşfeder. Actions yalnız Marmara kaynağını bir kez indirir, MD5 ve iki replication state dosyasını karşılaştırır. Pilot poligonlarının kutusu ve küçük tamponla osmium extract (smart), ardından osmium tags-filter (referanslar korunarak) yapılır. [Osmium extract](https://docs.osmcode.org/osmium/latest/osmium-extract.html) ve [tags-filter](https://docs.osmcode.org/osmium/latest/osmium-tags-filter.html) yöntemleri. Ham PBF ve XML yayınlanmaz.

İzin kapsamı yalnız 41/54: ortak kutu dışındaki bölgeler ve pilot poligonları dışına düşen tesisler çıktı olmaz. Nokta gerçek kaynak noktası; way/relation için tam referanslı sınırlayıcı kutu merkezi (giriş değildir). Eksik referans veya döngü varsa geometri uydurulmaz. Tek il poligonu içinde aday üretilir; örtüşen veya dışarıdaki yeni nokta atanmaz. Mevcut pilot kimliği 30 m sınır adayı ise önceki il korunur, ilçe belirsiz kalır. Çıktının adı kaynak adı, orijinal osm_tourism, iletişim ve yıldız izinli etiketlerden; kişisel etiket ve puanlar aktarılmaz.

Çalıştırma (workflow_dispatch / discovery, açık kullanıcı onayıyla):
- `python scripts/discover_pbf.py bbox`, `python scripts/discover_pbf.py filter`
- doğrulanmış PBF, uygun osmium extract ve tags-filter sonrası: `python scripts/discover_pbf.py extract FILTERED.osm STATE.txt MD5 candidates`
- `python scripts/audit.py --input candidates --baseline data/osm --output candidates/quality-report.json`

Artefakt `osm-pbf-discovery-candidates`: il JSON'ları, `extraction-summary.json` (kaynak tarih/MD5, atama/eksik geometri sayıları, mevcut ama atanamayan pilot kimlikleri) ve kalite raporu. Çıkış 2 yayın engeli/inceleme gerektirir; Actions bu durumu uyarı olarak kaydeder, hiçbir veri otomatik yayınlanmaz. Gerçek aday çekiminde Overpass bazına göre yeni/silinen kimlik ve koordinat farkları beklenebilir, gözden geçirilir. 81 il genişlemesi ve bölgesel tanım ayrıca onaya bağlıdır.

### Gerçek pilot sonuçları (23.12.2026)
[Actions #24](https://github.com/cisey/konaklama/actions/runs/51313948071), artefakt 17654177553, SHA256 1a5d99352c6f229660f6d4e1034fcc7af7a53be915fdd0b9da4db000d809bdcf doğrulandı. Aynı OSM anlık görüntüsü (2026-12-23T03:02:50Z, PBF MD5 eb68cb09bee159e79f915ee033a907f1): Kocaeli 100, Sakarya 70, yeni/silinen kimlik 0, 170/170 aynı kaynak kimliği. 86 pilot dışı aday çıktı dosyalarına alınmadı; eksik geometri/atanamayan mevcut kimlik yok. İletişim/yıldız/kategori ve ilçe sayıları bazla aynı. 14 way merkezinde 0,0000001 derece enlem yuvarlama farkı (en çok 0,0111 m); iki sınır mesafesi 0,1 m gösterim basamağında değişti, ilçe durumları aynı. Yeni ağsız rapor bu farkları ayrı kaydeder, 0 yayın engeli; 6 ilçe ve 5 mükerrer aday çifti hâlâ inceleme bayraklı. Ham canlı veri değişmedi. 2 cm eşiği yalnız küçük sayısal fark içindir; diğer kimlik/güven alanı farkı varsa uyarı bloke edici kalır. 81 il performans/eksiksizlik kanıtı değildir.

## Bölgesel çalışma planı ve kapsam kapısı (23.12.2026)

`data/regions.json` tek bölge/kaynak yapılandırmasıdır. Marmara için yalnız 41 ve 54 onaylı; diğer bölge ve iller tanımlanmadan/izin verilmeden ağ erişimi başlamaz. `scripts/regions.py` lisans, sağlayıcı, kaynak adresi ve il kapsamını doğrular. Her koşu tek doğrulanmış PBF ile bir veya çok il üretebilir; il bazlı sınır verileri ve il tanımları ön koşuldur. Yeni bölge URL'leri tahmin edilmez.

- Ağsız plan: `python scripts/discover_pbf.py plan --region marmara --provinces 41 54`. Tek il için ilgili kod yeterlidir. Plan kutu, izinli etiket filtresi, kaynak/state/checksum adreslerini döndürür.
- Çıkarım komutunun sonuna `--region marmara --provinces 41 54` eklenebilir. Farklı il grubu içeren aday dizini reddedilir. `audit.py --provinces 41 54` yalnız seçilen aday dosyalarını kontrol eder, bütün mevcut bazda kimlik çakışması arar. Bir il dosyası eksikse işlem başarısız olur.
- Actions el ile çalıştırma seçenekleri: qa (ağdan tesis verisi çekmez), overpass (eski pilot yöntemi), discovery (bölge + il kodları; gerekli sınırlar ve onaylı kapsam). 23.12.2026 kontrolünde pilot.yml varsayılan main dalında yok (GitHub API 404); workflow_dispatch bu durumda kullanılamaz. İlk yeni grup açık onayından sonra yalnız o gruba bağlı, tek seferlik kontrollü pilot push koşusu veya yerel osmium + discover_pbf.py kullanılmalı. Şimdilik yeni çekim tetikleyicisi eklenmez; main değişmez.
- Çıkarım raporu artık sadece Python XML → aday aşamasının süresini ve Linux pik RSS (KiB) değerini taşır. Ağ/OSMium süresi ayrı ölçülmelidir. Önceki gerçek pilot Actions #24 logunda Python aşaması 0,195 saniye; geniş ölçek için kanıt değil.
- 20 yerel birim testi başarılı. Sentetik geometride tek il ve iki il aday JSON çıktısı birebir aynı; 34 ve yapılandırılmamış bölge reddedildi. Önceki gerçek artefaktı tekrar indirmeden iki il birlikte veya ayrı kalite raporlandı: 100 + 70 kayıt, 0 sert inceleme engeli, 6 ilçe bayrağı ve 5 muhtemel mükerrer çift. Gerçek PBF'nin yeni yapılandırmayla yeniden çalıştırılması ve daha büyük grubun süre/disk/RAM ölçümü henüz yapılmadı.

Genişleme onayı sonrası: izinli idari sınırları, kaynak lisansını ve bölgesel extract URL'sini bir kez doğrula; il tanımlarını ve kapsam listesini ekle; bir grup aday üret; yeni/silinen/değişen kimlikler, ilçe ve tekrar istisnalarını incele; kullanıcı onayı olmadan yayınlama. Polisevleri ayrı çalışma olarak bekler.

## Yayın öncesi tek inceleme özeti

`python scripts/audit.py --input candidates/discovery --baseline data/osm --provinces 41 54 --output candidates/quality-report.json --markdown candidates/quality-review.md`

- JSON ayrıntılı kimlik ve alan değişikliklerini, aday ve tüm baz il dosyalarının SHA-256 değerlerini kaydeder. Markdown gruptaki illeri tek tabloda özetler; herhangi bir yayın komutu içermez. Onaydan sonra manage_provinces.py ile rapor/adayı/bazı yeniden doğrulayıp açık onayla yerel aktarım yapılır; otomatik yayın veya commit yok.
- Adres, telefon, web ve yıldız değeri değişiklikleri (eklendi/değişti/kayboldu) ID düzeyinde görünür. Bir dolu alanın kaybolması, kaynak anlık görüntüsünün gerilemesi veya aynı extract için uyumsuz PBF tarih/checksum kombinasyonu sert inceleme engelidir. Yeni/değişen değerler raporlanır; hiçbir kayıt otomatik yayınlanmaz.
- OSM dosyalarında izinli PBF adresi, sağlayıcı/lisans ve zaman dilimli kaynak tarihi; PBF keşfinde checksum ve geometri yönteminin tutarlılığı; adres/telefon/site etiketlerinin izin listesi; OSM'nin doğrulamadığı sivil kabul, belge, fiziksel konum ve olanak iddiaları kontrol edilir. İleride doğrulanan resmî bilgiler ayrı izinli adaptör/katman gerektirir.
- Aday üreticileri ve rapor yazımı üretim veri dizinine yazamaz; sembolik bağlantı üzerinden oraya yönlendirme de engellenir. Mevcut bazda yayınlı bir il dosyası eksikse karşılaştırma başarısız olur.
- Actions kalite raporu artefaktında JSON + Markdown bulunur. QA pilot push ve manuel QA ile çalışır; aynı repo/pilot PR QA tekrarı engellenir, diğer PR QA sürer ve Chromium cache kullanılır. Sadece il veri JSON ve docs değişikliklerinde doğrulanabilir Git farkıyla Chromium atlanır; diğer durumlarda tam QA.
- Gerçek eski aday dosyalar üzerinden ağsız ölçüm: 170 kimlik, 0 yeni/silinen, 0 adres/telefon/site/yıldız değer farkı, 14 yuvarlama, 6 ilçe ve 5 mükerrer çift; sert engel 0. 27 birim testi başarılı. Sıfır sert engel fiziksel doğrulama veya onay değildir.

### Carbon sonrası onaylı yönetim komutları

Kapsam değişikliği yalnız kullanıcı onayı sonrası. Topografya `v2026.10.0` kaynak commit'i `51ae45cfd56a685cfb9661353b0e04e9e56bd5e3` ve 81 il dosyasının yalnız blob kimliği/boyut bilgisi `data/boundaries/upstream-manifest.json` içinde sabit. Açık kullanıcı onayı sonrası sadece seçilen kodlar için `fetch-boundaries` çalıştır; commit, blob ve boyut kontrolünden geçen dosyalar cache edilir. Manifest otomatik yazılır. Aşağıdakiler örnek kullanım; pilot sırasında çalıştırma:

- `python scripts/manage_provinces.py fetch-boundaries --directory candidates/boundary-download --provinces 77 11 --approved-scope` (yalnız gerçek kapsam onayı sonrası).
- `python scripts/manage_provinces.py prepare --directory candidates/boundary-download --manifest candidates/boundary-download/manifest.json --provinces 77 11` (dry run, sınır ve il tanımı planı).
- Açık onay sonrası aynı komuta `--apply-approved` ekle; sonra izinli bölge kapsamını ayrıca güncelle.
- Aday üretimi ve audit sonrasında JSON kalite raporunun SHA-256 değerini insan onayıyla sabitle. `python scripts/manage_provinces.py promote --directory candidates/group --report candidates/group/quality-report.json --approved-report-sha <SHA> --region marmara --provinces 77 11` (dry run).
- Yalnız onay sonrası `--apply-approved`; değişiklikleri git diff ile denetle, ayrıca doğrula ve ayrı PR/commit. Komut hiçbir zaman GitHub'a push etmez. Yeni adaylar sıfır sert engel, aynı rapor ve baz hash, bölge kapsamı altında olmalıdır. Gerçek yeni il grubunun ölçek ölçümü halen açık.

### Tek geçişli veri QA

`python scripts/qa_data.py --output candidates/qa` üretim şema/geometriyi bir defa doğrular; aynı belgelerden rapor ve Git revizyonuna bağlı köprü oluşturur. Hash eşitliği, kaynak commit/konfigürasyon/sınır/review denetlenir. Aday çekiminde bağımsız aday ve baz doğrulaması korunur. Bbox alt sınırı ile dış noktada gereksiz poligon mesafesi hesaplanmaz. Aynı isimli uzak kayıtlar mekânsal kovalarla elenir; aynı ilçe çiftleri kaybolmaz. Pilot 170 kayıtta ve 50 sentetik koordinatta referans geometri ile eşitlik doğrulandı. 81 il süresi/RAM ancak onaylı ilk yeni grup ölçüldüğünde kesinleşir.

- Sivil rehber kapsamı: Açık askerî ad/işletmeci/etiket işareti olan konaklama adaylarını üretimden önce dışla; bu tesislere özel sorgu veya araştırma yapma. Aday özetinde yalnız kapsam dışı sayısı, ayrıntı yok. Üretim doğrulaması açık ad işaretlerini reddeder. İşaret eksikliği sivil kabulün kanıtı değildir.

İlk grup için main'de workflow_dispatch bulunmaması sebebiyle tek seferlik `marmara-group-01.yml` kullanılır; yalnız tam onaylı commit mesajı, sabit 77/11/16/59 kapsamı. Bölgesel PBF bir kez, checksum ve durum karşılaştırmasıyla çekilir; adaylar/rapor, geçici sınır/config ve zaman/RSS/disk ölçümleri 14 gün artefaktta. Ham PBF/XML yayınlanmaz. Polisevi kapsamı `--exclude-police` ile askıda tutulur. Üretim JSON'ları diff kontrolüyle değişmeden kalır; yeni grup aktarımı ayrı onay gerektirir.

İlk grup gerçek ölçümü: 175.225.166 bayt PBF, 5,43 s indirme; 11,22 s Osmium extract (4.043.804 KiB pik RSS), 4,38 s tags-filter (1.537.696 KiB), 0,3265 s Python (27.976 KiB). 301 aday ve 0 sert engel. Bölgesel kapsam genişlediğinde RAM darboğazı Osmium; gerektiğinde bölgeyi daha küçük coğrafi kesitlere ayır, aynı doğrulanmış PBF'yi yeniden kullan. Aday raporu SHA ve ZIP doğrulaması STATUS.md'de. Gerçek 81 il ölçümü henüz yok.


Grup 01 yayın dersi: onaylı rapor SHA-256 ile prepare/promote uygulandı, ham baz dosyaları değişmedi; tekrar PBF indirilmedi. Testlerde tarihsel iki il kesiti açık kapsamla, üretim denetimi ise bütün etkin illerle çalışır; prepare fixture izole dizinde olup yeni il eklenince test bozulmaz. Varsayılan açılış ili veri sözleşmesinden bağımsız olarak Kocaeli; il seçici Türkçe alfabetik. Her yeni grup için aynı onay zincirini kullan.

Grup 02 denemesi: kalan beş Marmara ili için bölgesel PBF doğrudan osmium tags-filter (referans geometrisi korunur), ardından mevcut seçili il poligon eşlemesi. Bu, önceki 4 GiB pik RSS bbox osmium extract adımını atlar; tam bölge filtreleme belleği ve yeni aday sayısı ölçülmeden kazanım kesinleşmiş sayılmaz. Ham kaynak ve kapsam dışı kayıtlar yayınlanmaz; QA ve ayrı onay zinciri değişmez.

Grup 02 ölçülen sonuç: aynı snapshot, beş il 2883 aday, 0 sert engel; tam bölge tags-filter 12,96 s / 1.600.844 KiB, Python 1,155 s / 51.012 KiB, 168+3 MiB disk. Önceki 4.043.804 KiB bbox kesim pikine göre yaklaşık %60 daha az bellek. İl sınırları ve seçili poligon kapısı değişmedi. Büyük illerde 20 kart ve tüm harita işaretlerinin eşzamanlı davranışını ölçmek için `tests/scale-ui.cjs` eklenir; aday artefaktını runner'da SHA ile geçici staged ederek test et, tekrar kaynak indirme yapma.

Ölçek testi kanıtı: [Actions 51416484223](https://github.com/cisey/konaklama/actions/runs/51416484223), 2108 İstanbul adayı / 20 kart 111 ms, harita 152 ms, filtre + 1732 işaret 89 ms. Mobil viewport emülasyonu, tile servisi engelli; gerçek cihaz performans ölçümü değildir. Yeni büyük il gruplarında aynı smoke yaklaşımı, gerçek telefon testinin yerine geçmez.

Grup 02 aktarım dersi: 2,59 MB İstanbul JSON dosyasını minify veya parçalı il dosyalarına dönüştürmeden, orijinal byte dizisiyle Git blob olarak aktar; aktarım hash'i yerel Git blob ile aynı olmalıdır. Büyük dosya taşıma sırasında veri şeması ve il başına tek JSON korunur. Tek kaynak adayı ve baz hash onay zinciri, yeni PBF çekmeden aktarım sağlar.

Ege 01 dersi: ikinci bölge kaynak adı `aegean` doğrulandı; seçili il poligonları ve ayrı ODbL kaynak bölgesi aynı adaptörle çalıştı. 90.628.927 bayt PBF, 3,43 s indirme, 3,10 s tags-filter (1.507.420 KiB), 2,469 s Python / 42.044 KiB. 1968 aday ve 0 engel. En büyük il 1132 kayıt, 2108 İstanbul ölçek kanıtının altında; yeni ölçek testi yalnız yeni rekor/belirgin risk durumunda. İzinli OSM alanlarının seyrekliği il bazında ölçülür, eksik alanlar uydurulmaz.

Ulusal toplu koşu: `national_rollout.py` 81 il kodunun tam ve tekrarsız kapsamını kontrol eder; her bölge ayrı aday/manifest/rapor artefaktı, mevcut Ege artefaktı yeniden kullanılır. Kaynak slug alt çizgi desteği OSM France resmi dizinindeki central_anatolia, black_sea, eastern_anatolia ve southeastern_anatolia adları için, yol ayracı yasak. Aday ve mevcut baz SHA, kaynak/boundary doğrulaması, birleşik audit/global ID, tam üretim audit, Git hash köprü ve UI kapıları. Geçici staging dalı yalnız bütün kontroller geçerse; pilot ref ayrı doğrulanarak güncellenir. Main ve diğer atlaslar değişmez.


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

Toplu yöntem: 5 paralel kaynak çekimi, Ege artefaktı yeniden kullanım, tek bütünleşik kalite raporu; Git runner büyük dosyaları byte değişmeden staging commit olarak taşıdı. Pilot ref only fast-forward, eski 11 il blob eşitliği doğrulandı. Sonraki yenilemede aynı kaynağın tarihi/MD5, eski baz ve kayıp kimlik denetimleri korunur; otomatik yıkıcı değişiklik yok.
