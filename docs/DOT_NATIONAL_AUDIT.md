# Konaklama Atlası — 81 il bağımsız genel denetim raporu

**Tarih:** 23 Aralık 2026 • **İncelenen dal:** `pilot-kocaeli-sakarya` • **Sabit commit:** [156991b9b65dd6a7bf81bc38990000ce216f8d11](https://github.com/cisey/konaklama/tree/156991b9b65dd6a7bf81bc38990000ce216f8d11) (uzak dalın ucu da aynı). [Canlı site](https://cisey.github.io/konaklama/index.html). Türkiye Atlası karşılaştırması yalnız okunur, main [c50fef78](https://github.com/cisey/turkiye-atlasi/tree/c50fef78bf6626054642bc22dfde95ab37b5b144).

## Yönetici özeti ve karar

**Bağımsız OSM aday rehberi olarak koşullu kabul; Türkiye Atlası'na henüz entegrasyon onayı verilmemeli.** 81 il ve temel veri sayıları doğru. Yayın açılıyor, filtreler ve harita çalışıyor; veri katmanının aday/teyitsiz niteliği korunmuş. Buna karşılık yanlış yurt sınıflandırmaları, kapalı/tesis dışı şüpheli adaylar, mükerrer raporunun UI ile kapsam farkı ve yenileme zincirinde önceki veriyle karşılaştırmanın zorunlu olmaması gözden kaçmış. Köprünün sıfır rota hedefi üretmesi doğru; bunu "entegrasyona hazır" diye yorumlamak yanlış olur.

| İddia | Bağımsız sonuç |
|---|---|
| 81 il, 7 bölge | Doğru; 81 ayrı veri dosyası, 81 ayrı il kodu, 7 ayrık kaynak grubu |
| 10.274 ham / 10.273 görünür | Doğru; 10.274 benzersiz ham ID, 1 editoryal hariç tutma |
| 657 olası mükerrer çift | Rapor 657 **inceleme girdisi** üretiyor; bazı girdiler ikiden çok kimlikli. Gerçek tekrar sayısı değil. |
| 196 ilçe uyarısı | Doğru: 177 sınır incelemesi + 19 OSM ilçe etiketi çatışması |
| 46 Python testi | **46/46 başarılı**, sabit commit'te bağımsız tek yerel test koşusu, 58,0 saniye |
| Saha doğrulaması | Yok. 10.273 görünür adayda işletmenin açık olduğu, belge, sivil kabul ve giriş noktası teyit edilmemiş. |
| Türkiye Atlası | Entegrasyon yapılmamış; köprü provasında 10.273 aday, **0 rota uygun**. |

**Metot:** Salt okunur sabit checkout. Tüm JSON'ları ve kaynak/ID alanlarını ayrı sayaçla okudum; bir kez tüm üretim geometri/şema QA + hash bağlı köprü, 46 Python testi (tek koşu). QA: geometri 7,901 sn, toplam 11,781 sn (bulut ortamı, PBF çekimi değil). Hash bağlı köprüde dosyalar Git commit ile eşleşti. Kaynak PBF'leri yeniden indirmedim; saha, gerçek iPhone/Android ve tüm uzak tesislerin durumunu doğrulamadım. GitHub Actions API'de [ulusal staging](https://github.com/cisey/konaklama/actions/runs/51429935271) 5d3f724 olayı 6/6 iş başarılı; [pilot QA](https://github.com/cisey/konaklama/actions/runs/51430524990) ve [Pages](https://github.com/cisey/konaklama/actions/runs/51430522710) 4cdd68f başarılı; [sabit commit QA](https://github.com/cisey/konaklama/actions/runs/51430970552) ve [sabit commit Pages](https://github.com/cisey/konaklama/actions/runs/51430968685) da başarılı. Canlı beş temel dosyanın SHA-256'sı eşleşti, canlı bulut Chrome masaüstünde Antalya/İstanbul işlev denemesi yapıldı. Fiziksel mobil cihaz ve uzun ağ performansı ayrı tutuldu. **Kod, commit, push, merge, deploy veya ücretli işlem yok.**

**Kritiklik tanımı:** Kritik = veri bütünlüğü koruması veya entegrasyon güvenliği için zorunlu kapı; mevcut canlıda gerçekleşmiş veri kaybı anlamına gelmez. Önemli = somut doğruluk/işlev kusuru veya bakım gereksinimi. Ertelenebilir = ölçüme bağlı iyileştirme. Dosya/satırlar yukarıdaki sabit commit'e aittir (Atlas atıflarında Atlas commit'i).

## 1. Veri kalitesi (156991b bağımsız sayımı)

**Doğrulama:** JSON dosyaları doğrudan okunarak ayrı sayaçla 81 il/config eşitliği, 10.274 ham ve 10.274 benzersiz OSM ID, 10.273 görünür aday doğrulandı. Görünür sayı, 41 ilinde resmî `not_lodging` kaydı olan bir kimliğin çıkarılmasıdır; favori ve ham kimlik korunur. Yerel depodaki 81 sınır dosyası kullanılarak `audit.load_documents` ile şema/konum doğrulaması ağsız tekrar edildi; `audit_documents` 657 mükerrer aday girdisi, 196 ilçe uyarısı ve 0 sert engel verdi (geçmiş baz ile karşılaştırma yapılmadığı için 0 alan değişimi/silme bir yenileme garantisi değildir).

- 10.274/10.274 sonlu, kaba Türkiye sınırı içinde ve `DistrictIndex.match` ile kaydedilen ilçe sonucu tutarlı; fiziksel giriş noktası teyidi yok. Görünür adaylarda 7.164 node, 3.043 way, 66 relation; way/relation PBF'de tamamlanmış bbox merkezi, tesis girişi değildir. Koordinat min–max 36.0078961–42.0463271 enlem, 25.6768821–44.5747967 boylam. 177 sınır incelemesi (ilçe null), 19 OSM beyan çatışması (ilçe mevcut) = 196; çakışma yok. `scripts/validate.py:39–85`, `scripts/boundaries.py:74–96`.
- 6.960 otel, 848 pansiyon, 685 kamp, 607 apart, 239 hostel, 200 butik, 165 öğretmenevi, 146 motel, 129 misafirhane, 76 yurt, 74 karavan, 65 dağ evi, 64 bungalov, 9 sosyal tesis, 5 tatil köyü, 1 polisevi (görünür).
- 64 il OSM iletişim snapshot 23.12 03:02:50Z, 17 il 21.12 02:51:21Z.

| Alan | Dolu | Eksik / bilinmiyor |
|---|---:|---:|
| Adres | 3.346 | 6.927 (%67,43) |
| Telefon | 2.343 | 7.930 (%77,19) |
| Web | 2.042 | 8.231 (%80,12) |
| Yıldız (tüm kayıtlar) | 745 | 9.528 (%92,75) |
| Yıldız (uygun dört otel türü) | 745 | 7.027 (%90,41) |
| İlçe | 10.096 | 177 (%1,72) |
| İnternet etiketi | 1.750 (1.727 olumlu, 23 hayır) | 8.523 |
| Tekerlekli sandalye | 445 (265 evet, 77 sınırlı, 103 hayır) | 9.828 |
| Kahvaltı | 3 evet | 10.270 |
| Belge, saha teyidi, sivil kabul, features (parking/accessibility/family) | 0 | 10.273 |

OSM hizmet alanı ile `features.accessibility` farklı; ikincisi hep null iken OSM wheelchair etiketi 445 kayıt. Bilinmeyen, bulunmadığı anlamına gelmez. Saha doğrulanmış hiçbir kayıt yok. Kapsam düşük görünen iller: Siirt 1, Kilis 2, Bayburt 3, Iğdır/Muş 4, Bingöl/Kırıkkale 5, Gümüşhane/Çankırı 7, Elazığ 8, Kırşehir 9, Ardahan 10. En yoğun Antalya 2.304, İstanbul 2.108, Muğla 1.132, İzmir 438. KTB yetkili tesis sayısı ile ortak kapsamda bağımsız payda doğrulanmadı; düşük ham sayı kesin eksiklik oranı değildir. 8 ilde hiç öğretmenevi OSM adayı yok; iki pilot ilde birer aday. Resmî liste ile olası eksikler, izinli veri olmadan otomatik tesis eklenmemeli.

### KV-01 — Önemli — Yurt sınıflandırması B-08 tam kapanmamış
`scripts/adapters/osm.py:16–20,36` yalnız belirli tourism türleri + öğrenci yurdu/kyk regex'ini kullanır. `scripts/validate.py:63–65` aynı sınıflandırıcıya dayalı, dolayısıyla hata testten geçebilir. 76 yurt doğru görünür kategoriye ayrılmış (OSM ham tourism: 37 hostel, 26 guest_house, 12 hotel, 1 apartment), fakat 14 görünür adayın adında öğrenci/yurt/talebe/dormitory işareti varken `type != yurt`. Somut örnekler:
- `data/osm/59.json:2865` Mustafa & Ümmühan Kayrak Öğrenci Yurdu motel (ham motel regex'in izinli türlerine dahil değil).
- `data/osm/43.json:75` Şahmaran Özel Erkek Öğrenci Apartman Yurdu hostel (arada 'apartman' var); `data/osm/66.json:202` Yozgat Selimiye Talebe Yurdu hostel; `data/osm/70.json:159` Hamidiye kız yurdu hostel; `data/osm/59.json:3643` Çorlu Meslek Yüksekokulu Yurdu hostel.
- `data/osm/74.json:129` Ağdacı Kız Yurdu Güvenlik Girişi hostel; işlevi konaklama da olmayabilir.
**Risk:** turist/öğrenci olmayan kişiye hostel, hatta rota hedefi sanılması. **Çözüm:** isim/etiket adaylarını elle teyit edip ayrı editoryal sınıf/inceleme statüsü ver; sınıflandırıcıya tutarlı açık 'talebe/kız/erkek/öğrenci ... yurdu' ve motel kapsamı, giriş vb. ayrı aday inceleme kuralı ekle. Ham ID/sınıf kanıtı saklansın; fiziksel işletme durumu doğrulanmadan varsayım yok. Küçük regresyon testi yeterli.

### KV-02 — Önemli — Kapalı / tesis olmayan OSM adayları görünür
`scripts/discover_pbf.py:53–59` tourism + ad + askerî/polis kapsam filtresine bakar; açık/kapalı, yaşam döngüsü, erişim veya alt POI olarak kullanılma kanıtını tutmaz. `app.js:35,40,45,48` sadece editoryal not_lodging girdisini normal listeden çıkarır. Görünür ad örnekleri: `data/osm/77.json:1229` Eski Kaplıca Oteli (Yıkıldı); `data/osm/48.json:33409` Özlen pansiyon&camping closed ve :34670 Sesil hotel abandoned; `data/osm/07.json:16207` Ada beach otopark (karavan), `data/osm/20.json:4174` Manzara restaurant (otel), `data/osm/48.json:12204` Parking Ayaz (otel), `data/osm/50.json:16450` Kapadokya Hill Hotel & Spa - Private Parking Lot (otel), `data/osm/67.json:530` Public Parking Filyos (kamp).
**Risk:** yanlış konaklama seçimi. Bu adların gerçek işletme durumunun saha teyidi değildir; güçlü inceleme işaretleridir, otomatik kapatma/silme nedeni değil. **Çözüm:** mevcut `data/reviews/41.json` editoryal kanıt modelini kapalı/konaklama dışı/inceleme gerektiren kayıt statülerine genişlet; özellikle açık-olmama ve giriş/otopark gibi adları küçük teyit listesine al, kaynağı ayrı tut. `app.js:45` bütün kayıtların açık ve kabul durumunun doğrulanmadığını zaten belirtiyor, bu olumlu. Askerî hariç tutma `adapters/osm.py:9–14,83` ve `validate.py:59`; isim kuralından geçen bir kayıt bulunmadı fakat ham PBF etiketleri/saha bağımsız teyitsiz. `54.json:1427` bir eski pilot polis evi görünür; yeni polisevi kapsamı kapalı (`discover_pbf.py:55`), eski kimlik korunması farklı konudur; polisevi askıda açıklamasını netleştir, yeni veri çekme. 

### KV-03 — Önemli — '657 mükerrer çift' raporu ve UI bayrakları aynı kapsam değil (B-05)
`scripts/audit.py:42–60,109–131`: 657 öğe = 382 aynı ad/ilçe, 129 yakın node-way, 78 ortak telefon, 59 ortak web, 9 yakın aynı ad. 14 iletişim grubunda 2'den fazla ID (maks 8), ikili kombinasyonlar açılıp eşit ikililer birleştirildiğinde 658 benzersiz olası ikili; **gerçek kopya sayısı değil**. 924 benzersiz kimlik aday incelemesinde, 596 tanesi `duplicate_review`, 328 uyarısız. `scripts/adapters/osm.py:110–121` yalnız aynı ad ve ilçe / 250m ad eşitliği, `app.js:45,48` 'olası tekrarlar işaretlidir' metni ve dar bayrak; geniş rapor adayı UI'da yok. Örneğin Ankara Mega Hotel Residence/Mona Hotel farklı ID ve ad 20,8m; ikisi de uyarısız ancak yakın node-way incelemesinde. Ortak telefon/site aynı zincire de ait olabilir, otomatik silme doğru değil. **Çözüm:** sayaç metni '657 inceleme grubu/aday girdisi' şeklinde doğruluğa kavuştur; UI'da dar uyarının kapsamını açıkla veya editoryal inceleme durumunu ayrı sebep etiketiyle aktar. 657 grup toplu elle silme değil, risk sırasıyla gerçek tekrar teyidi; doğrulanmış ID alias'ı favorilerin korunmasına yardımcı olur.

### KV-04 — Önemli — Kamp noktası ile işletme ayrımı eksik
`scripts/discover_pbf.py:53–59` ad+tourism etiketiyle kabul ediyor; `scripts/adapters/osm.py:5,16–36,40–43` her camp_site'i kamp olarak alır. Canlı Antalya listesinde en başta "1", "1 tent", "1 tent place", "1 tent, not very good", "2 tents" kayıtları çıktı (ör. `data/osm/07.json:59138,9995,15648,9127`). **Kanıt:** bunlar OSM aday adları, işletme adı oldukları doğrulanmadı. **Risk:** kullanıcı resmi/ücretli kamp tesisi veya konaklama hizmeti bekleyebilir; başka gerçek kamp alanları da bu şekilde adlandırılmış olabilir. **Çözüm:** belirsiz serbest kamp/nokta adaylarını işletme/tesislerden ayıran inceleme statüsü; bütün kamp kayıtlarını silme veya tahmini ticari tesis adı üretme. Bu, KV-02 ile birlikte tek istisna inceleme işi olmalı.


## 2. Kaynaklar ve lisanslar

**Kapsam:** `156991b9b65dd6a7bf81bc38990000ce216f8d11`, salt okunur. Aşağıdaki kanıtlar kaynak koda, tüm yayımlı il JSON'larının yerel okumalarına, upstream Git ağacının küçük metadata yanıtına, bir geçici dosyada tek mutasyona ve resmî kaynak sayfalarına dayanır. PBF/Overpass veya resmî tesis listesi toplu aktarımı yapılmadı; depo değişmedi.

### Doğrulananlar

- **Topografya, 81/81:** [sabit upstream Git ağacı](https://api.github.com/repos/topografya/veri/git/trees/51ae45cfd56a685cfb9661353b0e04e9e56bd5e3?recursive=1) (89 nesne, `truncated=false`) ile `data/boundaries/upstream-manifest.json` ve mevcut 81 .topo.json dosyasının Git blob SHA-1 değerleri **ve byte boyutlarını** üçlü karşılaştırdım; tamamı eşleşti. [Upstream README](https://github.com/topografya/veri/blob/51ae45cfd56a685cfb9661353b0e04e9e56bd5e3/README.md) kaynağın 20 Ekim 2026 OSM verisi olduğunu, ODbL lisansını ve sınırların resmî olmadığını doğruluyor. `scripts/boundaries.py:4–20,74–79` manifest tam kapsamı ve gerçek blob/boyutu; `scripts/manage_provinces.py:27–64,66–88` indirilen/cache'lenmiş ve prepare aşamasındaki geometri hash'lerini denetliyor. Bu, sınırların sahadaki doğruluğunu veya 30 m yakınındaki ilçelerin kesin olduğunu göstermez.
- **ODbL:** 10.274/10.274 kayıtta `source.provider=osm` ve `source.license=ODbL-1.0`, tamamında nesne bağlantısı vardır. `data/osm/LICENSE.txt:1–3`, `data/boundaries/LICENSE.txt:1–6` veri lisansı ve tam ODbL bağlantısını içerir. `index.html:7,9` harita yanında ve footer'da atıf, `app.js:53` normal Leaflet attribution; OSM tile ön indirme kodu yok. [OSMF atıf rehberi](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines) ve [tile politikası](https://operations.osmfoundation.org/policies/tiles/) ile yöntem temelde uyumlu. GitHub Pages yayınında tarayıcı HTTP Referer/cache davranışı ve her ekran boyutunda atıf görünürlüğü bu bölümde bağımsız dinamik olarak doğrulanmadı. Harita servisi ücretsiz ama kapasitesi sınırlı ve kullanılabilirlik garantisi yoktur.
- **Resmî / izin belirsiz kaynak:** `data/official-links.json:1–68` sekiz adet HTTPS link-only referans (ulusal 2, il 4, öğretmenevi bağımsız referansı 2); `scripts/adapters/official.py:1–6` HTTP çekmeyen link adaptörü; `official.js:8–9` bağlantıları gösterir; `scripts/validate.py:113–127` resmî kaynak girişlerinde kesin anahtar seti, HTTPS, kullanıcı/parola olmaması ve izinli tür kontrolü. `data/reviews/41.json:4–9` bir kaynak URL'sine bağlı kısa editoryal olgu özeti (tesis veri listesi kopyası değil). `scripts/validate.py:58–85` resmi doğrulama iddiasını engeller. Tüm il kayıtlarında gözlemlenen alan adları OSM veri sözleşmesine ait; KTB/MEB'den veya Google'dan aktarılmış toplu tesis tablosu bulunmadı. Alanların etiket kaynakları kesin olarak ham veriden yeniden kontrol edilmedi; aşağıdaki yayın kapısı açığı nedeniyle gelecekteki içe aktarımlar için mutlak garanti verilemez.
- **Google Maps:** `app.js:31,48` OSM adı/adres/yer adından URL-encoded arama bağlantısı oluşturuyor; `index.html:9` eşleşme garantisi olmadığını açıklıyor; `scripts/validate.py:85` belirtilen rating/review_count/google_rating/google_reviews/place_id alanlarını engelliyor. [Google Maps URLs resmî belgesi](https://developers.google.com/maps/documentation/urls/get-started) URL ile arama yapmak için API anahtarına gerek olmadığını doğruluyor. OSM website alanında Google markalı üç URL gözlendi; üçüncü taraf linkidir, Google veri alımı veya doğrulanmış Google Place ID kanıtı değildir. Arama linki tıklanınca dış servise geçilir; doğru tesis garantisi yok.
- [KTB resmî kullanım koşulları, A.1](https://www.ktb.gov.tr/TR-96808/site-kullanim-kosullari-yasal-uyari.html) izinsiz çoğaltma/yayıma sınırlama getiriyor; tesis düzeyinde açık yeniden dağıtım lisansı bulunmuş değil. [MEB E-Destek](https://dhgm.meb.gov.tr/edestek/ogretmenevi/ogretmenevi_liste.aspx) il/ilçe/kurum/telefon dizinini yayımlıyor; sıranın son numarası 522, bu 522 açık veya turist kabul eden konaklama tesisi demek değil ve yeniden yayım izni doğrulanmadı. [Öğretmenevine.com kullanım şartları](https://ogretmenevine.com/kullanim-sartlari) izinsiz toplu otomatik erişim ve yeniden yayımı kısıtlıyor. Mevcut bağlantı yaklaşımı doğru. `docs/SOURCES.md:5–17,43–47` lisans kararları ve açık izin eksikliğini saklıyor.

### Bulgular

**LIS-01 — Önemli | OSM yayımlama şemasında izinli alanlar kapısı tam kapalı değil.**  
Dosya: `scripts/validate.py:40,47–48,60–61,68,75–85`; `scripts/adapters/osm.py:81–95`.  
Kanıt: üretici yalnız seçili alanları üretiyor; ancak kayıt kontrolü `required <= r.keys()` şeklinde, kaynak ve üst belge nesnesi de kesin anahtar setiyle doğrulanmıyor. Salt-okunur incelemede 41 ilinin geçici bir kopyasına tamamen sentetik `third_party_payload`, `source.third_party_provenance` ve belge düzeyi `additional_provider_data` ekledim. Gerçek `validate(...,'osm','41',set())` bu dosyayı 98 kayıt olarak başarılı kabul etti. Repo değiştirilmedi. Mevcut 10.274 kayıt içinde yabancı alan görülmedi; bu geleceğe dönük somut kalite kapısı kusurudur.  
Risk: izinsiz yeniden yayım verisi, kişisel veri veya yanlış kaynak metadata'sı fark edilmeden JSON ile birlikte yayımlanabilir; beş yasak Google alanı tüm olası alanları kapsamaz. Kaynak etiketlerinin varlığı değerin gerçekten o kaynaktan geldiğini tek başına kanıtlamaz.  
Çözüm: il belgesi, kayıt, source, district_assignment ve ilgili metadata nesnelerinde gerekli+izinli opsiyonel anahtarları kesin tanımla; bilinmeyen alanı reddet. Haricî izinli tesis verisi ayrı şema/katman/izin belgesiyle gelmeli. Tek hedefli sentetik ek alan testi yeterli. Mevcut veriyi yeniden çekmeye gerek yok.

**LIS-02 — Ertelenebilir | Harita kapalıyken veri atfı daha açık gösterilebilir.**  
Dosya: `index.html:7–9`, `app.js:44,48,53`.  
Kanıt: harita açıkken açık OpenStreetMap ve ODbL atfı var, footer'da `OSM / ODbL` kısaltması linkli; kartlarda OSM nesnesi bağlantısı var. OSMF rehberi “OpenStreetMap” adıyla açık, anlaşılır, üretime yakın atıf öneriyor.  
Risk: mobil kullanıcı harita açmadan uzun liste gezerken OSM kısaltmasının tam karşılığını ve lisansı kolayca anlayamayabilir. Bunun kesin lisans ihlali olduğunu ileri sürmüyorum.  
Çözüm: footer kısaltmasını açık “Veri: © OpenStreetMap katkıcıları (ODbL 1.0)” olarak yaz; tercihen sonuç sayısı yakınında tek küçük bağlantı. Her kartta tekrar etme. Türkiye Atlası'nda da ayrı veri atfı ve ODbL linki korunmalı.

**LIS-03 — Önemli (yeni kaynak çalışması bakımından) | İletişim sahipliği teyit edilmemiş.**  
Dosya: `scripts/adapters/osm.py:44–62,91–95`; `app.js:45,48`; `docs/SOURCES.md:34`.  
Kanıt: biçim filtresi mevcut; 2.343 OSM telefonunun 668'i +905 ile başlayan mobil numaralar. Bunların özel kişi numarası olduğuna ilişkin kanıt yok; ticari tesislerde cep telefonu da işletme hattı olabilir. Kod `contact:phone/phone` etiketlerini kullanıyor, `contact:mobile` toplamıyor. Kaynak sahipliğini doğrulamıyor.  
Risk: kapanmış, yanlış veya el değiştirmiş numara ya da web bağlantısı kullanıcıyı yanlış kuruma yönlendirebilir.  
Çözüm: kaynak/teyitsizlik açıklamasını koru; iletişim düzeltme/bildirim yolu ve izinli resmî veri varsa ayrı karşılaştırma. Tüm telefonları topluca arama, kişisel numaraları araştırma veya sırf cep telefonu diye silme gereksiz.


## 3. Otomasyon ve veri güncelleme

**Revizyon:** 156991b9b65dd6a7bf81bc38990000ce216f8d11, yalnızca `pilot-kocaeli-sakarya`. Yerel kopya, Git refs ve GitHub Actions REST kayıtları okundu. Repo değiştirilmedi, PBF indirilmedi, CI tetiklenmedi; sadece iki kontrollü bellek içi örnek.

## Doğrulanan mevcut yayın ve olumlu kontroller

- Git uzak ref: pilot = 156991b; main = cff5318999289c162336f5f14a6dfc7f10b10d65; staging = 4cdd68f8a4d2e9232f184f58cb5e4b3d27e90b2a.
- [51429935271](https://github.com/cisey/konaklama/actions/runs/51429935271) head 5d3f7247ca835b9c43eeba4ebb61760d009e30d4: beş discover + stage, 6/6 success; 20:23:27–20:25:51 UTC; job süreleri toplam ~317 sn. Bu kayıt 156991b'nin doğrudan CI'si değil.
- [51430524990](https://github.com/cisey/konaklama/actions/runs/51430524990) Pilot QA success, QA 97 sn; discovery/overpass skipped; [51430522710](https://github.com/cisey/konaklama/actions/runs/51430522710) Pages build/deploy/report success. İkisinin head'i 4cdd68f8.
- Exact 156991b için [51430970552](https://github.com/cisey/konaklama/actions/runs/51430970552) Pilot QA ve [51430968685](https://github.com/cisey/konaklama/actions/runs/51430968685) Pages success. Eski tek-seferli dört workflow skipped (beklenen).
- 46 test metodu mevcut; ana denetimde tam suite bir kez çalıştırıldı (46/46). Gerçek cihaz/ağ performansı bu CI kayıtlarıyla kanıtlanamaz.
- `national-rollout.yml:35–45`: kaynak MD5 ve indirme öncesi/sonrası state eşitliği. `national_rollout.py:42,49–62,71–87`: aday SHA-256, eski baz hash, birleşik audit/global kimlik, sınır manifest ve blob kontrolü, tam üretim audit. Workflow :119–125 eski 11 il/review/demo byte diff sıfır ve QA; :152–155 yalnız staging ref push. Doğrudan prod otomatik yayını yok.
- `manage_provinces.py:91–112` insan onaylı rapor SHA, aday/baz SHA, bölge kapsamı, yeniden taze audit. `write_plan:13–25` olağan yazım hatalarında rollback. `validate.py:32–37,49–74` beklenmedik dosya, duplicate ID, geçersiz koordinat ve il poligonu kontrolü. `boundaries.py:9–17,74–82` sabit Topografya Git blob/byte boyutunun her doğrulamada kontrolü. `atlas_bridge.py:18–40` gerçek mevcut commit ve Git byte eşitliği, review bağı; :51 rota uygunluğu false.
- 7 bölgenin konfigürasyonunda 81 kodun her biri tam bir kez. 7 bölgede mevcut extraction metadata taşıyan dosyaların kendi kaynak URL/tarih/MD5 çiftleri tutarlı.
- Kota yönünden mevcut bir bölge kaynağı tek çekiliyor, Ege eski doğrulanmış artifact yeniden kullanıldı; aynı pilot PR/push QA tekrarı atlanır; Chromium cache ve docs/veri-only skip var. Toplam runner süresi aktarıldı ama hesap bazlı ücretsiz kota veya faturalama durumu doğrulanmadı. Tek seferli workflow'ların push'ta skipped olması kaynak indirme değildir.

### Bulgular

### KA-OT-01 — Önemli: ulusal genişleme bir yenileme iş akışı değildir
- Dosya: `scripts/national_rollout.py:9–40`, `.github/workflows/national-rollout.yml:9–16,101–106`, `scripts/manage_provinces.py:95–103`, `scripts/national_report.py:6–9`.
- Kanıt: BASE yalnız 11, mevcut P 81; prepare-region ve stage her ikisinde set(P)==BASE şartı artık yanlış. Beş bölge job, Ege 14 gün artifact sabit run 51427422819, Marmara yenilemesi yok. Onay SHA doğru olsa bile review_required olan promosyon revize edilmeden kabul edilmez. national_report n−1 ve tam bir review sabitinden görünür toplam alır.
- Risk: gelecekte tekrar çalıştırılan ulusal job başarısız olur. Gerçek kapanış/ID değişimi, taşınma, alan kaybı insan onayından sonra da kontrollü kabul edilemiyor; manuel geçiş teşvik edilir. Bugün yayımlanan verinin bozukluğu değildir.
- Çözüm: ilk rollout'u arşivleyip bölge bazlı reusable aday yenileme; mevcut 81 il baseline; tam bölge aynı snapshot; onaylı ID düzeyinde istisna/alias/tombstone; bütünleşik QA; ayrı yayın onayı. Yeni veri çekimine gerek olmadan mevcut adaylarla sözleşmeyi sınamak.

### KA-OT-02 — Önemli: tek il promosyonu birleşik bölge snapshot'ı bozar
- Dosya: `scripts/audit.py:124–130`, `scripts/manage_provinces.py:98–111`, `.github/workflows/pilot.yml:103–133`.
- Kanıt: gerçek 10 ve 11 JSON dosyaları belleğe alındı; 10'un snapshot ve MD5'i sentetik ileri alındı, kayıt içeriği aynı. Yalnız 10 adayının bazlı audit'i review_required=[]; 10+11 birlikte audit'inde inconsistent_regional_snapshot (Marmara) engeli. Hiçbir veri dosyası yazılmadı. Normal kullanım bir veya çok il seçmesine izin verir.
- Risk: tek il yenilemesi promotion kapısından geçip nihai production QA'yı kırabilir. Üretim dalı henüz yeni veriyle güncellenmiş olabilir. Birleşik son görünüm önceden doğrulanmıyor. 
- Çözüm: üretilmiş tüm bölge parçalarını aynı kaynak snapshot ile bir arada promosyon; merged candidate+baseline production QA ve hash manifestini write öncesinde doğrula. Kısmi aday yalnız inceleme amaçlı.

### KA-OT-03 — Kritik (yayın denetimi boşluğu, mevcut veri kaybı kanıtı değil): genel pilot QA tarihsel kayıp farkını denetlemiyor
- Dosya: `scripts/qa_data.py:12–19`, `.github/workflows/pilot.yml:51–53`; audit baz farkı `scripts/audit.py:61–108`.
- Kanıt: gerçek 10.json bellekte kopyalandı, bir ID çıkarıldı, duplicate flags yeniden hesaplandı. Aday + önceki baz audit sonucu removed_ids=1; bazsız üretim audit'i 10 ve 11'de review_required=[]. Hash ve şema değişmiş olan yeni commit'e bağlı kalabilir, önceki verinin kaybolmasını göstermez. Bu deney yalnız audit fonksiyonunun gözlenen davranışı; CI veya deploy tetiklenmedi.
- Risk: kontrollü `promote` dışında doğrudan veya hatalı sonraki pilot push, şemasal olarak geçerli fakat satır kayıplı JSON ile yeşil QA alabilir ve Pages'e gidebilir. Mevcut veri bozulmuş anlamına gelmez.
- Çözüm: veri değişiminde git'teki onaylı baz revizyonuyla zorunlu `audit` karşılaştırması ve imzalanan/bağlanan istisna manifesti; pilot/Pages deploy veri-approval kontrolüne bağlanmalı, doğrudan korumasız push engellenmeli. Tekrar 81 il indirme değil, Git'teki mevcut verinin karşılaştırılması.

### KA-OT-04 — Önemli: polisevi askı kuralı manuel yenilemede taşınmıyor
- Dosya: `.github/workflows/pilot.yml:131`, `.github/workflows/national-rollout.yml:56`, `scripts/discover_pbf.py:39,54–57,95,134,142`.
- Kanıt: national rollout --exclude-police kullanır; manuel discovery kullanmaz; flag varsayılan false. Yeni adaylar için scope kararını ihlal ederek polisevi üretebilir. Bu aday üretimidir, yeni polisevi yayımlandığına dair kanıt değil.
- Risk: askı kararı sonraki bakımda yanlışlıkla delinmiş olur; tersine tüm eskileri çıkarmak mevcut ID kaybı yaratır.
- Çözüm: eski polisevi ID'leri değişmeden tutulacak ve yeni polisevi adayları dışlanacak ortak kural; kapsam kullanıcı tekrar onaylayana dek değişmemeli.

### KA-OT-05 — Önemli: köken bilgisinin istisnası ve revizyon belgeleri
- Dosya: `docs/SOURCES.md:53`, `data/osm/41.json`, `data/osm/54.json`, `scripts/validate.py:16–28`, `scripts/audit.py:125–130`.
- Kanıt: 81 dosyada contact_source var; 41 (98) ve 54 (70) eski pilot dosyalarında extraction_source ve PBF MD5 yok. 79 yeni dosyada extraction_source var. Bunlar PBF kaynak ailesiyle zenginleştirilmiş eski pilot katmanı; dokümanın her il MD5 metadata taşıyor iddiası doğru değil. Tarih dağılımı: Akdeniz/Güneydoğu 21.12 02:51:21Z, diğerleri 23.12 03:02:50Z. Audit consistency sadece extraction_source için.
- Risk: eski pilot ile tam PBF discovery aynı provenance gibi sunulabilir; pilot kaynak tarihi değiştirilmeden MD5 iddiası yapılamaz. Date check yalnız zaman dilimi ve bazdan geri kalmama; geleceğe hatalı tarih olasılığı doğrulanmış mevcut hata değil.
- Çözüm: eski kaynak formatını açıkça belgele, ilk onaylı tam Marmara yenilemesinde normalize et; kaynak snapshot doğruluğunu ve bölge sürümünü zorunlu raporla. Var olan dosyaları sadece metadata uydurarak değiştirme.

### KA-OT-06 — Önemli: devir dokümanları (DOC-01 ile aynı iş paketi)
- Dosya: `docs/AUTOMATION.md:8–9,25–29,35–37,51–55,80,84,90`; `docs/ROADMAP.md:73,76,78–79`; `README.md:17,22`.
- Kanıt: PBF hâlâ yalnız 41/54, discovery geliştirilmeli, 81 il ölçümü açık, Ege yayını ve ulusal QA unchecked gibi ifadeler mevcut 81 il yayınıyla çelişkili; son bölümlerde doğru durum var. README eski Overpass import ve bazsız rapor komutunu ilk yöntem olarak gösteriyor. Manuel workflow dispatch varsayılan main dalında yok; eski doküman bunu doğru tarihsel sınırlama olarak kaydetmiş.
- Risk: başka AI eski talimatı izleyerek gereksiz toplu çekim, tekrar test ve hatalı yayın yolu önerebilir.
- Çözüm: tarihli geçmişi koru ancak "Güncel tek giriş noktası"nda mevcut 81 il, yenilemenin henüz reusable olmadığı, 6.2 test CI ve fiziksel kabul farkı, bir onaylı aday→fark→staging prosedürünü göster. Tarihi checkbox'ları açık tarihsel statüyle tamamla.

### Otomasyon kararı
Mevcut 81 il ulusal üretim/staging başarısı doğrulandı; bu tek başına düzenli otomatik bakım garantisi değildir. Statik deneme mevcut gözlenen kalite belirtileriyle çalışabilir. Türkiye Atlası'na bağlamadan önce özellikle gizli veri kaybına karşı bazlı CI ve birleşik bölge yenileme kapıları çözülmeli. Eldeki snapshot'lar tekrar indirilmeden, mevcut veri üzerinde ağsız karşılaştırma yeterlidir. Daha sonra yalnız değişen bölgenin izinli yeni sürümü alınmalı.

## 4. Arayüz, canlı yayın ve performans (bağımsız alt denetim)

**Sınır:** 156991b9b65dd6a7bf81bc38990000ce216f8d11 salt okunur checkout. Canlı siteden yalnız beş dosya indirildi, tekrar OSM/PBF çekilmedi. Yerel Playwright Chromium başlatma denemesinde /usr/bin/chromium sarmalayıcısının gerçek ikilisi bulunamadı (exit 127); yerel bağımsız Chromium emülasyonu yapılamadı; bunun yerine canlı bulut Chrome masaüstü kontrolü yapıldı. Fiziksel telefon/Safari testi doğrulanmadı. Yeni tarayıcı indirilmedi, CI tekrar tetiklenmedi.

### Doğrulananlar

- [Canlı yayın](https://cisey.github.io/konaklama/index.html) ile sabit checkout byte SHA-256: index.html `b2c2fa7d08f9cf87994f5c40c19d675e05d678738744d7dbb8d2b8649e9c931e`; app.js `aa610800d1aa83a76fbf4915134355cf1b5e197c6d2b8efb291b02c46ee5e96d`; style.css `ebec3a2bc8f36c2bd2d1c73467d0505adf1904312dfb88ea04f96e0ec227ef50`; data/provinces.json `f2caee6ca4035df1b8dc09374573005e6b69e17be45532b91e707beb177bdaf5`; data/osm/41.json `881d142f02a155ce26ab0c2a1a94269cd84ded676c5a4e6e65ecf6e82925ec52`. Bu dosyalar eşleşiyor; 81 canlı JSON'un tamamı yeniden indirilmedi.
- GitHub API üzerinden [QA job 158921956370](https://github.com/cisey/konaklama/actions/runs/51430524990/job/158921956370) gerçek `success`, head SHA `4cdd68f8a4d2e9232f184f58cb5e4b3d27e90b2a`; Python, kalite, JS sözdizimi ve HTTP server/UI adımları başarı. .github/workflows/pilot.yml:69–83 UI smoke ve audit-ui çalıştırılıyor. tests/ui.cjs:2 gerçek ilin seçimi, filtre, 20→40, favoriler, hata/reload ve tüm illeri kapsıyor; tests/audit-ui.cjs:19–58,61–95 hizmet kesişimleri, koyu tema, 1280x900 yan harita, 360x800 üst harita ve iki sekmeli favori/bozuk depo korumasını kapsıyor. Bu benim yeniden çalıştırdığım test değil.
- app.js:30,56–57: açılışta il dizini+resmî linkler, ardından seçili il (varsayılan 41) tek JSON ve varsa aynı il editoryal değerlendirmesi. İl değiştirme sırasında generation token eski cevabın görünümü ezmesini engelliyor. app.js:34–40 pozitif OSM olanakları; bilinmeyen/no olumlu sayılmaz, yıldız otel türleriyle sınırlı; ilçe/tür/arama/yıldız/olanak AND. app.js:28,44,48–51,57 ilk 20 kart, sonraki 20'lik artış; filtre değişince limit sıfırlanır; harita sayfalanmış kartları değil bütün seçimi gösterir.
- style.css:2–4,13–14; app.js:25,54,57: açık/koyu tema saklanıyor, geniş masaüstü sağ harita ve iki sütunlu liste, mobilde tek sütun ve üst harita; Atlas nötr renkleri + konaklama amber vurgusu. Harita açık/kapalı tercihi yenilemede korunuyor. index.html:7–9 yaklaşık konum, OSM atfı, Google arama (eşleşme garantisi yok), Atlas linkleri mevcut.
- app.js:7–9,31,48,51 metin DOM textContent kullanımı, HTTP(S) doğrulaması, noopener/noreferrer ve URL kodlama; Google aramasına sadece kullanıcı tıklayınca gidilir. Harita zemini açıkken OpenStreetMap tile isteği var (app.js:53); kapalı ilk görünümde harita servisi çağrısı yok, JS/CSS yerel ve vendor/leaflet/ dosyaları toplam yaklaşık 159 KB. Dışarıya favori veya üyelik gönderimi görünmüyor. Tesis sitesine izin verilen HTTP bağlantıları tıklanırsa şifrelenmemiş harici trafik olabilir; otomatik içerik çalıştırılmaz. Harita zemin istekleri doğal olarak üçüncü tarafa IP/harita alanı bilgisi taşır.
- Antalya sabit JSON gerçek dosya boyutu 2.752.454 B, 2.304 kayıt/koordinat, 1.610 otel; İstanbul 2.593.023 B, 2.108 kayıt/koordinat, 1.732 otel. [İstanbul CI ölçek testi](https://github.com/cisey/konaklama/actions/runs/51416484223) docs/STATUS.md:142 ölçümü 111/152/89 ms; [Antalya CI](https://github.com/cisey/konaklama/actions/runs/51429935271) docs/STATUS.md:194 ölçümü 124/119/77 ms (liste/işaretçi/filtre). tests/scale-ui.cjs:11–35: tile istekleri bilinçli engelli, 360x800 Chromium. Bunlar CI rapor değerleri, bağımsız ölçüm veya eski telefon garantisi değil.

### Bulgular

| Kod | Kritiklik | Dosya/satır | Kanıt / risk / çözüm |
|---|---|---|---|
| KA-UI-01 | Önemli (uyumluluk; bilinen tasarım tercihi, yeni veri kaybı değil) | app.js:13–24; docs/CARBON_REVIEW.md:19 | Web Locks bulunmazsa her favori ekleme/silme throws; kayıtlar korunur ancak eski tarayıcıda favori yazılamaz (HTTPS/uyumlu tarayıcı gerekli). UI kalp düğmesi başlangıçta etkin, uyarı ancak tıklamada. Koruma gevşetilmemeli; düğme önceden işlev uyumsuzluğunu bildirsin, gerçek iOS/Android'de sınansın, gerekiyorsa güvenli uyumluluk stratejisi ayrı karar. |
| KA-UI-02 | Ertelenebilir (ölçek riski, sahada yavaşlık doğrulanmadı) | app.js:40,44–51,57; tests/scale-ui.cjs:11–35 | Her arama input olayında normalize + tüm kayıtları sıralama, 20 kartı yeniden üretme, harita açıksa tüm SVG işaretçilerini silip yeniden oluşturma ve fitBounds. 2.304/2.108 yoğun il işaretçisi. CI başarısı var, ancak düşük donanım, gerçek ağ/harita zemini ve art arda yazma için ölçüm yok. Önce gerçek cihazda tek Antalya+İstanbul kabul testi, sorun varsa debounce, görünüm korunması, marker clustering veya Canvas; şimdi geniş refactor gerekmez. |
| KA-UI-03 | Ertelenebilir (ağ verimliliği) | app.js:30,56 | Generation token eski il cevabını reddeder, ama fetch AbortController yok; art arda il seçilirse eski 2,75 MB indirme bitene kadar sürebilir. Normal kullanım yalnız seçilen il; 81 il önceden indirilmez. Yoğun ilde tekrar seçim / zayıf ağ olursa eski fetch iptali ve koşullu cache. |
| KA-UI-04 | Ertelenebilir (bağlamı koruma) | app.js:54,57 | Yalnız harita/tema/favoriler kalıcı, reload her seferinde varsayılan Kocaeli. İl/filtre arayüzü hata değildir ancak özellikle Antalya/İstanbul verisi incelerken yenileme kullanıcının il seçimini kaybettirir. Kullanıcı isterse il seçimini sakla; şimdilik kapsam genişletme yok. |

### Canlı masaüstü kontrolü (1363×936)

- İlk açılış: Kocaeli 97 görünür kayıt, 20 kart, 81 seçenek. Antalya: 2304 kayıt, 20 kart, 21 ilçe menü seçeneği (tüm ve belirsiz dahil); yıldız ve olanak filtreleri görünür. 20 daha göster sonucu 40/2304. Koyu tema açık, 2304 SVG işaretçi ve 4 yüklenen harita tile gözlendi.
- İstanbul: 2108 kayıt, 20 kart, 2108 işaretçi. Otel filtresi 1732, Hilton araması 37 kayıt/37 işaretçi, 20 kart. Yenilemede koyu tema ve harita açık korunuyor, seçilen il Kocaeli'ye dönüyor. Bu gerçek bulut Chrome davranışıdır; fiziksel telefon veya ölçülmüş düşük donanım performansı değildir.

**Karar:** bağımsız site arayüzünde doğrulanmış kritik kod engeli yok. Gerçek telefon/Safari ve yavaş ağ performansı **doğrulanmadı**. 20 kart ve il bazlı yükleme doğru; yayının bağımsız aday rehber olarak kullanılabilirliği UI açısından koşullu olumlu.

## 5. Türkiye Atlası entegrasyonu — bağımsız inceleme

İncelenen Konaklama commit'i `156991b9b65dd6a7bf81bc38990000ce216f8d11`; Türkiye Atlası `main` ucu salt okunur `git ls-remote` ile `c50fef78bf6626054642bc22dfde95ab37b5b144` olarak doğrulandı. Yalnızca bu sabit sürümün [aktif okuyucusu](https://github.com/cisey/turkiye-atlasi/blob/c50fef78bf6626054642bc22dfde95ab37b5b144/yerel-atlas.html) ve [hedef veri sözleşmesi](https://github.com/cisey/turkiye-atlasi/blob/c50fef78bf6626054642bc22dfde95ab37b5b144/docs/contracts/atlas-data-v1.md) okundu; Atlas veri dosyaları topluca indirilmedi.

**Köprü provası başarıyla yeniden üretildi:** `PYTHONDONTWRITEBYTECODE=1 python scripts/atlas_bridge.py --revision 156991b9b65dd6a7bf81bc38990000ce216f8d11 --output /tmp/konak-atlas-integration/bridge.json` (çıktı depo dışında). 81 il, 10.274 ham, 1 editoryal hariç, 10.273 aday; 10.273 benzersiz kaynak ID, tüm 10.273 adayın lat/lon değerleri boş, erişim noktası yok, route_eligible=false. Köprü üretim onaylı DEĞİL; bu davranış doğru ve güvenli. `scripts/atlas_bridge.py:20–36` gerçek Git commit nesnesini ve il/ham veri/sınır/editoryal dosyasının byte eşitliğini denetliyor; önceki sadece-hex kabulü sorunu geri dönmemiş. Üretilen JSON 11.777.583 bayt, kompakt il parçaları toplamı ~7.36 MB. Gerçek Atlas entegrasyonu test edilmedi; uygulanmış bir adaptör yok.

### KAI-01 — Kritik (entegrasyon engeli): yeni tür ve kaynak sözleşmesi aktif okuyucuda yok

- Kanıt: Konaklama `scripts/atlas_bridge.py:46–60` aday formatı, category=konaklama, type=otel vb. ve kaynak dörtlüsü çıkarıyor. Atlas `yerel-atlas.html:271–283,308–314,490–508` yalnız gezi/lezzet/fuel/charge ve bunların veri şemalarını tanıyor. Yeni bir adı types listesine eklemek yetmez: sources() varsayılan dalı akaryakıt/şarj deposuna gider, adapt() bir JSON nesnesinin records[] alanını okumaz. Harita renkleri 636–637, paylaşım türleri 1107, plan içe alımı 698 ayrıca dört türe bağlı.
- Risk: yanlış kaynak okunması, boş kayıt, kırılan harita/favori/yolculuk veya kaynaktan gelen semantiklerin kaybı.
- Çözüm: ayrı onaylı PR ile açık konaklama kaynağı ve il-kod adaptörü, liste/tür/palet/harita/favori/yolculuk paylaşımı ve eski plan uyumluluğu. Şimdilik bağımsız rehberi kullan.

### KAI-02 — Kritik (yolculuk güvenliği): aday koordinatına rota yetkisi verilmemeli

- Kanıt: köprü `scripts/atlas_bridge.py:49–54` source_point ayrı tutuyor; güncel prova sıfır rota hedefi. Atlas `yerel-atlas.html:397–410` sonlu koordinattan harita hedefi oluşturuyor, 1084 rota yakınlığına dahil ediyor, 1263–1265 sonlu lat/lon ile durak ekleme düğmesini açıyor. Konaklama için route_eligible, gerçek giriş/park, kapalı tesis ve misafir kabulü kontrolü mevcut değil. Adayların 76'sı yurt, biri polisevi; aday sayısı sivil konaklama garantisi değildir.
- Risk: aday bina merkezi, sınır hatası veya izin gerektiren tesis sürücüye kesin rota hedefi olarak gösterilebilir. Bu hata henüz canlıda YOK; aday noktaları doğrudan aktarılırsa oluşacak somut kod yolu.
- Çözüm: Keşfet adayları ile güvenilir fiziksel nokta/erişim noktası ayrımı; `route_eligible` ve erişim rolü (giriş/park) açıkça onaylanmadan rota/durak eklenmesin. Kaynak konumu yalnız yaklaşık inceleme bağlantısı; hizmetin açık olması ve sivil kabul ayrı teyit. Yurt/polisevi uygunluğunu otomatik olumlu varsayma.

### KAI-03 — Önemli (favori taşıma engeli): kalıcı OSM kimliği ile snapshot referansı farklı

- Kanıt: Konaklama `app.js:11–20` `konaklama:favorites` anahtarında en çok 1000 OSM ID, il veya revizyon içermez. Atlas `yerel-atlas.html:280–301` 4 bileşenli [tür, il adı, commit, kaynak ID] dörtlüsü, en çok 500 kayıt; mevcut tür denetimi konaklamayı reddeder. 302 ve 318–334 eski revizyonu pasif gösterir; birebir kesin kaynak eşleşmesi ile taşıma önerir, fakat konaklama nesne şemasını tanımaz. Köprü `atlas_bridge.py:46` revizyonlu tuple önerir. İl veya revizyon değişince tuple değişecektir; veri ID'si korunmuş olsa bile favori otomatik eşleşmez.
- Risk: bağımsız favorilerin taşınmaması, eski revizyondaki seçimlerin görünmemesi veya yanlış adayların birleştirilmesi. 657 olası mükerrer inceleme girdisinin varlığı OSM ID'nin gerçek tesis kimliği olmasını garanti etmez. 
- Çözüm: OSM kaynak ID→istikrarlı gerçek kimlik/alias sicili; kullanıcı onaylı açık aktarım; anlaşılmayan kimlikleri karantinada koru, otomatik yakın-ad birleştirmesi yok. 1000→500 sınırı nedeniyle taşıma kapasitesi veya ayrı katman açıkça belirlenmeli. A→B→geri, silinen/taşınan il, çoklu sekme, filtre ve eski plan kayıtlarının korunması tek regresyon senaryosunda sınanmalı.

### KAI-04 — Kritik (üretim paketi engeli): mevcut hedef sözleşmesi henüz farklı taksonomi ve ölçek için

- Kanıt: Atlas `docs/contracts/atlas-data-v1.md:5,9–21,24,27`: onaylı SHA parçaları, `place:<32hex>` kimlik, yalnız gezi/lezzet/akaryakit/sarj, alan bazlı izin/provenance, doğrulanmış tier, ayrı erişim noktaları, 250 kayıt/parça, en çok 5000 kayıt/324 parça, SHA ve sabit yayın pini. Köprüde 10.273 aday var, `publication_approved=false`; o formatla uyumlu üretim paketi değildir. Alanlarına `duplicate_review`, telefon/site/adres/olanaklar ve saha doğrulama kanıtı taşınmıyor (scripts/atlas_bridge.py:46–56); doğru biçimde tanısal olarak tasarlanmış, komple ürün verisi değil.
- Risk: adayı üretim girdisi sanarak güvenlik ve veri bütünlüğü denetimlerini gevşetmek, ham aday durumunu gizlemek. Tek paket dönüştürülse bile 5000 sınırını aşar.
- Çözüm: ilk aşama küçük ve ayrı, salt-aday/Keşfet uyarlaması. Üretim şemasına geçilecekse gözden geçirilmiş v2/konaklama dalı, alan kanıtı ve doğrulama katmanları, paket/adaptör boyutları, alias ve onay kapısı. Mevcut validator'ı geçsin diye kimlik veya koordinat uydurulmasın.

### KAI-05 — Önemli: veri hacmi ve çok illi istek planı

- Kanıt: kaynak 81 JSON toplamı 12.444.602 bayt (yaklaşık 11,87 MiB; disk blok toplamı ~13 MiB); en büyük Antalya 2.752.454 B/2304 kayıt, İstanbul 2.593.023 B/2108, Muğla 1.344.732 B/1132. Köprü kompakt Antalya parçası dahi 1.640.294 B. Atlas `yerel-atlas.html:383–388,1280–1293`: ulusal diziler oturumda 12M karaktere kadar cache; yalnız lezzet per-city job, diğer türlerde ilk ilin URL'si okunur ve tüm illere uygulanır. Konaklama il bazlı nesnedir.
- Risk: yeni tür aynı job dalına takılırsa çok illi rotada birinci il dışı tesisler sessizce yok sayılabilir. Tüm ülke tek JSON → gereksiz ilk yükleme ve bellek.
- Çözüm: yalnız seçili il/rotanın dokunduğu iller için bağımsız ve iptal edilebilir lazy job; il kodu/şema/revizyon/hash doğrulaması; dokunulmamış diğer il kayıtları yüklenmesin. Atlas'ın mevcut büyük iki kaynak dosyası stratejisini konaklamaya kopyalama. Sadece Antalya+İstanbul, filtre ve iki il örneğiyle gerçek telefonda ölç. Ölçek iyileştirme için önce ham dosyayı kompakt paketle, yeni servis gerekmiyor.

### KAI-06 — Önemli: lisans, yıldız ve veri kaynağı semantiği

- Kanıt: Konaklama `docs/SOURCES.md:5–17,33–47` ODbL ayrı veri katmanı, KTB/MEB link-only, Google yalnız Maps arama URL, yıldız OSM sınıfı ve teyitsiz; `scripts/atlas_bridge.py:52–59` ODbL ve atfı muhafaza ediyor. Atlas `yerel-atlas.html:412–415,461,483–484` kullanıcı değerlendirmesi/yorum alanları ve puan sıralamasına göre işliyor; konaklama yıldızı bu alan değildir.
- Risk: yıldızı Google puanı gibi gösterme veya KTB/MEB/Google bilgilerini izinli OSM türev verisine karıştırma; Atlas genel lisans sayfasında yeni katmanın türetilmiş veritabanı yükümlülüğünün görünmemesi.
- Çözüm: atıf/lisans ve sabit OSM kaynak provenance il katmanında korunmalı; türetilmiş ODbL veritabanını ayrı dağıt ve erişilebilir yap, Atlas birleşik lisans sayfasına ekle. Açık izin olmadan MEB/KTB verisini çoğaltma. Google sayfasına bağlantı yalnız arama; yıldız etiketi ayrı filtre/gösterim, rating/reviews null, puan/yorum filtresini konaklamaya uygulama.

### Sonuç

Bağımsız yayın için aday rehber mimarisi ve köprü denetimi geçiyor; bu sonuca gerçek işletme veya giriş doğruluğu dahil değil. Keşfet'e kontrollü ve küçük salt-aday entegrasyonuna hazırlık altyapısı mevcut; fakat mevcut haliyle Atlas'a eklenemez ve güvenilir Yolculuk entegrasyonu hazır değildir. Önce 01/02/03/04, ardından 05/06 için tek PR planı, gerçek cihazda iki il ve bir rota kontrolü. 81 il ham verilerini tekrar indirmek, şimdiden tüm tesisleri onaylamak veya her olası tekrarı topluca birleştirmek gerekmiyor.

## 6. Proje hafızası, öğretmenevleri ve Carbon yeniden denetimi

**DOC-01 — Önemli | Devir rehberinde eski görevler güncel görev gibi görünüyor.**  
Dosya: `docs/PROJECT_GUIDE.md:29,71–82,94–104,114–143,162`; `docs/ROADMAP.md:18,28,33,59,69,73,76,78–80`; `docs/AUTOMATION.md:51,55,80,84,90,105–126`; `docs/CARBON_REVIEW.md:22–33`.  
Kanıt: son bölümde ulusal yayın ve gerçek cihazın açık olduğu doğru yazıyor; ancak aynı rehberde “son veri yenilemesi” eski PBF #15, “güncel devir” yalnız Marmara 41/54, ilk yeni il onayı ve Ege onayı bekliyor gibi tarihsel metinler kalmış. ROADMAP'ta ulusal staging/QA/Pages 76. satırda açık, 78–79'da yapılmış. `docs/INTEGRATION_AUDIT.md:20–24` 169 aday ve pilot dışı çekim yok bilgisini tarihsel olarak içeriyor. AGENTS.md doğru sınırları verse de karma devir bilgisi modelin çelişkili talimat okumasına neden olabilir.  
Risk: aynı büyük PBF tekrar indirilebilir; çözülmüş işlere yeniden test/inceleme açılır; yanlış kullanıcı onayı istenir.  
Çözüm: PROJECT_GUIDE üstüne tek tarihli **güncel devam noktası** (exact commit, 81 il; açık bulgular, son CI, izin bekleyen iş), ROADMAP'ta kapanmış maddeler, eski güncellemeleri tarihsel arşiv/STATUS altında tut. README/AGENTS bu tek girişe bağlansın. Tarihsel test ve hata dersleri silinmesin. INTEGRATION_AUDIT'ta köprünün 10.273 aday / 0 rota güncel sonucuna referans ekle. Belgeler düzeltildiğinde network veri testlerini yeniden koşturma.

**DOC-02 — Ertelenebilir | Kaynak MD5 ve şema açıklaması ulusal veriyle birebir uyuşmuyor.**  
Dosya: `docs/SOURCES.md:33,51–53`; `docs/DATA.md:3,15–19,28–34`; `scripts/validate.py:13–28`.  
Kanıt: SOURCES.md:53 her ilde MD5 metadata olduğunu söylüyor. Gerçekte 79/81 ilde `extraction_source.pbf_md5` var, 41/54 tarihsel Overpass kayıtlarında yalnız `contact_source` mevcut. Ege'nin onay beklediği satır da artık tarihsel. DATA.md:15 tüm yıldız alanları bilinmiyor diyor (ilk evrenin tarihsel metni; güncel veri değil); :18 yalnız hotel sınıfı derken kod resort'u da kabul ediyor; :28–32 kablolu/karma internet değerleri daha sonra :34'te ekleniyor.  
Risk: devir ajanı geçerli 41/54'ü yanlışlıkla eksik veya bozuk kaynak sanabilir; eski yıldız/olanak kuralları ile UI veya Atlas adaptörü yazabilir.  
Çözüm: tarihsel örnekleri işaretle, güncel şemayı tek tablo halinde tut; yerel JSON üzerinden otomatik metadata özeti ve 2 tarihsel istisna. Eski PBF'yi sırf MD5 eklemek için yeniden indirme.

### Öğretmenevleri için düşük maliyetli, izinli yol

Ulusal OSM dosyalarında **165 öğretmenevi adayı, 73 ilde** bulunuyor. Sekiz ilde aday yok: Burdur, Kayseri, Kütahya, Siirt, Uşak, Kırıkkale, Bartın, Iğdır. MEB'in resmi sayfasında 522'ye kadar sıra numarası var; bunları aynı evren/kapsam saymak veya 165/522 ile kesin kapsama oranı ilan etmek yanlış. Kurum listesi işletme/konaklama/sivil kabul/koordinat kanıtı değildir. `app.js:42` öğretmenevi filtresinde MEB linkini doğru gösteriyor, bağımsız link yalnız Kocaeli/Sakarya (`data/official-links.json:52–67`).

1. Önce yazılı yeniden dağıtım izni, periyodik izinli CSV/JSON ve sabit kurum kodu, kaynak tarihi, izin kapsamı iste. MEB, birinci tercih; KTB için ayrı izin ve belge kapsamı. Yazılı izin gelmezse bağlantı diziniyle kal.
2. İzinli veriyi OSM/ODbL katmandan ayrı tut; yalnız kurum kodu + il/ilçe + ad/telefon gibi alanlarla deterministik eşleşme önerileri üret. OSM ID ve favori kimliğini değiştirme. Eşleşmeyen/çakışan adayları manuel istisna listesine bırak, koordinat üretme.
3. Önce iki pilot ilde kurum–tesis ayrımı, gerçek konaklama ve sivil kabul/konum teyidi; ardından bir defalık ulusal izinli dosyadan tüm illere aynı mekanik adaptör. Sadece değişen satır/istisna raporu; 81 il için AI ile tekrar sorgu yok. Fiyat, oda paketi ve belge gibi alanlar için ayrıca kaynağın kapsamını doğrula. Polisevleri ve askerî konaklama konusunda yeniden araştırma yapma.
4. Bağımsız rehber ancak yazılı izinli bir dosya sağlarsa ikincil; toplu sayfa çekimi yok. Bu incelemede hiçbir kuruma başvuru veya dış iletişim yapılmadı.

### Carbon B-01–B-14: yeniden kontrol matrisi (statik, diğer audit bölümlerinin dinamik kanıtıyla birleştirilmeli)

| Bulgu | Güncel kaynakta bulguya karşı koruma | Karar |
|---|---|---|
| B-01 | validate.py:72–74, audit.py:99–100, boundaries.py:74–79 | Koruma duruyor; saha teyidi ayrı. |
| B-02 | validate.py:31–37,129–140, audit.py:137–149 | Beklenmeyen il JSON ve eksik kapsam kontrolü duruyor. |
| B-03 | validate.py:113–127, official.js:8–9 | Resmî link-only kesin şeması duruyor. OSM belge şeması ayrı LIS-01. |
| B-04 | boundaries.py:58–60,79, adapters/osm.py:88–90 | İlçe/Merkez kanonikleştirme duruyor. |
| B-05 | audit.py:41–60,109–123; adapters/osm.py:110–121 | Ortak iletişim/komşu node-way/yoğun küme raporu duruyor; Ulusal veri ölçeğinde 328 rapor adayı UI uyarısız; KV-03 kısmi kapsam sorunu. |
| B-06 | boundaries.py:62–80, audit.py:109–123, qa_data.py:12–24 | Bbox, yakınlık grid'i, tek geçişli QA duruyor. |
| B-07 | manage_provinces.py:28–89,91–109, boundaries.py:4–17 | Sabit upstream, hash, insan onaylı rapor/baz kapısı duruyor; tüm 81 blob bağımsız eşleşti. |
| B-08 | adapters/osm.py:16–36, validate.py:63–65, audit.py:101–105 | Yurt ve açık tür kanıtı, editoryal kimlik kaybı kontrolü duruyor; Somut yanlış sınıflamalar var; KV-01 nedeniyle kısmen açık. |
| B-09 | atlas_bridge.py:12–40 | Gerçek commit ve il/tesis/sınır/review byte bağlama duruyor. |
| B-10 | pilot.yml:22–27,36–83 | Aynı PR QA tekrarını önleme, docs/data özel Chromium atlama ve cache duruyor. Güncelleme workflow maliyet analizi ayrı. |
| B-11 | adapters/osm.py:37–39,78–80, app.js:34,37–39 | Resort yıldız, kablolu/karma internet, hariç kayıt yıldız/olanak filtresi kontrolü duruyor. |
| B-12 | style.css responsive/grid | Kaynakta duyarlı CSS var; gerçek cihaz testine eşdeğer değil. |
| B-13 | app.js:13–22 | 1000/100000 sınırı, Web Locks ve bozuk veriyi koruma kodu duruyor. |
| B-14 | index.html:2, app.js:44,57, resmi-konaklama.html:2,8 | İlk boyama tema, yeniden deneme ve yeniden deneme duruyor; canlı tarayıcı davranışı UI bölümünde. |

Sonuç: Eski 14 koruma kodu genel olarak yerinde. Ulusal ölçekte B-05 bayrak kapsamı ve B-08 yurt ayrımı kısmen açık (somut KV-03/KV-01); B-07 gelecekteki yenileme ve B-10 yayın zinciri daha geniş ölçekte yeni koşullar gerektiriyor. B-12/B-13 gerçek eski telefon testine bağlı. Dolayısıyla koşulsuz 14/14 kapalı sonucu vermiyorum. Sonuç raporunun diğer bölümlerinde yeni bulunan işleyiş hatalarını ayrı değerlendir.


## Son karar — yapılacakların sırası

1. **Mevcut bağımsız yayın güvenilir mi?** Teknik açıdan gözlenen canlı yayın, kimlikler ve kaynak geometrisi doğru çalışıyor; **deneme/aday rehberi olarak evet, doğrulanmış otel kataloğu olarak hayır.** Bir kullanıcının yanlış yerde konaklama aramaması için açık olmayan/tesis dışı/yurt şüphelerini öncelikle değerlendir. 81 il yeniden çekilmesine gerek yok. Harita konumları resmî veya doğrulanmış giriş değil.
2. **Türkiye Atlası entegrasyonuna hazır mı?** **Hayır.** Köprü yalnız teşhis ve aday formatında, rota uygunluğu 0. Atlas okuyucu ve hedef sözleşmesi farklı. Keşfet ile Yolculuk aynı gün zorunlu olarak açılmamalı.
3. **Entegrasyon öncesi zorunlu düzeltmeler:** KA-OT-03 bazlı sürüm farkı/approval kapısı, KA-OT-01/02 güvenli bölgesel yenileme ve birleştirilmiş final veri kontrolü; KV-01/02/03/04 sınıflandırma/inceleme etiketi; LIS-01 alan izin listesi; KAI-01/02/03/04/05/06 veri sözleşmesi, il bazlı okuyucu, favori ve ODbL, yıldız/puan ayrımı. Rotaya yalnız açıkça doğrulanmış erişim ve gerekli kabul kanıtıyla geç; diğerleri Keşfet adayları.
4. **Gereksiz iş/kota harcamadan uygulama sırası:**
   - **P0:** mevcut snapshot üzerinde tek ağsız düzeltme paketi: önce güvenli CI baz farkı, schema allowlist, hedefli mutasyon regresyonları; sonra isim bazlı yurt/tesis/kapalı/kamp şüphelerinin raporu ve editoryal katman. Toplu silme/birleştirme yok. Mükerrer grup sayısını doğru adlandır.
   - **P0:** ulusal genişleme betiğini bir defalık işlem olarak ayır; onaylı bölge yenileme sözleşmesini yaz, doğru birleşik kalite kapısını mevcut JSON'larla test et. Dokümanları tek güncel devir özetine indir, eski kanıtları arşivle. Yedi PBF'yi şimdi tekrar indirme.
   - **P1:** tek gerçek telefon kabul senaryosu: düşük donanım varsa orada Antalya/İstanbul listesi, açık/koyu, 20→40, filtre, favori, harita açıkken geri/yenileme, ağ hatası; önemli bir gecikme varsa yalnız tespit edilen sorunu optimize et. Eski tarayıcı favori uyumu konusunda güvenli veri korumasını bozma.
   - **P1:** kullanıcı onayından sonra Türkiye Atlası'nda önce küçük, ayrı **Keşfet** aday katmanı (il bazlı). Aynı ID'yi tekrar kullan, lisans/atribüsyon ve filtre semantiğini doğrula. Favori aktarımı ayrı güvenli işlem; rota otomatik ekleme yok. Bu deney tamamlanınca ulusal kapsam ve Yolculuk için ayrı karar.
   - **P2:** Öğretmenevleri için MEB'den açık dosya/lisans iste; mevcut link-only yaklaşım izin gelene kadar korunur. Yalnız düşük kapsama ve yüksek riskli şüphelilere istisna kontrolü, tüm tesisleri AI ile tek tek araştırma yok. Polisevi ve askerî konaklama hakkında yeni çalışma yok.

**Önemli ayrım:** 46/46 test, sıfır "sert engel" ve başarılı Pages, tüm işletmelerin doğru/sivil kullanıma uygun olduğunu kanıtlamaz; CI'nın kapsamı şema, geometri, aday denetimi ve seçili arayüz senaryolarıdır. Tespit edilen yayın kapısı boşluğu gerçekten bugünkü verinin silindiğini göstermiyor. Türkiye Atlası uyumsuzlukları entegrasyon yapılırsa ortaya çıkacak önkoşullardır. Kullanıcının talebi uyarınca bu denetimde hiçbir düzeltme uygulanmadı; main, pilot ve Türkiye Atlası değiştirilmedi.
