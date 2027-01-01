# Konaklama Atlası — geliştirme protokolü

İşe başlamadan önce [proje rehberini](docs/PROJECT_GUIDE.md), ilgili [durum](docs/STATUS.md) ve [yol haritasını](docs/ROADMAP.md) oku. Kaynak/veri işi için [kaynaklar](docs/SOURCES.md), [veri sözleşmesi](docs/DATA.md) ve [otomasyon](docs/AUTOMATION.md) geçerlidir. Bu dosya, yeni bir geliştiricinin veya AI ajanının sohbet geçmişine ihtiyaç duymadan doğru yerden başlamasını sağlar.

- 1 Ocak 2027 kullanıcı kararı: yayının ana dalı `main`; pilot dalı tarihsel/QA amaçlı korunur. Canlı Konaklama görünümü mevcut Local Radar verisini kullanır; OSM yeni konaklama veri kaynağı olarak eklenmez. Eski OSM bazını ve kalite kapılarını koru; yeni veri yenilemesi ayrı onay gerektirir. Diğer atlaslarda yalnızca açıkça istenen değişikliği yap.
- Statik HTML/CSS/JS, GitHub Pages, ücretsiz kaynaklar; ücretli API/deneme, sunucu veya gereksiz bağımlılık ekleme. Her ilde yeni uygulama oluşturma.
- ODbL kaynak katmanını ayrı tut. Kamu verisinin sitede görünmesi yeniden yayın izni değildir. Google'dan puan/yorum/tesis bilgisi toplama; arama bağlantısı serbest. Kaynak, tarih ve izin belirsizliğini saklama.
- Bilinmeyeni bilinmiyor bırak; adres/konum, açık olma, yıldız, belge ve sivil erişim farklı kanıt gerektirir. Kimlikleri koru; muhtemel tekrarları otomatik silme/birleştirme.
- Önce mevcut işi ve son başarılı Actions sonucunu kontrol et. Veri indirmeden yerel kalite raporunu çalıştır. Her ili ayrı ayrı AI ile işlemek yerine ortak kod ve istisna raporu kullan; aynı testi gerekmedikçe tekrar etme.
- Veri güncellemesi ayrı aday dizininde, kaynak lisansı ve anlık görüntü kontrolü, şema ve baz karşılaştırmasıyla yapılır. İstisnaları incelemeden üretim JSON'una aktarma.
- Her anlamlı iş paketi sonunda STATUS.md'ye gerçek değişiklik, kanıt/commit veya Actions bağlantısı, kalan riskleri ekle. ROADMAP.md'de yalnız doğrulanan işi tamamlandı işaretle. PROJECT_GUIDE.md'deki geçerli kısa devir özetini gerektiğinde güncelle. Kullanıcının hatırlatmasını bekleme.
- Sonuç bildirirken yapılan işi, eksikleri ve varsa yeni kararı açıkça belirt; test geçmediyse veya henüz çalışmadıysa bunu geçilmiş gibi sunma.

- Polisevleri özel kaynak araştırması, doğrulaması ve veri güncellemesi kullanıcı yeniden açıkça istemedikçe yapılmaz; mevcut editoryal hariç tutma/favori kimliği korunur.
- Askerî misafirhane/orduevi ve açıkça askerî hizmet bağlantısı bulunan konaklama kayıtları rehber kapsamı dışındadır. Yeni araştırma yapma; açık OSM ad/işletmeci/etiket işaretleri varsa aday üretmeden dışla, üretim JSON'una veya köprüye aktarma. Belirsiz kayıtları sivil kabulü kesinmiş gibi sunma. Bu kapsam kararı mevcut OSM kaydının doğruluğu veya hukuki statüsü hakkında iddia değildir.

- Ulusal bağımsız denetim sonrası ilk giriş: [güncel bakım planı](docs/NATIONAL_MAINTENANCE.md). Onaylı ulusal snapshot kaynak dosyaları sabittir; yenilemede güvenilir dış onay zinciri ve ayrı kullanıcı/yayın onayı zorunludur; tarihsel workflow tekrar çalıştırılmaz.

- Öğrenci yurtları (ham veya editoryal etkin `yurt` türü) rehberin görünür kapsamı dışındadır. Ham veriyi ve favori kimliklerini silme; liste, filtre, harita ve entegrasyon köprüsüne dahil etme. Normal kartlarda yalnız Google arama ve favori düğmesi; şüpheli ve resmî hariç kartlarda Google araması yok.

- Konum bağlantısı tesis adı/türü/ilçe/il ile Google Maps araması yapar; eski/teyitsiz açık adres aramaya eklenmez. Sonuç bir doğrulanmış tesis veya rota girişi değildir.
