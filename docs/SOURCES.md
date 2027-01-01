# Kaynak uygunluğu — 23.12.2026

| Kaynak | Bulgular | Pilot kararı |
|---|---|---|
| [KTB tesis sorgulama](https://www.ktb.gov.tr/genel/searchhotelgenel.aspx?lang=tr) | Ad, belge numarası/türü/durumu, tesis sınıfı, il, ilçe filtreleri. Sonuçlar dönemsel; güncel işletme durumunu garanti etmez. | Bağlantı, toplu veri aktarımı yok. |
| [YİGM tesis yayımı](https://yigm.ktb.gov.tr/TR-456742/belgeli-tesis-bilgilerinin-yayimi.html) | Turizm İstatistikleri Sistemi kaynaklı sorguya yönlendiriyor. | Bağlantı. |
| [KTB kullanım koşulları](https://www.ktb.gov.tr/TR-96808/site-kullanim-kosullari-yasal-uyari.html) | A.1 site eserlerinin izinsiz çoğaltım/yayımını sınırlıyor. Açık veri lisansı/yeniden dağıtım izni tespit edilmedi. | Yazılı izin alınana dek kazıma veya kopyalama yok. |
| [YİGM aylık istatistikler](https://yigm.ktb.gov.tr/TR-275524/aylik-istatistikler.html) | XLS istatistik tabloları bulundu; tekil, yeniden dağıtılabilir güncel tesis envanteri olarak doğrulanmadı. | Kullanma. |
| [TGA tesis entegrasyonu](https://tga.gov.tr/tesis-entegrasyon) | 2026/1 genelgesi, yetkilendirmeli işletme → merkez istatistik aktarımı; açık tesis okuma API'si değil. | Kullanma. |
| [MEB öğretmenevi listesi](https://dhgm.meb.gov.tr/edestek/ogretmenevi/ogretmenevi_liste.aspx) | İl, ilçe, kurum adı, telefon dizini; açık yeniden dağıtım lisansı doğrulanmadı. | Bağlantı; konaklama/civilian erişimini ayrıca teyit et. |
| [Kocaeli Emniyet](https://kocaeli.pol.tr/kocaeli-polisevi) | Kurum sayfası ilde konaklama hizmeti veren polisevi olmadığını belirtiyor. | Konaklama olarak ekleme. |
| [Sakarya Emniyet](https://sakarya.pol.tr/sosyal-tesisler) | Konaklama tarifesi ve rezervasyon koşulları yayımlanmış; yeniden kullanım lisansı doğrulanmadı. | Bağlantı; sivil erişim için koşulları doğrudan kontrol et. |
| Diğer kamu misafirhaneleri | Kuruma özel konaklama ve sivil kabul koşulları, ortak açık lisanslı ulusal envanter doğrulanmadı. | Kurum bazında ayrı kaynak/izin araştırması; varsayım yok. |
| [OSM lisansı](https://www.openstreetmap.org/copyright/tr) | ODbL 1.0, atıf ve türetilmiş veritabanı paylaşım yükümlülükleri. | Uygun; ayrı `data/osm/` katmanı. |
| Google Haritalar ve ticari platformlar | İzinli toplu yeniden yayım kaynağı olarak kabul edilmedi. | Aktarım yok. |

Bakanlığın **tesis bazlı**, açık izinli indirilebilir Excel/CSV veya belgelenmiş kamuya açık okuma API'si araştırmada doğrulanamadı; yokluğu kesinleşmiş değildir. Bakanlıktan anonim, tesis bazlı lisanslı veri ve yeniden dağıtım izni yazılı olarak sorulmalı (istatistik@ktb.gov.tr, sorgu sayfasındaki iletişim). Kamu sayfalarının HTML/telefon listeleri topluca alınmadı.

## OSM yöntemi

Overpass sorgusu ISO3166-2 TR-41 / TR-54 idari alanlarında tourism etiketlerini seçer; yalnız adlandırılmış konaklamalar. İl sınırı sorgu alanından, ilçe yalnız açıkça eşleşen addr:district/addr:city etiketinden; bilinmeyen ilçe null. Nokta ya da poligon merkezinin giriş olduğu varsayılmaz. Kaynak URL, OSM tür/ID, çekim tarihi ve ODbL işaretlenir. Çekim tarihi fiziksel doğrulama değildir. Tesis durumu, sivil erişim, belge durumu bilinmiyor. Ad/ilçe ve yakın koordinat çakışmaları manuel inceleme gerektirir. Aynı kimlik tek kayda; eşleşme şüphesi olanlar raporlanır, otomatik birleştirilmez.

İlk yerel Overpass erişimi HTTP 503, ilk CI HTTP 502; alternatif ücretsiz uç nokta ve GET sorgusu eklendikten sonra ikinci GitHub çalışmasında 170 aday kayıt başarıyla alındı. OSM çıkarımı resmi veriden ayrı; [ODbL tam metni](https://opendatacommons.org/licenses/odbl/1-0/). Harita döşemeleri [OSM tile kuralları](https://operations.osmfoundation.org/policies/tiles/) kapsamında yalnız kullanıcı haritayı açtığında yüklenir, önceden toplu indirme yok.

Alternatif kamu Overpass uç noktası: https://overpass.private.coffee/api/interpreter ([OSM Wiki örnek listesi](https://wiki.openstreetmap.org/wiki/Overpass_API)); yalnız birincil erişim hatasında denenir. İlk GitHub çekimi HTTP 502; ikinci çalışmanın aday artefaktı 17645857987, 170 kayıt. Tarih 2026-12-23 09:16:06 UTC. Verinin ham aday düzeyi korunmuştur; her kayıt kaynak nesnesine bağlanır.

## Diğer kamu kaynağı adayları (yalnız bağlantı)
- [Gebze Teknik Üniversitesi misafirhanesi](https://www.gtu.edu.tr/icerik/1229/7810/display.aspx): kurumun konaklama sayfası; kabul ve yeniden kullanım izni ayrıca doğrulanmalı.
- [Sakarya Üniversitesi erişilebilir misafirhane](https://engelsiz.sakarya.edu.tr/tr/icerik/28493/156044/konaklama-imkanlari) ve [2026 tarifesi](https://yurt.sakarya.edu.tr/tr/icerik/12442/57593/fiyatlandirma-2026): koşulları kurumdan teyit et.
- [TEİAŞ iletişim ve misafirhaneler](https://www.teias.gov.tr/iletisim): Sakarya misafirhanesi listelenmiş; dış misafir koşulları ve lisans doğrulanmadı.

## İlçe ve iletişim geliştirmesi
Topografya `v2026.10.0` OSM kaynaklı 41 ve 54 TopoJSON dosyaları [sabit sürümden](https://github.com/topografya/veri/tree/v2026.10.0) alınmıştır. ODbL 1.0 uyumlu, katkıcı atıflı, resmî olmayan ~30 m sadeleştirilmiş poligonlardır; ilçe adları pilot diziniyle karşılaştırılır. İçerme, delik ve çoklu poligon desteklenir; 30 m içindeki veya dışındaki konumlara tahmini ilçe verilmez. Kaynak dosyaları ve blob kimlikleri `data/boundaries/LICENSE.txt` içinde.
OSM'nin addr:full veya yapılandırılmış addr:* etiketi, contact:phone/phone ve contact:website/website alanı, biçim doğrulaması sonrası kullanılır. Bunlar işletme POI etiketleri olup telefon/site sahipliği ayrıca teyit edilmemiştir. Mobil kişisel etiketleri, çoklu/bozuk telefonları, kimlik bilgili/yerel IP ve HTTP dışı siteleri aktarma. Google Maps [URL sözleşmesi](https://developers.google.com/maps/documentation/urls/get-started) yalnız bağlantı; Google'dan okuma, kazıma veya puan kopyalama yok.

İletişim yenileme alternatif yöntemi: [OpenStreetMap France günlük Marmara bölge özeti](https://download.openstreetmap.fr/extracts/europe/turkey/), MD5 doğrulaması ve aynı replication state kontrolü ardından Osmium getid ile yalnız mevcut tesis kimliklerinin seçimi. Ham PBF/XML ve editör meta verileri yayınlanmaz. İsim ve tourism türü uyuşmayan veya bulunamayan nesneye iletişim yazılmaz. İletişim anlık görüntüsü koordinat çekim tarihiyle karıştırılmaz.

## Otel yıldızı, öğrenci yurdu ve harita
- [OSM stars](https://wiki.openstreetmap.org/wiki/Key:stars): yıldız sınıflandırması, değerlendirme puanı değildir; yalnız 1–5 tam sayı ve otel türü, ODbL kaynaklı/teyitsiz olarak işlenir. Resmî sınıflandırma ayrıca doğrulanmalıdır.
- [OSM hostel](https://wiki.openstreetmap.org/wiki/Tag:tourism%3Dhostel) ve [dormitory](https://wiki.openstreetmap.org/wiki/Tag:building%3Ddormitory): hostel kaynak etiketini koru; açık öğrenci yurdu/KYK ifadesi içeren kayıtları yurt olarak ayır. Genel erişim çıkarımı yapılmaz.
- [Leaflet 1.9.4](https://github.com/Leaflet/Leaflet/releases/tag/v1.9.4) yerel dağıtım ve BSD-2-Clause lisansı (vendor/leaflet/LICENSE). OSM harita zemini [tile kullanım politikası](https://operations.osmfoundation.org/policies/tiles/) kapsamında yalnızca etkileşimli normal görüntüleme için istenir; ön indirme yapılmaz.

## Öğretmenevi kapsamı ve hizmetler — 23.12.2026

- [MEB E-Destek](https://dhgm.meb.gov.tr/edestek/ogretmenevi/ogretmenevi_liste.aspx) pilot listesinde 41 ve 54 için beşer kurum satırı görüldü. OSM ham katmanında birer öğretmenevi aday kaydı var; Sakarya'daki Hendek adayının güncel MEB listesinde eşleşmesi görülmedi. Kurum listesi konaklamanın açık olduğunu veya sivil kabulü kanıtlamaz; sayı farkı otomatik eşleştirme/yayın gerekçesi değildir. MEB yeniden dağıtım lisansı bulunmadı; açık veri/izin ve sabit kurum kimliği istenmeli.
- [Öğretmenevine.com](https://ogretmenevine.com/) bağımsız rehber. [Kullanım şartları](https://ogretmenevine.com/kullanim-sartlari), 04.09.2026 güncellemesi, izinsiz toplu otomatik istek ve yeniden yayımı yasaklıyor. Fiyat dahil hiçbir tesis alanı bu kaynaktan alınmadı. Yalnız [Kocaeli](https://ogretmenevine.com/sehir/kocaeli) ve [Sakarya](https://ogretmenevine.com/sehir/sakarya) bağlantıları sunulur. Site sahibi yazılı izin ve mümkünse lisanslı fiyat içermeyen veri dosyası/API verirse ayrı adaptör düşünülebilir; [iletişim](https://ogretmenevine.com/iletisim).
- [OSM breakfast](https://wiki.openstreetmap.org/wiki/Key:breakfast), [internet_access](https://wiki.openstreetmap.org/wiki/Key:internet_access), [wheelchair](https://wiki.openstreetmap.org/wiki/Key:wheelchair): yalnız kaynak nesnesindeki açık allowlist değerleri, ODbL ve teyitsiz hizmet işareti. Kahvaltı sunulması, oda fiyatına dahil olması değildir. İnternetin ücretsizliği/oda erişilebilirliği varsayılmaz. Polisevi hizmet çalışması yapılmaz.

Topografya bağlama: [v2026.10.0 sabit commit](https://github.com/topografya/veri/tree/51ae45cfd56a685cfb9661353b0e04e9e56bd5e3). `data/boundaries/upstream-manifest.json` yalnız upstream Git dosya kimlikleri ve boyutlarını içerir; yeni il sınırı veya konaklama verisi değildir. ODbL atfı ve mevcut geometri kapsamı aynı.

Ege için aynı ODbL kaynak ailesi: [OSM France Türkiye bölgesel özetleri](https://download.openstreetmap.fr/extracts/europe/turkey/), `aegean.osm.pbf` + MD5 + state, 2026-12-23T03:02:50Z anlık görüntüsü. Ham kaynak yeniden yayımlanmaz; sekiz il aday çıktı/review, tarihsel genişleme sırasında işlendi. Güncel 81 il snapshotı korunuyor.

Ulusal kaynaklar aynı ODbL OSM France Türkiye bölge özeti ailesidir: [dizin](https://download.openstreetmap.fr/extracts/europe/turkey/). Bölgesel slug: `marmara`, `aegean`, `mediterranean`, `central_anatolia`, `black_sea`, `eastern_anatolia`, `southeastern_anatolia`. Akdeniz/Güneydoğu 2026-12-21T02:51:21Z; diğer yeni bölgeler 2026-12-23T03:02:50Z. 79 yeni ilin extraction_source alanında gerçek kaynak URL, tarih ve MD5 bulunur; eski 41/54 pilotunda yalnız contact_source vardır; kaynak tarihleri zorla eşitlenmez. Eksik OSM kapsamı doğrulanmış tesis yokluğu anlamına gelmez. Resmî kaynaklar bağlantı olarak kalır; askerî konaklama kapsam dışı, polisevi askıda.


**Ulusal denetim düzeltmesi:** 79 ilde `extraction_source.pbf_md5` var; tarihsel 41/54 pilotunda yalnız `contact_source` var. Eksik MD5 uydurulmaz; sırf metadata için yeniden veri çekilmez.
