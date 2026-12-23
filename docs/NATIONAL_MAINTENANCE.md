# Ulusal yayın sonrası bakım ve çıkarılan dersler

Denetim: [Dot, 156991b](DOT_NATIONAL_AUDIT.md). Başarılı bağımsız QA: [51430970552](https://github.com/cisey/konaklama/actions/runs/51430970552). 81 il mevcut; ham veri fiziksel teyit değildir. Main ve Türkiye Atlası ayrı onaya kadar dokunulmaz.

## P0 — önce veri güvenliği
- LIS-01: kesin izinli şema alanları; kaynak belgesi, kayıt, kaynak ve ilçe alt nesneleri. Sentetik izinsiz alan mutasyon testi.
- KA-OT-03: geçici fail-closed koruma — CI onaylı 156991b Git ağacı ile kaynak dosyalarını birebir karşılaştırır. Kimlik/alan silme dahil tüm kaynak değişiklikleri durur. Bu kontrol tek başına bağımsız Pages dal yayımını engellemez; güvenli deploy zinciri ve onaylı yenileme manifesti henüz açık iş.
- KA-OT-02: promosyonda tüm birleşik veri görünümünü yazmadan önce denetle. Yeni bölge yenilemesi aynı snapshot parçaları ile tek işlem olmalı.
- KA-OT-04: discovery varsayılan olarak yeni polis kayıtlarını dışlar; mevcut kayıtlara dokunma. Askerî konaklama kapsam dışı.
- LIS-02: açık OpenStreetMap / ODbL atfı.

## Açık işlerin sırası
1. Mevcut adaylarda KV-01–04: yurt sınıflandırması, kapanma/giriş/otopark/kamp noktası işaretleri; ayrı editoryal inceleme katmanı, ham ID ve bilgi korunur. 657 inceleme girdisindeki 924 ID için uyarı kapsamı; 328 eksik. Otomatik birleştirme/silme yok.
2. KA-OT-01/03: tekrar kullanılabilir bölgesel yenileme. İlk rollout betiğini tekrar çalıştırma. Açık insan kapsam onayı → aynı bölgenin tüm illeri → Git bazlı fark → istisna ve alias/tombstone onayı → birleşik denetim → hash bağlı QA → ayrı Pages yayın onayı. Sabit kaynak koruması ancak bu kapı hazır olduğunda değiştirilir.
3. Gerçek Android/iOS cihazda Antalya/İstanbul, filtre, favori, harita, tema, 20→40 ve ağ hatası. Ölçülmeyen performansı optimize etme.
4. Atlas entegrasyonu ayrı PR ve kullanıcı onayı: önce Keşfet, rota yok; format/lisans/ID/yıldız semantiği, il bazlı yükleme; Yolculuk ancak güvenilir erişim kanıtı ve ayrı onayla.
5. Öğretmenevi: MEB yazılı yeniden kullanım izni ve sabit kurum kodlu dosya istenebilir. İzin yoksa sadece link; bağımsız siteden toplu çekme yok. Polisevi ve askerî çalışma yok.

Ders: başarılı şema testi tek başına kaynak bütünlüğünü, veri kalitesini veya sahada açıklığı kanıtlamaz. İstatistik ve inceleme sayıları ayrılır. Eski talimatlar tarihsel olarak saklanır, bu giriş güncel kabul edilir. Kaynakları tekrar indirmeden mevcut snapshot üzerinden test ve istisna raporu kullan.
