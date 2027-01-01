# Ulusal yayın sonrası bakım ve çıkarılan dersler

Denetim: [Dot, 156991b](DOT_NATIONAL_AUDIT.md). Başarılı bağımsız QA: [51430970552](https://github.com/cisey/konaklama/actions/runs/51430970552). 81 il mevcut; ham veri fiziksel teyit değildir. Main ve Türkiye Atlası ayrı onaya kadar dokunulmaz.

## Güncel zorunlu prosedür (24.12.2026, nihai denetim düzeltme dalı)

[235ac24 nihai denetimi](DOT_FINAL_AUDIT.md) ve canlı [51444116950](https://github.com/cisey/konaklama/actions/runs/51444116950). Ham 10.274 kimlik değişmedi; yeni kalite dizininde 36 şüpheli + 1 resmî hariç, 10.237 normal, 0 rota uygun. Mevcut canlı 235ac24; bu düzeltmeler yayın onayı bekler.

- Mevcut üretim kaynak kilidinde iki yönetici variable da boş bırakılır. İlk **gelecek** onaylı bölge yenilemesinde base = 156991b tam SHA; önce `regional_refresh.py`, sonra `refresh_approval.py` (rapor hash, kararlar, Git base, staging) ve ayrı inceleme.
- Yalnız açık yönetici yayın onayı ile `KONAKLAMA_APPROVED_DATA_REVISION` tam yeni staged SHA yapılır. İlk onayda `KONAKLAMA_APPROVED_DATA_HISTORY` boş. Sonraki her onayda önceki onaylı SHA'yı sıralı, virgülle ayrılmış HISTORY'ye ekle (sabit 156991b baseline ve mevcut yeni onay SHA'sı HISTORY'ye **girmez**); yeni REVISION yaz. Her linkin manifest base değeri bir önceki dış onayla aynı olmalı; CI baştan her farkı, karar ve kümülatif tombstone'u doğrular. HISTORY sıfırlama/ara commit base kabulü yok. Variable değerleri bu paketle değiştirilmez; yeni gerçek veri alınmadı.
- Tarihsel Overpass/rollout/Marmara/Ege workflow'ları kapalı. Gerçek yeni kaynak ancak tek tam bölge için açık kapsam onayıyla staging; askıdaki ve askerî kapsam yok.
- Canlı release.json ve istemci SHA-256 aynı paket verilerini bağlar; uyuşmazlıkta adaylar gizlenir, yeniden yükleme istenir. Eski tarayıcıda Web Locks yoksa favori yazımı kapalı, kimlikler korunur.
- İlk iş CI/düzeltme PR yayın onayı; ardından gerçek telefonla bir Antalya/İstanbul testi. Yeni gerçek snapshot ve Atlas Keşfet/Yolculuk ayrı onaylı işlemler; 81 il yeniden çekilmez.

## Tarihsel P0 — ilk denetim sonrası plan
- LIS-01: kesin izinli şema alanları; kaynak belgesi, kayıt, kaynak ve ilçe alt nesneleri. Sentetik izinsiz alan mutasyon testi.
- KA-OT-03: geçici fail-closed koruma — CI onaylı 156991b Git ağacı ile kaynak dosyalarını birebir karşılaştırır. Kimlik/alan silme dahil tüm kaynak değişiklikleri durur. Bu kontrol tek başına bağımsız Pages dal yayımını engellemez; güvenli deploy zinciri ve onaylı yenileme manifesti henüz açık iş.
- KA-OT-02: promosyonda tüm birleşik veri görünümünü yazmadan önce denetle. Yeni bölge yenilemesi aynı snapshot parçaları ile tek işlem olmalı.
- KA-OT-04: discovery varsayılan olarak yeni polis kayıtlarını dışlar; mevcut kayıtlara dokunma. Askerî konaklama kapsam dışı.
- LIS-02: açık OpenStreetMap / ODbL atfı.

## Tarihsel plan — güncel sırayı en üstten izle
1. Mevcut adaylarda KV-01–04: yurt sınıflandırması, kapanma/giriş/otopark/kamp noktası işaretleri; ayrı editoryal inceleme katmanı, ham ID ve bilgi korunur. 657 inceleme girdisindeki 924 ID için uyarı kapsamı; 328 eksik. Otomatik birleştirme/silme yok.
2. KA-OT-01/03: tekrar kullanılabilir bölgesel yenileme. İlk rollout betiğini tekrar çalıştırma. Açık insan kapsam onayı → aynı bölgenin tüm illeri → Git bazlı fark → istisna ve alias/tombstone onayı → birleşik denetim → hash bağlı QA → ayrı Pages yayın onayı. Sabit kaynak koruması ancak bu kapı hazır olduğunda değiştirilir.
3. Gerçek Android/iOS cihazda Antalya/İstanbul, filtre, favori, harita, tema, 20→40 ve ağ hatası. Ölçülmeyen performansı optimize etme.
4. Atlas entegrasyonu ayrı PR ve kullanıcı onayı: önce Keşfet, rota yok; format/lisans/ID/yıldız semantiği, il bazlı yükleme; Yolculuk ancak güvenilir erişim kanıtı ve ayrı onayla.
5. Öğretmenevi: MEB yazılı yeniden kullanım izni ve sabit kurum kodlu dosya istenebilir. İzin yoksa sadece link; bağımsız siteden toplu çekme yok. Polisevi ve askerî çalışma yok.

Ders: başarılı şema testi tek başına kaynak bütünlüğünü, veri kalitesini veya sahada açıklığı kanıtlamaz. İstatistik ve inceleme sayıları ayrılır. Eski talimatlar tarihsel olarak saklanır, bu giriş güncel kabul edilir. Kaynakları tekrar indirmeden mevcut snapshot üzerinden test ve istisna raporu kullan.

## Paket 2 — veri inceleme katmanı
`scripts/editorial.py --write` mevcut izinli OSM kaynak dosyaları ve kalite raporundan ayrı, deterministik `data/quality-index.json` üretir (72 KB, ODbL 1.0). Tüm illerin tesis verisi değil, kimlik bazlı küçük uyarı dizini. CI dosyayı tekrar hesaplayıp kaynak SHA-256 ile bağlar. 924 mükerrer aday, 29 yurt yorumu, 31 inceleme adayı; hiçbir ham kayıt silinmedi. Normal keşfet ve köprü şüpheli adayları hariç tutar, favori kimliği korunur. Yalnız inceleme kutucuğu ve OSM bağlantısı ile kontrol edilebilir; açık/kapalı veya sivil kabul teyitli değildir. 10.242 normal görünür, 31 ayrı inceleme, 1 resmî hariç. Yeni veride bu kurallarla aynı süreç tekrarlanır; insan teyidi gerektiren istisnalar silinmez.

## Bölgesel yenileme provası
`python scripts/regional_refresh.py --region aegean --input candidates/<bölge>/records --output candidates/refresh-report.json` tüm onaylı bölge illerini, ortak PBF snapshot/MD5, 81 il baz SHA ve birleşik audit raporunu doğrular. Çıktı yayın yetkisi değildir; kaynak dosyası değiştirmez. Mevcut Ege artefaktıyla ağsız provada 10.274 kayıt, 0 silinen/eklenen, 0 sert engel; rapor SHA-256 `53a126155e1c1e720b12a0824e7c8cce21387e95664a1006ba7a705d3fd6dfb9`. Gerçek yeni snapshot alınmadı; QA'ya bağlı Pages ve onay mekanizması sonraki pakette oluşturuldu.

## Paket 3 — açık onaylı yenileme ve Pages kapısı (24.12.2026)
1. Kullanıcı kaynak/bölge edinimini onaylar; bölgenin **tüm** illeri aynı yeni tarih ve MD5 ile aday dizinine alınır. `regional_refresh.py` raporunu oluştur. Yeni snapshot önceki her il tarihinden kesin yeni olmak zorundadır.
2. Rapor SHA-256'sını ve gerçek değişiklikleri incele. Silinen/kimliği değişen/iletişim veya hizmet alanı kaybı-değişimi olan her ID için karar JSON: `{"osm:node:123":{"kind":"removed","reason":"kanıt ve onay notu","replacement_id":null}}`. Değişen kimlik/alan için kind=changed ve replacement_id=null. Alias yalnız doğrulanmış aynı ildeki güncel kimliğe elle yazılır; otomatik birleştirme yok. Yapısal hata, bölge/snapshot, eski tarih, çapraz il kimliği, resmî editoryal kimlik kaybı veya polis kapsamı override edilemez. Önceki tombstone yeniden ortaya çıkarsa veya alias hedefi kaybolursa dur; ayrı müdahale gerekir.
3. `python scripts/refresh_approval.py --region <bölge> --input <aday-dizini> --report <rapor> --approved-report-sha <sha> --base-revision <son-onaylı-tam-git-sha> --decisions <kararlar.json> --output candidates/staged-<sürüm>`. Çıktı yalnız staging; üretime yazmaz. Mevcut bazın Git baytları, tüm sonuç SHA'ları, audit ve emekli favori dizini bağlanır. Ayrı dalda bu dosyaları commit et, incele. 
4. **Tarihsel paket 3 talimatı (yerini aşağıdaki onay zinciri aldı):** Repo yöneticisi açık yayın onayı verince GitHub Settings → Secrets and variables → Actions → Variables içinde `KONAKLAMA_APPROVED_DATA_REVISION` değişkenini doğrulanan staged commit'in tam SHA'sı yapar. Bu dış onay olmadan kaynak değişikliği CI'da reddedilir; henüz değişken tanımlanmazsa 156991b sabit kaynak kilidi aynen sürer. Sonra staged commit pilot dala fast-forward edilir. CI tekrar manifesti kurar, bütün 81 il ve kalite katmanını denetler. Önceki onaylı Git SHA ve rapor ayrıca STATUS'ta saklanır.
5. Pages ayar kaynağı **GitHub Actions** ve `KONAKLAMA_PAGES_ACTIONS_ENABLED=true` olmalı. `github-pages` environment deployment branches yalnız pilot dalı. `Pilot QA` başarıyla biterse sadece izinli statik dosyalar tam test edilen Git SHA'dan paketlenir, release.json hash dizini eklenir, eski dal ucu yayımı engellenir. Kaynak/raw PBF, aday raporu, docs, kod testleri ve Git metadata pakete girmez. PR/main deploy yok. Eski branch yayın ayarı değişmeden bu koruma yürürlükte değildir. GitHub resmî rehber: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site.
6. Favori tombstone geçmişi ayrı ve kümülatif, kullanıcı favori ID'si otomatik silinmez veya taşınmaz; varsa onaylı alias adı yalnız bilgi olarak gösterilir, rota yok. Şu anda gerçek emekli ID yok. UI geçmişi yükleyemezse hata verip yeniden deneme sunar.
7. Gerçek yenileme verisi alınmadı. Marmara eski polis kayıtları değişir/eksilirse işlem bloklanır; bu kasıtlı kapsam sınırı. İstisnalar gerçek kanıt ve ayrı onay olmadan uydurulmaz.

## Denetim v2 — hazırlık güvenlik kapısı
konaklama-regional-refresh-review-v2 / konaklama-regional-release-v2 mevcut görünürlük ve öğrenci kanıtı farklarını her ID için bağlar. Önceki v1 aday raporu veya staging manifesti yeni onay için kullanılmaz; tekrar hazırlanır, fark/karar ve özeti yeniden onaylanır. Mevcut yayında gerçek bölgesel yenileme onayı verilmedi. Eski zincir v1 varsa otomatik geçiş yapılmaz; fail-closed tutulup ayrı açık inceleme gerekir. Yeni/osm kaynaklarını çekmeden önce ayrı bölge onayı; emekli hedefi kaybolursa veya artık görünür/uygun değilse hazırlık durur. K01/K07 isim ipuçları ayrı teyit gerektirir; mevcut normal kimlikleri kendiliğinden gizleme.
