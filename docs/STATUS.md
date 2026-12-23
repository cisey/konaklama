# Durum — 23.12.2026
- Pilot: yalnız Kocaeli (41), Sakarya (54). KTB/MEB/EGM lisans incelemesi yapıldı; izin belirsiz kaynaklardan tesis verisi alınmadı.
- İkinci [GitHub çekimi](https://github.com/cisey/konaklama/actions/runs/51295787412) başarılı: Kocaeli 100, Sakarya 70 OSM kaynak kaydı. Veri tarihi 23.12.2026 09:16:06 UTC. Toplam 170 **aday kayıt**; fiziksel teyit yok. Aday artefaktı 17645857987 indirildi, yerelde şema denetimi yapıldı ve pilot ODbL katmanına alındı; dört aynı ad/ilçe grubundaki sekiz kayıt olası tekrar olarak işaretlendi. Bunları otomatik birleştirmedik.
- İlçe bilgisi eksik: Kocaeli 91/100, Sakarya 54/70. Koordinat mevcut: 170/170; tamamı kaynak konumu, doğrulanmadı. Adres, telefon, web sitesi, belge ve son fiziksel doğrulama alanları henüz işlenmedi (170/170 null); bunların kaynakta hiç olmadığı anlamına gelmez. Sivil kabul bilinmiyor.
- Demo: Kocaeli 3, Sakarya 3; gerçek veri ile ayrı tutuldu.
- Türkiye Atlası, Gezi, Yemek, Akaryakıt/Şarj README'leri; Türkiye Atlası mimari ve kaynak sözleşmesi salt okunur incelendi. İl bazlı JSON, kaynak kimliği, seçili il yükleme ve tarayıcı favorileri benimsendi. Var olan repo verisi aktarılmadı.
- İlk CI: veri şeması ve JS geçti, Chromium runner uyumsuzluğu düzeltildi. [İkinci PR denetimi](https://github.com/cisey/konaklama/actions/runs/51295798217): veri, JS, önizleme ve Chromium smoke testi başarılı. Gerçek kayıt eklemesi sonrası güncel PR denetimi ayrıca çalışır.
- Pilot PR kullanıcı onayına tabidir. Boş repo nedeniyle main'e sadece başlangıç README'si oluşturuldu. Uygulama dalda; yayın, merge, 81 il genişlemesi yok.

## Pilot v0.2 — ilçe ve kaynak adaptörleri
- Local Radar salt okunur inceleme: [classify.py](https://github.com/cisey/local-radar/blob/main/local_radar/classify.py) konaklama arama sözcükleri otel/pansiyon/apart, sınıflandırma öğretmenevi/konukevi/hostel/uygulama oteli de içerir; kamp gezi kuralında, polisevi ve bungalov ayrı kapsanmıyor. [ilce_ata.py](https://github.com/cisey/local-radar/blob/main/ilce_ata.py) geoBoundaries, STRtree, 250 m yakın/1000 m uzak eşiği ve onaylı yayın akışı. Google tabanlı çıktısı otomatik atlas girdisi yapılmaz. Gece taraması ve yemek yayını değiştirilmedi.
- Topografya ODbL sınırları sabitlendi. Mevcut 170 kaynak noktasının 164 tanesi tek ilçe içinde ve 30 m dışında; 6 tanesi sınır incelemesi için ayrıldı. OSM iletişim etiketleri yeni aday çekiminde işlenir.
- Pages için yayın kaynağı pilot-kocaeli-sakarya, /(root), .nojekyll; Settings → Pages ayarından etkinleştirilir. Ana dal ve Türkiye Atlası değişmez.
