# Konaklama Atlası — nihai bağımsız denetim

24 Aralık 2026 • [cisey/konaklama](https://github.com/cisey/konaklama) • pilot-kocaeli-sakarya • [235ac2405d0749f459bdc51e6f92df8b5ae32484](https://github.com/cisey/konaklama/tree/235ac2405d0749f459bdc51e6f92df8b5ae32484). Önceki docs/DOT_NATIONAL_AUDIT.md (156991b) ve sonrasındaki dört commit karşılaştırıldı. Bu rapor düzeltmeler **öncesindeki** durumu belgeler. Denetimde depo/yayın değiştirilmedi, PBF/Overpass veya resmî veri tekrar çekilmedi, polisevi/askerî çalışma yapılmadı. Olumsuz testler geçici kopyalarda yapıldı.

## Üç karar

| Soru | Karar |
|---|---|
| Bağımsız yayın hazır mı? | **Evet, koşullu olarak teyitsiz OSM aday rehberi.** Mevcut veri kaybı yok, canlı yayın çalışıyor. Kalan şüpheli adları ayrı incelemeye almak gerekir. Gerçek tesis/işletme garantisi yok. |
| Gelecekte veri yenilemesi güvenli mi? | **Hayır.** Kritik ardışık onay zinciri açığı giderilmeden yeni kaynak yayını yapılmamalı. |
| Türkiye Atlası entegrasyonu hazır mı? | **Hayır.** Köprü güvenli olarak 0 rota hedefi üretiyor; Atlas okuyucusu konaklama sözleşmesini tanımıyor. Keşfet ve Yolculuk ayrı aşamalar. |

## Doğrulanmış veri
- 81 il/7 bölge, 10.274 ham ve benzersiz OSM kimliği, 196 ilçe uyarısı. Ham il files, sınırlar, il dizini, review, official-links, region iki commit arasında byte-identical.
- 10.273 eski normal aday → 10.242 normal; 31 şüpheli ayrı inceleme, 1 eski resmî ayrım. 29 yeni yurt yorumu, normal 99 yurt; 924 mükerrer kimlik etiketi (596+328). 657 **inceleme girdisi**, doğrulanmış kopya sayısı değil (382 ad/ilçe,129 yakın node-way,78 telefon,59 web,9 yakın ad).
- 81/81 il SHA-256 kalite diziniyle eşleşti; dizin yeniden üretildi ve byte-identical. 10.274 ODbL + OSM nesne URL'si; 79 extraction MD5, 81 contact snapshot. 41/54 tarihsel istisnası. İl sınırı 81 dosya önceki doğrulamayla aynı. Düşük görünen kapsam: Siirt 1, Kilis 2, Bayburt 3; resmî payda/saha teyidi yok.
- LIS-01: üç sentetik izinsiz ek alan (belge/kayıt/source) gerçek validate() tarafından reddedildi (validate.py:43,54–55). LIS-02: index.html:9 açık OSM/ODbL atfı.

## Kritik bulgular

**KA-FIN-01 — Kritik: ardışık onay zinciri veri kaybını gizleyebiliyor.** scripts/published_baseline.py:16–43, refresh_approval.py:20–35,44–74,76–91, qa_data.py:13–22; pilot.yml:51–66. Gerçek 81 dosyalı sentetik Git depoda 10.274 başlangıçtan bir ID çıkarıldı, doğrudan onaysız silme reddedildi. Sonra bu onaysız ara commit doğru tarih/MD5 ile oluşturulmuş sentetik tam Ege yenilemesinin base_revision değeri yapıldı: manifest 0 silinen ID/0 retirement bildirdi. Son commit dış onay olarak seçildiğinde gerçek published_baseline.check ve qa_data.run ikisi de başarılı: 10.273 ham, 10.241 köprü, 0 sert engel. Bu mevcut canlı kayıp değil, gelecek için somut açık. Risk: önceki kayıp görünmez, favori tombstone oluşmaz. **Çözüm:** dış yönetici kontrolündeki onaylı SHA zinciri; base tam önceki güvenilir onaylı revision; her linkin veri farkı, manifest, istisna ve kümülatif retirement yeniden doğrulanmalı; eksik zincir fail-closed.

**KAI-01/02/04 — Kritik: Atlas sözleşmesi ve rota.** Konaklama scripts/atlas_bridge.py:21–34,49–66; Atlas [d5dbda59](https://github.com/cisey/turkiye-atlasi/tree/d5dbda59bc1abb775578eb2fabae8f986e1023b5) yerel-atlas.html:271–283,308–314,490–518,1084,1266–1268,1288–1296, docs/contracts/atlas-data-v1.md:5,9–27. Sabit Git-byte bağlı köprü 10.242 farklı aday,32 hariç, lat/lon null,0 route_eligible; kaynak noktası ayrı. Gerçek Atlas validRef konaklama kimliğine false, adapt «Kaynak veri biçimi beklenenden farklı» döndürdü. Atlas 4 tür ve mevcut 5.000 kayıt/324 parça sözleşmesi, rotada sonlu koordinat kontrolü. Risk: doğrudan bağlama çalışmaz, OSM kaynak merkezi giriş noktası sanılabilir. **Çözüm:** ayrı izinli PR önce küçük Keşfet aday katmanı, rota yok; Yolculuk ancak doğrulanmış erişim/giriş ve açık route_eligible kontrolü.

## Önemli bulgular

**KA-FIN-02: Eski Overpass ve tek seferli rollout.** pilot.yml:128–140, import_osm.py:13–33, national-rollout.yml:9–16,87–105. Yeni PBF discovery scope dışlıyor ve refresh_approval.py:42–43 eski askı kimliğini donduruyor. Eski Overpass tüm 81 ili iter, province parametresini kullanmaz ve kapsam filtresi eksik; tarihsel rollout magic commit ile tetiklenebilir. Olağan push'ta atlandı, gerçek yeni istek yok. Risk yanlış kapsam ve kota. Çözüm tarihsel işleri devre dışı/arşiv, eski CLI ağdan önce durmalı, yalnız onaylı bölge yöntemi.

**KA-FIN-03: Farklı yayın sürümlerini istemci kabul edebiliyor.** app.js:30,36,60–61, package_pages.py:21–26. Kalite dizini, retirement ve il dosyası aynı release/sha kontrolüne bağlı değil. Gerçek app.js Node stub'da uyuşmayan 07 SHA ve eksik camp_point_hint ile load records=1,error=false,suspect=false. Canlı CDN karışması gözlenmedi. Risk yeni veri ile eski bayrak birleşince şüpheli kayıt normal harita/link kazanır. Çözüm release manifest ve byte SHA, kalite-il hash eşleştirme, fail-closed reload, ayrı güvenli preview yolu.

**KV-02/04: Şüpheli adaylar kısmen düzeltilmiş.** editorial.py:12,20–22; app.js:42,52,55; atlas_bridge.py:49–57. İlk örnekler 31 ayrı bayrağa alındı; fakat normal listede 09.json:6580 Tusan Beach Resort - Entrance, 34.json:75848 Hotel Kleopatra Açık ve Kapalı Havuz, 34.json:72034 Dereağzı Restaurant, 38.json:1438 Soğanlı Kapadokya Restaurant, 07.json:16704 King pool 2. Bunlar güçlü inceleme işareti, kesin işletme durumu değil. Risk tesis/alt nokta karışması. Çözüm dar editoryal kural, ham ID ve veri aynen, otel+restoran gibi belirsiz karma isimleri otomatik silme.

**KAI-03/05/06: Favori, ölçek, lisans.** refresh_approval.py:44–74, app.js:49–50; Atlas yerel-atlas.html:283,308–314,1288–1296, contracts/atlas-data-v1.md:9–27. Bağımsız tombstone/alias var (gerçek emekli ID yok). Atlas 500, konaklama 1000 favori; snapshot referansı ile OSM kalıcı ID farklı; retirement köprüde yok. İl parçaları kompakt toplam 7.341.759 B, Antalya 1.631.787 B, pretty köprü 11.742.128 B. OSM yıldızı Google puanı değil. Çözüm ayrı il okuyucu, lisans/attribution, açık favori aktarımı; rota false.

**DOC-01/KA-OT-06: Güncel belgelerde çelişki.** PROJECT_GUIDE.md:5 10.273 ve 10.242 aynı paragraf; ROADMAP.md:5,89,93–95 ve STATUS.md:208–209 Pages durum farkı; AUTOMATION.md:13–14,18 eski pilot/alias bilgisi; NATIONAL_MAINTENANCE.md:7,12–17,25 eski görevler; INTEGRATION_AUDIT.md:20,24 170 pilot; SOURCES.md:53,56 MD5 çelişkisi. Risk yeni model gereksiz tekrar veya yanlış işlem. Çözüm tek güncel devir bölümü, tarihsel kanıtlar ayrı.

**KA-UI-01:** app.js:13–24,52; Web Locks olmayan tarayıcıda favori yazımı reddedilir, eski kayıt korunur; ilk kalp etkin, bilgi geç görünür. Çözüm önceden uyarı ve disabled, veri korumasını gevşetme. Fiziksel eski Safari/Android doğrulanmadı.

**LIS-03:** SOURCES.md:34,app.js:47,52; OSM telefon/site sahipliği ve açıklık/sivil erişim fiziksel teyitsiz. Uyarı doğru. İzinli resmî kaynak/tekil kullanıcı teyidi; toplu iletişim taraması yok.

## Ertelenebilir
KA-UI-02 app.js:42,46–55; her filtrede bütün marker çizimi; eski telefon performansı ölçülmeden refactor yok. KA-UI-03 app.js:30,60; generation token güvenli ama eski il fetch devam edebilir; gerekirse AbortController. KA-UI-04 app.js:25,58,61; reload Kocaeli, harita/tema kalıcı; il tercihi isteğe bağlı. DOC-02 güncel şema/MD5 istisna tablosu. LIS-04 repo kökünde ayrı özgün kod lisansı yok (data ODbL ve Leaflet BSD ayrı); kullanıcı isterse özgün yazılım lisansı, veri lisansına dokunma.

## QA, yayın ve arayüz

- [Pilot QA/Pages #51444116950](https://github.com/cisey/konaklama/actions/runs/51444116950) head exact 235ac24, job 158968777474 ve deploy job 158969423391 success. 54/54 Python (32,751 s), Node syntax, 81 il/10.274 ham/196 ilçe/657 inceleme/0 sert engel. Geometri tek geçiş 3,508 s, QA toplam 4,722 s. Eski rollout/ağ işleri atlandı. Son doc-only commit'te Chromium bilinçli atlandı (pilot.yml:36–50,83–98), önceki [Paket 2 UI CI](https://github.com/cisey/konaklama/actions/runs/51437457698) ayrı kanıt. Fiziksel cihaz testi değildir.
- Yayımlama needs:qa; yalnız pilot push ve variable true; deploy ayrı izinli job, stale HEAD kontrolü ve concurrency (pilot.yml:99–127). package_pages.py:5–26 allowlist, exact Git bytes. [Canlı release.json](https://cisey.github.io/konaklama/release.json) 235ac24, 104 hash sabit checkout'a eşit. Bağımsız cache-busted GET 8/8 eşleşme: index, app.js, style.css, provinces, quality-index, favorite-retirements, 07 ve 34 JSON. 41 JSON, resmi-konaklama ve official.js GET zaman aşımı; Kocaeli tarayıcıda açıldı; ayrı byte eşitliği bu üçünde doğrulanmadı. 81 canlı dosyayı tekrar çekmedim. Mevcut snapshot korunuyor; KA-FIN-01 gelecekteki açık, gerçek deploy tetiklenmedi.
- Canlı bulut Chrome 1363×936: Kocaeli 97/20, 81 il menüsü, koyu tema ve açık harita. Antalya 2.292 normal/işaretçi, 20→40; inceleme filtresi 12 aday/0 harita/0 Google linki ve teyit uyarısı. İstanbul 2.108 normal/işaretçi, 20; otel 1.731, Hilton 37 ve eşleşen marker. app.js textContent, HTTP(S) link ve noopener/noreferrer; Google sadece tıklama, harita açıkken OSM tile. Mobil responsive CSS tek sütun, desktop yan harita; favori storage güvenliği ve filtre kodu mevcut. Canlıda kullanıcının favorileri değiştirilmedi.
- Yerel 360px/1363px bağımsız Chromium denemesi çalışmadı: /usr/bin/chromium sarmalayıcısının binary'si yok, exit 127. Yeni tarayıcı indirilmedi. **Fiziksel Android/iOS/Safari, eski Web Locks, yavaş ağ, gerçek işletme/rota girişi, tarayıcıda gerçek CDN sürüm karışması, gelecekteki gerçek bölge yenilemesi ve tüm yönetici branch protection ayarları teyit edilmedi.** Sıfır hata veya fiziksel kabul iddiası yok.

## Önceki bulgu matrisi
| Eski bulgu | 235ac24 kararı |
|---|---|
| KV-01/B-08 | Önceki isimler düzeldi, 29 yurt yorumu; fiziksel/sivil kabul belirsiz. |
| KV-02/04 | Kısmi, 31 ayrı; 5 ek güçlü aday. |
| KV-03/B-05 | Kapandı: 924 bayrak, 657 girdinin doğru adı. |
| LIS-01/02 | Kapandı: üç mutasyon reddi ve açık ODbL atfı. |
| LIS-03 | Teyitsizlik doğru sunuluyor, saha teyidi yok. |
| KA-OT-01 | Tekrar kullanılabilir hazırlama ve staging var, gerçek yenileme bekliyor. |
| KA-OT-02 | Tam bölge + birleşik 81 il fark QA, kapandı. |
| KA-OT-03 | İlk baseline koruması ve gated Pages, fakat KA-FIN-01 kritik. |
| KA-OT-04 | PBF düzeldi, eski Overpass açık (KA-FIN-02). |
| KA-OT-05 | 79/81 istisnası belgelendi, eski cümle çelişkisi var. |
| KA-OT-06/DOC-01/02 | Kısmi; tek güncel özet şart. |
| KA-UI-01…04 | Eski tarayıcı uyumu açık, diğerleri ölçüm/isteğe bağlı; KA-FIN-03 yeni. |
| KAI-01…06 | Ayrı Atlas PR için engeller; entegrasyon yapılmadı. |

Carbon: B-01/02 geometri ve kapsam, B-03 link-only, B-04 ilçe/Merkez, B-06 yakınlık QA, B-09 gerçek Git bytes, B-11 hizmet/yıldız, B-14 tema ve retry korumaları yerinde. B-05 kapsam kapandı, B-08 örnekler düzeldi. B-07/B-10 kaynak onayı ve CI geliştirilmiş, zincir açığı nedeniyle tam kabul yok. B-12/13 gerçek eski telefon davranışı henüz doğrulanmamış.

## Lisans, kota ve düşük maliyetli sıra
OSM/ODbL ayrı, Topografya sınırları sabit önceki manifest; KTB/MEB/öğretmenevi izin belirsiz ise yalnız link, toplu transfer yok. Google yalnız Maps arama. Polisevi/askerî çalışma yok. 
1. P0: onay zinciri regresyonu, manifest-byte uyumu, eski workflow kapısı, beş şüpheli ad ayrı inceleme, tek güncel docs. Ham veri değişmesin.
2. P1: fiziksel telefon Antalya/İstanbul bir defa; ardından açık onayla tek gerçek yeni bölge snapshot'ı.
3. P2: ayrı Keşfet aday entegrasyonu, sonra ancak giriş/erişim kanıtlı Yolculuk. İzinli MEB verisi gelirse ayrı kaynak.
4. Gereksiz 81 il indirmesi, test döngüsü, ölçülmemiş performans refactor'u yok. Eski CI tarihsel kanıt. Tek hedefli regresyon ve mevcut diff/QA yeterli.

**Sonuç:** Mevcut aday rehberi korunabilir. Gelecekteki veri yenilemesi kritik onay zinciri düzeltilmeden güvenli sayılmaz. Türkiye Atlası entegrasyonu ayrı sözleşme ve kullanıcı onayı gerektirir.
