# Pilot istisna kararları — 23.12.2026

Bu inceleme OSM anlık görüntüsü ve mevcut lisanslı Topografya poligonlarıyla yapıldı; OSM yeniden indirilmedi. İsim/mesafe/iletişim benzerliği fiziksel doğrulama değildir. Her kayıt kimliğini korur, teyit olmadan koordinat değiştirilmez.

## İlçe sınırı (6 kayıt)

| OSM kimliği | Tesis | Sınıra uzaklık | Karar |
|---|---|---:|---|
| osm:node:11234424945 | Sardala koyu kamp alanı | 19,8 m | İlçe bilinmiyor; kıyı/sınır ve kayıt türü kontrolü |
| osm:node:4365935000 | Sardala Koyu Kamp Alanı | 13,3 m | İlçe bilinmiyor; ilk kamp kaydıyla olası ilişki ayrıca inceleme |
| osm:node:4388831195 | Liman Hotel | 26,5 m | İlçe bilinmiyor; kaynak etiketi yok |
| osm:node:5293882354 | City Light Otel | 29,5 m | İlçe bilinmiyor; kaynak etiketi yok |
| osm:node:7073599834 | wild camping | 29,7 m | İlçe bilinmiyor; kıyı/sınır kontrolü |
| osm:way:604316982 | Hacının Mekanı | 28,4 m | OSM Çayırova adresi var, poligon sınır toleransı nedeniyle bağımsız teyit yok |

Karar: 30 m eşiği düşürülmez; 6 aday harita/listede işaretli kalır. İlçe etiketi tek başına kesinleştirme için yeterli değildir. Sardala iki farklı normalize ad olduğu için otomatik 5 çift raporuna dahil değildir; aynı bölgedeki kamp kayıtları olabilir, birleştirme yapılmaz. Gerçek giriş noktası ve idari sınır ayrıca teyit edilebilir.

## Mükerrer adaylar

| Aday | Kimlikler | Yakınlık | Değerlendirme / karar |
|---|---|---:|---|
| Volens Hotel | osm:node:10694848150, osm:node:10914321519 | 17,2 m | Aynı normalize ad, ilçe ve tür; iletişim yok. Belirsiz, ikisini koru. |
| Karamanpark Karavan Parkı | osm:node:14505643238, osm:way:1595910260 | 57,8 m | Nokta ve alan aynı isim; giriş/alan ilişkisi olabilir. Belirsiz, ikisini koru. |
| Life Port Istanbul | osm:way:288171561, osm:way:288171562 | 27,5 m | Aynı telefon/site; ayrı bina veya aynı tesis olabilir. Güçlü aday; birleştirme yok. |
| Yasin Pansiyon | osm:node:14226008437, osm:way:1568735978 | 1,1 m | Aynı adres, tür ve neredeyse aynı konum. Güçlü aday; kaynak kimliği ve favori geçişi belirlenmeden birleştirme yok. |
| Kocaali Karavan Parkı | osm:node:14230295973, osm:way:1565405693 | 25,9 m | Aynı adres ve isim, nokta/alan. Güçlü aday; birleştirme yok. |

Bu 5 çift için otomatik raporda inceleme bayrağı kalır. İleride kesin eşleşme kanıtı ve alias/favori geçişi ile kontrollü birleştirme yapılabilir. Aynı isim ancak farklı ilçe veya aynı isim/250 m ölçümü tek başına kesin kanıt sayılmaz.

## Kocaeli Polis Evi — resmî kaynak çelişkisi

OSM `osm:node:7793720936` (İzmit/Karabaş) konaklama aday türüyle geliyor. [Kocaeli İl Emniyetinin resmî açıklaması](https://kocaeli.pol.tr/kocaeli-polisevi) 23.12.2026 incelemesinde Kocaeli'de polisevi konaklaması olmadığını bildiriyor. Bu kaynakla çelişen kayıt konaklama listesinden ve harita işaretçilerinden ayrıldı. OSM ham kaydı silinmedi, lisanslı veri katmanına resmî site verisi kopyalanmadı: yalnız ayrı editoryal karar dosyası `data/reviews/41.json` içinde kısa olgusal açıklama, tarih, kaynak URL'si ve OSM kimliği. Favoride önceden saklayan kullanıcı uyarılı kartı görür; normal konaklama yönlendirmeleri verilmez. Yeni bir kaynakla durum değişirse karar tekrar incelenir. Pilot ham kayıt 170; normal listede 169 aday (Kocaeli 99, Sakarya 70).
