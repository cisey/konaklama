# Durum — 23.12.2026
- Pilot: yalnız Kocaeli (41), Sakarya (54). KTB/MEB/EGM lisans incelemesi yapıldı; izin belirsiz kaynaklardan veri alınmadı.
- OSM erişimi bu ortamda engellendi (503). Gerçek veri dosyaları boş; **0 alınabilen kayıt**, tesislerin olmadığı anlamına gelmez. Gerçek kayıt alan doluluk oranı hesaplanamaz (0 payda).
- Demo: Kocaeli 3, Sakarya 3; tüm konumlar, telefon, adres, belge, sivil kabul ve doğrulama bilinmiyor. Örnekler yalnız demo modunda.
- Türkiye Atlası, Gezi, Yemek, Akaryakıt/Şarj README'leri; Türkiye Atlası mimari ve mevcut kaynak sözleşmesi salt okunur incelendi. İl bazlı JSON, kaynak kimliği, seçili il yükleme ve tarayıcı favorileri yaklaşımı benimsendi. Var olan repo verisi aktarılmadı.
- Pilot PR kullanıcı onayına tabidir. Boş repo nedeniyle main'e sadece başlangıç README'si oluşturuldu. Uygulama dalda; yayın, merge, 81 il genişlemesi yok.

- İlk GitHub Actions çalışması: veri ve JS sözdizimi denetimi geçti. OSM çekimi HTTP 502; Chromium kurulumu ubuntu-latest (26.04) ile Playwright 1.51.1 uyumsuzluğu nedeniyle durdu. Runner 24.04'e sabitlendi, OSM için ikinci resmî wiki listesindeki ücretsiz uç nokta eklendi. Önizleme derleme adımı tarayıcı kurulumundan bağımsız yapıldı. [İlk PR çalışması](https://github.com/cisey/konaklama/actions/runs/51295560080).
