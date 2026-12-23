# Pilot dersleri ve 81 il için otomasyon sözleşmesi

**Yayılım kilidi:** Bu belge ve araç yalnız pilot Kocaeli/Sakarya ile denendi. Kullanıcı onayı olmadan başka ilde veri çekimi, main birleştirmesi veya Türkiye Atlası düzenlemesi yapılmaz.

## Tekrarlanabilir iş akışı

1. İzin ve kaynak sözleşmesi: OSM/ODbL katmanı dışında kaynağı ayrı adaptörde ve lisansıyla yönet. Belirsiz lisanslı kamu verisi sadece bağlantı; Google puanı/yorum sayısı çekilmez. Ücretli servis yok.
2. İl konfigürasyonu: il kodu, kanonik ilçeler, merkez, sabit sürümlü ve izinli ilçe poligonları. İl adı üzerinden uydurma koordinat/ilçe yok. Yeni il için UI kaynak kodu yerine il tanımı ve JSON hazırlanacak; il seçiciler artık konfigürasyondan dinamik; veri/demolar/reviews kullanılabilirlik alanları ile yönetilir. PBF scripti hâlâ Marmara/41/54 ile sınırlı.
3. OSM veri alımı: üretimde bölgesel PBF dosyalarını bir kez alıp birden fazla ili aynı çekimden üretmek tercih edilir. Mevcut PBF scripti sadece bilinen pilot kimliklerini zenginleştirir; sıfırdan tesis keşfi için bölgesel PBF çıkarım adaptörü ayrıca yazılmalı/ölçülmeli. Overpass pilot sorgusu yedek/küçük ölçek içindir. Snapshot, checksum, lisans, kaynak nesne ID'si korunur.
4. Normalleştirme: açık tesis türü adı + kaynak etiketi, Türkçe ad/ilçe normalleştirmesi, izinli adres/telefon/site/yıldız etiketi. Belge, erişim, açık olma ve fiziksel doğrulama yalnız kanıtla.
5. İlçe eşleştirme: nokta/poligon kontrolü; 30 m sınır çevresi veya dışına düşenler inceleme adayı. Türkiye genel koordinat kaba kontrolü, asıl il kontrolü ilçe poligonu. Kayıp koordinat uydurulmaz.
6. Kalite raporu: `python scripts/audit.py --input candidates --baseline data/osm --output candidates/quality-report.json`. Yapısal hata, yinelenen kaynak kimliği veya yanlış mükerrer işareti hata ile durur. Boş il, silinen kimlik, ad/tür/konum/ilçe değişimi yayımdan önce inceleme gerektirir (çıkış 2). Eksik alanlar, sınır adayları, aynı normalize ad/ilçe veya 250 m içinde aynı ad çiftleri raporlanır; otomatik birleştirme yok. Yeni il için önce yayımlanmış baz yoktur; baz konfigürasyonunun yeni il dosyası içermemesi normaldir.
7. Çıktı: il bazlı aday JSON + kalite raporu + değişiklik özeti Actions artefaktı. Aday üretimi yayın değildir; denetim ve insan onayı ardından pilot dala kontrollü aktarım, sonra onaylı PR. Kimlik değişirse favoriler için alias/migrasyon ayrıca çözülecek.
8. Arayüz: seçilen il JSON'u, 20 kart, tüm filtrelenmiş noktalar, yerel Leaflet, favoriler, kaynak bağlantısı. Tek kod, tüm iller. UI testini her il için yeniden yazmak yerine şema/rapor iller üzerinde; temel mobil/masaüstü test örnekleri ortak.

## Pilot ölçümü (23.12.2026)

- 170 OSM kayıt; 6 ilçe sınır incelemesi; 5 aynı isim/ilçe aday çifti (10 kayıt). Bunlar doğrulanmış mükerrer değildir.
- 59 adres parçası, 53 telefon, 60 site, 9 yıldız etiketi. Hepsi OSM kaynaklı; resmi belge/sivil erişim teyidi yok.
- Otomatik rapor mevcut veri üzerinde ve aynı baz ile çalışır. Ağ erişimi yok, OSM yeniden indirilmez. Kalite raporu üretmek için AI gerekmez.
- İzin belirsiz kaynak dizini ve Google arama bağlantıları korunur. Yıldızlar kullanıcı puanı değildir.

## Yayılım öncesi tamamlanması gerekenler

- [ ] Pilotun sınır ve mükerrer adayları incelenmiş, kararları ve gerekli alias'lar kaydedilmiş.
- [x] İl seçici ve demo/veri olmayan il davranışı dinamik; 81 ilin tümü aynı anda yüklenmez. Bölgesel kaynak seçimi henüz hazır değil.
- [ ] Bölgesel PBF'den yeni tesis çıkarımı, pik veri hacmi ve işlem süresi ölçülmüş; küçük grup üzerinde onaylı koşu.
- [ ] İl bazında kalite raporu ve kaynak lisansları kontrol edilmiş; kaynak düşüşü veya kimlik değişiminde yayın durur.
- [ ] Kullanıcı pilotu ve ilk bölge grubunu onaylamış. Ardından gruplar halinde aday üretimi; tek inceleme özeti ile onay. Ana Türkiye Atlası entegrasyonu ayrı iş.

Kota stratejisi: her il için yeni sohbet veya yeni UI yok; aynı script/Actions çalışması, değişiklik+istisna raporu. Yeniden indirme yerine aynı doğrulanmış PBF anlık görüntüsü ve artımlı güncelleme. İnsan incelemesini yalnız riskli istisnalara odakla. Tam veri ve gerçek dünya doğruluğu hiçbir açık kaynaktan otomatik garanti edilemez.
