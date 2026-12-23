# Carbon bağımsız genişleme denetimi — uygulama kaydı (23.12.2026)

Taban: 96781db267d88ccea465c5c8766306b5a1a75c5d. Kaynak: kullanıcı tarafından sağlanan bağımsız denetim raporu. Yalnız pilot dalı; yeni illere geçme izni değildir.

| Bulgu | Düzeltme / durum |
|---|---|
| B-01 | OSM koordinatsız ve il dışı kayıt reddi; audit bellek düzeyinde de sert engel. 30 m sınır istisnası görünür. |
| B-02 | Beklenen dosya kapsamı kontrol edilir; aday kısmi grup kabul edilir, beklenmedik JSON reddedilir; yayınlı dosyanın eksikliği hata. |
| B-03 | Açık kaynak türü (kind) ve HTTPS/link-only şema kontrolü; ilde kaynak olmaması normal; üniversite kimlikleri sabit değil. |
| B-04 | Topografya il adı + Merkez kanonik Merkez; OSM adres alias eşleşmesi ve köprüye aynı ad aktarımı. |
| B-05 | Ortak telefon/site, yakın node/way (25 m), yoğun bungalov/dağ evi grupları ve yakın aynı adlar; otomatik silme yok. PERA NORTH HOTEL çifti 5,2 m ve Derince 12 dağ evi kümesi bulunuyor. |
| B-06 | İlçe bbox ön filtresi, çıkarımda da kullanılır; gerçek 81 il performansı ölçülmedi. Baz tam doğrulaması güvenlik için korunuyor. |
| B-07 | manage_provinces.py hazırlanmış, varsayılan dry run. Pinned Topografya yerel dosyaları ve doğrulanmış blob manifesti gerekir; ağdan otomatik indirme henüz yok. Promote için bölge kapsamı, insan onaylı rapor SHA, aday/baz hash ve güncel audit eşleşmesi; otomatik push yok. |
| B-08 | Açık yurt, sosyal tesis, apart/butik ve Türkçe/İngilizce ad kuralları; sınıflandırma kanıtı izinli etiketlerden; editoryal kimlik kaybı sert uyarı. Mevcut 3 sınıf düzeltildi; kimlik korunuyor. Sadece tourism etiketli adaylar kapsamda; salt dormitory binaları otomatik konaklama sayılmaz. |
| B-09 | Git commit türü gerçek doğrulanır, il konfigürasyonu, tesis, sınır ve review dosyası byte-for-byte revizyona bağlanır; sentetik testte ayrı açık opt-out. |
| B-10 | Pilot push QA, aynı dalın PR QA tekrarı atlanır; diğer PR ve manuel QA; Chromium cache; eski temas zenginleştirmesi workflow'dan kaldırıldı, tarihsel script tutuluyor. Veri-özel QA atlama henüz yok. Veri çekimi yalnız manuel. |
| B-11 | Resort yıldızları, kablolu/karma internet etiketleri ve hariç tutulan kaydın yıldız filtresini açmaması. |
| B-12 | Tablet/masaüstü akışkan filtre ızgarası. |
| B-13 | Favori ham veri 100.000 karakter / 1.000 kayıt sınırı, yanlış veri silinmez. HTTPS Web Locks zorunluluğu korunur; LAN HTTP favori yazmaz. |
| B-14 | İlk boyamada kayıtlı tema, veri hatasında yeniden dene düğmesi. Pilot kaynak dalı bağlantısı main birleştirmesine kadar bilinçli korunuyor. |

## İzlenecek yol

1. Pilot gerçek telefon kontrolü ve bağımsız yeniden denetim.
2. Kullanıcı açık onay verirse ilk yeni il grubu; Topografya blob manifesti, bölge kapsamı, tek PBF çekimi ve süre/RAM ölçümü; insan onaylı aday aktarımı.
3. Bölgesel gruplar; resmi kaynaklar yazılı yeniden yayın izni gelene kadar link-only; fiyat yok.
4. Ana dal ve Türkiye Atlası değişiklikleri ayrı kullanıcı onaylarıyla. Köprü rota uygunluğu 0; kaynak koordinatları araç giriş noktası değildir. Polisevleri özel araştırması askıda.
