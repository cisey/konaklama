# Genişleme öncesi denetim — 23.12.2026

## Güncel durum — 24.12.2026
Nihai bağımsız denetim [235ac24](DOT_FINAL_AUDIT.md): 81 il, ham 10.274, normal 10.242 (düzeltme dalında 10.237), 0 rota uygun. Atlas d5dbda59 mevcut okuyucu konaklama türünü/ref kabul etmiyor; ayrı Keşfet adapter/il başına yükleme, ODbL atfı ve kalıcı kimlik sözleşmesi gerekir. Tombstone/alias ayrı koruma; Yolculuk yalnız fiziksel erişim ve route_eligible kanıtlıysa. Aşağıdaki 170 kayıtlık pilot ölçümü tarihsel kanıttır. Entegrasyon yapılmadı; ayrı kullanıcı onayı gerekir.


Salt okunur referans: [Türkiye Atlası ana dalı c50fef7](https://github.com/cisey/turkiye-atlasi/tree/c50fef78bf6626054642bc22dfde95ab37b5b144), [aktif okuyucu](https://github.com/cisey/turkiye-atlasi/blob/c50fef78bf6626054642bc22dfde95ab37b5b144/yerel-atlas.html), [hedef veri sözleşmesi](https://github.com/cisey/turkiye-atlasi/blob/c50fef78bf6626054642bc22dfde95ab37b5b144/docs/contracts/atlas-data-v1.md), [Gezi](https://github.com/cisey/gezi/blob/main/index.html), [Yemek](https://github.com/cisey/yemek/blob/main/index.html), [Akaryakıt/Şarj](https://github.com/cisey/akaryakit-sarj/blob/main/index.html). Diğer depolarda yazma yapılmadı.

| Konu | Bulgu | Çözüm / durum |
|---|---|---|
| Görsel tutarlılık | Konaklama nötr yüzeyleri diğer atlaslardan farklıydı. | Türkiye Atlası açık/koyu yüzey, metin ve sınır paleti esas alındı; konaklamaya özgü amber vurgu ve kompakt kartlar. Mevcut tema seçimi korunur; tema depoları birbirine yazılmaz. |
| Masaüstü | Harita listenin üstünü kaplıyordu. | 1050 px ve üstünde harita sağda yaklaşık üçte bir, kart listesi solda; mobilde harita üstte. |
| Footer | Projelerin ortak ana sayfa bağlantısı eksikti. | Her iki sayfada Anasayfa/Projeler, Türkiye Atlası ve GitHub; lisans ve resmî kaynaklar korunur. |
| Favoriler | Birden fazla sekmede son yazan önceki sekmenin verisini silebilirdi. | Aynı anahtar ve eski OSM kimlik listesi korunur; Web Locks ile güncel diskten ekle/çıkar, storage olayı ile senkron, bozuk kayıt halinde yazma engeli. Web Locks olmayan tarayıcıda gerçek favori değişikliği güvenlik nedeniyle yapılmaz; mevcut kayıt korunur ve açıklama gösterilir. |
| Tarayıcı veri yükleme | Yanlış il/katman dosyası sessiz kullanılabilirdi. | İl kodu, şema, katman ve gerekli editoryal kayıt dosyası kontrolü; hata halinde liste kapalı. |
| Aktif Atlas okuyucu | Kaynak türleri gezi/lezzet/fuel/charge, sabit 40 hex revizyonlu ref; konaklama türü yok. | Bu depoda salt-okunur aday köprü provası. Aktif okuyucuya ileride ayrı PR ve açık izin gerekir. Mevcut favori kayıtları değiştirilmez. |
| Güvenilir hedef sözleşmesi | atlas-data-v1 izinli taksonomi, place:32hex kimlik, alan kanıtları, konum tier ve onaylı paket ister. Konaklama OSM ID'leri ve aday koordinatlar bunları karşılamaz. | Aday köprü formatı özellikle farklı; publication_approved=false, rota uygunluğu false, lat/lon null, erişim noktaları boş. Kaynak nokta ayrı tanısal alanda. Hiçbir OSM kaydı otomatik doğrulanmış rota hedefine çevrilmez. |
| Lisans ve hariç tutma | ODbL, demo ve resmî editoryal karar farklı katmanlar. | Köprü yalnız OSM gerçek adayları; demo yok, editoryal not_lodging hariç, veri ve editoryal dosya SHA-256 + sabit revizyon; ODbL ve atıf korunur. |

## Köprü provası

`python scripts/atlas_bridge.py --revision <40-hex-source-commit> --output candidates/atlas-integration.json`

İl dosyası, SHA-256, editoryal karar dosyası SHA-256, kaynak kimliği, il kodu, kategori ve ODbL atfıyla ayrı aday nesnesi üretir. `source_ref = ["konaklama", il adı, commit, OSM ID]` gelecekteki aktif kaynak-okuyucu uyarlamasına öneridir; **şu an kabul edilen tür değildir**. Gerçek favori sicili/alias kararı daha sonra ayrı Türkiye Atlası işi. Onaylı üretim paketi oluşturmaz, ham aday noktayı navigasyona göndermez. Pilot ölçümü: 170 ham, 1 editoryal hariç, 169 aday, 0 doğrulanmış rota hedefi. 6 ilçe ve 5 olası tekrar inceleme bayrağı açık; kayıtlar birleştirilmez.

## Kalanlar ve yayın kapısı

Türkiye Atlası aktif okuyucuya yeni tür/il kaynağı, izinli içe alım ve rota/Keşfet filtreleri; hedef atlas-data-v1 için ayrı taksonomi/kimlik/kanıt/onay; favori taşıma ve fiziksel erişim doğrulaması. Bunlar **bu pilotta yapılmadı**, kullanıcı onayından sonra ayrı PR. Polisevi özel araştırması ertelendi. Pilot dışı veri çekilmedi. Kullanıcı mobil/masaüstü görünümünü ve pilotu onaylamadan genişleme yok. Yerel Chromium çalıştırılamadı (sistem wrapper'ı gerçek binary içermiyor); tarayıcı testi GitHub Actions'ta çalışır.

## Denetim v2
Köprü aday formatı konaklama-atlas-integration-candidates-v2; 907 normal tekrar uyarısı ve isim inceleme ipuçları duplicate_reasons / review_hints alanlarında. 10.138 normal aday ve 0 rota uygunluğu korunur. V2 için aktif Atlas okuyucu uyumu, izin, gerçek erişim ve ayrı yayın kararı gerekir; üretime aktarılmadı.
